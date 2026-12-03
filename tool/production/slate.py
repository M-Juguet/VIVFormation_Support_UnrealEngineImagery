"""Aides pour piloter l'interface de l'éditeur par le MCP (SlateInspectorToolset) et capturer.

Utilisées par les scripts de captures des chapitres. Toutes les fonctions prennent un ClientMcp ouvert.
"""
import pathlib
import re
import sys
import time

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from ue_mcp import ClientMcp, resultat  # noqa: E402,F401

SLATE = "SlateInspectorToolset.SlateInspectorToolset"
EDITEUR = "EditorToolset.EditorAppToolset"
SANS_MOD = {"bShift": False, "bCtrl": False, "bAlt": False, "bCmd": False}
SANS_ANNOTATION = {"gridSpacing": 0, "gridExtent": 0, "gridHeight": 0, "maxLabelDistance": 0,
                   "classFilter": {"refPath": "/Script/Engine.Actor"}, "maxLabels": 0}


def outil(client, toolset, nom, arguments=None, dossier=None, prefixe="capture"):
    contenu, erreur = resultat(client.appeler("call_tool", {"toolset_name": toolset, "tool_name": nom,
                                                             "arguments": arguments or {}}), dossier, prefixe)
    if erreur:
        raise RuntimeError(f"{nom} : {str(contenu)[:400]}")
    return contenu


def fenetres(client):
    return outil(client, SLATE, "Windows", {"action": "list", "index": -1})


def fermer_fenetres_secondaires(client):
    for f in reversed(fenetres(client)):
        if f["index"] > 0:
            outil(client, SLATE, "Windows", {"action": "close", "index": f["index"]})
            time.sleep(0.3)


def observer(client, ref="w1", profondeur=60):
    outil(client, SLATE, "Observe", {"ref": ref, "maxDepth": profondeur})


def arbre(client, ref="", profondeur=60):
    return outil(client, SLATE, "Snapshot", {"ref": ref, "maxDepth": profondeur, "bIncludeSourceLocations": False})


def chercher(texte, motif):
    """Les refs des lignes de l'arbre qui correspondent au motif (expression régulière)."""
    return [m.group(1) for ligne in texte.splitlines() if re.search(motif, ligne)
            for m in [re.search(r"\[ref=(\w+)\]", ligne)] if m]


def ligne(texte, ref):
    return next((l for l in texte.splitlines() if f"[ref={ref}]" in l), "")


def cliquer(client, ref, bouton="left", double=False):
    outil(client, SLATE, "Click", {"ref": ref, "button": bouton, "doubleClick": double, "modifiers": SANS_MOD})


def survoler(client, ref):
    outil(client, SLATE, "Hover", {"ref": ref})


def touche(client, touche_):
    outil(client, SLATE, "PressKey", {"key": touche_})


def capturer_widget(client, ref, dossier, nom):
    """Capture un widget (ou la fenêtre active si ref vide) ; renvoie le chemin du PNG."""
    dossier = pathlib.Path(dossier)
    outil(client, SLATE, "Screenshot", {"ref": ref}, dossier, nom)
    return dossier / f"{nom}_01.png"


def capturer_vue(client, dossier, nom, transform=None):
    if transform is None:
        transform = outil(client, EDITEUR, "GetCameraTransform")
    outil(client, EDITEUR, "CaptureViewport", {"captureTransform": transform, "annotations": SANS_ANNOTATION,
                                               "bShowUI": False}, pathlib.Path(dossier), nom)
    return pathlib.Path(dossier) / f"{nom}_01.png"


def fenetre_menu(client):
    """La fenêtre du menu ouvert : la plus haute des fenêtres secondaires, infobulles exclues."""
    t = arbre(client, "", 12)
    meilleure, hauteur = None, -1
    lignes = t.splitlines()
    for k, l in enumerate(lignes):
        m = re.match(r'window (?:"[^"]*" )?\[pos=-?\d+,-?\d+ size=(\d+),(\d+)\] \[ref=(\w+)\]', l)
        if not m or m.group(3) == "w1":
            continue
        suivante = lignes[k + 1] if k + 1 < len(lignes) else ""
        if "tooltip" in suivante or "tooltip" in "".join(lignes[k + 1:k + 3]):
            continue
        if int(m.group(2)) > hauteur:
            meilleure, hauteur = m.group(3), int(m.group(2))
    return meilleure


def choisir_dans_menu(client, motif):
    """Clique l'entrée du menu ouvert dont la ligne correspond au motif."""
    ref = fenetre_menu(client)
    observer(client, ref, 30)
    choix = chercher(arbre(client, ref, 30), motif)
    if not choix:
        raise RuntimeError(f"entrée de menu introuvable : {motif}")
    cliquer(client, choix[0])


def activer_selection(client):
    """Remet le sélecteur de mode sur Selection Mode (un chargement de niveau par Python le laisse vide)."""
    import time as _t
    observer(client, "w1", 80)
    t = arbre(client, "w1", 80)
    textes = chercher(t, r'text "(No Active Mode|Selection Mode)"')
    if not textes or "Selection Mode" in ligne(t, textes[0]):
        return
    lignes = t.splitlines()
    i = next(k for k, l in enumerate(lignes) if f"[ref={textes[0]}]" in l)
    bouton = next(re.search(r"\[ref=(\w+)\]", lignes[k]).group(1) for k in range(i - 1, -1, -1)
                  if lignes[k].lstrip().startswith("button"))
    cliquer(client, bouton)
    _t.sleep(0.8)
    try:
        choisir_dans_menu(client, r'generic "Selection')
    except RuntimeError:
        pass
    _t.sleep(0.5)
    fermer_fenetres_secondaires(client)


def placer_vue(client, x, y, z, pitch, yaw, roll=0):
    outil(client, EDITEUR, "SetCameraTransform", {"transform": {
        "location": {"x": x, "y": y, "z": z}, "rotation": {"pitch": pitch, "yaw": yaw, "roll": roll},
        "scale": {"x": 1, "y": 1, "z": 1}}})
