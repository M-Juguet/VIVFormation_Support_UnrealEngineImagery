"""Chapitre 1, captures de l'interface : fenêtre entière, panneaux, menus, vue 3D.

S'exécute sur le projet de capture (copie de TRL01_ch1_projet.zip avec le pilotage activé) :
    python -I tool/production/ch1/captures_ch1_interface.py <dossier_brut> [figure ...]
Écrit des PNG bruts (nom de la figure) dans le dossier ; finaliser_captures.py les met au format.
"""
import pathlib
import re
import sys
import time

from PIL import Image

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import slate as s  # noqa: E402
from ue_python import executer  # noqa: E402


def python(code):
    res = executer(code)
    sortie = "\n".join(l.get("output", "") for l in res.get("output", []))
    if not res.get("success"):
        raise RuntimeError(sortie or res.get("result"))
    return sortie


class Fenetre:
    """Une capture de la fenêtre principale et la géométrie de ses widgets (pour découper)."""

    def __init__(self, client, dossier, nom):
        s.observer(client, "w1", 80)
        self.arbre = s.arbre(client, "w1", 80)
        self.chemin = s.capturer_widget(client, "w1", dossier, nom)
        self.image = Image.open(self.chemin).convert("RGB")
        x, y, w, h = self.geo("w1")
        self.origine = (x, y)
        self.echelle = self.image.size[0] / w

    def geo(self, ref):
        l = s.ligne(self.arbre, ref)
        m = re.search(r"\[pos=(-?\d+),(-?\d+) size=(\d+),(\d+)\]", l)
        return tuple(int(v) for v in m.groups())

    def rect(self, ref, marge=0):
        """Rectangle en pixels de l'image : positions physiques, tailles logiques (constaté)."""
        x, y, w, h = self.geo(ref)
        x0, y0 = x - self.origine[0], y - self.origine[1]
        return (max(0, x0 - marge), max(0, y0 - marge),
                min(self.image.size[0], x0 + int(w * self.echelle) + marge),
                min(self.image.size[1], y0 + int(h * self.echelle) + marge))

    def ref(self, motif):
        refs = s.chercher(self.arbre, motif)
        if not refs:
            raise RuntimeError(f"widget introuvable : {motif}")
        return refs[0]

    def bouton(self, motif):
        """Le bouton qui contient la ligne correspondant au motif (le premier parent « button »)."""
        lignes = self.arbre.splitlines()
        cible = self.ref(motif)
        i = next(k for k, l in enumerate(lignes) if f"[ref={cible}]" in l)
        retrait = len(lignes[i]) - len(lignes[i].lstrip())
        for k in range(i - 1, -1, -1):
            r = len(lignes[k]) - len(lignes[k].lstrip())
            if r < retrait and lignes[k].lstrip().startswith("button"):
                return re.search(r"\[ref=(\w+)\]", lignes[k]).group(1)
        raise RuntimeError(f"pas de bouton autour de : {motif}")


def popup(client, dossier, nom, ref_bouton, attente=1.0):
    """Ouvre un menu par son bouton, capture la fenêtre du menu, puis la referme."""
    s.cliquer(client, ref_bouton)
    time.sleep(attente)
    chemin = s.capturer_widget(client, "", dossier, nom)
    s.fermer_fenetres_secondaires(client)
    time.sleep(0.4)
    return chemin


def sous_le_bouton(fond_rect, image_fond, image_menu, bouton_rect, sortie):
    """Compose une bande d'image (fond_rect) avec un menu collé sous le bouton."""
    x0, y0, x1, y1 = fond_rect
    menu = Image.open(image_menu).convert("RGB")
    bx0, by0, bx1, by1 = bouton_rect
    hauteur = max(y1 - y0, (by1 - y0) + menu.size[1] + 8)
    largeur = max(x1 - x0, (bx0 - x0) + menu.size[0] + 8)
    toile = Image.new("RGB", (largeur, hauteur), (21, 21, 21))
    toile.paste(image_fond.crop(fond_rect), (0, 0))
    toile.paste(menu, (max(0, bx0 - x0), by1 - y0 + 4))
    toile.save(sortie)


def main():
    dossier = pathlib.Path(sys.argv[1])
    dossier.mkdir(parents=True, exist_ok=True)
    voulues = set(sys.argv[2:])

    def faire(nom):
        return not voulues or nom in voulues

    client = s.ClientMcp()
    client.ouvrir()
    try:
        s.fermer_fenetres_secondaires(client)
        python("import unreal\n"
               "unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).load_level('/Game/TRL01/Maps/L_Plateau')\n"
               "unreal.get_editor_subsystem(unreal.EditorActorSubsystem).select_nothing()\n")
        s.activer_selection(client)
        s.placer_vue(client, -880, -880, 260, -10, 45)
        time.sleep(10)
        f = Fenetre(client, dossier, "brut_plateau_fenetre")

        if faire("plateau_outliner"):
            f.image.save(dossier / "plateau_outliner.png")
        if faire("editor_overview_annotated"):
            f.image.save(dossier / "editor_overview_base.png")
            zones = {
                "menus": f.rect(f.ref(r'button "File"')),
                "barre": f.rect(f.ref(r'button "Save Current Level"')),
                "outliner": f.rect(f.ref(r'tab "Outliner"')),
                "details": f.rect(f.ref(r'tab "Details"')),
                "drawer": f.rect(f.ref(r'button "Content Drawer"')),
                "statut": f.rect(f.ref(r'button "All Saved"')),
            }
            (dossier / "editor_overview_zones.txt").write_text(repr(zones), encoding="utf-8")
        if faire("main_toolbar"):
            y = f.rect(f.ref(r'button "Save Current Level"'))[1]
            f.image.crop((0, y - 14, f.image.size[0], y + 70)).save(dossier / "main_toolbar.png")
        if faire("viewport_toolbar"):
            y = f.rect(f.ref(r'text "Perspective"'))[1]
            outliner_x = f.rect(f.ref(r'tab "Outliner"'))[0]
            bande = (0, y - 20, outliner_x - 4, y + 60)
            f.image.crop(bande).save(dossier / "viewport_toolbar.png")
        if faire("outliner_panel"):
            o = f.rect(f.ref(r'tab "Outliner"'))
            d = f.rect(f.ref(r'tab "Details"'))
            f.image.crop((o[0] - 4, o[1] - 4, f.image.size[0], d[1] - 10)).save(dossier / "outliner_panel.png")

        # Les menus : (figure, motif du texte du bouton, marge à gauche, marge à droite)
        menus = (("modes_menu", r'text "Selection Mode"', 200, 500),
                 ("viewport_view_menu", r'text "Perspective"', 400, 300),
                 ("view_modes_menu", r'text "Lit"', 400, 300),
                 ("camera_speed", r'text "1" ', 400, 400),
                 ("snapping_toolbar", r'text "10" ', 700, 600))
        for nom, motif, gauche, droite in menus:
            if not faire(nom):
                continue
            try:
                ref_bouton = f.bouton(motif)
                menu = popup(client, dossier, f"brut_{nom}", ref_bouton)
                r = f.rect(ref_bouton)
                sous_le_bouton((max(0, r[0] - gauche), r[1] - 20, min(f.image.size[0], r[2] + droite), r[3] + 20),
                               f.image, menu, r, dossier / f"{nom}.png")
                print("fait :", nom)
            except Exception as e:  # une figure ratée n'arrête pas les autres
                print("ÉCHEC", nom, e)
                s.fermer_fenetres_secondaires(client)

        # Le Content Drawer
        if faire("content_drawer"):
            s.cliquer(client, f.ref(r'button "Content Drawer"'))
            time.sleep(2)
            Fenetre(client, dossier, "brut_content_drawer").image.save(dossier / "content_drawer.png")
            s.touche(client, "Escape")
            s.cliquer(client, f.ref(r'button "Content Drawer"'))
            time.sleep(1)
    finally:
        client.fermer()


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
