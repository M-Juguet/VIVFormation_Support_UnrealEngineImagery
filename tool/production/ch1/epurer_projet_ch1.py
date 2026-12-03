"""Chapitre 1 : ne garde dans la copie d'emballage que ce qui sert au chapitre 1.

S'exécute dans l'éditeur ouvert sur la COPIE d'emballage, jamais sur le projet de production :
    python -I tool/production/ue_python.py tool/production/ch1/epurer_projet_ch1.py

Reste : L_Demo_Ch1, L_Plateau (le plateau brut, sans voiture), SM_Plateau_Mur en gris neutre,
/Game/InterchangePipeline. Part : la ConceptCar (contenu d'Epic, l'apprenant la fait entrer),
les matériaux et textures du décor (chapitre 3), le plateau complet (corrigé du chapitre 4),
le niveau /Game/Main du modèle.
"""
import unreal

eal = unreal.EditorAssetLibrary
les = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
acteurs = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)

projet = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_dir())
assert "emballage" in projet, f"Ce script ne s'exécute que sur la copie d'emballage, pas sur {projet}"

# 1. Le mur, en gris neutre par défaut
mur = unreal.load_asset("/Game/TRL01/Environment/Plateau/SM_Plateau_Mur")
mur.set_material(0, unreal.load_asset("/Engine/BasicShapes/BasicShapeMaterial"))
eal.save_loaded_asset(mur)

# 2. Le plateau brut, sans la voiture
les.load_level("/Game/TRL01/Maps/L_Plateau_Brut")
for a in acteurs.get_all_level_actors():
    if a.get_actor_label() == "ConceptCar":
        acteurs.destroy_actor(a)
les.save_current_level()

# 3. Ce qui ne sert pas au chapitre 1
unreal.EditorLoadingAndSavingUtils.new_blank_map(False)
for chemin in ("/Game/TRL01/Maps/L_Plateau", "/Game/TRL01/Environment/Plateau/MI_Plateau_Mur",
               "/Game/TRL01/Environment/Plateau/MI_Plateau_Sol", "/Game/TRL01/Environment/Plateau/M_Decor",
               "/Game/Main", "/Game/Main_BuiltData"):
    if eal.does_asset_exist(chemin):
        print("supprimé", chemin, eal.delete_asset(chemin))
for dossier in ("/Game/TRL01/Environment/Plateau/Textures", "/Game/ConceptCar"):
    if eal.does_directory_exist(dossier):
        print("supprimé", dossier, eal.delete_directory(dossier))

# 4. Le plateau brut devient L_Plateau
print("renommé", eal.rename_asset("/Game/TRL01/Maps/L_Plateau_Brut", "/Game/TRL01/Maps/L_Plateau"))

# 5. Contrôle : contenu restant, et ce dont dépend chaque niveau
ar = unreal.AssetRegistryHelpers.get_asset_registry()
opts = unreal.AssetRegistryDependencyOptions(include_soft_package_references=True, include_hard_package_references=True)
print("contenu :", sorted(str(a) for a in eal.list_assets("/Game", recursive=True)))
for niveau in ("/Game/TRL01/Maps/L_Plateau", "/Game/TRL01/Maps/L_Demo_Ch1", "/Game/TRL01/Environment/Plateau/SM_Plateau_Mur"):
    deps = [str(d) for d in ar.get_dependencies(niveau, opts) if str(d).startswith("/Game")]
    manquants = [d for d in deps if not eal.does_asset_exist(d)]
    print(niveau, "dépend de", deps, "; manquants :", manquants)
