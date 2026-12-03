"""Recette du projet de base, étape 6 : construit le niveau L_Plateau.

python -I tool/production/ue_python.py tool/production/recette/06_construire_plateau.py
Les réglages sont en tête de fichier ; le script est rejouable (il reconstruit le niveau).
"""
import unreal

NIVEAU = "/Game/TRL01/Maps/L_Plateau"
PLATEAU = "/Game/TRL01/Environment/Plateau"

HDRI = "/HDRIBackdrop/Textures/circus_maximus_2_4k"
HDRI_INTENSITE = 17000.0   # cd/m² : environ 70 000 lux au sol (tool/production/analyser_hdri.py)
HDRI_LACET = 90.0          # le soleil de l'HDRI est à −60° d'azimut au lacet 0 : +90° le place à +30°
HDRI_TAILLE = 1500.0       # m, choisie par le formateur (10 000 était trop grand)

# Variante « A » : un soleil (Directional Light) calé sur celui de l'HDRI, que la Sky Light ne rend pas.
# Variante « B » : l'HDRI seule. On peut la forcer en définissant VARIANTE avant ce code.
VARIANTE = globals().get("VARIANTE", "A")
SOLEIL = {"azimut": 30.0, "hauteur": 31.0, "lux": 92000.0, "angle_source": 0.53}

# L'exposition est portée par les réglages de l'appareil, comme une photo de plein jour :
# ISO 100, 1/250 s, f/8, soit EV100 ≈ 14, sans compensation (comme CAM_Heros).
EXPOSITION = {"iso": 100.0, "vitesse": 250.0, "ouverture": 8.0, "compensation": 0.0}

acteurs = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
les = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
eal = unreal.EditorAssetLibrary

# Le niveau : on repart d'un niveau vide à chaque exécution
if eal.does_asset_exist(NIVEAU):
    les.load_level(NIVEAU)
else:
    les.new_level(NIVEAU)
for a in acteurs.get_all_level_actors():
    acteurs.destroy_actor(a)


def poser(maillage, label, position=(0, 0, 0), echelle=(1, 1, 1), materiau=None):
    a = acteurs.spawn_actor_from_object(unreal.load_asset(maillage), unreal.Vector(*position))
    a.set_actor_label(label)
    a.set_actor_scale3d(unreal.Vector(*echelle))
    if materiau:
        a.static_mesh_component.set_material(0, unreal.load_asset(materiau))
    return a


# Le mur porte son matériau par défaut, pour qu'il soit complet seul
mur_sm = unreal.load_asset(f"{PLATEAU}/SM_Plateau_Mur")
mur_sm.set_material(0, unreal.load_asset(f"{PLATEAU}/MI_Plateau_Mur"))
eal.save_loaded_asset(mur_sm)

poser("/Engine/BasicShapes/Plane", "Sol", echelle=(40, 40, 1), materiau=f"{PLATEAU}/MI_Plateau_Sol")
poser(f"{PLATEAU}/SM_Plateau_Mur", "Mur")
poser("/Game/ConceptCar/Car/SM_AutomotiveTP_Car", "ConceptCar")

# Le ciel
classe = eal.load_blueprint_class("/HDRIBackdrop/Blueprints/HDRIBackdrop")
ciel = acteurs.spawn_actor_from_class(classe, unreal.Vector(0, 0, -10), unreal.Rotator(0, 0, HDRI_LACET))
ciel.set_actor_label("HDRIBackdrop")
ciel.set_editor_property("cubemap", unreal.load_asset(HDRI))
ciel.set_editor_property("intensity", HDRI_INTENSITE)
ciel.set_editor_property("size", HDRI_TAILLE)
# La Sky Light de l'HDRI Backdrop capture le dôme (SLS_CapturedScene) : on la recapture
ciel.get_component_by_class(unreal.SkyLightComponent).recapture_sky()

if VARIANTE == "A":
    soleil = acteurs.spawn_actor_from_class(
        unreal.DirectionalLight, unreal.Vector(0, 0, 600),
        unreal.Rotator(0, -SOLEIL["hauteur"], SOLEIL["azimut"] + 180.0))
    soleil.set_actor_label("Soleil")
    lc = soleil.light_component
    lc.set_editor_property("intensity", SOLEIL["lux"])
    lc.set_editor_property("light_source_angle", SOLEIL["angle_source"])
    lc.set_editor_property("mobility", unreal.ComponentMobility.MOVABLE)

# L'image
ppv = acteurs.spawn_actor_from_class(unreal.PostProcessVolume, unreal.Vector(0, 0, 0))
ppv.set_actor_label("PPV_Global")
ppv.set_editor_property("unbound", True)
s = ppv.get_editor_property("settings")


def regler(nom, valeur):
    s.set_editor_property(f"override_{nom}", True)
    s.set_editor_property(nom, valeur)


regler("auto_exposure_method", unreal.AutoExposureMethod.AEM_MANUAL)
regler("auto_exposure_apply_physical_camera_exposure", True)
regler("camera_iso", EXPOSITION["iso"])
regler("camera_shutter_speed", EXPOSITION["vitesse"])
regler("depth_of_field_fstop", EXPOSITION["ouverture"])
regler("auto_exposure_bias", EXPOSITION["compensation"])
regler("local_exposure_middle_grey_bias", 0.0)
regler("local_exposure_highlight_contrast_scale", 1.0)
regler("local_exposure_shadow_contrast_scale", 0.9)
regler("local_exposure_detail_strength", 1.0)
regler("bloom_method", unreal.BloomMethod.BM_FFT)
regler("bloom_intensity", 0.5)
regler("vignette_intensity", 0.4)
regler("lumen_final_gather_quality", 2.0)
regler("lumen_reflection_quality", 2.0)
regler("lumen_front_layer_translucency_reflections", True)
regler("path_tracing_max_bounces", 16)
ppv.set_editor_property("settings", s)

les.save_current_level()
print("L_Plateau :", [(a.get_actor_label(), a.get_class().get_name()) for a in acteurs.get_all_level_actors()])
