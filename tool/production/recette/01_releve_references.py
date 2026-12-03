"""Recette du projet de base, étape 1 : relevé de la scène de référence CarRendering.

S'exécute dans l'éditeur (python -I tool/production/ue_python.py --projet CarRendering_final <ce fichier>),
sur une copie de lecture du projet. N'écrit rien dans le projet.
Imprime un JSON : acteurs, caméras, mur (bornes, et distances de sa face intérieure).
"""
import json
import math

import unreal

monde = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
acteurs = unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors()


def vec(v):
    return [round(v.x, 2), round(v.y, 2), round(v.z, 2)]


def rot(r):
    return {"roll": round(r.roll, 2), "pitch": round(r.pitch, 2), "yaw": round(r.yaw, 2)}


releve = {"niveau": monde.get_path_name(), "acteurs": [], "cameras": [], "mur": None}
mur = None
for a in acteurs:
    origine, etendue = a.get_actor_bounds(False)
    fiche = {
        "label": a.get_actor_label(),
        "classe": a.get_class().get_name(),
        "position": vec(a.get_actor_location()),
        "rotation": rot(a.get_actor_rotation()),
        "echelle": vec(a.get_actor_scale3d()),
        "bornes_centre": vec(origine),
        "bornes_demi": vec(etendue),
    }
    if isinstance(a, unreal.StaticMeshActor):
        sm = a.static_mesh_component.static_mesh
        fiche["maillage"] = sm.get_path_name() if sm else None
        fiche["materiaux"] = [m.get_path_name() if m else None for m in a.static_mesh_component.get_materials()]
        if sm and "Wall" in sm.get_name():
            mur = a
    releve["acteurs"].append(fiche)
    if isinstance(a, unreal.CineCameraActor):
        c = a.get_cine_camera_component()
        f = c.filmback
        releve["cameras"].append({
            "label": a.get_actor_label(),
            "position": vec(a.get_actor_location()),
            "rotation": rot(a.get_actor_rotation()),
            "focale_mm": round(c.current_focal_length, 2),
            "ouverture": round(c.current_aperture, 2),
            "capteur_mm": [round(f.sensor_width, 2), round(f.sensor_height, 2)],
            "mise_au_point_cm": round(c.focus_settings.manual_focus_distance, 1),
        })

if mur:
    origine, etendue = mur.get_actor_bounds(False)
    centre = unreal.Vector(origine.x, origine.y, 50.0)
    distances = {}
    for angle in range(0, 360, 45):
        rad = math.radians(angle)
        fin = centre + unreal.Vector(math.cos(rad) * 5000, math.sin(rad) * 5000, 0)
        coup = unreal.SystemLibrary.line_trace_single(
            monde, centre, fin, unreal.TraceTypeQuery.TRACE_TYPE_QUERY1, True, [], unreal.DrawDebugTrace.NONE, True)
        if coup:
            h = coup.to_tuple()
            # to_tuple : (blocking_hit, initial_overlap, time, distance, location, ...)
            distances[f"{angle}°"] = round(h[3], 1)
        else:
            distances[f"{angle}°"] = None
    sommet = unreal.SystemLibrary.line_trace_single(
        monde, unreal.Vector(origine.x + etendue.x - 1, origine.y, origine.z + etendue.z + 500),
        unreal.Vector(origine.x + etendue.x - 1, origine.y, -100), unreal.TraceTypeQuery.TRACE_TYPE_QUERY1,
        True, [], unreal.DrawDebugTrace.NONE, True)
    releve["mur"] = {
        "label": mur.get_actor_label(),
        "bornes_centre": vec(origine),
        "bornes_demi": vec(etendue),
        "hors_tout_cm": [round(2 * etendue.x, 1), round(2 * etendue.y, 1), round(2 * etendue.z, 1)],
        "face_interieure_depuis_le_centre_cm": distances,
        "triangles_lod0": mur.static_mesh_component.static_mesh.get_num_triangles(0),
    }

print(json.dumps(releve, ensure_ascii=False, indent=1))
