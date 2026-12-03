"""Recette du projet de base, étape 1 : les captures de référence de CarRendering.

Pilote chaque caméra de la scène (Cam01 à Cam03), puis une vue d'ensemble, et capture la vue
en mode jeu, sans les icônes. S'exécute hors de l'éditeur, sur la copie de lecture.

Usage : python -I tool/production/recette/01_captures_references.py <dossier> [--port 8001]
"""
import argparse
import json
import pathlib
import sys
import time

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from ue_mcp import ClientMcp, resultat  # noqa: E402
from ue_python import executer  # noqa: E402

EDITEUR = "EditorToolset.EditorAppToolset"
SANS_ANNOTATION = {"gridSpacing": 0, "gridExtent": 0, "gridHeight": 0, "maxLabelDistance": 0,
                   "classFilter": {"refPath": "/Script/Engine.Actor"}, "maxLabels": 0}
VUE_ENSEMBLE = {"location": {"x": -2300, "y": 2300, "z": 1900}, "rotation": {"pitch": -35, "yaw": -45, "roll": 0},
                "scale": {"x": 1, "y": 1, "z": 1}}


def python(code, projet):
    res = executer(code, projet=projet)
    sortie = "\n".join(l.get("output", "") for l in res.get("output", []))
    if not res.get("success"):
        raise RuntimeError(sortie or res.get("result"))
    return sortie


def capturer(client, dossier, nom, transform=None):
    if transform is None:
        transform, _ = resultat(client.appeler("call_tool", {"toolset_name": EDITEUR, "tool_name": "GetCameraTransform", "arguments": {}}))
    res, err = resultat(client.appeler("call_tool", {"toolset_name": EDITEUR, "tool_name": "CaptureViewport", "arguments": {
        "captureTransform": transform, "annotations": SANS_ANNOTATION, "bShowUI": False}}), dossier, nom)
    if err:
        raise RuntimeError(res)
    print(nom, "FOV", res.get("cameraFOV"), res.get("image"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dossier")
    ap.add_argument("--port", type=int, default=8001)
    ap.add_argument("--projet", default="CarRendering_final")
    args = ap.parse_args()
    dossier = pathlib.Path(args.dossier)

    python("import unreal\nunreal.get_editor_subsystem(unreal.LevelEditorSubsystem).editor_set_game_view(True)", args.projet)
    client = ClientMcp(f"http://127.0.0.1:{args.port}/mcp")
    client.ouvrir()
    try:
        for cam in ("Cam01", "Cam02", "Cam03"):
            python(
                "import unreal\n"
                "les = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)\n"
                f"cam = [a for a in unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors() if a.get_actor_label() == '{cam}'][0]\n"
                "les.pilot_level_actor(cam)\n", args.projet)
            time.sleep(2.0)
            capturer(client, dossier, f"reference_{cam.lower()}")
        python("import unreal\nunreal.get_editor_subsystem(unreal.LevelEditorSubsystem).eject_pilot_level_actor()", args.projet)
        time.sleep(1.0)
        capturer(client, dossier, "reference_vue_ensemble", VUE_ENSEMBLE)
    finally:
        client.fermer()
        python("import unreal\nunreal.get_editor_subsystem(unreal.LevelEditorSubsystem).editor_set_game_view(False)", args.projet)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
