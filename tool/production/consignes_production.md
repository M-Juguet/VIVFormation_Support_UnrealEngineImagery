# TRL01 · Consignes de production des chapitres, phase 1 : plans et textes

Ces consignes valent pour les six sessions qui préparent, en parallèle, les contenus des chapitres 1 à 6. Elles complètent la référence `_resources/plans/TRL01-decoupage-formation.md` : lisez-la en premier, en entier.

## L'organisation

- **Six sessions en parallèle,** une par chapitre, dans le même dossier de travail. La session principale coordonne et arbitre.
- **Le formateur est absent.** Il a délégué ses décisions à la session principale.
  - **Les questions vont à la session principale,** par `SendMessage` vers `local_3c95a320-7e7d-470b-825d-564e02e5220e`. N'utilisez jamais `AskUserQuestion`.
  - **Un point mineur :** appliquez votre recommandation, et notez-la dans le plan avec la mention « par délégation, à confirmer par le formateur ».
  - **Une question :** n'attendez pas la réponse, avancez sur une autre partie.
- **Ce que vous modifiez, et rien d'autre :**
  - `_resources/plans/TRL01-plan-chapN.md` : votre plan ;
  - `_resources/TRL01-SU-26v01_chapN_<titre>.md` : votre texte, avec le nom donné dans votre consigne.

  Les plans et les textes des autres chapitres se lisent, sans jamais se modifier.
- **Ce qui est interdit :**
  - **Les fichiers communs.** Ne touchez ni à `course_data.dart`, ni aux `chapterN_data.dart`, ni à ce document, ni au découpage, ni au README.
  - **Git.** Aucune commande qui écrit : pas de commit, d'`add`, de `stash`, de `checkout`, de `reset`, de `switch` ni de `push`. Le dossier est partagé par sept sessions.
  - **Flutter.** Aucune commande : la session principale intègre et compile.
  - **Unreal Engine.** Ne le lancez pas : ni éditeur, ni `UnrealEditor-Cmd`, ni MCP. Vous pouvez en revanche **lire** l'installation, sans rien y modifier, pour vérifier un nom de plugin, de modèle ou de réglage : `C:\Program Files\Epic Games\UE_5.8`.
  - **Les téléchargements de ressources.** N'en faites aucun : textures, HDRI, IES, assets. Identifiez seulement les sources et leurs licences. Lire la documentation en ligne est permis et recommandé.
  - **Les déroulés formateur.** N'en produisez aucun : ils sont hors du périmètre et n'existent que sur demande explicite du formateur.
  - **Les écritures hors du dépôt,** sauf dans le dossier temporaire de votre session.

## La référence : le support Blender

Le support Blender PRC02 est le modèle validé : méthode, ton, niveau de détail, forme des plans et des textes. Un clone se trouve dans `C:\Users\mjugu\AppData\Local\Temp\claude\93d61aefbacca935\83f50ab6-8a92-44e3-9d84-f9109c973059\scratchpad\ref-blender\`. S'il a disparu, clonez `https://github.com/M-Juguet/VIVFormation_Support_BlenderDesignAndVisualization` dans votre dossier temporaire. À lire :
- `_resources/plans/PRC02-decoupage-formation.md` ;
- `_resources/plans/PRC02-plan-chap3.md`, le plan le plus abouti, pour la forme ;
- le texte du chapitre Blender le plus proche du vôtre :
  - `PRC02-SU-26v01_chap3_matieres_finitions_sans_uv.md` pour les matériaux ;
  - `PRC02-SU-26v01_chap4_visualisation_temps_reel_eevee.md` pour l'éclairage, la caméra et l'export ;
  - `PRC02-SU-26v01_chap1_blocage_environnement.md` pour la prise en main ;
- `tool/production/consignes_production.md`, pour les règles de captures et d'échelle d'affichage.

Les fichiers `PRC02-deroule-*` sont des déroulés formateur : ne les prenez pas pour modèle.

## Le déroulé du travail

1. **Lire :**
   - le découpage ;
   - ces consignes ;
   - le programme : `_resources/initiation-unreal-engine-imagerie.md` ;
   - `writer_guide.md` ;
   - les références Blender ci-dessus ;
   - les points prévus pour votre chapitre dans `lib/core/data/course_data.dart`. Ils sont provisoires, et votre plan les remplace.
2. **Vérifier tôt les faits qui touchent les autres chapitres,** listés dans votre consigne. Envoyez-les à la session principale dès qu'ils sont établis, avec leurs sources.
3. **Écrire le plan.** Envoyez ensuite à la session principale un résumé de 15 lignes au plus :
   - les sections ;
   - le minutage global ;
   - les fichiers d'exercice ;
   - ce que vous supposez des chapitres voisins.

   Continuez sans attendre de réponse.
4. **Écrire le texte complet** du chapitre, au format de `writer_guide.md`.
5. **Vous relire :**
   - le minutage tombe juste ;
   - les ancres du texte correspondent au plan ;
   - le YAML des blocs est valide ;
   - aucune notion n'appartient à un autre chapitre ;
   - les libellés d'UE 5.8 sont vérifiés, ou listés comme « à vérifier ».
6. **Envoyer le compte rendu de fin** (voir plus bas).

## La forme du plan

`_resources/plans/TRL01-plan-chapN.md`. Il reprend la forme du plan Blender, adaptée à la journée :
1. **Titre et en-tête :** TRL01, le chapitre, le jour, UE 5.8 avec l'interface en anglais, l'effectif, et la mention « Plan v1 du 1er décembre 2026, par délégation, à valider par le formateur ».
2. **En bref :** l'objectif, ce que l'apprenant sait à la fin, le format, le principe, le fil rouge, et l'affichage ou le niveau de travail.
3. **La progression :**
   - ce que le chapitre reprend des chapitres précédents ;
   - un tableau « Une notion nouvelle à la fois ».
4. **Le minutage :** un tableau sur la journée (ou la demi-journée), de 0:00 à la fin, avec les pauses et le déjeuner.
5. **Avant la journée :** les postes, le poste de démonstration, les fichiers à copier.
6. **Les sections,** une par point clé. Pour chacune :
   - les notions prévues dans l'application ;
   - les séquences minutées : démonstration, pratique guidée, autonomie ;
   - le quiz ;
   - le défi pour ceux qui avancent vite.
7. **L'atelier de fin de chapitre,** et pour le chapitre 6, la galerie et le bilan.
8. **Le fil rouge :** l'état de la trottinette au début et à la fin du chapitre.
9. **Les fichiers d'exercice :**
   - un tableau récapitulatif : exercice, moment du minutage, fichier de travail, emplacement du corrigé ;
   - une fiche de construction par fichier : contenu, format, unités, sources et licences, comment le produire.
10. **Les captures Unreal à prévoir.** Pour chaque figure du texte :
    - le nom de l'emplacement réservé ;
    - ce qu'elle montre ;
    - si elle est en pleine largeur ou en côte à côte.
11. **En cas de retard, et pour ceux qui avancent vite.**
12. **La coordination avec les chapitres voisins :** ce que vous prenez d'eux, ce que vous leur laissez.
13. **Le contrôle face aux critères du découpage.**
14. **Les points techniques vérifiés dans UE 5.8,** avec leurs sources (documentation Epic ou fichier de l'installation). Puis les points à vérifier dans l'éditeur.
15. **Les points clés pour `course_data.dart` :** pour chaque section, un libellé court et son ancre `chN_secX_title`.
16. **Les décisions prises par délégation,** et les questions ouvertes pour le formateur.

Un plan Blender aboutit à environ 90 ko après plusieurs relectures. Pour cette version 1, visez un plan complet et précis, sans délayage.

## La forme du texte

`_resources/TRL01-SU-26v01_chapN_<titre>.md`, au format exact de `writer_guide.md`, comme les textes du support Blender.
- **Structure.** Le texte commence directement par le titre de la section 1 (`## 1. …`).
  - Chaque section porte l'ancre `chN_secX_title`, que la conversion en Dart reprendra.
  - Ouvrez sur « Où l'on en est » et sur ce que l'apprenant saura faire.
- **Pratique.** Des recettes numérotées pour les gestes, des encarts (`[!NOTE]`, `[!TIP]`, `[!CAUTION]`) pour les remarques et les défis, et un quiz par section.
- **Figures.** Elles sont numérotées « Figure N.x » et ont une légende qui dit ce que l'on voit. Le chemin est un emplacement réservé : `assets/images/placeholder_<sujet>_unreal.jpg`.
- **Fichiers.** Les blocs `resource` reprennent le lien type de la release `exercices` (voir le découpage). La taille s'écrit « (taille à venir) ».

## Phase 2 : la révision du 2 décembre 2026

Le formateur a répondu aux questions de la synthèse. Le fil rouge devient la **Toyota Yaris**, à la place de la trottinette. Le découpage a été réécrit en conséquence : relisez-le **en entier** avant de toucher à votre chapitre, en particulier les décisions 9 à 22 et la section « Les réponses du formateur, 2 décembre 2026 ».

- **Les règles ci-dessus restent valables.** Une seule exception : la session du chapitre 1 écrit aussi `_resources/TRL01-preparation-poste.md`.
- **La source des noms partagés est le découpage,** et non les plans des autres chapitres, qui sont réécrits en même temps que le vôtre. En particulier, les noms de la Yaris viennent de la décision 14.
- **L'en-tête du plan devient :** « Plan v2 du 2 décembre 2026, intégrant les réponses du formateur ».
- **La section 16 du plan** gagne une sous-section « Réponses du formateur (2 décembre) ». Les questions tranchées sortent des questions ouvertes.
- **Les cotes de la Yaris sont provisoires.** Le texte les donne sans réserve. Le plan les liste parmi les points « à recaler sur le FBX reçu ».
- **Tout changement qui touche un autre chapitre** part aussitôt vers la session principale, sans attendre la fin du travail.

## Phase 3 : la version 3 du 2 décembre 2026 au soir

Le formateur a réorienté la formation : elle tourne autour d'un **projet de base simple et léger**, le sien, avec une voiture d'appoint, la **ConceptCar** d'Epic. La **Yaris** sert au traitement de véritables données, en mise en situation. Le découpage est réécrit (version 3) : relisez-le **en entier**, en particulier « Le principe de la version 3 », « Les deux fils de la semaine », « Le projet des apprenants », « Les fichiers d'exercice », « La lecture du plateau » et les décisions 2 à 28.

- **Les règles des phases 1 et 2 restent valables,** sauf ce que la version 3 change.
- **Le fil principal porte le support.** Les sections, les recettes, les quiz et les captures s'appuient sur le plateau (`L_Plateau`) et la ConceptCar. La Yaris n'apparaît que dans les mises en situation, minutées et annoncées comme telles, jamais comme prérequis du fil principal (règle 11).
- **Les captures de la Yaris** se limitent aux gestes propres aux données réelles. Les emplacements réservés qui montraient la Yaris pour un geste général sont redécrits sur le plateau et la ConceptCar.
- **L'en-tête du plan devient :** « Plan v3 du 2 décembre 2026, recentré sur le projet de base ».
- **La section 16 du plan** gagne une sous-section « Réponses du formateur, troisième tour (2 décembre au soir) ».
- **Les valeurs du plateau sont provisoires.** Ce qui dépend de la place de la ConceptCar, de son pivot, du mur ou de l'exposition est marqué « à recaler » dans le plan, et donné sans réserve dans le texte, avec une valeur plausible.
- **La recette du projet de base** est dans `tool/production/recette_projet_base.md`. Elle ne se déroule pas dans cette phase.
- **Tout changement qui touche un autre chapitre** part aussitôt vers la session principale.

## Phase 3.1 : le projet de base remasterisé, 3 décembre 2026

Le formateur demande des données à jour d'UE 5.8 et des cadrages de qualité photographique. Le projet de base est reconstruit à neuf depuis *Automotive Product Design & Manufacturing > Blank*, avec *CarRendering* comme référence. Relisez dans le découpage l'en-tête « Version 3.1 », « Le plateau remasterisé », les décisions 3, 4, 9, 10, 11, 13, 14, 24, 25 et 28, et « Les réponses du formateur, quatrième tour ».

- **L'en-tête du plan devient :** « Plan v3.1 du 3 décembre 2026, projet de base remasterisé ».
- **La section 16 du plan** gagne une sous-section « Réponses du formateur, quatrième tour (3 décembre) ».
- **La voiture est alignée sur X** (à l'origine, sans rotation, l'avant vers +X, le flanc gauche vers −Y) : toute mention d'un *Yaw* de 90° disparaît, et les coordonnées de la version 3 se tournent de −90° autour de Z, (x ; y) devenant (y ; −x).
- **Les règles des phases précédentes restent valables.**

## Le compte rendu de fin

Quand vous avez terminé, envoyez à la session principale un message court qui donne :
- les fichiers créés ;
- le minutage final et le nombre de quiz ;
- les décisions prises par délégation ;
- les questions ouvertes pour le formateur ;
- les points à vérifier dans l'éditeur ;
- tout écart avec le découpage, et ce que cela demande aux autres chapitres.
