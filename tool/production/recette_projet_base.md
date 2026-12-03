# Recette du projet de base `TRL01_Imagerie`, version remasterisée

Cette recette construit **à neuf, dans UE 5.8,** le projet de base de la formation. Elle prend le projet *CarRendering_final* du formateur comme référence d'objectif et d'esthétique :
- une voiture au centre d'un plateau, entourée d'un mur bas et courbe ;
- un grand ciel clair ;
- des rendus photoréalistes de grande qualité.

Les données et les réglages, eux, sont ceux d'UE 5.8 : le modèle *Automotive Product Design & Manufacturing > Blank*, la ConceptCar du modèle *Photo Studio* d'UE 5.8, des textures CC0, une HDRI fournie avec le moteur. Elle applique les décisions 3, 4, 5, 9, 10, 24, 25 et 28 du découpage (`_resources/plans/TRL01-decoupage-formation.md`, version 3.1).

- **Le résultat :** `TRL01_ch1_projet.zip`, une dizaine de mégaoctets, publié dans la release `exercices`. Il ne contient ni la ConceptCar, ni aucun contenu Fab, ni fichier HDRI.
- **Qui l'exécute (validé) :** la session principale, avec le MCP Unreal Engine. Les gestes impossibles par le MCP sont marqués **[Formateur]** : le formateur les fait à la main.
- **La règle :** le projet *CarRendering* n'est que lu, comme référence. On n'y enregistre rien.
- **Ce qu'elle rapporte :** les valeurs marquées « à relever » vont dans la section « Le plateau remasterisé » du découpage. La session principale les relaie aux chapitres.

## 1. Les références

1. Ouvrir *CarRendering_final* **[Formateur]**. Pas de MCP ici : il faudrait activer son plugin dans le projet, donc y écrire.
2. Faire quatre captures de référence, à garder dans `_resources/plans/apercus/reference_carrendering/` :
   - la vue d'ensemble du plateau ;
   - les trois images fixes du formateur (`Stillshot_Cam01` à `03`).
3. Relever le mur courbe :
   - sa forme : un carré à coins arrondis, d'environ 21 × 21 m hors tout, fermé ;
   - **à relever :** le rayon de ses coins, son épaisseur, sa hauteur (environ 3 m), l'arrondi de son sommet, la distance de l'origine à sa face intérieure, sur un axe et sur une diagonale. `CAM_Heros` et `CAM_Tournette` sont prévues à 11,5 m sur la diagonale avant gauche : vérifier qu'elles restent bien à l'intérieur.
4. Fermer sans enregistrer.

## 2. Le projet neuf [Formateur]

1. Dans le lanceur, créer un projet UE 5.8 depuis *Automotive Product Design & Manufacturing > Blank*, nommé `TRL01_Imagerie`, dans `Documents\Unreal Projects\`, avec les autres projets du formateur. C'est exactement la démonstration du chapitre 1.
2. **Ce que le modèle apporte** (constaté dans `Templates/TP_MFG_BlankBP` d'UE 5.8) :
   - **les plugins :** Datasmith Importer, Datasmith CAD Importer, Datasmith C4D Importer, Interchange, Dataprep, Variant Manager, Sun Position, HDRI Backdrop, Python, Modeling Tools, Movie Render Queue et sa passe de masques (*Movie Render Queue Additional Render Passes*), AxF. *Sequencer Scripting* est désactivé par le modèle ;
   - **les réglages de rendu :** ray tracing matériel, Lumen avec l'éclairage par impact pour les réflexions (`r.Lumen.HardwareRayTracing.LightingMode=1`), réflexions des translucides au premier plan, Substrate actif, *Auto Exposure* et *Motion Blur* désactivés par défaut. Ce sont les réglages qu'Epic a choisis pour l'automobile ;
   - **le contenu :** le niveau `/Game/Main` et le dossier `/Game/InterchangePipeline/`.
3. Vérifier que le Path Tracing est actif (*Project Settings > Rendering > Hardware Ray Tracing*). **À relever :** s'il fallait l'activer.
4. **Ne pas activer** *USD Importer* : c'est le geste du jour 1.
5. **Les outils de production** (fait le 2 décembre) : *Unreal MCP* et *All Toolsets*, avec le démarrage automatique du serveur, et *Enable Remote Execution* du plugin Python, lié à 127.0.0.1. Ils ne partent jamais dans un paquet (étape 10).

## 3. La ConceptCar d'UE 5.8 (éditeur fermé)

1. Copier le contenu de `C:\Program Files\Epic Games\UE_5.8\Templates\TemplateResources\Standard\ConceptCar\Content\` dans `TRL01_Imagerie\Content\ConceptCar\`. On obtient `/Game/ConceptCar/Car/SM_AutomotiveTP_Car`, avec ses matériaux, au chemin d'un projet *Photo Studio*.
2. Ouvrir le projet, et **relever sur l'asset** (MCP) :
   - **l'axe avant du maillage :** on l'attend vers +X ;
   - **la place du pivot :** on l'attend au sol, centré en largeur ;
   - **les dimensions :** environ 439 × 205 × 148 cm ;
   - **les cinq emplacements :** `CarPaint`, `Plastic_Black_FullGloss`, `Plastic_Black_Matte`, `Metal` et `TireRubber` ;
   - **la teinte de `MI_CarPaint` :** la vignette de l'asset est dorée, mais la valeur de *PaintColor* lue dans les fichiers est un bleu, et la voiture du formateur s'affiche en bleu. Noter la teinte réellement rendue ; les textes restent neutres jusque-là ;
   - **l'intérieur :** y a-t-il un habitacle derrière les vitres ? On s'attend à une coque vide. Si c'est le cas, les vitres restent opaques (validé). Faire une capture de contrôle.
3. **Ne rien modifier** dans `/Game/ConceptCar/` (décision 25).

## 4. Le mur

1. Récupérer le mur du formateur, `SM_CarRendering_Wall` : *Migrate* depuis *CarRendering* (MCP, ou **[Formateur]**), ou export FBX puis import. C'est un asset du formateur : il peut être redistribué.
2. Le ranger et le renommer : `/Game/TRL01/Environment/Plateau/SM_Plateau_Mur`.
3. **Jugez sa qualité pour des vues rapprochées et basses** : l'arrondi du sommet, la densité du maillage, les UV. S'il ne suffit pas, le refaire avec *Modeling Tools*, sur la même emprise. **À relever :** la décision prise.
4. Le *Migrate* entraîne aussi les matériaux et les textures Megascans : les supprimer du projet neuf, après l'étape 5. Aucun contenu Fab ne doit rester (vérification par le *Reference Viewer* et la *Size Map*).

## 5. Les matériaux et les textures du plateau

1. Le matériau du décor : partir de `M_Master_noReapeat` du formateur, renommé `/Game/TRL01/Environment/Plateau/M_Decor`, ou d'un matériau simple équivalent. Le nom `M_Master` reste libre pour le chapitre 3.
2. Choisir, avec l'accord du formateur, deux jeux CC0 de Poly Haven ou d'ambientCG : un béton peint clair pour le mur, un béton de sol. En 2K, la normale en version DirectX.
3. Les paqueter en `_BC`, `_N` et `_ORD` (occlusion en R, rugosité en G, déplacement en B), en suivant les canaux que lit `M_Decor`.
4. Les importer dans `/Game/TRL01/Environment/Plateau/Textures/` : `T_Plateau_Mur_BC`, `_N`, `_ORD`, et `T_Plateau_Sol_BC`, `_N`, `_ORD`. La couleur en sRGB ; la normale en *Normalmap* ; l'ORD en *Masks*, sRGB décoché.
5. Créer `MI_Plateau_Mur` et `MI_Plateau_Sol`. Les teintes suivent l'esthétique de la référence : un mur clair, un sol de béton gris. Régler la répétition pour une échelle juste à 1 m de distance.

## 6. Le niveau `L_Plateau`

1. *File > New Level > Empty Level*, puis l'enregistrer sous `/Game/TRL01/Maps/L_Plateau`.
2. **Les acteurs,** sans préfixe :
   - `Sol` : un plan d'au moins 40 × 40 m, avec `MI_Plateau_Sol`, à Z = 0 ;
   - `Mur` : `SM_Plateau_Mur`, centré sur l'origine, comme dans la référence ;
   - `ConceptCar` : à l'origine, **sans rotation**, l'avant vers +X, le flanc gauche vers −Y, comme la Yaris (décision 14). Si l'avant du maillage n'est pas vers +X, la tourner pour qu'il le soit, et le rapporter ;
   - `HDRIBackdrop` : voir l'étape 3 ;
   - `PPV_Global` : voir l'étape 4.
3. **Le ciel (décision 28).**
   1. Essayer d'abord `ostrich_road_4k`, l'une des cinq HDRI CC0 livrées avec le plugin *HDRI Backdrop* (les autres : `approaching_storm_4k`, `autumn_hockey_4k`, `circus_maximus_2_4k`, `misty_pines_4k`). A priori, c'est un ciel clair, avec un soleil franc et un horizon dégagé ; à vérifier à l'écran. Elle ne pèse rien dans notre paquet, et chaque poste l'a déjà.
   2. La comparer aux captures de référence avec le formateur.
   3. Si elle ne convient pas, essayer les quatre autres, puis une HDRI CC0 de ciel clair de Poly Haven, importée sous `/Game/TRL01/Lighting/HDRI/HDR_Plateau`. **À relever :** son poids.
   4. **Le soleil voulu par le chapitre 5 :** un azimut d'environ +30° (devant la voiture, un peu sur sa droite, entre +X et +Y), et une hauteur de 30 à 35°, jamais sous 20° (l'ombre du mur atteindrait la voiture). La rotation de l'HDRI règle l'azimut ; la hauteur est propre à chaque HDRI et compte dans son choix. Contrôler l'image depuis la place de `CAM_Heros` (découpage, décision 11) : face avant, capot et toit au soleil, flanc gauche dans une ombre douce.
   5. **À relever :** la rotation, *Size*, *Projection Center* et *Lighting Distance Factor*.
4. **L'exposition (décision 9),** dans `PPV_Global` :
   1. *Infinite Extent (Unbound)* ; *Metering Mode* sur *Manual* ; *Apply Physical Camera Exposure* coché ; ISO 100, 1/60 s, f/4.
   2. Le plateau est éclairé par un ciel de jour. Régler l'intensité de l'HDRI pour une luminance de ciel plausible (plusieurs milliers de cd/m²), puis la compensation, attendue vers −4, comme en plein jour.
   3. **À relever :** l'intensité, la compensation et l'EV100 effectif. Il servira de repère aux caméras du chapitre 5.
5. **L'exposition locale (le formateur l'a demandée, et accepte qu'elle soit revue).**
   1. Partir des valeurs par défaut. Le *Middle Grey Bias* revient à 0 : la valeur de 10 de la référence compensait son exposition non physique.
   2. Ajuster sur l'image, sans effet « HDR » : *Shadow Contrast* vers 0,9, *Detail Strength* vers 1,0, *Highlight Contrast* selon le ciel.
   3. **À relever :** les valeurs retenues.
6. **La qualité :**
   - Lumen : garder les réglages du modèle. Dans `PPV_Global`, monter *Lumen Final Gather Quality* et *Lumen Reflections Quality* au niveau d'une image fixe de qualité ;
   - les réflexions des translucides en haute qualité, pour le verre de la Yaris ;
   - Path Tracing : 16 rebonds, comme la référence ; les échantillons se règlent dans la *Movie Render Queue* (chapitre 6) ;
   - **à relever :** chaque valeur retenue, avec le temps d'une image fixe 1080p sur le poste.
7. **L'image :**
   - un bloom *Convolution* léger, comme la référence ;
   - le vignettage à 0,4 au plus ;
   - pas d'étalonnage : c'est le travail du chapitre 5.
8. **Le rayon libre de la tournette (décision 10) :** aucun acteur à moins de 3 m du pivot de la voiture.
9. **Pas de caméra dans le niveau :** le chapitre 5 les pose.
10. Enregistrer.

## 7. Le contrôle visuel, avec le formateur

1. Faire trois captures depuis des points de vue proches de ceux de la référence, en Lumen et au Path Tracer (1080p).
2. Les comparer aux captures de référence : même intention, même esthétique générale, une qualité photoréaliste supérieure.
3. Le formateur valide, ou demande des retouches : teintes, ciel, exposition, mur.
4. Garder les captures validées dans `_resources/plans/apercus/plateau_remasterise/`. Elles servent aux figures « images visées » du chapitre 1.

## 8. Le nettoyage et les réglages du projet

1. *Project Settings > Maps & Modes* : *Editor Startup Map* et *Game Default Map* sur `/Game/TRL01/Maps/L_Plateau`.
2. Supprimer `/Game/Main` et ses données. Garder `/Game/InterchangePipeline/`.
3. Supprimer les restes du *Migrate* : le dossier d'origine du formateur et les textures Megascans.
4. *Update Redirector References* sur `Content/`.

## 9. Le contrôle technique

1. Fermer, puis rouvrir le projet : aucun asset manquant dans le *Message Log*, et *Map Check* propre.
2. Faire une copie de contrôle **sans** `Content\ConceptCar\`, l'ouvrir : seule la voiture doit manquer. Recopier le dossier depuis un projet *Photo Studio*, éditeur fermé : elle doit revenir à sa place, avec ses matériaux.
3. Mesurer la taille de `Content\` sans `ConceptCar\`. La cible est une dizaine de mégaoctets, plus le poids d'une HDRI importée s'il y en a une.

## 10. L'emballage

1. Retirer les outils de production : désactiver *Unreal MCP* et *All Toolsets*, retirer *Enable Remote Execution*, supprimer `.mcp.json`. Ni le `.uproject` ni `Config\DefaultEngine.ini` ne doivent plus les citer.
2. Supprimer `Saved\`, `Intermediate\` et `DerivedDataCache\`.
3. Zipper le dossier `TRL01_Imagerie\` **sans** `Content\ConceptCar\` (contenu d'Epic) : `TRL01_ch1_projet.zip`.
4. Le publier dans la release `exercices`.

## 11. Les captures du support

Les captures du support se font sur ce projet, une fois la recette terminée et validée, avec la ConceptCar telle que les apprenants l'auront.
