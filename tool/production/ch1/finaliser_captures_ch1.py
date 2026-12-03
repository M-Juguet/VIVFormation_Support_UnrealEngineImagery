"""Chapitre 1 : met les captures brutes au format de l'application et les range dans assets/images.

    C:/Workspace/tools/py313-cad/Scripts/python.exe -I tool/production/ch1/finaliser_captures_ch1.py <dossier_brut>

Pleine largeur : 1920 px de large ; côte à côte : 1280 px au plus ; jamais agrandies. JPG qualité 88.
La figure 1.13 reçoit ses zones numérotées.
"""
import ast
import pathlib
import sys

from PIL import Image, ImageDraw, ImageFont

RACINE = pathlib.Path(__file__).resolve().parents[3]
SORTIE = RACINE / "assets/images"

# figure : (fichier brut, mise en page)
FIGURES = {
    "plateau_outliner": ("plateau_outliner.png", "pleine"),
    "lumen_panneau_conceptcar": ("lumen_panneau_conceptcar_01.png", "pleine"),
    "lit_path_tracing": ("lit_path_tracing.png", "cote"),
    "editor_overview_annotated": ("editor_overview_annote.png", "pleine"),
    "main_toolbar": ("main_toolbar.png", "pleine"),
    "viewport_toolbar": ("viewport_toolbar.png", "cote"),
    "outliner_panel": ("outliner_panel.png", "cote"),
    "details_panel": ("details_panel.png", "cote"),
    "modes_menu": ("modes_menu.png", "cote"),
    "viewport_view_menu": ("viewport_view_menu.png", "cote"),
    "view_modes_menu": ("view_modes_menu.png", "cote"),
    "camera_speed": ("camera_speed.png", "cote"),
    "transform_units": ("transform_units.png", "cote"),
    "content_drawer": ("content_drawer.png", "pleine"),
    "trl01_folder_tree": ("trl01_folder_tree.png", "cote"),
    "naming_plateau": ("naming_plateau.png", "cote"),
    "gizmos_translate_rotate_scale": ("gizmos_translate_rotate_scale.png", "pleine"),
    "details_transform_units": ("details_transform_units.png", "cote"),
    "snapping_toolbar": ("snapping_toolbar.png", "cote"),
    "outliner_attach_hierarchy": ("outliner_attach_hierarchy.png", "cote"),
    "mise_en_place_plateau": ("mise_en_place_plateau_01.png", "pleine"),
    "mise_en_place_outliner": ("mise_en_place_outliner.png", "cote"),
    "mise_en_place_tournette": ("mise_en_place_tournette_01.png", "cote"),
}


def annoter(dossier):
    """Figure 1.13 : pastilles numérotées sur les sept zones de l'éditeur."""
    image = Image.open(dossier / "editor_overview_base.png").convert("RGB")
    zones = ast.literal_eval((dossier / "editor_overview_zones.txt").read_text(encoding="utf-8"))
    w, h = image.size
    centre = lambda r: ((r[0] + r[2]) // 2, (r[1] + r[3]) // 2)
    points = [
        (int(w * 0.36), centre(zones["menus"])[1] + 4),                      # 1 la barre de menus, après Help
        (zones["barre"][2] + 60, centre(zones["barre"])[1]),                 # 2 la barre d'outils
        (int(w * 0.38), int(h * 0.45)),                                      # 3 la vue 3D
        (zones["outliner"][2] + 60, centre(zones["outliner"])[1]),           # 4 l'Outliner
        (zones["details"][2] + 60, centre(zones["details"])[1]),             # 5 Details
        (zones["drawer"][2] + 40, centre(zones["drawer"])[1] - 70),          # 6 le Content Drawer
        (zones["statut"][0] - 60, centre(zones["statut"])[1] - 70),          # 7 la barre d'état
    ]
    trace = ImageDraw.Draw(image)
    rayon = int(h * 0.024)
    police = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", int(rayon * 1.3))
    for i, (x, y) in enumerate(points, start=1):
        trace.ellipse((x - rayon, y - rayon, x + rayon, y + rayon), fill=(232, 93, 4), outline=(255, 255, 255), width=4)
        trace.text((x, y), str(i), fill=(255, 255, 255), font=police, anchor="mm")
    image.save(dossier / "editor_overview_annote.png")


def main():
    dossier = pathlib.Path(sys.argv[1])
    annoter(dossier)
    SORTIE.mkdir(parents=True, exist_ok=True)
    for figure, (brut, mise) in FIGURES.items():
        source = dossier / brut
        if not source.exists():
            print("absente :", figure)
            continue
        image = Image.open(source).convert("RGB")
        largeur_max = 1920 if mise == "pleine" else 1280
        if image.size[0] > largeur_max:
            image = image.resize((largeur_max, round(image.size[1] * largeur_max / image.size[0])), Image.LANCZOS)
        cible = SORTIE / f"placeholder_{figure}_unreal.jpg"
        image.save(cible, quality=88)
        print(f"{cible.name} : {image.size[0]} × {image.size[1]}, {cible.stat().st_size // 1024} Ko")


if __name__ == "__main__":
    main()
