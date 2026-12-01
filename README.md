# [SU] Initiation à Unreal Engine pour l'imagerie

Support de formation interactif de la formation **TRL01 — Initiation à Unreal Engine pour l'imagerie** de VIV Formation : une application de bureau Windows (Flutter) qui accompagne les participants pendant et après la session.

Le projet reprend l'architecture validée du support Blender (dépôt modèle : `M-Juguet/VIVFormation_Support_BlenderDesignAndVisualization`). Il en garde la structure, l'arborescence, le fonctionnement et le design system **VIV Formation**.

## La formation

- 35 heures, en **5 journées complètes**, niveau débutant ;
- Unreal Engine 5.8, interface en anglais ;
- programme de référence : `_resources/initiation-unreal-engine-imagerie.md`.

## Ce que contient l'application

- **Tableau de bord** : progression, accès direct au prochain chapitre, dernier signet, liens utiles.
- **Programme** : chapitres de la formation et points clés, avec un lien direct vers chaque section.
- **Formation** (chapitres 1 à 6), un chapitre par bloc du programme :
  1. Découverte d'Unreal Engine et prise en main
  2. Ingestion de données et géométrie
  3. Surfaçage PBR et création de matériaux
  4. Éclairage temps réel et mise en scène studio ou extérieure
  5. Caméras cinématographiques et traitement de l'image
  6. Animation de présentation et export haute définition
- **Signets**, **recherche plein texte**, **quiz d'auto-évaluation**, **mises à jour automatiques** depuis les releases GitHub.

Un chapitre sans contenu s'affiche « en préparation » avec ses points clés. Les rubriques *Les bases* et *Pour aller plus loin* existent dans le code ; elles restent masquées tant qu'aucun chapitre ne leur est déclaré.

## Arborescence

```text
lib/
  core/
    data/
      course_data.dart          # Registre des chapitres : titres, objectifs, icônes, routes, points clés (source unique)
      chapterN_data.dart        # Contenu de chaque chapitre (listes de modules)
    models/                     # Modules de contenu (texte, image, encart, quiz, ressource…)
    router/                     # GoRouter : une branche par écran
    services/                   # Recherche, mises à jour GitHub
    storage/                    # Préférences locales : progression, signets, réglages
    theme/                      # Jetons du design system VIV Formation (couleurs, typo, espacements, mouvement)
    widgets/                    # Page de chapitre, rendu des modules, composants de marque (viv_brand.dart)
  features/                     # Écrans : tableau de bord, programme, signets, chapitres, paramètres, coque
_resources/                     # Sources Markdown : programme TRL01 et textes des chapitres
viv-formation-design-system/    # Référence du design system (tokens, composants, logos, polices)
writer_guide.md                 # Format Markdown des sources de chapitre
setup.iss                       # Installeur Inno Setup
tool/build_release.ps1          # Compilation Release + installeur
visualiser_application.bat      # Lancement en mode développement (double-clic)
```

L'application ne cible que Windows : le dépôt ne contient que le dossier de plateforme `windows/`.

## Prérequis

- **Flutter** (canal stable, testé avec 3.50.1) avec le support Windows ;
- **Visual Studio** avec la charge de travail « Développement Desktop en C++ » ;
- **Mode développeur Windows** activé (liens symboliques des plugins) ;
- **Inno Setup 6** pour produire l'installeur.

## Visualiser l'application

Double-cliquez sur **`visualiser_application.bat`**, à la racine du projet. Le fichier ouvre une invite de commandes, met à jour les paquets (`flutter pub get`), puis lance l'application en mode développement (`flutter run -d windows`). Dans cette fenêtre, `r` recharge le code modifié, `R` redémarre l'application et `q` la ferme.

> Pourquoi un `pub get` à chaque lancement ? L'application Claude est empaquetée en MSIX. Les paquets Dart téléchargés par ses outils sont donc rangés dans son stockage privé (`AppData\Local\Packages\Claude_…`), invisible des terminaux Windows. Lancé depuis l'Explorateur, le `pub get` les récupère dans le cache normal. Il est quasi instantané quand rien ne manque, et ne change aucun réglage hors de ce projet.

## Développer

```bash
flutter pub get
flutter run -d windows
flutter analyze
flutter test
```

## Ajouter ou modifier du contenu

1. Rédiger le chapitre en Markdown dans `_resources/` en suivant `writer_guide.md` (fichiers `TRL01-SU-26v01_chapN_<titre>.md`).
2. Le transcrire en modules dans `lib/core/data/chapterN_data.dart` (`chapter1Modules`…). Les identifiants de section (`ch1_sec1_title`…) doivent correspondre aux `targetModuleId` des points clés déclarés dans `course_data.dart`.
3. Déposer les captures dans `assets/images/` (`<sujet>_unreal.jpg`, captures prises dans Unreal Engine 5.8, interface en anglais).
4. Titres, objectifs, libellés et icônes des chapitres : `lib/core/data/course_data.dart` uniquement.

## Publier une version

1. Incrémenter `version:` dans `pubspec.yaml` (ex. `0.2.0+2`).
2. Lancer :

   ```bash
   powershell -ExecutionPolicy Bypass -File tool/build_release.ps1
   ```

   Le script compile l'application et produit `Output/unreal_engine_imagerie_setup_v<version>.exe`.
3. Créer une release GitHub sur ce dépôt avec le tag `v<version>` et y joindre l'installeur. Les postes équipés sont prévenus au lancement suivant et se mettent à jour en silence.

> L'`AppId` de `setup.iss` est propre à ce support : ne jamais le modifier ni le réutiliser pour un autre support, sinon les mises à jour ne remplaceraient plus l'installation existante.

## Design system

Le dossier `viv-formation-design-system/` est la référence. Les points qui s'appliquent ici :

- deux familles, Playfair Display Bold Italic (titres) et Noto Sans, **sans gras droit** ;
- le texte et les actions sont en `action` (#9c3f68), l'accent en `accent-deep` ;
- les pastels de marque et le dégradé (`brand-rose` → `brand-gold`, toujours horizontal) servent à habiller, jamais à écrire ;
- un seul bouton plein par bloc, les autres en contour ;
- une barre de navigation sombre, un contenu clair, un filet de dégradé sous l'en-tête ;
- pas d'emoji ;
- mouvement limité à 120, 200 ou 320 ms, coupé si le système demande de réduire les animations.
