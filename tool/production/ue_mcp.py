"""Client minimal du serveur MCP d'Unreal Engine 5.8 (plugin Unreal MCP), en HTTP.

Il permet aux scripts de production d'appeler les outils de l'éditeur sans passer
par la configuration de Claude Code. Les images renvoyées par un outil sont
enregistrées en PNG.

Exemples :
    python -I tool/production/ue_mcp.py outils
    python -I tool/production/ue_mcp.py appel list_toolsets "{}"
    python -I tool/production/ue_mcp.py appel call_tool "{...}" --images dossier/
"""
import argparse
import base64
import json
import pathlib
import sys
import urllib.error
import urllib.request

URL = "http://127.0.0.1:8000/mcp"
VERSION_PROTOCOLE = "2025-06-18"


class ClientMcp:
    def __init__(self, url=URL, delai=600):
        self.url = url
        self.delai = delai
        self.session = None
        self.n = 0

    def _poster(self, corps):
        entetes = {
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
            "MCP-Protocol-Version": VERSION_PROTOCOLE,
        }
        if self.session:
            entetes["Mcp-Session-Id"] = self.session
        req = urllib.request.Request(self.url, data=json.dumps(corps).encode("utf-8"), headers=entetes, method="POST")
        try:
            with urllib.request.urlopen(req, timeout=self.delai) as rep:
                if rep.headers.get("Mcp-Session-Id"):
                    self.session = rep.headers["Mcp-Session-Id"]
                brut = rep.read().decode("utf-8")
                type_ = rep.headers.get("Content-Type", "")
        except urllib.error.HTTPError as e:
            raise RuntimeError(f"HTTP {e.code} : {e.read().decode('utf-8', 'replace')}") from None
        if not brut.strip():
            return None
        if "text/event-stream" in type_:
            # Flux SSE : on garde le dernier message qui porte la réponse à notre requête.
            reponse = None
            for bloc in brut.split("\n\n"):
                donnees = "".join(l[5:].strip() for l in bloc.splitlines() if l.startswith("data:"))
                if donnees:
                    msg = json.loads(donnees)
                    if "result" in msg or "error" in msg:
                        reponse = msg
            return reponse
        return json.loads(brut)

    def requete(self, methode, params=None):
        self.n += 1
        msg = self._poster({"jsonrpc": "2.0", "id": self.n, "method": methode, "params": params or {}})
        if msg is None:
            raise RuntimeError(f"Pas de réponse à {methode}")
        if "error" in msg:
            raise RuntimeError(f"{methode} : {msg['error']}")
        return msg["result"]

    def ouvrir(self):
        res = self.requete("initialize", {
            "protocolVersion": VERSION_PROTOCOLE,
            "capabilities": {},
            "clientInfo": {"name": "trl01-production", "version": "1.0"},
        })
        self._poster({"jsonrpc": "2.0", "method": "notifications/initialized"})
        return res

    def fermer(self):
        if not self.session:
            return
        req = urllib.request.Request(self.url, method="DELETE", headers={"Mcp-Session-Id": self.session})
        try:
            urllib.request.urlopen(req, timeout=10).close()
        except Exception:
            pass

    def outils(self):
        return self.requete("tools/list")["tools"]

    def appeler(self, nom, arguments=None):
        return self.requete("tools/call", {"name": nom, "arguments": arguments or {}})


def extraire_images(valeur, dossier_images, prefixe, compteur):
    """Remplace les images {mimeType, data} d'un résultat par le chemin du PNG enregistré."""
    if isinstance(valeur, dict):
        if str(valeur.get("mimeType", "")).startswith("image/") and isinstance(valeur.get("data"), str):
            compteur[0] += 1
            if not dossier_images:
                return f"[image {valeur['mimeType']}, non enregistrée]"
            dossier = pathlib.Path(dossier_images)
            dossier.mkdir(parents=True, exist_ok=True)
            chemin = dossier / f"{prefixe}_{compteur[0]:02d}.png"
            chemin.write_bytes(base64.b64decode(valeur["data"]))
            return f"[image enregistrée : {chemin}]"
        return {k: extraire_images(v, dossier_images, prefixe, compteur) for k, v in valeur.items()}
    if isinstance(valeur, list):
        return [extraire_images(v, dossier_images, prefixe, compteur) for v in valeur]
    if isinstance(valeur, str) and valeur[:1] in "{[":
        try:
            return extraire_images(json.loads(valeur), dossier_images, prefixe, compteur)
        except ValueError:
            return valeur
    return valeur


def resultat(res, dossier_images=None, prefixe="capture"):
    """Renvoie le contenu utile d'un résultat d'outil, images enregistrées en PNG."""
    compteur = [0]
    if res.get("structuredContent") is not None:
        contenu = extraire_images(res["structuredContent"], dossier_images, prefixe, compteur)
    else:
        contenu = []
        for item in res.get("content", []):
            if item.get("type") == "image":
                contenu.append(extraire_images(item, dossier_images, prefixe, compteur))
            elif item.get("type") == "text":
                contenu.append(extraire_images(item["text"], dossier_images, prefixe, compteur))
        contenu = contenu[0] if len(contenu) == 1 else contenu
    if isinstance(contenu, dict) and set(contenu) == {"returnValue"}:
        contenu = contenu["returnValue"]
    return contenu, bool(res.get("isError"))


def afficher_resultat(res, dossier_images=None, prefixe="capture"):
    """Affiche le contenu d'un résultat d'outil et enregistre ses images."""
    contenu, erreur = resultat(res, dossier_images, prefixe)
    print(contenu if isinstance(contenu, str) else json.dumps(contenu, ensure_ascii=False, indent=1)[:20000])
    if erreur:
        print("[l'outil signale une erreur]")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--port", type=int, default=8000, help="port du serveur MCP (8000 par défaut)")
    sous = ap.add_subparsers(dest="commande", required=True)
    sous.add_parser("outils", help="liste les outils exposés")
    a = sous.add_parser("appel", help="appelle un outil")
    a.add_argument("nom")
    a.add_argument("arguments", nargs="?", default="{}", help="arguments JSON, ou @fichier.json")
    a.add_argument("--images", help="dossier où enregistrer les images renvoyées")
    a.add_argument("--prefixe", default="capture")
    args = ap.parse_args()

    client = ClientMcp(f"http://127.0.0.1:{args.port}/mcp")
    info = client.ouvrir()
    print(f"# serveur : {info.get('serverInfo')} ; protocole {info.get('protocolVersion')}", file=sys.stderr)
    try:
        if args.commande == "outils":
            for o in client.outils():
                print(f"## {o['name']}\n{o.get('description', '').strip()}\nentrée : {json.dumps(o.get('inputSchema', {}), ensure_ascii=False)}\n")
        else:
            texte = args.arguments
            if texte.startswith("@"):
                texte = pathlib.Path(texte[1:]).read_text(encoding="utf-8")
            afficher_resultat(client.appeler(args.nom, json.loads(texte)), args.images, args.prefixe)
    finally:
        client.fermer()


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
