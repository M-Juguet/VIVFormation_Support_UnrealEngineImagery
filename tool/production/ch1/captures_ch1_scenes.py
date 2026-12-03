"""Chapitre 1, captures des scènes : démonstration, gizmos, Details, Content Browser, hiérarchies, mise en place.

Sur le projet de capture, après captures_ch1_interface.py :
    python -I tool/production/ch1/captures_ch1_scenes.py <dossier_brut> [figure ...]
Les niveaux sont modifiés en mémoire, jamais enregistrés.
Prérequis : la ConceptCar et le cyclo copiés dans Content (état d'après la migration de la section 6).
"""
import json
import pathlib
import sys
import time

from PIL import Image

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import slate as s  # noqa: E402
from captures_ch1_interface import Fenetre, python  # noqa: E402

CS = "ConfigSettingsToolset.ConfigSettingsToolset"


def charger(client, niveau):
    python("import unreal\n"
           f"unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).load_level('{niveau}')\n"
           "unreal.get_editor_subsystem(unreal.EditorActorSubsystem).select_nothing()\n")
    s.activer_selection(client)


def selectionner(label):
    python("import unreal\n"
           "acts = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)\n"
           f"acts.set_selected_level_actors([a for a in acts.get_all_level_actors() if a.get_actor_label() == '{label}'])\n")


def vue_jeu(actif):
    python(f"import unreal\nunreal.get_editor_subsystem(unreal.LevelEditorSubsystem).editor_set_game_view({actif})\n")


def zone_vue(f):
    """Le rectangle de la vue 3D dans la capture de la fenêtre."""
    y0 = f.rect(f.ref(r'text "Perspective"'))[3] + 8
    x1 = f.rect(f.ref(r'tab "Outliner"'))[0] - 6
    y1 = f.rect(f.ref(r'button "Content Drawer"'))[1] - 6
    return (4, y0, x1, y1)


def panneau_details(f, hauteur=None):
    d = f.rect(f.ref(r'tab "Details"'))
    bas = f.rect(f.ref(r'button "Content Drawer"'))[1] - 6
    return f.image.crop((d[0] - 4, d[1] - 4, f.image.size[0], bas if hauteur is None else d[1] + hauteur))


def main():
    dossier = pathlib.Path(sys.argv[1])
    voulues = set(sys.argv[2:])

    def faire(nom):
        return not voulues or nom in voulues

    client = s.ClientMcp()
    client.ouvrir()
    try:
        s.fermer_fenetres_secondaires(client)
        f0 = Fenetre(client, dossier, "brut_etat")
        if s.chercher(f0.arbre, r'"Dock in Layout"'):
            s.cliquer(client, f0.ref(r'button "Content Drawer"'))
            time.sleep(1)

        # --- La scène de démonstration ---
        if faire("details_panel") or faire("lumen_panneau_conceptcar") or faire("lit_path_tracing"):
            charger(client, "/Game/TRL01/Maps/L_Demo_Ch1")
        if faire("details_panel"):
            selectionner("ShaderBall_02")
            s.placer_vue(client, -520, -620, 330, -20, 50)
            time.sleep(6)
            f = Fenetre(client, dossier, "brut_demo_details")
            panneau_details(f).save(dossier / "details_panel.png")
            print("fait : details_panel")
        if faire("lumen_panneau_conceptcar") or faire("lit_path_tracing"):
            python("import unreal\n"
                   "acts = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)\n"
                   "acts.select_nothing()\n"
                   "p = acts.spawn_actor_from_object(unreal.load_asset('/Engine/BasicShapes/Cube'), unreal.Vector(0, -190, 150))\n"
                   "p.set_actor_label('Panneau_Blanc')\n"
                   "p.set_actor_scale3d(unreal.Vector(7.0, 0.05, 3.0))\n")
            vue_jeu(True)
            s.placer_vue(client, 120, 520, 140, -6, -100)
            time.sleep(8)
            s.capturer_vue(client, dossier, "lumen_panneau_conceptcar")
            print("fait : lumen_panneau_conceptcar")
        if faire("lit_path_tracing"):
            f_lit = Fenetre(client, dossier, "brut_lit")
            vue = zone_vue(f_lit)
            f_lit.image.crop(vue).save(dossier / "brut_lit_vue.png")
            bouton = f_lit.bouton(r'text "Lit"')
            s.cliquer(client, bouton)
            time.sleep(1)
            s.choisir_dans_menu(client, r'"Path Tracing')
            time.sleep(25)
            f_pt = Fenetre(client, dossier, "brut_path_tracing")
            f_pt.image.crop(vue).save(dossier / "brut_pt_vue.png")
            a, b = Image.open(dossier / "brut_lit_vue.png"), Image.open(dossier / "brut_pt_vue.png")
            toile = Image.new("RGB", (a.size[0] + b.size[0] + 16, max(a.size[1], b.size[1])), (255, 255, 255))
            toile.paste(a, (0, 0))
            toile.paste(b, (a.size[0] + 16, 0))
            toile.save(dossier / "lit_path_tracing.png")
            # Retour en Lit
            s.cliquer(client, f_pt.bouton(r'text "Path Tracing"'))
            time.sleep(1)
            s.choisir_dans_menu(client, r'"Lit')
            time.sleep(1)
            s.fermer_fenetres_secondaires(client)
            print("fait : lit_path_tracing")
        vue_jeu(False)

        # --- Les unités et les gizmos, sur le plateau ---
        if faire("gizmos_translate_rotate_scale") or faire("details_transform_units") or faire("transform_units"):
            a = {"containerName": "Project", "categoryName": "Editor", "sectionName": "EditorProjectAppearanceSettings"}
            try:
                s.outil(client, CS, "SetSectionProperties", dict(a, propertiesJson=json.dumps({"bDisplayUnitsOnComponentTransforms": True})))
            except Exception as e:
                print("unités :", e)
            charger(client, "/Game/TRL01/Maps/L_Plateau")
            python("import unreal\n"
                   "acts = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)\n"
                   "c = acts.spawn_actor_from_object(unreal.load_asset('/Engine/BasicShapes/Cube'), unreal.Vector(300, 0, 25))\n"
                   "c.set_actor_label('Cube')\n"
                   "acts.set_selected_level_actors([c])\n")
            s.placer_vue(client, 60, -240, 230, -30, 45)
            time.sleep(5)
            f = Fenetre(client, dossier, "brut_gizmo_w")
            d = f.rect(f.ref(r'tab "Details"'))
            haut = f.rect([r for r in s.chercher(f.arbre, r'text "Transform"') if f.geo(r)[0] >= f.geo(f.ref(r'tab "Details"'))[0] - 2][0])[1] - 10
            bas_loc = f.rect([r for r in s.chercher(f.arbre, r'"Location"') if f.geo(r)[0] >= f.geo(f.ref(r'tab "Details"'))[0] - 2][0])[3] + 12
            bas_ech = f.rect([r for r in s.chercher(f.arbre, r'"Scale"') if f.geo(r)[0] >= f.geo(f.ref(r'tab "Details"'))[0] - 2][0])[3] + 12
            if faire("details_transform_units"):
                f.image.crop((d[0] - 4, haut, f.image.size[0], bas_ech)).save(dossier / "details_transform_units.png")
            if faire("transform_units"):
                f.image.crop((d[0] - 4, haut, f.image.size[0], bas_loc)).save(dossier / "transform_units.png")
            if faire("gizmos_translate_rotate_scale"):
                vue = zone_vue(f)
                cx, cy = (vue[0] + vue[2]) // 2, (vue[1] + vue[3]) // 2
                demi = (vue[3] - vue[1]) // 3
                cadre = (cx - demi, cy - demi, cx + demi, cy + demi)
                images = [f.image.crop(cadre)]
                outils = [r for r in s.chercher(f.arbre, r"checkbox ") if f.geo(r)[1] < f.geo(f.ref(r'text "Perspective"'))[1] + 20][:4]
                for k, nom in ((2, "e"), (3, "r")):
                    s.cliquer(client, outils[k])
                    time.sleep(2)
                    images.append(Fenetre(client, dossier, f"brut_gizmo_{nom}").image.crop(cadre))
                s.cliquer(client, outils[1])
                l, h = images[0].size
                toile = Image.new("RGB", (3 * l + 32, h), (255, 255, 255))
                for i, im in enumerate(images):
                    toile.paste(im, (i * (l + 16), 0))
                toile.save(dossier / "gizmos_translate_rotate_scale.png")
            print("fait : gizmos, details_transform_units, transform_units")

        # --- Le Content Browser rangé ---
        if faire("trl01_folder_tree") or faire("naming_plateau"):
            python("import unreal\n"
                   "eal = unreal.EditorAssetLibrary\n"
                   "for d in ['Yaris/Polygonal', 'Echantillons', 'Materials/Master', 'Materials/Instances', 'Materials/Functions',\n"
                   "          'Materials/Demo', 'Textures/LUT', 'Decals', 'Lighting/IES', 'Lighting/HDRI', 'Cinematics', 'Environment/HalfDome']:\n"
                   "    eal.make_directory('/Game/TRL01/' + d)\n")
            for nom, chemin in (("trl01_folder_tree", "/Game/TRL01"), ("naming_plateau", "/Game/TRL01/Environment/Plateau")):
                if not faire(nom):
                    continue
                f0 = Fenetre(client, dossier, "brut_avant_drawer")
                s.cliquer(client, f0.ref(r'button "Content Drawer"'))
                time.sleep(1.5)
                s.outil(client, s.EDITEUR, "SetContentBrowserPath", {"path": chemin})
                time.sleep(2)
                f = Fenetre(client, dossier, f"brut_{nom}")
                haut = f.rect(f.ref(r'text "Favorites"'))[1] - 70
                bas = f.rect(f.ref(r'button "Content Drawer"'))[1] - 6
                f.image.crop((0, haut, int(f.image.size[0] * 0.62), bas)).save(dossier / f"{nom}.png")
                s.cliquer(client, f.ref(r'button "Content Drawer"'))
                time.sleep(1)
                print("fait :", nom)

        # --- Les hiérarchies et la mise en place ---
        if faire("outliner_attach_hierarchy"):
            charger(client, "/Game/TRL01/Maps/L_Plateau")
            python("import unreal\n"
                   "acts = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)\n"
                   "pile = acts.spawn_actor_from_class(unreal.Actor, unreal.Vector(300, 0, 0))\n"
                   "pile.set_actor_label('Pile')\n"
                   "pile.root_component.set_mobility(unreal.ComponentMobility.STATIC)\n"
                   "z = 0\n"
                   "for nom, cote in (('Caisse_A', 0.4), ('Caisse_B', 0.3), ('Caisse_C', 0.2)):\n"
                   "    c = acts.spawn_actor_from_object(unreal.load_asset('/Engine/BasicShapes/Cube'), unreal.Vector(300, 0, z + cote * 50))\n"
                   "    c.set_actor_label(nom); c.set_actor_scale3d(unreal.Vector(cote, cote, cote)); z += cote * 100\n"
                   "    c.attach_to_actor(pile, '', unreal.AttachmentRule.KEEP_WORLD, unreal.AttachmentRule.KEEP_WORLD, unreal.AttachmentRule.KEEP_WORLD, False)\n"
                   "acts.set_selected_level_actors([pile])\n")
            time.sleep(2)
            f = Fenetre(client, dossier, "brut_attach")
            o = f.rect(f.ref(r'tab "Outliner"'))
            d = f.rect(f.ref(r'tab "Details"'))
            f.image.crop((o[0] - 4, o[1] - 4, f.image.size[0], d[1] - 10)).save(dossier / "outliner_attach_hierarchy.png")
            print("fait : outliner_attach_hierarchy")

        if faire("mise_en_place_plateau") or faire("mise_en_place_outliner") or faire("mise_en_place_tournette"):
            charger(client, "/Game/TRL01/Maps/L_Plateau")
            python("import unreal\n"
                   "acts = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)\n"
                   "def forme(m, nom, pos, ech, rot=(0, 0, 0)):\n"
                   "    a = acts.spawn_actor_from_object(unreal.load_asset(m), unreal.Vector(*pos), unreal.Rotator(*rot))\n"
                   "    a.set_actor_label(nom); a.set_actor_scale3d(unreal.Vector(*ech)); return a\n"
                   "car = forme('/Game/ConceptCar/Car/SM_AutomotiveTP_Car', 'ConceptCar', (0, 0, 10), (1, 1, 1))\n"
                   "t = acts.spawn_actor_from_class(unreal.Actor, unreal.Vector(0, 0, 0)); t.set_actor_label('Tournette')\n"
                   "t.root_component.set_mobility(unreal.ComponentMobility.STATIC)\n"
                   "pod = forme('/Engine/BasicShapes/Cylinder', 'Podium', (0, 0, 5), (5.2, 5.2, 0.1))\n"
                   "pg = forme('/Engine/BasicShapes/Cube', 'Panneau_G', (-380, -60, 120), (0.05, 1.2, 2.4), (0, 0, -30))\n"
                   "pd = forme('/Engine/BasicShapes/Cube', 'Panneau_D', (380, -60, 120), (0.05, 1.2, 2.4), (0, 0, 30))\n"
                   "for e in (pod, car):\n"
                   "    e.attach_to_actor(t, '', unreal.AttachmentRule.KEEP_WORLD, unreal.AttachmentRule.KEEP_WORLD, unreal.AttachmentRule.KEEP_WORLD, False)\n"
                   "for e in (t, pg, pd):\n"
                   "    e.set_folder_path('MiseEnPlace')\n")
            if faire("mise_en_place_outliner"):
                selectionner("Tournette")
                time.sleep(2)
                f = Fenetre(client, dossier, "brut_mep_outliner")
                o = f.rect(f.ref(r'tab "Outliner"'))
                d = f.rect(f.ref(r'tab "Details"'))
                f.image.crop((o[0] - 4, o[1] - 4, f.image.size[0], d[1] - 10)).save(dossier / "mise_en_place_outliner.png")
                python("import unreal\nunreal.get_editor_subsystem(unreal.EditorActorSubsystem).select_nothing()\n")
            vue_jeu(True)
            if faire("mise_en_place_plateau"):
                s.placer_vue(client, 640, -760, 170, -8, 132)
                time.sleep(8)
                s.capturer_vue(client, dossier, "mise_en_place_plateau")
            if faire("mise_en_place_tournette"):
                python("import unreal\n"
                       "t = [a for a in unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors() if a.get_actor_label() == 'Tournette'][0]\n"
                       "t.set_actor_rotation(unreal.Rotator(0, 0, 45), False)\n")
                s.placer_vue(client, 0, 0, 1350, -89.9, 0)
                time.sleep(6)
                s.capturer_vue(client, dossier, "mise_en_place_tournette")
            vue_jeu(False)
            print("fait : mise en place")
    finally:
        client.fermer()


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
