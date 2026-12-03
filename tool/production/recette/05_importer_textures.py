"""Recette du projet de base, étape 5 : importe les textures CC0 du décor et retire les Megascans.

S'exécute dans l'éditeur de TRL01_Imagerie. Le dossier des PNG prêts (sortie de 05_textures_cc0.py,
sous-dossier « pret ») se donne en définissant DOSSIER avant le code :
    python -I tool/production/ue_python.py -c "$(printf 'DOSSIER = r"%s"\n' <dossier>/pret; cat tool/production/recette/05_importer_textures.py)"
"""
import os

import unreal

DOSSIER = globals().get("DOSSIER")
if not DOSSIER or not os.path.isdir(DOSSIER):
    raise RuntimeError("Définir DOSSIER, le dossier des PNG prêts, avant d'exécuter ce script.")
DESTINATION = "/Game/TRL01/Environment/Plateau/Textures"
MEGASCANS = "/Game/_MyFolder"

eal = unreal.EditorAssetLibrary

# 1. L'import
taches = []
for fichier in sorted(os.listdir(DOSSIER)):
    if not fichier.endswith(".png"):
        continue
    t = unreal.AssetImportTask()
    t.set_editor_property("filename", os.path.join(DOSSIER, fichier))
    t.set_editor_property("destination_path", DESTINATION)
    t.set_editor_property("automated", True)
    t.set_editor_property("replace_existing", True)
    t.set_editor_property("save", False)
    taches.append(t)
unreal.AssetToolsHelpers.get_asset_tools().import_asset_tasks(taches)

# 2. Les réglages : couleur en sRGB, normale DirectX, ORD en masques linéaires
for chemin in eal.list_assets(DESTINATION, recursive=False):
    tex = unreal.load_asset(chemin)
    nom = tex.get_name()
    if nom.endswith("_N"):
        tex.set_editor_property("compression_settings", unreal.TextureCompressionSettings.TC_NORMALMAP)
        tex.set_editor_property("srgb", False)
        tex.set_editor_property("flip_green_channel", False)
        tex.set_editor_property("lod_group", unreal.TextureGroup.TEXTUREGROUP_WORLD_NORMAL_MAP)
    elif nom.endswith("_ORD"):
        tex.set_editor_property("compression_settings", unreal.TextureCompressionSettings.TC_MASKS)
        tex.set_editor_property("srgb", False)
    else:
        tex.set_editor_property("srgb", True)
    eal.save_loaded_asset(tex)
    print(nom, tex.get_editor_property("compression_settings"), "sRGB", tex.get_editor_property("srgb"),
          tex.blueprint_get_size_x(), "x", tex.blueprint_get_size_y())

# 3. Les Megascans : leurs références passent aux textures du sol, puis ils disparaissent
remplacement = {"_D": "T_Plateau_Sol_BC", "_N": "T_Plateau_Sol_N", "_ORDp": "T_Plateau_Sol_ORD"}
for chemin in eal.list_assets(MEGASCANS, recursive=True):
    ancien = unreal.load_asset(chemin)
    for suffixe, nouveau in remplacement.items():
        if ancien.get_name().endswith(suffixe):
            cible = unreal.load_asset(f"{DESTINATION}/{nouveau}")
            print("remplace", ancien.get_name(), "par", nouveau, eal.consolidate_assets(cible, [ancien]))
            break
eal.save_directory("/Game/TRL01", only_if_is_dirty=True, recursive=True)
if eal.does_directory_exist(MEGASCANS):
    restes = eal.list_assets(MEGASCANS, recursive=True)
    if not restes:
        eal.delete_directory(MEGASCANS)
    print("restes Megascans :", restes)
