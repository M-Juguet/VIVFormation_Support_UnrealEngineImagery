"""Chapitre 1 : les deux captures du document « l'essentiel de la journée ».

python -I tool/production/ch1/captures_essentiel_ch1.py <dossier>
1. L'éditeur entier ouvert sur L_Demo_Ch1, une shader ball sélectionnée (fenêtre Slate, pleine définition).
2. Le plateau brut, la ConceptCar au centre (vue 3D, caméra temporaire à 24 mm).
"""
import pathlib
import sys
import time

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from capturer_camera import capturer, python  # noqa: E402
from ue_mcp import ClientMcp, resultat  # noqa: E402

SLATE = "SlateInspectorToolset.SlateInspectorToolset"
EDITEUR = "EditorToolset.EditorAppToolset"


def main():
    dossier = pathlib.Path(sys.argv[1])
    python(
        "import unreal\n"
        "unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).load_level('/Game/TRL01/Maps/L_Demo_Ch1')\n"
        "acts = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)\n"
        "balle = [a for a in acts.get_all_level_actors() if a.get_actor_label() == 'ShaderBall_02'][0]\n"
        "acts.set_selected_level_actors([balle])\n")
    client = ClientMcp()
    client.ouvrir()
    try:
        fenetres, _ = resultat(client.appeler("call_tool", {"toolset_name": SLATE, "tool_name": "Windows", "arguments": {"action": "list", "index": -1}}))
        for f in reversed(fenetres):
            if f["index"] > 0:
                client.appeler("call_tool", {"toolset_name": SLATE, "tool_name": "Windows", "arguments": {"action": "close", "index": f["index"]}})
        vue = {"location": {"x": -520, "y": -620, "z": 330}, "rotation": {"pitch": -20, "yaw": 50, "roll": 0}, "scale": {"x": 1, "y": 1, "z": 1}}
        client.appeler("call_tool", {"toolset_name": EDITEUR, "tool_name": "SetCameraTransform", "arguments": {"transform": vue}})
        time.sleep(4)
        print(resultat(client.appeler("call_tool", {"toolset_name": SLATE, "tool_name": "Screenshot", "arguments": {"ref": "w1"}}), dossier, "ch1_editeur_demo")[0])
    finally:
        client.fermer()

    python("import unreal\nunreal.get_editor_subsystem(unreal.LevelEditorSubsystem).load_level('/Game/TRL01/Maps/L_Plateau_Brut')\n")
    time.sleep(3)
    r = capturer(dossier, "ch1_plateau_brut_conceptcar", (-1150, -1150, 520), (0, -18, 45), 24, attente=6.0)
    print(r.get("image"))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
