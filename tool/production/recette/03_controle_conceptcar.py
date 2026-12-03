"""Recette du projet de base, étape 3 : contrôle visuel de la ConceptCar (axe avant, intérieur).

Dans le niveau d'exemple de la ConceptCar, la voiture est mise sans rotation le temps des
captures, puis le niveau est rechargé sans être enregistré.

Usage : python -I tool/production/recette/03_controle_conceptcar.py <dossier>
"""
import pathlib
import sys
import time

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from ue_mcp import ClientMcp, resultat  # noqa: E402
from ue_python import executer  # noqa: E402

EDITEUR = "EditorToolset.EditorAppToolset"
SANS_ANNOTATION = {"gridSpacing": 0, "gridExtent": 0, "gridHeight": 0, "maxLabelDistance": 0,
                   "classFilter": {"refPath": "/Script/Engine.Actor"}, "maxLabels": 0}
VUES = {
    # nom : (position, rotation pitch/yaw)
    "conceptcar_flanc_moins_y": ((15, -750, 80), (0, 90)),
    "conceptcar_face_plus_x": ((900, 0, 90), (-2, 180)),
    "conceptcar_interieur": ((10, 0, 85), (-5, 0)),
}


def python(code):
    res = executer(code)
    if not res.get("success"):
        raise RuntimeError(res)
    return "\n".join(l.get("output", "") for l in res.get("output", []))


def main():
    dossier = pathlib.Path(sys.argv[1])
    python("import unreal\n"
           "unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).editor_set_game_view(True)\n"
           "car = [a for a in unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors() if a.get_actor_label() == 'SM_AutomotiveTP_Car'][0]\n"
           "car.set_actor_location_and_rotation(unreal.Vector(0, 0, 0), unreal.Rotator(0, 0, 0), False, False)\n")
    client = ClientMcp()
    client.ouvrir()
    try:
        for nom, ((x, y, z), (pitch, yaw)) in VUES.items():
            t = {"location": {"x": x, "y": y, "z": z}, "rotation": {"pitch": pitch, "yaw": yaw, "roll": 0},
                 "scale": {"x": 1, "y": 1, "z": 1}}
            time.sleep(1.0)
            res, err = resultat(client.appeler("call_tool", {"toolset_name": EDITEUR, "tool_name": "CaptureViewport", "arguments": {
                "captureTransform": t, "annotations": SANS_ANNOTATION, "bShowUI": False}}), dossier, nom)
            print(nom, res.get("image") if isinstance(res, dict) else res)
    finally:
        client.fermer()
        python("import unreal\n"
               "unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).editor_set_game_view(False)\n"
               "unreal.EditorLoadingAndSavingUtils.new_blank_map(False)\n")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
