"""Emballe une copie de projet Unreal pour les apprenants : retire le pilotage, nettoie, contrôle, zippe.

Usage : python -I tool/production/emballer_projet.py <dossier_du_projet> <archive.zip>

1. Retire les outils de production : les plugins ModelContextProtocol et AllToolsets du .uproject,
   la section Python à distance de Config/DefaultEngine.ini, le .mcp.json.
2. Supprime Saved, Intermediate, DerivedDataCache.
3. Refuse l'emballage si du contenu d'Epic ou de Fab est présent (ConceptCar, Megascans, Fab).
4. Zippe le dossier (le dossier du projet à la racine de l'archive) et affiche sa taille.
"""
import json
import pathlib
import shutil
import sys
import zipfile

PLUGINS_PRODUCTION = {"ModelContextProtocol", "AllToolsets"}
SECTION_PYTHON = "[/Script/PythonScriptPlugin.PythonScriptPluginSettings]"
INTERDITS = ("Content/ConceptCar", "Content/Megascans", "Content/Fab", "Content/_MyFolder")


def retirer_pilotage(racine):
    up = next(racine.glob("*.uproject"))
    donnees = json.loads(up.read_text(encoding="utf-8-sig"))
    donnees["Plugins"] = [p for p in donnees.get("Plugins", []) if p["Name"] not in PLUGINS_PRODUCTION]
    up.write_text(json.dumps(donnees, indent="\t"), encoding="utf-8")

    ini = racine / "Config/DefaultEngine.ini"
    lignes = ini.read_text(encoding="utf-8-sig").splitlines()
    garde, dans_section = [], False
    for l in lignes:
        if l.strip().startswith("["):
            dans_section = l.strip() == SECTION_PYTHON
        if not dans_section:
            garde.append(l)
    ini.write_text("\r\n".join(garde).rstrip() + "\r\n", encoding="utf-8")
    (racine / ".mcp.json").unlink(missing_ok=True)


def controler(racine):
    erreurs = []
    up = next(racine.glob("*.uproject"))
    noms = {p["Name"] for p in json.loads(up.read_text(encoding="utf-8-sig")).get("Plugins", [])}
    if noms & PLUGINS_PRODUCTION:
        erreurs.append(f"plugins de production encore présents : {noms & PLUGINS_PRODUCTION}")
    if "bRemoteExecution" in (racine / "Config/DefaultEngine.ini").read_text(encoding="utf-8-sig"):
        erreurs.append("le Python à distance est encore activé")
    for interdit in INTERDITS:
        if (racine / interdit).exists():
            erreurs.append(f"contenu d'Epic ou de Fab présent : {interdit}")
    for dossier in ("Saved", "Intermediate", "DerivedDataCache"):
        if (racine / dossier).exists():
            erreurs.append(f"dossier à supprimer : {dossier}")
    return erreurs


def main():
    racine = pathlib.Path(sys.argv[1]).resolve()
    archive = pathlib.Path(sys.argv[2]).resolve()
    retirer_pilotage(racine)
    for dossier in ("Saved", "Intermediate", "DerivedDataCache"):
        shutil.rmtree(racine / dossier, ignore_errors=True)
    erreurs = controler(racine)
    if erreurs:
        sys.exit("Emballage refusé :\n- " + "\n- ".join(erreurs))
    with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for f in sorted(racine.rglob("*")):
            if f.is_file():
                z.write(f, pathlib.Path(racine.name) / f.relative_to(racine))
    with zipfile.ZipFile(archive) as z:
        fichiers = z.namelist()
    print(f"{archive} : {archive.stat().st_size / 1048576:.1f} Mo, {len(fichiers)} fichiers")
    for nom in fichiers:
        print("  ", nom)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
