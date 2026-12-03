"""Recette du projet de base, étape 4 : migrer le mur et le matériau du décor du formateur.

S'exécute dans l'éditeur de la copie de lecture de CarRendering :
    python -I tool/production/ue_python.py --projet CarRendering_final tool/production/recette/04_migrer_mur.py
L'éditeur de TRL01_Imagerie doit être fermé. Les textures Megascans suivent le matériau :
elles seront remplacées par des textures CC0 puis supprimées (étape 5).
"""
import os

import unreal

DESTINATION = os.path.expanduser(r"~\Documents\Unreal Projects\TRL01_Imagerie\Content")
PAQUETS = ["/Game/_MyFolder/SM_CarRendering_Wall", "/Game/_MyFolder/M_Master_noReapeat"]

options = unreal.MigrationOptions()
options.set_editor_property("prompt", False)
outils = unreal.AssetToolsHelpers.get_asset_tools()
outils.migrate_packages(PAQUETS, DESTINATION, options)

migres = []
for racine, _, fichiers in os.walk(os.path.join(DESTINATION, "_MyFolder")):
    migres += [os.path.relpath(os.path.join(racine, f), DESTINATION) for f in fichiers]
print("migrés :", sorted(migres))
