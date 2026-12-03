"""Test du pilotage de l'interface par le MCP : ouvrir le menu File, le capturer, le refermer.

Usage : python -I tool/production/test_mcp_interface.py <dossier_images>
"""
import json
import pathlib
import re
import sys
import time

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from ue_mcp import ClientMcp, resultat  # noqa: E402

SLATE = "SlateInspectorToolset.SlateInspectorToolset"


def slate(client, nom, arguments, dossier=None, prefixe="capture"):
    contenu, erreur = resultat(client.appeler("call_tool", {"toolset_name": SLATE, "tool_name": nom, "arguments": arguments}), dossier, prefixe)
    if erreur:
        raise RuntimeError(f"{nom} : {contenu}")
    return contenu


def main():
    dossier = pathlib.Path(sys.argv[1])
    client = ClientMcp()
    client.ouvrir()
    try:
        fenetres = slate(client, "Windows", {"action": "list", "index": -1})
        print("fenêtres :", fenetres)
        # Referme le Message Log s'il est ouvert par-dessus l'éditeur.
        for f in fenetres:
            if f["title"] == "Message Log":
                slate(client, "Windows", {"action": "close", "index": f["index"]})
                print("Message Log refermé")
        slate(client, "Observe", {"ref": "w1", "maxDepth": 40})
        arbre = slate(client, "Snapshot", {"ref": "w1", "maxDepth": 40, "bIncludeSourceLocations": False})
        ref_file = re.search(r'button "File" .*\[ref=(\w+)\]', arbre).group(1)
        print("bouton File :", ref_file)

        print("capture de la fenêtre principale :", slate(client, "Screenshot", {"ref": "w1"}, dossier, "t4c_fenetre"))

        slate(client, "Click", {"ref": ref_file, "button": "left", "doubleClick": False,
                                "modifiers": {"bShift": False, "bCtrl": False, "bAlt": False, "bCmd": False}})
        time.sleep(1.0)
        fenetres = slate(client, "Windows", {"action": "list", "index": -1})
        print("fenêtres, menu ouvert :", fenetres)
        print("capture, menu ouvert :", slate(client, "Screenshot", {"ref": ""}, dossier, "t4d_menu_file"))
        print(slate(client, "Snapshot", {"ref": "", "maxDepth": 6, "bIncludeSourceLocations": False})[:3000])
        slate(client, "PressKey", {"key": "Escape"})
        print("menu refermé :", slate(client, "Windows", {"action": "list", "index": -1}))
    finally:
        client.fermer()


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
