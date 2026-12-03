"""Recette du projet de base, étape 5 : supprime les restes Megascans et crée MI_Plateau_Mur et MI_Plateau_Sol.

python -I tool/production/ue_python.py tool/production/recette/05_instances_plateau.py

Répétition (paramètre Tiling de M_Decor, appliqué aux UV du maillage) : chez le formateur,
6 sur le mur et 15 sur un sol de 30 m (une dalle de 2 m). Nos textures : mur 3 × 3 m, sol 2 × 2 m,
sur un sol de 40 m : 4 sur le mur, 20 sur le sol. À juger à l'écran à 1 m de distance.
"""
import unreal

eal = unreal.EditorAssetLibrary
mel = unreal.MaterialEditingLibrary
PLATEAU = "/Game/TRL01/Environment/Plateau"
TEX = f"{PLATEAU}/Textures"

# Les restes Megascans : des redirecteurs que plus rien ne référence
if eal.does_directory_exist("/Game/_MyFolder"):
    print("Megascans supprimés :", eal.delete_directory("/Game/_MyFolder"))

parent = unreal.load_asset(f"{PLATEAU}/M_Decor")
fabrique = unreal.MaterialInstanceConstantFactoryNew()
outils = unreal.AssetToolsHelpers.get_asset_tools()

REGLAGES = {
    "Mur": {"Tiling": 4.0, "Offset": 1.0, "Normal Intensity": 1.0},
    "Sol": {"Tiling": 20.0, "Offset": 2.0, "Normal Intensity": 1.0},
}
for role, scalaires in REGLAGES.items():
    chemin = f"{PLATEAU}/MI_Plateau_{role}"
    mi = unreal.load_asset(chemin) if eal.does_asset_exist(chemin) else outils.create_asset(
        f"MI_Plateau_{role}", PLATEAU, unreal.MaterialInstanceConstant, fabrique)
    mel.set_material_instance_parent(mi, parent)
    mel.set_material_instance_texture_parameter_value(mi, "Base Color Texture", unreal.load_asset(f"{TEX}/T_Plateau_{role}_BC"))
    mel.set_material_instance_texture_parameter_value(mi, "Normal Map", unreal.load_asset(f"{TEX}/T_Plateau_{role}_N"))
    mel.set_material_instance_texture_parameter_value(mi, "ORDp Texture", unreal.load_asset(f"{TEX}/T_Plateau_{role}_ORD"))
    for nom, valeur in scalaires.items():
        mel.set_material_instance_scalar_parameter_value(mi, nom, valeur)
    mel.update_material_instance(mi)
    eal.save_loaded_asset(mi)
    print(chemin, {n: mel.get_material_instance_scalar_parameter_value(mi, n) for n in scalaires})
print("contenu :", eal.list_assets("/Game/TRL01", recursive=True))
