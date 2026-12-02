"""Convertit les textes Markdown des chapitres (`_resources/TRL01-SU-26v01_chapN_*.md`, format de
`writer_guide.md`) en données Dart (`lib/core/data/chapterN_data.dart`).

Rejouable : relancez-le après toute modification d'un texte. Il produit aussi la liste des captures
à fournir (`_resources/plans/TRL01-captures-a-produire.md`) et affiche les sections de chaque chapitre,
qui servent de points clés dans `course_data.dart`.

Usage (depuis la racine du dépôt) :
    python tool/convertir_chapitres.py

Les modules suivent la spécification du guide :
- `## N. Titre`                          -> TitleModule, identifiant `chC_secN_title`
- `### Titre` + paragraphes              -> TextModule
- `### Titre` + intro + une liste + fin  -> ListModule (une liste numérotée garde ses numéros en gras)
- bloc ```side-by-side```                -> SideBySideModule
- `![légende](chemin)`                   -> FullMediaModule
- `> [!TYPE]`                            -> InfoModule
- bloc ```resource```                    -> ResourceModule
- bloc ```quiz```                        -> QuizModule
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
SOURCES = RACINE / "_resources"
DONNEES = RACINE / "lib" / "core" / "data"
CAPTURES = SOURCES / "plans" / "TRL01-captures-a-produire.md"

INFO_TYPES = {
    "NOTE": "InfoType.info",
    "TIP": "InfoType.tip",
    "WARNING": "InfoType.warning",
    "IMPORTANT": "InfoType.objective",
    "CAUTION": "InfoType.challenge",
    "IDEA": "InfoType.idea",
}

RE_SECTION = re.compile(r"^## (\d+)\. (.+)$")
RE_SOUS_TITRE = re.compile(r"^### (.+)$")
RE_IMAGE = re.compile(r"^!\[(.*)\]\((\S+)\)\s*$")
RE_ITEM = re.compile(r"^(\s*)([-*]|\d+\.)\s+(.*)$")
RE_ENCART = re.compile(r"^> \[!([A-Z]+)\]\s*$")


class ErreurDeFormat(Exception):
    pass


# --- YAML minimal : le guide n'autorise que des chaînes entre guillemets doubles, des entiers et des listes.

def _decoder_chaine(valeur: str, contexte: str) -> str | int:
    valeur = valeur.strip()
    if valeur.startswith('"'):
        if not valeur.endswith('"') or len(valeur) < 2:
            raise ErreurDeFormat(f"{contexte} : chaîne YAML mal fermée : {valeur}")
        interieur = valeur[1:-1]
        sortie, i = [], 0
        echappements = {'"': '"', "\\": "\\", "n": "\n", "t": "\t", "/": "/"}
        while i < len(interieur):
            c = interieur[i]
            if c == "\\":
                if i + 1 >= len(interieur) or interieur[i + 1] not in echappements:
                    raise ErreurDeFormat(f"{contexte} : échappement YAML invalide dans {valeur}")
                sortie.append(echappements[interieur[i + 1]])
                i += 2
                continue
            if c == '"':
                raise ErreurDeFormat(f"{contexte} : guillemet non échappé dans {valeur}")
            sortie.append(c)
            i += 1
        return "".join(sortie)
    if re.fullmatch(r"-?\d+", valeur):
        return int(valeur)
    raise ErreurDeFormat(f"{contexte} : valeur YAML non entre guillemets : {valeur}")


def lire_yaml(lignes: list[str], contexte: str) -> dict:
    donnees: dict = {}
    cle = None
    for ligne in lignes:
        if not ligne.strip():
            continue
        m = re.match(r"^([A-Za-z]+):\s*(.*)$", ligne)
        if m:
            cle = m.group(1)
            donnees[cle] = [] if m.group(2).strip() == "" else _decoder_chaine(m.group(2), contexte)
            continue
        m = re.match(r"^\s+-\s+(.*)$", ligne)
        if m and cle is not None and isinstance(donnees.get(cle), list):
            donnees[cle].append(_decoder_chaine(m.group(1), contexte))
            continue
        raise ErreurDeFormat(f"{contexte} : ligne YAML non reconnue : {ligne!r}")
    return donnees


# --- Chaînes Dart

def dart(texte: str) -> str:
    return "'" + texte.replace("\\", "\\\\").replace("'", "\\'").replace("$", "\\$").replace("\n", "\\n") + "'"


# --- Découpage d'un segment de texte (sous le `###`) en paragraphes et en listes

def blocs_du_segment(lignes: list[str]) -> list[tuple[str, list[str]]]:
    """Retourne une suite de ('p', lignes) et ('l', lignes) : paragraphes et listes."""
    blocs: list[tuple[str, list[str]]] = []
    courant: tuple[str, list[str]] | None = None
    for ligne in lignes:
        if not ligne.strip():
            if courant:
                blocs.append(courant)
                courant = None
            continue
        item = RE_ITEM.match(ligne)
        if item:
            if courant and courant[0] == "l":
                courant[1].append(ligne)
            else:
                if courant:
                    blocs.append(courant)
                courant = ("l", [ligne])
            continue
        if courant and courant[0] == "l" and ligne.startswith(("  ", "\t")):
            courant[1].append(ligne)  # suite indentée d'un élément de liste
            continue
        if courant and courant[0] == "p":
            courant[1].append(ligne)
        else:
            if courant:
                blocs.append(courant)
            courant = ("p", [ligne])
    if courant:
        blocs.append(courant)
    return blocs


def elements_de_liste(lignes: list[str]) -> list[str]:
    elements: list[str] = []
    for ligne in lignes:
        m = RE_ITEM.match(ligne)
        if m and not m.group(1):
            marque, texte = m.group(2), m.group(3)
            elements.append(f"**{marque}** {texte}" if marque[0].isdigit() else texte)
        else:
            elements[-1] += "\n" + ligne
    return elements


def markdown_des_blocs(blocs: list[tuple[str, list[str]]]) -> str:
    return "\n\n".join("\n".join(lignes) for _, lignes in blocs)


# --- Conversion d'un chapitre

def convertir(numero: int, chemin: Path) -> tuple[list[str], list[tuple[str, str]], list[dict]]:
    lignes = chemin.read_text(encoding="utf-8").splitlines()
    modules: list[str] = []
    sections: list[tuple[str, str]] = []
    figures: list[dict] = []
    section = 0
    compteurs: dict[str, int] = {}
    segment_titre: str | None = None
    segment_lignes: list[str] = []

    def ident(genre: str) -> str:
        if section == 0:
            raise ErreurDeFormat(f"{chemin.name} : un module précède la première section (## 1.)")
        compteurs[genre] = compteurs.get(genre, 0) + 1
        return f"ch{numero}_sec{section}_{genre}{compteurs[genre]}"

    def vider_segment():
        nonlocal segment_titre, segment_lignes
        blocs = blocs_du_segment(segment_lignes)
        titre = segment_titre
        segment_titre, segment_lignes = None, []
        if not blocs and titre is None:
            return
        listes = [b for b in blocs if b[0] == "l"]
        if titre is not None and len(listes) == 1:
            i = blocs.index(listes[0])
            intro = markdown_des_blocs(blocs[:i])
            fin = markdown_des_blocs(blocs[i + 1:])
            items = ", ".join(dart(e) for e in elements_de_liste(listes[0][1]))
            champs = [f"id: {dart(ident('list'))}", f"title: {dart(titre)}"]
            if intro:
                champs.append(f"intro: {dart(intro)}")
            champs.append(f"items: [{items}]")
            if fin:
                champs.append(f"outro: {dart(fin)}")
            modules.append(f"  ListModule({', '.join(champs)}),")
            return
        champs = [f"id: {dart(ident('text'))}"]
        if titre is not None:
            champs.append(f"title: {dart(titre)}")
        champs.append(f"content: {dart(markdown_des_blocs(blocs))}")
        modules.append(f"  TextModule({', '.join(champs)}),")

    i = 0
    while i < len(lignes):
        ligne = lignes[i]
        contexte = f"{chemin.name}:{i + 1}"

        m = RE_SECTION.match(ligne)
        if m:
            vider_segment()
            section = int(m.group(1))
            compteurs = {}
            ident_titre = f"ch{numero}_sec{section}_title"
            titre = f"{section}. {m.group(2).strip()}"
            modules.append(f"  TitleModule(id: {dart(ident_titre)}, title: {dart(titre)}),")
            sections.append((ident_titre, m.group(2).strip()))
            i += 1
            continue

        m = RE_SOUS_TITRE.match(ligne)
        if m:
            vider_segment()
            segment_titre = m.group(1).strip()
            i += 1
            continue

        if ligne.startswith("```"):
            vider_segment()
            genre = ligne[3:].strip()
            fin = i + 1
            while fin < len(lignes) and lignes[fin].strip() != "```":
                fin += 1
            if fin >= len(lignes):
                raise ErreurDeFormat(f"{contexte} : bloc ```{genre} non fermé")
            contenu = lignes[i + 1:fin]
            if genre == "side-by-side":
                if "---" not in contenu:
                    raise ErreurDeFormat(f"{contexte} : side-by-side sans séparateur ---")
                k = contenu.index("---")
                y = lire_yaml(contenu[:k], contexte)
                texte = "\n".join(contenu[k + 1:]).strip()
                if y.get("layout") not in ("textLeft", "textRight"):
                    raise ErreurDeFormat(f"{contexte} : layout invalide")
                champs = [f"id: {dart(ident('sbs'))}"]
                if "title" in y:
                    champs.append(f"title: {dart(y['title'])}")
                champs += [
                    f"content: {dart(texte)}",
                    f"imagePath: {dart(y['imagePath'])}",
                    f"caption: {dart(y['caption'])}",
                    f"layout: ContentLayout.{y['layout']}",
                ]
                modules.append(f"  SideBySideModule({', '.join(champs)}),")
                figures.append({"chemin": y["imagePath"], "legende": y["caption"], "type": "côte à côte"})
            elif genre == "resource":
                y = lire_yaml(contenu, contexte)
                champs = [f"id: {dart(ident('res'))}"] + [
                    f"{k}: {dart(y[k])}" for k in ("title", "description", "fileName", "downloadUrl")
                ]
                modules.append(f"  ResourceModule({', '.join(champs)}),")
            elif genre == "quiz":
                y = lire_yaml(contenu, contexte)
                options = ", ".join(dart(o) for o in y["options"])
                bonnes = ", ".join(str(n) for n in y["correctIndices"])
                if any(n >= len(y["options"]) for n in y["correctIndices"]):
                    raise ErreurDeFormat(f"{contexte} : indice de bonne réponse hors des options")
                modules.append(
                    f"  QuizModule(id: {dart(ident('quiz'))}, question: {dart(y['question'])}, "
                    f"options: [{options}], correctIndices: [{bonnes}], explanation: {dart(y['explanation'])}),"
                )
            else:
                raise ErreurDeFormat(f"{contexte} : bloc de code non prévu par le guide : ```{genre}")
            i = fin + 1
            continue

        m = RE_IMAGE.match(ligne)
        if m:
            vider_segment()
            modules.append(
                f"  FullMediaModule(id: {dart(ident('img'))}, imagePath: {dart(m.group(2))}, caption: {dart(m.group(1))}),"
            )
            figures.append({"chemin": m.group(2), "legende": m.group(1), "type": "pleine largeur"})
            i += 1
            continue

        m = RE_ENCART.match(ligne)
        if m:
            vider_segment()
            if m.group(1) not in INFO_TYPES:
                raise ErreurDeFormat(f"{contexte} : type d'encart inconnu : {m.group(1)}")
            corps = []
            i += 1
            while i < len(lignes) and lignes[i].startswith(">"):
                corps.append(lignes[i][2:] if lignes[i].startswith("> ") else lignes[i][1:])
                i += 1
            modules.append(
                f"  InfoModule(id: {dart(ident('info'))}, text: {dart(chr(10).join(corps).strip())}, type: {INFO_TYPES[m.group(1)]}),"
            )
            continue

        if ligne.startswith(">"):
            raise ErreurDeFormat(f"{contexte} : citation sans type d'encart")
        if ligne.startswith("#"):
            raise ErreurDeFormat(f"{contexte} : titre non prévu par le guide : {ligne}")
        if re.search(r"</?[a-zA-Z][^>]*>", re.sub(r"`[^`]*`", "", ligne)):
            raise ErreurDeFormat(f"{contexte} : balise HTML interdite : {ligne}")
        segment_lignes.append(ligne)
        i += 1

    vider_segment()
    return modules, sections, figures


def ecrire_dart(numero: int, source: Path, modules: list[str]) -> None:
    entete = (
        "// Fichier généré par tool/convertir_chapitres.py : ne pas modifier à la main.\n"
        "// ignore_for_file: lines_longer_than_80_chars\n"
        "import '../models/content_module.dart';\n\n"
        f"/// Contenu du chapitre {numero}, généré depuis `_resources/{source.name}`\n"
        "/// (format de `writer_guide.md`). Pour le modifier, corrigez le texte, puis relancez le script.\n"
    )
    corps = f"const List<ContentModule> chapter{numero}Modules = [\n" + "\n".join(modules) + "\n];\n"
    (DONNEES / f"chapter{numero}_data.dart").write_text(entete + corps, encoding="utf-8", newline="\n")


def ecrire_captures(toutes: dict[int, list[dict]]) -> None:
    lignes = [
        "# TRL01 · Captures à produire",
        "",
        "Liste générée par `tool/convertir_chapitres.py` depuis les textes des chapitres : ne pas la modifier à la main.",
        "",
        "Chaque figure du support est pour l'instant un emplacement réservé : l'application affiche « Capture à venir »",
        "à sa place. Pour l'ajouter, déposez l'image dans `assets/images/` sous le nom indiqué : elle s'affiche alors",
        "sans autre changement. Le plan de chaque chapitre (`_resources/plans/TRL01-plan-chapN.md`) décrit plus en",
        "détail ce que chaque capture doit montrer.",
        "",
        "Format conseillé : JPG, 1920 px de large pour une figure pleine largeur, 1280 px pour une figure côte à côte.",
        "",
    ]
    deja_listees: set[str] = set()
    total = 0
    for numero, figures in toutes.items():
        lignes += [f"## Chapitre {numero} ({len(figures)} figures)", "", "| Fichier | Mise en page | Légende |", "|---|---|---|"]
        for f in figures:
            nom = f["chemin"].split("/")[-1]
            legende = f["legende"].replace("|", "\\|")
            if f["chemin"] in deja_listees:
                lignes.append(f"| `{nom}` | {f['type']} | {legende} *(même image qu'au chapitre précédent : rien à produire)* |")
                continue
            deja_listees.add(f["chemin"])
            lignes.append(f"| `{nom}` | {f['type']} | {legende} |")
            total += 1
        lignes.append("")
    lignes.insert(4, f"**{total} captures** à produire au total, pour {sum(len(f) for f in toutes.values())} figures.")
    lignes.insert(5, "")
    CAPTURES.write_text("\n".join(lignes), encoding="utf-8", newline="\n")


def main() -> int:
    toutes_figures: dict[int, list[dict]] = {}
    chemins_vus: set[str] = set()
    erreurs = 0
    for numero in range(1, 7):
        sources = sorted(SOURCES.glob(f"TRL01-SU-26v01_chap{numero}_*.md"))
        if len(sources) != 1:
            print(f"Chapitre {numero} : {len(sources)} fichiers source trouvés, 1 attendu.")
            erreurs += 1
            continue
        try:
            modules, sections, figures = convertir(numero, sources[0])
        except ErreurDeFormat as e:
            print(f"ERREUR {e}")
            erreurs += 1
            continue
        noms_du_chapitre = [f["chemin"] for f in figures]
        for chemin_image in set(noms_du_chapitre):
            if noms_du_chapitre.count(chemin_image) > 1:
                print(f"ERREUR chapitre {numero} : image utilisée deux fois dans le chapitre : {chemin_image}")
                erreurs += 1
            elif chemin_image in chemins_vus:
                print(f"  (image partagée avec un chapitre précédent : {chemin_image.split('/')[-1]})")
        chemins_vus.update(noms_du_chapitre)
        ecrire_dart(numero, sources[0], modules)
        toutes_figures[numero] = figures
        print(f"Chapitre {numero} : {len(modules)} modules, {len(sections)} sections, {len(figures)} figures")
        for ident, titre in sections:
            print(f"    {ident} : {titre}")
    if erreurs:
        print(f"{erreurs} erreur(s) : rien n'est écrit pour les chapitres concernés.")
        return 1
    ecrire_captures(toutes_figures)
    print(f"Captures à produire : {CAPTURES.relative_to(RACINE)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
