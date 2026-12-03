"""Recette du projet de base, étape 6 : règle la lumière et l'exposition de L_Plateau, sans reconstruire.

python -I tool/production/ue_python.py tool/production/recette/06_regler_lumiere.py

Échelle physique : l'appareil du plateau est réglé comme pour une photo de plein jour,
et les sources sont en unités réelles (ciel en cd/m², soleil en lux).
- Appareil : ISO 100, 1/250 s, f/8, soit EV100 ≈ 14, compensation 0 (comme CAM_Heros).
- Ciel : l'HDRI à 17 000 cd/m² donne environ 22 000 lux de ciel au sol (analyser_hdri.py).
- Soleil : 92 000 lux, azimut +30°, hauteur 31°, calé sur le soleil de l'HDRI.
"""
import unreal

APPAREIL = {"iso": 100.0, "vitesse": 250.0, "ouverture": 8.0, "compensation": 0.0}
HDRI_INTENSITE = 17000.0
HDRI_TAILLE = 1500.0   # choisie par le formateur

acteurs = {a.get_actor_label(): a for a in unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors()}

ppv = acteurs["PPV_Global"]
s = ppv.get_editor_property("settings")
for nom, valeur in (("camera_iso", APPAREIL["iso"]), ("camera_shutter_speed", APPAREIL["vitesse"]),
                    ("depth_of_field_fstop", APPAREIL["ouverture"]), ("auto_exposure_bias", APPAREIL["compensation"])):
    s.set_editor_property(f"override_{nom}", True)
    s.set_editor_property(nom, valeur)
ppv.set_editor_property("settings", s)

ciel = acteurs["HDRIBackdrop"]
ciel.set_editor_property("intensity", HDRI_INTENSITE)
ciel.set_editor_property("size", HDRI_TAILLE)
ciel.get_component_by_class(unreal.SkyLightComponent).recapture_sky()

acteurs["Soleil"].set_is_temporarily_hidden_in_editor(False)
unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).save_current_level()
print("réglé : appareil", APPAREIL, "; HDRI", HDRI_INTENSITE, "cd/m²,", HDRI_TAILLE, "m ; soleil visible")
