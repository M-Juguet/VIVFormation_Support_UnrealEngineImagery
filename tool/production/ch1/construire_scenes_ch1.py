"""Chapitre 1 : la scène de démonstration et le plateau brut, avec l'éclairage par défaut d'Epic.

python -I tool/production/ue_python.py tool/production/ch1/construire_scenes_ch1.py

L'éclairage par défaut reprend celui du niveau /Game/Main du modèle MFG Blank : le Blueprint
SunSky du plugin Sun Position, un brouillard de hauteur, et un Post Process Volume en exposition
automatique physique (EV100 de −10 à 20, compensation 1).
Ne jamais dupliquer un niveau par duplicate_asset puis l'ouvrir dans la même session :
l'éditeur plante (« Old world not cleaned up by garbage collection »). On part d'un niveau neuf.

- L_Demo_Ch1 : un sol, trois shader balls et trois sphères, pour les démonstrations.
- L_Plateau_Brut : le sol de 40 m et le mur en gris neutre, la ConceptCar à l'origine.
"""
import unreal

eal = unreal.EditorAssetLibrary
les = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
acteurs = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
GRIS = unreal.load_asset("/Engine/BasicShapes/BasicShapeMaterial")


def niveau_neuf(chemin):
    if eal.does_asset_exist(chemin):
        unreal.EditorLoadingAndSavingUtils.new_blank_map(False)
        eal.delete_asset(chemin)
    les.new_level(chemin)
    soleil_ciel = acteurs.spawn_actor_from_class(eal.load_blueprint_class("/SunPosition/SunSky"), unreal.Vector(0, 0, 0))
    soleil_ciel.set_actor_label("SunSky")
    brouillard = acteurs.spawn_actor_from_class(unreal.ExponentialHeightFog, unreal.Vector(0, 0, 0))
    brouillard.set_actor_label("ExponentialHeightFog")
    ppv = acteurs.spawn_actor_from_class(unreal.PostProcessVolume, unreal.Vector(0, 0, 0))
    ppv.set_actor_label("PostProcessVolume")
    ppv.set_editor_property("unbound", True)
    s = ppv.get_editor_property("settings")
    for nom, valeur in (("auto_exposure_method", unreal.AutoExposureMethod.AEM_HISTOGRAM),
                        ("auto_exposure_apply_physical_camera_exposure", True),
                        ("auto_exposure_bias", 1.0),
                        ("auto_exposure_min_brightness", -10.0),
                        ("auto_exposure_max_brightness", 20.0)):
        s.set_editor_property(f"override_{nom}", True)
        s.set_editor_property(nom, valeur)
    ppv.set_editor_property("settings", s)


def poser(maillage, label, position=(0, 0, 0), echelle=(1, 1, 1), rotation=(0, 0, 0), materiau=None):
    a = acteurs.spawn_actor_from_object(unreal.load_asset(maillage), unreal.Vector(*position), unreal.Rotator(*rotation))
    a.set_actor_label(label)
    a.set_actor_scale3d(unreal.Vector(*echelle))
    if materiau:
        for i in range(a.static_mesh_component.get_num_materials()):
            a.static_mesh_component.set_material(i, materiau)
    return a


niveau_neuf("/Game/TRL01/Maps/L_Demo_Ch1")
poser("/Engine/BasicShapes/Plane", "Sol", echelle=(20, 20, 1), materiau=GRIS)
for i, x in enumerate((-250, 0, 250)):
    poser("/Engine/EngineMeshes/SM_MatPreviewMesh_01", f"ShaderBall_{i + 1:02d}", (x, 0, 0))
    poser("/Engine/BasicShapes/Sphere", f"Sphere_{i + 1:02d}", (x, 300, 50))
les.save_current_level()
print("L_Demo_Ch1 :", [a.get_actor_label() for a in acteurs.get_all_level_actors()])

niveau_neuf("/Game/TRL01/Maps/L_Plateau_Brut")
poser("/Engine/BasicShapes/Plane", "Sol", echelle=(40, 40, 1), materiau=GRIS)
poser("/Game/TRL01/Environment/Plateau/SM_Plateau_Mur", "Mur", materiau=GRIS)
poser("/Game/ConceptCar/Car/SM_AutomotiveTP_Car", "ConceptCar")
les.save_current_level()
print("L_Plateau_Brut :", [a.get_actor_label() for a in acteurs.get_all_level_actors()])
