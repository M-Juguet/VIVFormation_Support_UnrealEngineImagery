"""Capture la vue d'une caméra cinéma temporaire : position, rotation, focale.

La caméra est créée, pilotée par la vue 3D, capturée par le MCP (champ de la caméra, mode jeu),
puis supprimée. Le niveau n'est pas enregistré.

Usage :
    python -I tool/production/capturer_camera.py <dossier> <nom> x y z roll pitch yaw focale_mm
"""
import pathlib
import sys
import time

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from ue_mcp import ClientMcp, resultat  # noqa: E402
from ue_python import executer  # noqa: E402

SANS_ANNOTATION = {"gridSpacing": 0, "gridExtent": 0, "gridHeight": 0, "maxLabelDistance": 0,
                   "classFilter": {"refPath": "/Script/Engine.Actor"}, "maxLabels": 0}


def python(code, projet="TRL01_Imagerie"):
    res = executer(code, projet=projet)
    if not res.get("success"):
        raise RuntimeError("\n".join(l.get("output", "") for l in res.get("output", [])) or res.get("result"))
    return "\n".join(l.get("output", "") for l in res.get("output", []))


def capturer(dossier, nom, position, rotation, focale, port=8000, projet="TRL01_Imagerie", attente=3.0):
    x, y, z = position
    roll, pitch, yaw = rotation
    python(
        "import unreal\n"
        "acteurs = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)\n"
        "les = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)\n"
        "for a in acteurs.get_all_level_actors():\n"
        "    if a.get_actor_label() == '_CaptureTemp': acteurs.destroy_actor(a)\n"
        f"cam = acteurs.spawn_actor_from_class(unreal.CineCameraActor, unreal.Vector({x}, {y}, {z}), unreal.Rotator({roll}, {pitch}, {yaw}))\n"
        "cam.set_actor_label('_CaptureTemp')\n"
        "c = cam.get_cine_camera_component()\n"
        "c.filmback.sensor_width = 36.0\n"
        "c.filmback.sensor_height = 20.25\n"
        f"c.set_editor_property('current_focal_length', {focale})\n"
        "c.focus_settings.focus_method = unreal.CameraFocusMethod.DISABLE\n"
        "les.editor_set_game_view(True)\n"
        "les.pilot_level_actor(cam)\n", projet)
    time.sleep(attente)
    client = ClientMcp(f"http://127.0.0.1:{port}/mcp")
    client.ouvrir()
    try:
        t, _ = resultat(client.appeler("call_tool", {"toolset_name": "EditorToolset.EditorAppToolset", "tool_name": "GetCameraTransform", "arguments": {}}))
        res, err = resultat(client.appeler("call_tool", {"toolset_name": "EditorToolset.EditorAppToolset", "tool_name": "CaptureViewport", "arguments": {
            "captureTransform": t, "annotations": SANS_ANNOTATION, "bShowUI": False}}), dossier, nom)
        if err:
            raise RuntimeError(res)
    finally:
        client.fermer()
        python(
            "import unreal\n"
            "acteurs = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)\n"
            "les = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)\n"
            "les.eject_pilot_level_actor()\n"
            "les.editor_set_game_view(False)\n"
            "for a in acteurs.get_all_level_actors():\n"
            "    if a.get_actor_label() == '_CaptureTemp': acteurs.destroy_actor(a)\n", projet)
    return res


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    d, n, *v = sys.argv[1:]
    v = list(map(float, v))
    r = capturer(pathlib.Path(d), n, v[0:3], v[3:6], v[6])
    print(n, "FOV", r.get("cameraFOV"), r.get("image"))
