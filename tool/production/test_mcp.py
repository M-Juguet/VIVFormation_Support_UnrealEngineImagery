"""Tests de contrôle du MCP d'Unreal Engine (lecture, captures).

Usage : python -I tool/production/test_mcp.py <dossier_images>
L'éditeur doit être ouvert sur le projet, serveur MCP démarré.
"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from ue_mcp import ClientMcp, afficher_resultat, resultat  # noqa: E402

EDITEUR = "EditorToolset.EditorAppToolset"
SCENE = "editor_toolset.toolsets.scene.SceneTools"


def outil(client, toolset, nom, arguments=None):
    return client.appeler("call_tool", {"toolset_name": toolset, "tool_name": nom, "arguments": arguments or {}})


def main():
    dossier = pathlib.Path(sys.argv[1])
    client = ClientMcp()
    client.ouvrir()
    try:
        print("## T3a · le niveau ouvert")
        afficher_resultat(outil(client, SCENE, "get_current_level"))
        print("\n## T3b · les acteurs")
        acteurs, _ = resultat(outil(client, SCENE, "find_actors", {"name": ""}))
        print(json.dumps(acteurs, ensure_ascii=False)[:1500])
        print("\n## T3c · les réglages de rendu")
        for cvar in ("r.Lumen.HardwareRayTracing.LightingMode", "r.Substrate", "r.PathTracing", "r.RayTracing.Enable"):
            valeurs, _ = resultat(outil(client, EDITEUR, "SearchCVars", {"name": cvar}))
            print(f"{cvar} = {valeurs.get(cvar, {}).get('value') if isinstance(valeurs, dict) else valeurs}")
        print("\n## T4a · capture de l'éditeur entier")
        afficher_resultat(outil(client, EDITEUR, "CaptureEditorImage"), dossier, "t4a_editeur")
        print("\n## T4b · capture de la vue 3D")
        camera, _ = resultat(outil(client, EDITEUR, "GetCameraTransform"))
        print("caméra :", json.dumps(camera, ensure_ascii=False))
        annotations = {"gridSpacing": 0, "gridExtent": 0, "gridHeight": 0, "maxLabelDistance": 0,
                       "classFilter": {"refPath": "/Script/Engine.Actor"}, "maxLabels": 0}
        afficher_resultat(outil(client, EDITEUR, "CaptureViewport",
                                {"captureTransform": camera, "annotations": annotations, "bShowUI": False}),
                          dossier, "t4b_vue")
    finally:
        client.fermer()


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
