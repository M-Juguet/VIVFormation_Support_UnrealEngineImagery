"""Active le pilotage (MCP d'Epic et Python à distance) dans un projet Unreal, éditeur fermé.

Il modifie le .uproject, Config/DefaultEngine.ini et les réglages utilisateur du projet.
À n'utiliser que sur des projets de production ou des copies de lecture : jamais sur un
projet destiné aux apprenants sans le retirer ensuite.

Usage : python -I tool/production/activer_pilotage.py <projet.uproject> [--port 8000]
"""
import argparse
import json
import pathlib

PLUGINS = ["ModelContextProtocol", "AllToolsets", "PythonScriptPlugin"]


def lire(p):
    b = p.read_bytes() if p.exists() else b""
    return b.decode("utf-8-sig"), (b"\r\n" in b)


def ecrire_section(p, section, valeurs):
    """Remplace ou ajoute une section d'un fichier .ini."""
    texte, crlf = lire(p)
    lignes = texte.replace("\r\n", "\n").split("\n")
    entete = f"[{section}]"
    nouveau = [entete] + [f"{k}={v}" for k, v in valeurs.items()]
    if entete in lignes:
        i = lignes.index(entete)
        j = i + 1
        while j < len(lignes) and not lignes[j].startswith("["):
            j += 1
        lignes[i:j] = nouveau + [""]
    else:
        while lignes and lignes[-1] == "":
            lignes.pop()
        lignes += ["", *nouveau, ""]
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(("\r\n" if crlf else "\n").join(lignes).encode("utf-8"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("uproject")
    ap.add_argument("--port", type=int, default=8000)
    args = ap.parse_args()
    up = pathlib.Path(args.uproject)
    racine = up.parent

    donnees = json.loads(lire(up)[0])
    plugins = donnees.setdefault("Plugins", [])
    for nom in PLUGINS:
        p = next((x for x in plugins if x["Name"] == nom), None)
        if p:
            p["Enabled"] = True
        else:
            plugins.append({"Name": nom, "Enabled": True})
    up.write_text(json.dumps(donnees, indent="\t") , encoding="utf-8")

    ecrire_section(racine / "Config/DefaultEngine.ini", "/Script/PythonScriptPlugin.PythonScriptPluginSettings", {
        "bRemoteExecution": "True",
        "RemoteExecutionMulticastBindAddress": "127.0.0.1",
        "RemoteExecutionMulticastTtl": "0",
    })
    ecrire_section(racine / "Saved/Config/WindowsEditor/EditorPerProjectUserSettings.ini",
                   "/Script/ModelContextProtocolEngine.ModelContextProtocolSettings", {
                       "ServerUrlPath": "/mcp",
                       "ServerPortNumber": str(args.port),
                       "bAutoStartServer": "True",
                       "bEnableToolSearch": "True",
                   })
    print(f"Pilotage activé dans {up.name} (MCP sur le port {args.port}, Python à distance sur 127.0.0.1).")


if __name__ == "__main__":
    main()
