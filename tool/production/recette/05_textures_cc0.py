"""Recette du projet de base, étape 5 : télécharge les textures CC0 du décor et assemble les cartes.

Pour chaque jeu Poly Haven : la couleur (BC), la normale DirectX (N), et la carte ORD
(occlusion en R, rugosité en G, déplacement en B), comme les lit M_Decor.
Les fichiers portent déjà leur nom d'asset : T_Plateau_Mur_BC.png, etc.

Usage (Python avec Pillow) :
    C:/Workspace/tools/py313-cad/Scripts/python.exe -I tool/production/recette/05_textures_cc0.py <dossier>
"""
import json
import pathlib
import sys
import urllib.request

from PIL import Image

JEUX = {"Mur": "beige_wall_001", "Sol": "concrete_floor_02"}
RESOLUTION = "2k"
AGENT = {"User-Agent": "trl01-production/1.0"}


def lire_json(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=AGENT), timeout=60) as r:
        return json.load(r)


def telecharger(url, chemin):
    with urllib.request.urlopen(urllib.request.Request(url, headers=AGENT), timeout=300) as r:
        chemin.write_bytes(r.read())
    return chemin


def carte(fichiers, nom):
    variantes = fichiers[nom][RESOLUTION]
    return variantes.get("jpg") or variantes.get("png")


def main():
    racine = pathlib.Path(sys.argv[1])
    sources = []
    for role, ident in JEUX.items():
        brut = racine / "brut" / ident
        brut.mkdir(parents=True, exist_ok=True)
        fichiers = lire_json(f"https://api.polyhaven.com/files/{ident}")
        info = lire_json(f"https://api.polyhaven.com/info/{ident}")
        chemins = {}
        for nom in ("Diffuse", "nor_dx", "Rough", "AO", "Displacement"):
            f = carte(fichiers, nom)
            chemins[nom] = telecharger(f["url"], brut / pathlib.Path(f["url"]).name)
            print(f"{ident} {nom} : {chemins[nom].stat().st_size // 1024} Ko")

        sortie = racine / "pret"
        sortie.mkdir(parents=True, exist_ok=True)
        Image.open(chemins["Diffuse"]).convert("RGB").save(sortie / f"T_Plateau_{role}_BC.png")
        Image.open(chemins["nor_dx"]).convert("RGB").save(sortie / f"T_Plateau_{role}_N.png")
        canaux = [Image.open(chemins[n]).convert("L") for n in ("AO", "Rough", "Displacement")]
        taille = canaux[1].size
        canaux = [c if c.size == taille else c.resize(taille, Image.LANCZOS) for c in canaux]
        Image.merge("RGB", canaux).save(sortie / f"T_Plateau_{role}_ORD.png")
        sources.append({"role": role, "id": ident, "nom": info.get("name"), "auteurs": info.get("authors"),
                        "dimensions_m": [round(d / 1000, 2) for d in info.get("dimensions", [])],
                        "page": f"https://polyhaven.com/a/{ident}", "licence": "CC0"})
    (racine / "sources.json").write_text(json.dumps(sources, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(sources, ensure_ascii=False))


if __name__ == "__main__":
    main()
