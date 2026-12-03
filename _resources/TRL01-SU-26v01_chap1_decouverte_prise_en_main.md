## 1. Du lanceur au projet de la semaine

> [!NOTE]
> Où l'on en est : c'est le premier jour, et vous n'avez besoin d'aucune expérience d'Unreal Engine. Votre poste a été préparé : le projet de la semaine vous attend. Ce chapitre vous accompagne de son ouverture jusqu'à une première mise en place, rangée et enregistrée. Les captures et les libellés correspondent à Unreal Engine 5.8, avec l'interface en anglais.

### Ce que vous saurez faire ce soir
À la fin de cette journée, vous saurez :
- ouvrir le projet de la semaine, `TRL01_Imagerie`, et dire comment un projet se crée ;
- expliquer ce que font Lumen, Nanite et le ray tracing, et pourquoi Unreal Engine calcule une image en une fraction de seconde ;
- vous repérer dans l'éditeur et naviguer dans la vue 3D ;
- configurer le projet : plugins, unités, espace de couleurs, qualité de la vue ;
- ranger vos assets dans une arborescence claire, les nommer, les déplacer sans rien casser, et faire passer un asset d'un projet à l'autre ;
- placer des formes simples et les régler au millimètre.
Vous terminerez la journée en posant la ConceptCar sur le plateau de votre projet, puis par une mise en place : la voiture sur un podium tournant, prête à être présentée.

### Ce que vous allez construire cette semaine
Toute la semaine, vous construisez un projet pas à pas, comme dans une chaîne de production réelle : de l'arrivée des données jusqu'à l'image rendue. Il part d'un plateau de prise de vue encore brut, un sol et un mur courbe, sur lequel vous posez une voiture d'appoint, la ConceptCar d'Epic Games. Chaque jour ajoute une étape : vous habillez le décor et la voiture de vos propres matériaux, vous les éclairez sur le plateau, dans un studio et au bord d'un parc, vous placez vos caméras, et vendredi vous calculez vous-même des images comme celles-ci.

Chaque notion se découvre d'abord sur une scène très simple, avec des sphères et des *shader balls* ; vous l'appliquez ensuite sur votre projet.

Pour aller plus loin, une Toyota Yaris complète, livrée par un constructeur, vous permet de traiter de véritables données de production. Ces mises en situation sont facultatives : en séance si le temps le permet, ou entre les séances.

![Figure 1.1 : Le visuel visé en fin de semaine : la ConceptCar sur le plateau, en trois quarts avant, caméra basse, composée sur les tiers, au format 16:9.](assets/images/placeholder_plateau_remasterise_heros_unreal.jpg)

![Figure 1.2 : Le visuel de situation : la ConceptCar garée au bord d'un parc, en ville, au format 16:9.](assets/images/placeholder_visuel_situation_exterieur_unreal.jpg)

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_plateau_remasterise_detail_unreal.jpg"
caption: "Figure 1.3 : Le visuel de détail : la roue avant et son arche, sur la ConceptCar, à faible profondeur de champ, au format carré."
title: "Quatre images, quatre usages"
---
Une vue héros pour la présentation, une vue de situation pour raconter l'usage, une vue de détail pour la finition, une vue de profil pour les proportions. Ce jeu d'images se retrouve dans tous les secteurs : un nez de train, une cabine d'avion d'affaires, un appareil électroménager. Chacune de ces images se calcule dans Unreal Engine, à partir du même projet.
```

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_plateau_remasterise_profil_unreal.jpg"
caption: "Figure 1.4 : Le visuel de profil : la ConceptCar sur le plateau, à hauteur de caisse, à longue focale, le sommet du mur comme horizon, au format 16:9."
title: "Le profil, pour juger les proportions"
---
Une longue focale aplatit la perspective : la voiture se lit comme sur un plan, sans déformation. C'est la vue que l'on montre pour juger une ligne de caisse ou l'équilibre entre l'avant et l'arrière.
```

### Le parcours de la semaine
La formation suit le travail réel d'un imageur, d'une étape à la suivante :
- **Jour 1** : découvrir l'éditeur, ouvrir, configurer et ranger le projet, y faire entrer la ConceptCar.
- **Jour 2** : importer des données de plusieurs sources et préparer leur géométrie.
- **Jour 3** : créer les matériaux du décor et de la ConceptCar.
- **Jour 4** : éclairer le plateau par une image et un soleil, puis un studio et un extérieur.
- **Jour 5** : régler les caméras et l'image le matin, animer et calculer les rendus l'après-midi.
Chaque journée part du travail de la veille. Si vous en manquez une, un paquet de secours vous permet de reprendre avec le groupe.

### Le lanceur Epic Games
Unreal Engine s'installe et se lance depuis le lanceur Epic Games, l'application d'Epic Games pour Windows. Une même machine peut accueillir plusieurs versions du moteur : la formation utilise la version 5.8.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_epic_launcher_library_unreal.jpg"
caption: "Figure 1.5 : Le lanceur Epic Games, onglet Unreal Engine, page Library : la version 5.8 installée, son bouton Launch, et la liste My Projects avec TRL01_Imagerie."
title: "Lancer Unreal Engine 5.8"
---
Dans le lanceur, l'onglet Unreal Engine regroupe tout ce qui concerne le moteur. La page Library affiche les versions installées. Le bouton Launch de la version 5.8 ouvre le navigateur de projets. Plus bas sur la même page, la liste My Projects montre les projets du poste : un clic sur l'un d'eux l'ouvre directement.
```

### Comment naît un projet
Un projet Unreal Engine se crée toujours à partir d'un modèle (*template*). Le modèle fixe les plugins actifs, les réglages de rendu et le contenu de départ. Le navigateur de projets les classe par catégorie : jeu, cinéma, architecture, simulation…

Pour votre métier, la catégorie la plus proche est *Automotive Product Design & Manufacturing*, et son modèle *Blank*. Le formateur vous montre la création d'un projet de ce type ; vous n'avez pas à la refaire, puisque le projet de la semaine est déjà sur votre poste. Elle tient en quatre gestes :
1. Dans le navigateur de projets, cliquez sur la catégorie *Automotive Product Design & Manufacturing*.
2. Sélectionnez le modèle *Blank*. Sa description s'affiche à droite.
3. En bas, choisissez l'emplacement dans *Project Location* et tapez le nom dans *Project Name*, sans espace ni accent.
4. Cliquez sur *Create*.
Ce modèle n'affiche pas d'autres options : il a déjà fait ses choix, dont le ray tracing matériel et les outils d'import de la CAO. Un projet neuf de ce modèle s'ouvre sur un niveau nommé `Main`. C'est exactement ainsi qu'est né le projet de départ de la formation ; lui a retiré `Main`, et il démarre sur son propre niveau, `L_Plateau`.

![Figure 1.6 : Le navigateur de projets : la catégorie Automotive Product Design & Manufacturing, le modèle Blank sélectionné, l'emplacement et le nom du projet en bas.](assets/images/placeholder_project_browser_mfg_blank_unreal.jpg)

### Ouvrir le projet de la semaine
Le projet `TRL01_Imagerie` a été préparé avant la formation, dans `C:\TRL01\Projets\`. Pour l'ouvrir :
1. Dans le lanceur, onglet *Unreal Engine*, page *Library*, cliquez sur *Launch* sous la version 5.8.
2. Dans le navigateur de projets, rubrique *Recent Projects*, double-cliquez sur `TRL01_Imagerie`.
3. S'il n'apparaît pas, cliquez sur *Browse...*, puis choisissez `C:\TRL01\Projets\TRL01_Imagerie\TRL01_Imagerie.uproject`.
Le projet s'ouvre sur le niveau `L_Plateau` : le plateau brut, un sol et un mur courbe sous le ciel par défaut.

> [!WARNING]
> Les projets de la formation sont dans `C:\TRL01\Projets\`, et les fichiers d'exercice dans `C:\TRL01\Exercices\chN\` : `C:\TRL01\Exercices\ch1\` pour aujourd'hui. Ces chemins sont courts, sans espace ni accent, et hors d'un dossier synchronisé comme OneDrive. Un projet Unreal Engine contient des milliers de fichiers aux noms parfois longs : un chemin trop long ou une synchronisation en arrière-plan provoquent des erreurs difficiles à comprendre.

### La première ouverture
La première ouverture d'un projet prend plusieurs minutes. Unreal Engine prépare les *shaders*, les petits programmes que la carte graphique exécute pour dessiner chaque matériau. Ce travail n'est fait qu'une fois : il est ensuite gardé en mémoire sur le poste. Pour `TRL01_Imagerie`, il a été fait pendant la préparation du poste : l'ouverture est donc rapide aujourd'hui.

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_shader_compiling_unreal.jpg"
caption: "Figure 1.7 : La notification de compilation des shaders, en bas à droite de l'éditeur, avec le nombre de shaders restants."
title: "Patienter pendant la compilation"
---
Pendant la compilation, une notification s'affiche en bas à droite de l'éditeur et compte les shaders restants. Vous pouvez déjà regarder l'interface, mais l'affichage reste incomplet tant que le compte n'est pas à zéro. Ne fermez pas l'éditeur : la compilation reprendrait au début des shaders manquants à la prochaine ouverture.
```

### Ce que contient le projet de départ
Le projet ne contient que ce dont vous avez besoin aujourd'hui :
- `L_Plateau`, le plateau de prise de vue, encore brut : un sol, `Sol`, et un mur courbe, `Mur`, en gris neutre. Il est éclairé par le soleil et le ciel par défaut du modèle d'Epic, `SunSky`, avec un brouillard de hauteur et un volume de post-traitement qui règle l'exposition de lui-même ;
- `L_Demo_Ch1`, la scène de démonstration : un sol, trois *shader balls* et trois sphères, pour découvrir chaque notion avant de l'appliquer.
Le reste viendra jour après jour : la voiture dès aujourd'hui, les matériaux au chapitre 3, l'éclairage définitif au chapitre 4.

Dans le dossier `Content`, le dossier `TRL01` contient les deux niveaux, dans `Maps`, et le maillage du mur, dans `Environment/Plateau`. Le dossier `InterchangePipeline`, hérité du modèle, règle les imports du chapitre 2 : on le laisse tel quel.

`L_Plateau` est le niveau de votre projet : vous l'enrichirez chapitre après chapitre. Aujourd'hui, vous n'y ajoutez que la ConceptCar, pendant l'atelier ; vos essais se font dans des copies.

![Figure 1.8 : Le niveau L_Plateau à l'ouverture : le sol et le mur courbe en gris, sous le ciel par défaut, et à droite la liste des acteurs du niveau.](assets/images/placeholder_plateau_outliner_unreal.jpg)

```resource
title: "Projet de départ de la formation"
description: "Le projet TRL01_Imagerie de départ : le plateau brut et la scène de démonstration. Il ne contient pas la ConceptCar, que vous faites entrer vous-même en section 6. Extrayez l'archive dans le dossier des projets de la formation, puis ouvrez TRL01_Imagerie.uproject."
fileName: "TRL01_ch1_projet.zip (0,1 Mo)"
downloadUrl: "https://github.com/M-Juguet/VIVFormation_Support_UnrealEngineImagery/releases/download/exercices/TRL01_ch1_projet.zip"
```

### Rouvrir le projet
Demain matin, vous rouvrirez le même projet. Trois chemins y mènent :
- le lanceur, page *Library*, liste *My Projects* ;
- le navigateur de projets, rubrique *Recent Projects* ;
- un double-clic sur le fichier `TRL01_Imagerie.uproject`, dans le dossier du projet.
Ces trois chemins ouvrent le même projet, avec tout votre travail.

```quiz
question: "Le projet TRL01_Imagerie est déjà sur votre poste. Comment l'ouvrez-vous demain matin ?"
options:
  - "En créant un nouveau projet depuis le modèle Blank"
  - "Par le lanceur, liste My Projects, ou par un double-clic sur TRL01_Imagerie.uproject"
  - "En copiant le dossier Content dans un nouveau projet"
  - "En ouvrant le fichier du niveau L_Plateau dans l'Explorateur Windows"
correctIndices:
  - 1
explanation: "Un projet existant s'ouvre par le lanceur (**My Projects**), par **Recent Projects** dans le navigateur de projets, ou par un double-clic sur son fichier **.uproject**. Créer un nouveau projet repartirait de zéro, sans votre travail."
```

## 2. Le temps réel au service de l'image

> [!NOTE]
> Où l'on en est : le projet est ouvert sur le plateau. Avant d'y toucher, voyons ce qui rend Unreal Engine si différent d'un moteur de rendu classique. À la fin de cette section, vous saurez dire ce que font Lumen, Nanite et le ray tracing matériel, et comment un projet est organisé.

### Deux façons de calculer une image
Un moteur de rendu **précalculé**, comme Cycles, V-Ray ou le mode final de KeyShot, suit le trajet de la lumière rayon par rayon jusqu'à obtenir une image propre. C'est très fidèle, mais une image demande des secondes, des minutes, parfois des heures.

Un moteur **temps réel** doit afficher 30 à 60 images par seconde. Il dessine d'abord la géométrie à l'écran, très vite, puis il approche la lumière avec des techniques plus rapides. Le résultat se voit pendant que vous travaillez : vous déplacez une lumière, et l'image suit.

### Le budget d'une image
À 60 images par seconde, la carte graphique dispose d'environ 16 millisecondes pour tout calculer : la géométrie, les matériaux, la lumière, les reflets, les effets de l'objectif. Tout ce qu'Unreal Engine propose est une façon de dépenser ce budget au mieux.

Pour une image fixe destinée à un client, on peut desserrer ce budget : le calcul final du chapitre 6 prend plus de temps par image, pour une qualité supérieure. Mais l'essentiel du travail se fait en temps réel, et c'est ce qui fait gagner des jours sur un projet.

### Lumen : la lumière calculée en continu
Dans une scène, la lumière ne vient pas seulement des lampes. Elle rebondit sur le sol, sur les murs, sur l'objet lui-même : c'est l'**éclairage indirect**, ou illumination globale. Les reflets, eux, montrent l'environnement dans les surfaces brillantes.

Lumen calcule les deux en continu. Si vous déplacez le soleil ou un objet, l'éclairage indirect et les reflets se mettent à jour, sans calcul préalable. Dans votre projet, Lumen est déjà réglé pour l'illumination globale (*Dynamic Global Illumination Method*) et pour les reflets (*Reflection Method*). Le chapitre 4 vous apprendra à le régler.

![Figure 1.9 : Dans la scène de démonstration, un grand panneau blanc posé à côté des shader balls : elles le reflètent et reçoivent la lumière qu'il renvoie, aussitôt, sans aucun calcul préalable.](assets/images/placeholder_lumen_panneau_conceptcar_unreal.jpg)

### Le ray tracing matériel
Les cartes graphiques récentes, comme les NVIDIA RTX, savent lancer des rayons très rapidement. Unreal Engine s'en sert pour rendre Lumen, les ombres et les reflets plus précis : c'est le **ray tracing matériel**. Le projet de départ l'active. Sur une carte qui ne le permet pas, Lumen se rabat sur une méthode logicielle, moins précise.

### Nanite : la géométrie sans compter
Une pièce CAO convertie en triangles peut en compter plusieurs millions. Un moteur temps réel classique impose de préparer des versions allégées de chaque pièce, les niveaux de détail, pour garder la fluidité.

Nanite supprime ce travail. Il découpe le maillage en petits groupes de triangles et n'affiche, à chaque image, que ceux qui comptent à l'écran. Un bogie entier, un train d'atterrissage ou la carrosserie d'une voiture de production restent fluides. La ConceptCar du plateau, avec environ 125 000 triangles, est assez légère pour s'en passer : le chapitre 2 vous montrera quand activer Nanite, sur des pièces bien plus denses.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_nanite_triangles_piece_cao_unreal.jpg"
caption: "Figure 1.10 : Une pièce CAO dense du chapitre 2, vue avec le mode de visualisation des triangles de Nanite : chaque couleur est un groupe de triangles géré à part."
title: "Ce que voit Nanite"
---
Ce mode de visualisation colore chaque groupe de triangles. De près, les groupes sont petits et nombreux ; de loin, Nanite en affiche moins, sans que vous voyiez la différence. Vous retrouverez cette vue au chapitre 2, sur la pièce CTC-02 et la Yaris.
```

### Le Path Tracing, la référence intégrée
Unreal Engine contient aussi un moteur précalculé, le *Path Tracing*. Il suit la lumière comme Cycles ou V-Ray, et l'image s'affine en quelques secondes. Il sert de référence pour juger le temps réel, et parfois pour le calcul final.

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_lit_path_tracing_unreal.jpg"
caption: "Figure 1.11 : La même vue en mode Lit, le temps réel, à gauche, et en mode Path Tracing, après quelques secondes de calcul, à droite."
title: "Comparer avec la référence"
---
À gauche, l'image temps réel, calculée en quelques millisecondes. À droite, la même vue en Path Tracing, après quelques secondes. Les différences portent sur des détails : la douceur d'une ombre, un reflet secondaire. Le mode Path Tracing se choisit dans le menu des modes d'affichage de la vue 3D, présenté à la section 4.
```

### L'architecture d'un projet
Quelques mots reviennent sans cesse dans Unreal Engine. Les voici, du plus grand au plus petit :
- **Le projet** : un dossier sur le disque, avec un fichier `.uproject`, un dossier `Config` pour les réglages et un dossier `Content` pour les assets.
- **Un asset** : un élément réutilisable rangé dans `Content`. Un maillage, un matériau, une texture, un niveau sont des assets.
- **Un niveau** (*level*) : une scène. Il place des acteurs dans l'espace. Un projet contient autant de niveaux que vous voulez : un studio, une allée de parc, un bac à sable.
- **Un acteur** (*actor*) : un objet placé dans un niveau, avec une position, une rotation et une échelle. La ConceptCar posée sur le plateau est un acteur qui utilise l'asset du maillage `SM_AutomotiveTP_Car`.
- **Un composant** (*component*) : une brique d'un acteur. Un acteur peut porter un maillage, une lumière, une caméra.
Un même asset peut être placé plusieurs fois : trois ConceptCar sur le plateau seraient trois acteurs, mais un seul maillage sur le disque. Et l'on déplace l'acteur, jamais l'asset : bouger la voiture dans le niveau ne touche pas à son maillage.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_project_folder_explorer_unreal.jpg"
caption: "Figure 1.12 : Le dossier du projet TRL01_Imagerie dans l'Explorateur Windows : le fichier .uproject, les dossiers Config, Content et Saved."
title: "Le projet sur le disque"
---
Le fichier .uproject ouvre le projet. Le dossier Config contient les réglages du projet, que vous modifierez à la section 5. Le dossier Content contient les assets, dans des fichiers .uasset, et les niveaux, dans des fichiers .umap. Les dossiers Saved, Intermediate ou DerivedDataCache contiennent des fichiers que le moteur sait régénérer.
```

> [!WARNING]
> Ne déplacez et ne renommez jamais un asset dans l'Explorateur Windows. Les assets se référencent entre eux : un matériau pointe vers ses textures, un niveau vers ses maillages. Seul l'éditeur sait mettre ces liens à jour, et la section 6 vous montre comment faire. La copie du dossier `ConceptCar`, faite pendant la préparation du poste, est la seule exception : un dossier complet, copié au même chemin, éditeur fermé.

> [!NOTE]
> Substrate, la nouvelle architecture des matériaux d'Unreal Engine, est actif dans le projet de départ : le chapitre 3 vous la présente.

```quiz
question: "Que calcule Lumen en continu, pendant que vous travaillez ?"
options:
  - "La tessellation des pièces CAO"
  - "L'éclairage indirect et les reflets"
  - "Les niveaux de détail des maillages"
  - "La compilation des shaders"
correctIndices:
  - 1
explanation: "**Lumen** calcule en continu l'illumination globale, c'est-à-dire la lumière qui rebondit, et les reflets. Déplacez le soleil ou un objet : l'image se met à jour sans calcul préalable. Les niveaux de détail, eux, sont l'affaire de **Nanite**."
```

```quiz
question: "Une pièce CAO tessellée compte plusieurs millions de triangles. Quelle technologie d'Unreal Engine permet de l'afficher sans préparer de versions allégées ?"
options:
  - "Lumen"
  - "Le Path Tracing"
  - "Nanite"
  - "Le ray tracing matériel"
correctIndices:
  - 2
explanation: "**Nanite** découpe le maillage en groupes de triangles et n'affiche que ceux qui comptent à l'écran. Plus besoin de préparer des niveaux de détail à la main : c'est idéal pour la CAO, comme vous le verrez au chapitre 2."
```

## 3. L'interface de l'éditeur

> [!NOTE]
> Où l'on en est : le projet est ouvert sur le niveau `L_Plateau`. Unreal Engine sert aussi à faire des jeux, des films, des simulations : son interface est vaste. Cette section ne retient que ce qui sert l'imagerie. À la fin, vous saurez situer chaque panneau utile et remettre l'interface en ordre.

### Une carte de l'éditeur
L'éditeur de niveaux s'organise en quelques zones, toujours les mêmes :
1. **La barre de menus**, tout en haut : *File*, *Edit*, *Window*, *Tools*, *Build*, *Select*, *Actor*, *Help*.
2. **La barre d'outils principale**, juste en dessous.
3. **La vue 3D** (*viewport*), au centre, avec sa propre barre d'outils.
4. **L'Outliner**, en haut à droite : la liste des acteurs du niveau.
5. **Le panneau *Details***, en bas à droite : les propriétés de l'acteur sélectionné.
6. **Le Content Drawer**, en bas à gauche : l'accès aux assets du projet.
7. **La barre d'état**, tout en bas.
Les autres panneaux s'ouvrent depuis le menu *Window*.

![Figure 1.13 : L'éditeur d'Unreal Engine 5.8 et ses zones numérotées : 1 la barre de menus, 2 la barre d'outils principale, 3 la vue 3D, 4 l'Outliner, 5 le panneau Details, 6 le Content Drawer, 7 la barre d'état.](assets/images/placeholder_editor_overview_annotated_unreal.jpg)

### La barre d'outils principale
Elle réunit les commandes les plus fréquentes. De gauche à droite, vous y trouvez l'enregistrement, le sélecteur de mode, le bouton d'ajout rapide (*Quickly add to the project*), et le menu *Cinematics*, qui servira au chapitre 6.

Les boutons *Play*, *Blueprints* et *Platforms* servent au jeu et à la publication d'applications. Vous ne vous en servirez pas cette semaine.

![Figure 1.14 : La barre d'outils principale : l'enregistrement, le sélecteur de mode, l'ajout rapide et Cinematics à gauche ; Play, Platforms et Settings, que la formation n'utilise pas ou peu, à droite.](assets/images/placeholder_main_toolbar_unreal.jpg)

### La vue 3D et sa barre
La vue 3D montre le niveau. Sa barre d'outils, en haut de la vue, porte les outils de transformation, les aimantations, le choix du point de vue, le mode d'affichage et le menu *Show*, qui masque ou affiche des catégories d'éléments. Vous les utiliserez aux sections 4 et 7.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_viewport_toolbar_unreal.jpg"
caption: "Figure 1.15 : La barre d'outils de la vue 3D : outils de transformation et aimantations à gauche, point de vue, mode d'affichage et menu Show à droite."
title: "La barre de la vue"
---
Chaque vue 3D a sa propre barre. À gauche, les outils de transformation et les aimantations ; à droite, le menu du point de vue, appelé Perspective par défaut, le mode d'affichage, appelé Lit par défaut, et le menu Show. Survolez un bouton : une bulle donne son nom et son raccourci.
```

### L'Outliner
L'Outliner liste tous les acteurs du niveau. Un clic sur un nom sélectionne l'acteur dans la vue, et inversement. L'œil, à gauche de chaque ligne, le masque ou l'affiche. La barre de recherche, en haut, filtre la liste. Les dossiers de l'Outliner rangent les acteurs, sans rien changer à la scène.

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_outliner_panel_unreal.jpg"
caption: "Figure 1.16 : L'Outliner du niveau L_Plateau : la liste des acteurs, l'œil de chaque ligne et la barre de recherche."
title: "La liste des acteurs"
---
La capture montre les acteurs du niveau L_Plateau : Sol, Mur, SunSky, le brouillard ExponentialHeightFog et le volume PostProcessVolume. La colonne de droite indique le type de chaque acteur. Un double-clic sur un nom cadre l'acteur dans la vue 3D.
```

### Le panneau Details
*Details* affiche les propriétés de l'acteur sélectionné. En haut, la liste de ses composants. Dessous, les propriétés rangées par catégories : *Transform* en premier, avec la position, la rotation et l'échelle. La barre de recherche de *Details* est précieuse : tapez quelques lettres d'un réglage pour le trouver aussitôt.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_details_panel_unreal.jpg"
caption: "Figure 1.17 : Le panneau Details d'une shader ball de la scène de démonstration : son composant en haut, la barre de recherche, la catégorie Transform, puis ses emplacements de matériau."
title: "Les propriétés d'un acteur"
---
La shader ball ShaderBall_02 est sélectionnée. En haut, son composant de maillage. Dessous, la catégorie Transform donne Location, Rotation et Scale, puis la catégorie Materials montre ses trois emplacements de matériau. Chaque catégorie se replie d'un clic sur son titre. Vous retrouverez la même organisation sur la ConceptCar, avec ses cinq emplacements.
```

### Le panneau Place Actors
*Place Actors* propose les acteurs prêts à placer, rangés par catégories : *Basic*, *Lights*, *Shapes*, *Cinematic*, *Visual Effects*, *Volumes*… Il s'ouvre par *Window > Place Actors*. C'est là que vous prendrez les formes simples de la section 7 : *Cube*, *Sphere*, *Cylinder*, *Cone* et *Plane*.

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_place_actors_panel_unreal.jpg"
caption: "Figure 1.18 : Le panneau Place Actors, catégorie Shapes ouverte : Cube, Sphere, Cylinder, Cone et Plane."
title: "Des acteurs prêts à placer"
---
Les catégories du panneau sont alignées à gauche ou en haut, selon sa largeur. La catégorie Shapes contient les cinq formes simples du moteur. La catégorie Basic contient l'Empty Actor, un acteur sans forme, qui servira à organiser vos scènes.
```

### Les modes de l'éditeur
L'éditeur fonctionne par modes. Le mode courant, *Selection Mode*, sert à sélectionner et à placer : c'est le seul dont vous aurez besoin aujourd'hui. Le sélecteur de mode, dans la barre d'outils principale, propose aussi d'autres modes. Le mode *Modeling* peut servir à retoucher une géométrie importée, au chapitre 2 ; les modes de paysage ou de feuillage ne concernent pas la formation.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_modes_menu_unreal.jpg"
caption: "Figure 1.19 : Le sélecteur de mode ouvert, avec Selection Mode actif."
title: "Rester en Selection Mode"
---
Si les outils de la vue 3D ne réagissent plus comme prévu, vérifiez le mode actif dans ce sélecteur. Revenir à Selection Mode remet l'éditeur dans son état habituel.
```

### Ranger les panneaux et revenir à l'origine
Chaque panneau est un onglet. Vous pouvez le glisser ailleurs, l'ancrer à côté d'un autre ou le fermer. Un panneau fermé se rouvre depuis le menu *Window*. Si l'interface devient confuse, *Window > Load Layout* propose de revenir à la disposition d'origine de l'éditeur.

Deux menus reviennent souvent : *Edit > Project Settings...* pour les réglages du projet, et *Edit > Editor Preferences...* pour ceux de l'éditeur. La section 5 les explique.

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_window_load_layout_unreal.jpg"
caption: "Figure 1.20 : Le menu Window, sous-menu Load Layout, pour revenir à la disposition d'origine des panneaux."
title: "Une interface toujours récupérable"
---
Le sous-menu Load Layout du menu Window recharge une disposition complète des panneaux. Choisissez la disposition par défaut de l'éditeur : tous les panneaux reprennent leur place d'origine. Rien n'est modifié dans votre niveau.
```

> [!CAUTION]
> La chasse aux panneaux. Sans rien modifier dans le niveau, retrouvez : *World Settings*, *Output Log*, la fenêtre *Plugins* (*Edit > Plugins*), le sélecteur de mode, le bouton d'ajout rapide et le menu *Cinematics*. Fermez ensuite l'Outliner, retrouvez-le par le menu *Window*, puis remettez la disposition d'origine.

```quiz
question: "Vous avez fermé ou déplacé plusieurs panneaux et l'interface est devenue confuse. Comment retrouver la disposition d'origine ?"
options:
  - "Fermer et rouvrir le projet"
  - "Window > Load Layout, puis la disposition par défaut"
  - "Edit > Project Settings"
  - "Ctrl + Z jusqu'à retrouver les panneaux"
correctIndices:
  - 1
explanation: "**Window > Load Layout** recharge une disposition complète des panneaux, sans toucher au niveau. Un panneau isolé se rouvre aussi depuis le menu **Window**. Ctrl + Z annule les modifications de la scène, pas la disposition de l'interface."
```

## 4. Naviguer dans la vue 3D

> [!NOTE]
> Où l'on en est : vous savez où se trouvent les panneaux. Il est temps de bouger dans la scène. Vous restez dans le niveau `L_Plateau`, sans le modifier. À la fin de cette section, vous saurez voler dans la scène, tourner autour d'un objet, changer de point de vue et enregistrer vos vues.

### Adapter le vol au clavier AZERTY
Unreal Engine désigne les touches de vol par leur lettre, pensée pour un clavier QWERTY : `W` pour avancer, `A` pour aller à gauche, `Q` pour descendre. Sur un clavier AZERTY, ces lettres sont dispersées. La première étape, pour tous, consiste donc à réaffecter trois touches :
1. Ouvrez *Edit > Editor Preferences...*.
2. Dans la colonne de gauche, cliquez sur *Keyboard Shortcuts*.
3. Tapez « Viewport Navigation » dans la recherche, ou faites défiler jusqu'au contexte de ce nom.
4. Sur la ligne *Forward*, cliquez sur le raccourci, puis appuyez sur `Z`.
5. Sur la ligne *Left*, faites de même avec `Q`.
6. Sur la ligne *World Down*, faites de même avec `A`.
7. Si l'éditeur signale qu'une touche sert déjà ailleurs, acceptez de la remplacer.
`S` recule, `D` va à droite et `E` monte : ces trois touches restent en place. La réaffectation est enregistrée dans les préférences du poste, pour tous vos projets.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_keyboard_shortcuts_azerty_unreal.jpg"
caption: "Figure 1.21 : Editor Preferences, page Keyboard Shortcuts, contexte Viewport Navigation : Forward sur Z, Left sur Q et World Down sur A."
title: "Trois touches à réaffecter"
---
La capture montre le contexte Viewport Navigation après la réaffectation. Chaque ligne donne une commande de vol et sa touche. Les flèches du clavier font aussi avancer, reculer et pivoter la caméra : elles restent un recours si une touche ne répond pas.
```

### Voler dans la scène
La façon la plus naturelle de se déplacer est le vol libre, comme dans un jeu vidéo :
- **Maintenez le clic droit** dans la vue : la souris oriente le regard.
- Sans relâcher, `Z` avance, `S` recule, `Q` va à gauche, `D` va à droite.
- `E` monte, `A` descend.
- La molette, clic droit maintenu, accélère ou ralentit le vol.
Relâchez le clic droit : la caméra s'arrête, et le clavier retrouve ses autres usages.

### Sans le clavier
Trois gestes à la souris suffisent pour se déplacer sans le clavier :
- **Clic gauche glissé** : avancer, reculer et tourner à gauche ou à droite.
- **Clic du milieu glissé** : glisser à plat, vers le haut, le bas ou les côtés.
- **Molette** : avancer ou reculer.

### Tourner autour d'un objet
Pour examiner un objet sous tous ses angles :
1. Sélectionnez-le, dans la vue ou dans l'Outliner.
2. Appuyez sur `F` (*Frame Selected*) : la vue le cadre.
3. Maintenez `Alt` et faites glisser le clic gauche : la vue tourne autour de l'objet.
4. `Alt` et clic droit glissé rapprochent ou éloignent ; `Alt` et clic du milieu glissé déplacent la vue à plat.
C'est la navigation que vous utiliserez le plus pour juger un produit.

![Figure 1.22 : Les gestes de navigation : le vol libre avec le clic droit et les touches Z, Q, S, D, A, E ; les gestes à la souris seule ; la rotation autour d'un objet avec Alt, après F.](assets/images/placeholder_navigation_mouse_keyboard_unreal.jpg)

### Changer de point de vue
Le menu du point de vue, à droite de la barre de la vue 3D, propose la perspective et les vues orthographiques : de dessus, de face, de côté. Une vue orthographique supprime la perspective, comme une mise en plan. Quatre raccourcis vous évitent le menu :
- `Alt + G` : perspective ;
- `Alt + J` : vue de dessus (*Top*) ;
- `Alt + H` : vue de face (*Front*) ;
- `Alt + K` : vue de gauche (*Left*).

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_viewport_view_menu_unreal.jpg"
caption: "Figure 1.23 : Le menu du point de vue de la vue 3D : Perspective, puis les vues orthographiques Top, Bottom, Left, Right, Front et Back."
title: "Les vues orthographiques"
---
Le menu s'ouvre depuis le bouton qui affiche le point de vue actuel, Perspective par défaut. Dans une vue orthographique, le clic droit glissé déplace la vue à plat et la molette zoome : il n'y a plus de vol libre.
```

### Les modes d'affichage
Le menu des modes d'affichage change la façon de dessiner la scène, sans rien modifier au niveau :
- *Lit* (`Alt + 4`) : l'image éclairée, le mode habituel ;
- *Unlit* (`Alt + 3`) : les couleurs sans éclairage, pour lire les matériaux ;
- *Wireframe* (`Alt + 2`) : les arêtes seules, pour voir la structure ;
- *Path Tracing* : la référence précalculée, présentée à la section 2.

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_view_modes_menu_unreal.jpg"
caption: "Figure 1.24 : Le menu des modes d'affichage de la vue 3D, avec Lit actif."
title: "Lire la scène autrement"
---
Le menu s'ouvre depuis le bouton Lit de la barre de la vue. Il contient d'autres modes, plus techniques, que vous découvrirez au fil de la semaine. En cas de doute, revenez à Lit avec Alt + 4.
```

### Voir l'image telle qu'elle sera
La touche `G` bascule en *Game View* : les icônes, les flèches et les repères de l'éditeur disparaissent. Vous voyez l'image telle qu'elle sera calculée. Appuyez de nouveau sur `G` pour retrouver les repères. C'est le bon réflexe avant de juger un cadrage.

### Régler la vitesse de la caméra
La vitesse du vol libre dépend de la taille de la scène : lente pour une poignée de porte, rapide pour un parc entier. Le réglage de vitesse se trouve dans la barre de la vue 3D. La molette, clic droit maintenu, l'ajuste aussi pendant le vol.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_camera_speed_unreal.jpg"
caption: "Figure 1.25 : Le réglage de la vitesse de la caméra, dans la barre de la vue 3D."
title: "Une vitesse adaptée à l'objet"
---
Une vitesse moyenne convient pour tourner autour d'un objet de la taille d'une voiture. Si la caméra traverse la scène en un éclair, baissez la vitesse ; si elle se traîne, augmentez-la.
```

### Les signets de la vue
Un signet enregistre la position de la caméra de la vue 3D. Il se rappelle d'une seule touche :
- `Ctrl + 1` à `Ctrl + 9` enregistrent la vue actuelle dans le signet correspondant ;
- `1` à `9` rappellent le signet.
Les signets sont enregistrés avec le niveau. Le chapitre 4 s'en sert pour revenir à ses vues de travail pendant le réglage de l'éclairage.

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_bookmarks_menu_unreal.jpg"
caption: "Figure 1.26 : Le sous-menu Bookmarks de la vue 3D, avec trois signets enregistrés."
title: "Revenir à une vue en une touche"
---
Le sous-menu Bookmarks, accessible depuis la barre de la vue 3D, liste les signets enregistrés et permet de les effacer. Au quotidien, les raccourcis suffisent : Ctrl et un chiffre pour enregistrer, le chiffre seul pour revenir.
```

> [!CAUTION]
> Dans le niveau `L_Plateau`, enregistrez trois signets : une vue d'ensemble du plateau (`Ctrl + 1`), une vue depuis un coin du mur (`Ctrl + 2`) et une vue au ras du sol, vers le centre (`Ctrl + 3`). Sélectionnez ensuite le mur, cadrez-le avec `F`, tournez autour avec `Alt`, rejoignez le centre du plateau en vol, puis revenez à la vue d'ensemble avec `1`. N'enregistrez pas `L_Plateau` : l'atelier vous fera poser vos signets dans votre propre niveau.

```quiz
question: "Comment enregistrer la vue actuelle de la vue 3D, puis y revenir plus tard ?"
options:
  - "F pour enregistrer, puis G pour revenir"
  - "Ctrl + 1 pour enregistrer, puis 1 pour revenir"
  - "Alt + 1 pour enregistrer, puis Ctrl + 1 pour revenir"
  - "Ctrl + S pour enregistrer, puis Ctrl + O pour revenir"
correctIndices:
  - 1
explanation: "**Ctrl** et un chiffre enregistrent la vue dans un signet ; le chiffre seul y ramène la caméra. **F** cadre la sélection et **G** bascule en Game View. Ctrl + S enregistre le niveau, ce qui garde aussi vos signets."
```

## 5. Configurer le projet pour l'imagerie

> [!NOTE]
> Où l'on en est : vous savez vous déplacer dans la scène. Avant de placer vos premiers objets, vous allez régler le projet une fois pour toute la semaine. Les réglages ci-dessous sont ceux de la formation : ce sont des options, et le texte explique pourquoi elles sont retenues. À la fin de cette section, le projet est prêt à recevoir des données.

### Réglages du projet, préférences de l'éditeur
Unreal Engine sépare deux familles de réglages :
- *Edit > Project Settings...* : les réglages **du projet**. Ils sont enregistrés dans son dossier `Config` et suivent le projet d'un poste à l'autre.
- *Edit > Editor Preferences...* : les préférences **de l'éditeur** sur ce poste, comme les raccourcis ou la taille de l'interface. Elles valent pour tous vos projets.
Les deux fenêtres ont une barre de recherche : c'est le moyen le plus rapide de trouver un réglage.

### Les plugins : le constat
Un plugin ajoute une fonction au moteur : un format d'import, un outil, un type d'acteur. La fenêtre *Edit > Plugins* les liste tous, avec une case *Enabled* pour chacun.

Le projet de départ est né du modèle *Blank* de la catégorie *Automotive Product Design & Manufacturing* : il a hérité de ses plugins. Il active déjà :
- *Datasmith Importer* et *Datasmith CAD Importer* : l'import de la CAO, au chapitre 2 ;
- *Interchange* : l'import des formats polygonaux, au chapitre 2 ;
- *HDRIBackdrop* : l'éclairage par image, au chapitre 4 ;
- *Sun Position Calculator* : le soleil et le ciel par défaut du plateau, `SunSky`, et le soleil du chapitre 4 ;
- *Movie Render Queue* et *Movie Render Queue Additional Render Passes* : le calcul des images, au chapitre 6 ;
- *Modeling Tools Editor Mode* : les retouches de géométrie, si besoin ;
- *Variant Manager*, *Dataprep*, *AxF*, *Datasmith C4D Importer* et *Python Editor Script Plugin*, utiles en production.
D'autres plugins sont actifs dans tout projet d'Unreal Engine 5.8, dont *Fab*, la bibliothèque d'assets du chapitre 4, et *Procedural Content Generation Framework (PCG)*, pour disperser des éléments de décor.

![Figure 1.27 : La fenêtre Plugins, avec la recherche Datasmith : Datasmith Importer et Datasmith CAD Importer sont déjà cochés.](assets/images/placeholder_plugins_window_unreal.jpg)

### Activer ce qui manque
Il ne manque que l'import du format USD, utilisé au chapitre 2. Chaque activation de plugin demande un redémarrage de l'éditeur : c'est pourquoi on active, dès le premier jour, tout ce qui manque à la semaine.
1. Ouvrez *Edit > Plugins*.
2. Dans la barre de recherche, tapez « USD ».
3. Cochez *Enabled* sur *USD Importer*. Un message signale que le plugin est en version bêta : confirmez.
4. Cliquez sur *Restart Now* dans le message qui propose de redémarrer l'éditeur.
L'éditeur se ferme, puis rouvre le projet sur le niveau `L_Plateau`.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_plugin_usd_restart_unreal.jpg"
caption: "Figure 1.28 : Le plugin USD Importer coché dans la fenêtre Plugins, et le message qui propose Restart Now."
title: "Un redémarrage par série d'activations"
---
Le message Restart Now apparaît dès qu'un plugin est coché ou décoché. Tant que l'éditeur n'a pas redémarré, le plugin n'est pas chargé. Vous pouvez cocher plusieurs plugins avant de redémarrer : un seul redémarrage suffit pour tous.
```

> [!WARNING]
> *USD Importer* est la seule activation de la semaine : n'activez pas d'autre plugin. Une version bêta est utilisable, mais peut encore évoluer ; un plugin expérimental l'est moins encore. Pour un projet client, activez seulement ce dont vous avez besoin.

### Les unités : Unreal Engine compte en centimètres
Dans Unreal Engine, une unité vaut un centimètre. Un cube de 100 unités mesure 1 m. Par défaut, les champs de position affichent un nombre seul, compris en centimètres.

Pour lire et saisir vos cotes sans calcul, cochez un réglage du projet :
1. Ouvrez *Edit > Project Settings...*.
2. Dans la colonne de gauche, rubrique *Editor*, cliquez sur *Appearance*.
3. Dans la rubrique *Units*, cochez *Display Units on Component Transforms*.
Les champs de position affichent désormais leur unité, et ils comprennent une valeur tapée avec son unité : `25mm`, `1.2m`, `40cm`.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_project_settings_units_unreal.jpg"
caption: "Figure 1.29 : Project Settings, rubrique Editor, page Appearance : dans Units, Display Units on Component Transforms est coché."
title: "Afficher l'unité dans les transformations"
---
La rubrique Units compte deux cases. La première, Display Units on Applicable Properties, est déjà cochée : elle affiche l'unité dans les réglages qui en ont une, comme la portée d'une lumière. La seconde, Display Units on Component Transforms, étend ce comportement aux champs de position des acteurs.
```

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_transform_units_unreal.jpg"
caption: "Figure 1.30 : Les champs Location d'un acteur après la saisie de 250mm en Z : le champ affiche 25 cm."
title: "Tapez l'unité, le moteur convertit"
---
La valeur 250mm a été tapée dans le champ Z de Location. Unreal Engine l'a convertie dans l'unité affichée, le centimètre : le champ indique 25 cm. Vous pouvez taper la cote dans l'unité de votre plan, sans conversion de tête.
```

> [!TIP]
> La règle de la semaine : tapez toujours l'unité dans le champ. `25mm`, `1.2m` ou `40cm` sont compris quelle que soit l'unité affichée. Utilisez le point comme séparateur décimal : `1.2m`, et non `1,2m`.

> [!NOTE]
> L'affichage peut aussi passer en millimètres : dans la même rubrique *Units*, ouvrez les options avancées et choisissez *Millimeters* dans *Distance/Length*. C'est une option. La formation garde les centimètres, l'unité interne du moteur et celle des pas d'aimantation de la section 7.

### L'espace de couleurs de travail
L'espace de couleurs de travail définit les couleurs primaires dans lesquelles le moteur calcule la lumière et les matériaux. Il se trouve dans *Project Settings*, rubrique *Engine*, page *Rendering*, réglage *Working Color Space*.

Il vaut *sRGB / Rec709*, le standard des textures, des images HDRI et des écrans. Gardez-le. Les autres espaces, comme *ACES AP1 / ACEScg*, servent à des chaînes de production cinéma ; les changer demande un redémarrage et des réglages en cascade. L'étalonnage de l'image, lui, viendra au chapitre 5.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_working_color_space_unreal.jpg"
caption: "Figure 1.31 : Project Settings, page Rendering, rubrique Working Color Space, réglée sur sRGB / Rec709."
title: "Un réglage à constater"
---
Tapez working color dans la recherche des Project Settings pour trouver la rubrique. La liste propose sRGB / Rec709, Rec2020, ACES AP0, ACES AP1 / ACEScg, P3DCI, P3D65 et Custom. Le projet de la formation reste en sRGB / Rec709.
```

### Le ray tracing matériel
Le ray tracing matériel est déjà actif dans le projet. Vous pouvez le constater dans *Project Settings*, page *Rendering* :
- rubrique *Hardware Ray Tracing* : *Support Hardware Ray Tracing* est coché ;
- rubrique *Lumen* : *Use Hardware Ray Tracing when available* est coché.
Il n'y a rien à changer. Si la carte graphique ne le permet pas, Lumen passe de lui-même en mode logiciel.

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_hardware_ray_tracing_settings_unreal.jpg"
caption: "Figure 1.32 : Project Settings, page Rendering : Support Hardware Ray Tracing dans la rubrique Hardware Ray Tracing, et Use Hardware Ray Tracing when available dans la rubrique Lumen."
title: "Deux cases déjà cochées"
---
La première case autorise le ray tracing matériel dans le projet. La seconde demande à Lumen de s'en servir quand la carte graphique le permet. Le modèle du projet a coché les deux : vous les vérifiez, sans les toucher.
```

### La qualité de la vue
La vue 3D n'affiche pas forcément la meilleure qualité possible : elle cherche l'équilibre entre beauté et fluidité. Trois réglages la pilotent :
- *Engine Scalability Settings*, dans le menu *Settings* de la barre d'outils principale : une qualité d'ensemble, de *Low* à *Cinematic*. Travaillez en *Epic*, passez en *Cinematic* pour juger un détail ;
- *Screen Percentage*, dans la barre de la vue 3D : la résolution de calcul de la vue ;
- *Show FPS* (`Ctrl + Shift + H`) : le nombre d'images par seconde, affiché dans la vue.
Ces réglages ne concernent que l'affichage pendant le travail. Le calcul des images finales, au chapitre 6, a ses propres réglages.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_engine_scalability_unreal.jpg"
caption: "Figure 1.33 : Le panneau Engine Scalability Settings, sur Epic, et le compteur d'images par seconde affiché dans la vue 3D."
title: "Qualité et fluidité"
---
Chaque bouton du panneau applique un niveau de qualité à toutes les catégories : ombres, reflets, illumination globale, effets. Le compteur Show FPS indique l'effet sur la fluidité. Au-dessus de 30 images par seconde, la navigation reste confortable.
```

> [!TIP]
> Quand vous lisez le support ou travaillez dans un autre logiciel, coupez le calcul permanent de la vue avec *Realtime* (`Ctrl + R`). La carte graphique se repose, et le poste reste réactif.

```quiz
question: "Vous tapez 25mm dans le champ Z de Location, et le champ refuse la valeur. Quel réglage du projet faut-il cocher ?"
options:
  - "Working Color Space, sur sRGB / Rec709"
  - "Display Units on Component Transforms, dans Project Settings, Editor, Appearance"
  - "Support Hardware Ray Tracing, dans Project Settings, Rendering"
  - "Distance/Length, sur Millimeters"
correctIndices:
  - 1
explanation: "C'est **Display Units on Component Transforms** qui fait afficher l'unité dans les champs de position et qui permet de taper une valeur avec son unité. **Distance/Length** choisit seulement l'unité affichée, une fois ce réglage coché."
```

## 6. Ranger le projet : Content Browser, niveaux et nomenclature

> [!NOTE]
> Où l'on en est : le projet est configuré. Avant d'y placer des objets, vous allez lui donner une organisation claire, que tous les chapitres suivront. À la fin de cette section, vous saurez créer des dossiers, nommer vos assets, enregistrer un niveau, faire passer des assets d'un projet à l'autre et les déplacer sans rien casser.

### Le Content Browser et le Content Drawer
Le Content Browser montre le contenu du dossier `Content` du projet, sous le nom `/Game`, ou simplement `Content`. À gauche, l'arborescence des dossiers ; à droite, les assets du dossier sélectionné, avec leur vignette ; en haut, la recherche et les filtres.

Le Content Drawer est le même outil, en tiroir : il s'ouvre depuis le bouton *Content Drawer*, en bas à gauche, et se referme dès que vous cliquez ailleurs. Pour le garder ouvert en permanence, ancrez-le dans l'interface avec le bouton prévu à cet effet, en haut à droite du tiroir.

![Figure 1.34 : Le Content Drawer ouvert en bas de l'éditeur : l'arborescence à gauche, les assets du dossier sélectionné à droite, la recherche et les filtres en haut.](assets/images/placeholder_content_drawer_unreal.jpg)

### Afficher le contenu du moteur
Le moteur livre ses propres assets : formes simples, matériaux de base, outils. Ils sont masqués par défaut. Pour les voir, ouvrez le menu *Settings* du Content Browser et cochez *Show Engine Content*. Un dossier `Engine` apparaît dans l'arborescence. Les formes simples sont dans `Engine/BasicShapes`.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_content_browser_settings_unreal.jpg"
caption: "Figure 1.35 : Le menu Settings du Content Browser, avec Show Engine Content coché, et le dossier Engine/BasicShapes ouvert."
title: "Le contenu du moteur, à la demande"
---
Show Engine Content ajoute le dossier Engine à l'arborescence ; Show Plugin Content fait de même pour le contenu des plugins. Consultez ces dossiers, mais n'y modifiez rien : ils appartiennent au moteur. Décochez la case une fois la consultation terminée, pour garder une arborescence lisible.
```

### L'arborescence de la formation
Tout votre travail de la semaine se range dans un seul dossier, `TRL01`. Le projet de départ l'a commencé ; vous le complétez aujourd'hui avec tous ses sous-dossiers :
- `Maps` : les niveaux. Il contient déjà `L_Plateau` et `L_Demo_Ch1` ;
- `Environment` : le décor. Il contient déjà `Plateau`, avec le maillage du mur ; vous y rangerez tout à l'heure le cyclo, dans `HalfDome` ;
- `Yaris`, avec `Polygonal` : la voiture de la mise en situation, importée au chapitre 2 ;
- `Echantillons` : les données d'essai, comme les pièces CAO du chapitre 2 ;
- `Materials`, avec `Master`, `Instances`, `Functions` et `Demo` : les matériaux du chapitre 3 ;
- `Textures`, avec `LUT`, et `Decals` : les images des chapitres 3 et 5 ;
- `Lighting`, avec `IES` et `HDRI` : les ressources d'éclairage du chapitre 4 ;
- `Cinematics` : les séquences et les caméras des chapitres 5 et 6.
À côté de `TRL01`, le dossier `InterchangePipeline` reste tel quel. Le dossier `ConceptCar` le rejoindra tout à l'heure, par migration, et restera lui aussi tel quel. Un dossier `Fab` apparaîtra au chapitre 4 : il est créé par le plugin Fab, et on le laisse aussi tel quel.

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_trl01_folder_tree_unreal.jpg"
caption: "Figure 1.36 : L'arborescence TRL01 complète dans le Content Browser, avec ses sous-dossiers, à côté du dossier InterchangePipeline."
title: "Un dossier par type de contenu"
---
Chaque chapitre sait où ranger ce qu'il produit, et chacun retrouve tout au même endroit. Un dossier vide n'a aucun coût : compléter toute l'arborescence dès le premier jour évite les rangements de dernière minute.
```

### Créer l'arborescence
1. Dans le Content Browser, faites un clic droit sur le dossier `TRL01`, puis *New Folder*.
2. Nommez le dossier `Yaris` et validez avec `Entrée`.
3. Créez de la même façon, dans `TRL01` : `Echantillons`, `Materials`, `Textures`, `Decals`, `Lighting` et `Cinematics`.
4. Créez enfin les sous-dossiers : `Polygonal` dans `Yaris` ; `Master`, `Instances`, `Functions` et `Demo` dans `Materials` ; `LUT` dans `Textures` ; `IES` et `HDRI` dans `Lighting`.
Un nom de dossier se corrige avec `F2`. Le dossier `HalfDome` arrivera dans `Environment` avec le cyclo, plus loin dans cette section.

### La nomenclature
Dans un projet, les assets se comptent vite par centaines. Une nomenclature commune permet de savoir ce qu'est un asset à la seule lecture de son nom. La formation suit la page d'Epic *Recommended Asset Naming Conventions*. Son modèle est le suivant : un préfixe de type, le nom de l'asset, un descripteur, puis une variante éventuelle, séparés par des tirets bas.

Les préfixes d'Epic que vous rencontrerez cette semaine :
- `SM_` : maillage statique (*Static Mesh*) ;
- `M_` : matériau (*Material*) ;
- `MI_` : instance de matériau (*Material Instance*) ;
- `T_` : texture ;
- `HDR_` : image HDRI ;
- `LS_` : séquence (*Level Sequence*) ;
- `BP_` : Blueprint.
La formation y ajoute ses propres conventions, que la page d'Epic ne fixe pas :
- `L_` pour les niveaux, l'usage d'Epic dans ses projets d'exemple ;
- `MF_` pour les fonctions de matériau ;
- un suffixe pour chaque texture, selon son rôle : `_BC` (couleur), `_N` (normales), `_ORM`, `_R` (rugosité), `_M` (métal), `_AO`, `_H` (hauteur), `_E` (émission), `_Mask`.
Quelques exemples : `SM_Bogie_Moteur`, `MI_Peinture_Bleu_Mat`, `T_Siege_Tissu_N`, `L_Cockpit_Revue`. D'autres préfixes viendront avec les outils qui les utilisent. Une exception vous attend au chapitre 2 : les maillages issus de la CAO, comme les pièces d'essai, gardent le nom de leur pièce, sans `SM_`, pour que leur réimport les retrouve. Ceux de la Yaris, polygonaux, prennent bien `SM_`.

### Le contenu d'Epic et le décor du plateau
Le contenu d'Epic Games garde ses noms : la ConceptCar (`SM_AutomotiveTP_Car`, `MI_CarPaint`…) et le cyclo (`SM_HalfDome`) ne sont pas renommés. On les reconnaît à leur dossier. Votre contenu, lui, suit la nomenclature : le mur du plateau s'appelle `SM_Plateau_Mur`, et les matériaux et les textures que vous lui créerez au chapitre 3 s'appelleront `MI_Plateau_Mur` ou `T_Plateau_Mur_BC`.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_naming_plateau_unreal.jpg"
caption: "Figure 1.37 : Le dossier TRL01/Environment/Plateau : le maillage SM_Plateau_Mur, nommé selon la nomenclature."
title: "Un nom qui dit ce qu'est l'asset"
---
Le Content Browser trie les assets par nom. Avec les préfixes, un maillage, son matériau, ses instances et ses textures se regroupent d'eux-mêmes : vous le verrez au chapitre 3, quand ce dossier se remplira. La recherche en profite aussi : taper MI_ affiche toutes les instances de matériau du projet.
```

> [!IMPORTANT]
> Pas d'espace, pas d'accent, pas de caractère spécial dans les noms d'assets et de dossiers. Séparez les mots par des tirets bas ou par des majuscules : `T_Plateau_Mur_BC`. Ne confondez pas le nom d'un asset, dans le Content Browser, et le nom d'un acteur, dans l'Outliner : les préfixes ci-dessus valent pour les assets ; les acteurs se nomment en clair, comme `Roue_AVG` ou `Podium`, avec quelques repères propres à la formation, comme `CAM_` pour les caméras ou `PPV_` pour le volume de post-traitement.

### Enregistrer et ouvrir un niveau
Un niveau est un asset comme un autre : il se range dans `TRL01/Maps` et porte le préfixe `L_`. Quatre commandes du menu *File* suffisent :
- *Open Level...* (`Ctrl + O`) : ouvrir un niveau ;
- *Save Current Level* (`Ctrl + S`) : enregistrer le niveau ouvert ;
- *Save Current Level As...* (`Ctrl + Alt + S`) : l'enregistrer sous un autre nom, ailleurs ;
- *Save All* (`Ctrl + Shift + S`) : enregistrer le niveau et tous les assets modifiés.
Un astérisque sur l'onglet du niveau ou sur la vignette d'un asset signale une modification non enregistrée.

### Créer votre niveau de travail
Cette semaine, chaque niveau de travail naît du niveau `L_Plateau`. Il hérite ainsi du plateau, de son éclairage et de son réglage d'image :
1. *File > Open Level...*, puis `L_Plateau`, dans `TRL01/Maps`.
2. *File > Save Current Level As...*.
3. Choisissez le dossier `TRL01/Maps`.
4. Nommez le niveau `L_Decouverte`, puis cliquez sur *Save*.
L'onglet du niveau affiche désormais `L_Decouverte`. `L_Plateau` reste intact, prêt à servir de point de départ au prochain niveau.

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_save_current_level_as_unreal.jpg"
caption: "Figure 1.38 : La fenêtre Save Current Level As : le dossier TRL01/Maps sélectionné, le nom L_Decouverte saisi."
title: "Un niveau rangé dès sa création"
---
La fenêtre reprend l'arborescence du Content Browser. Choisissez le dossier avant de taper le nom : un niveau enregistré au mauvais endroit se déplace ensuite, mais autant le ranger tout de suite.
```

> [!WARNING]
> La commande *File > New Level...* existe aussi, mais elle part d'un niveau vide ou générique : sans le plateau, son éclairage ni son réglage d'image. Avec *Empty Level*, sans ciel ni lumière, le niveau s'affiche noir. Préférez *Save Current Level As...* depuis `L_Plateau`.

> [!TIP]
> Le projet s'ouvre sur `L_Plateau` : c'est son niveau de démarrage, réglé dans *Project Settings > Maps & Modes > Editor Startup Map*. Vous pouvez y choisir votre niveau de travail ; c'est une option.

### Passer des assets d'un projet à l'autre : Migrate
Un asset ne se copie pas d'un projet à l'autre dans l'Explorateur Windows : ses dépendances resteraient derrière. La commande *Migrate...* copie l'asset avec tout ce dont il a besoin, matériaux et textures, dans le dossier `Content` d'un autre projet.

Vous allez récupérer deux éléments du modèle *Photo Studio* : la ConceptCar, la voiture de la semaine, et le fond de studio arrondi, ou cyclo, qui servira au chapitre 4 pour le studio à éclairage artificiel, dans le niveau `L_Studio`. Le projet `TRL01_PhotoStudio` a été préparé sur votre poste à partir de ce modèle, avant la formation.
1. *File > Open Project...*, puis `TRL01_PhotoStudio`. Le projet courant se ferme.
2. Dans le Content Browser, ouvrez `ConceptCar/Car` et sélectionnez `SM_AutomotiveTP_Car`.
3. Clic droit, puis *Migrate...* (dans *Asset Actions*).
4. La fenêtre liste l'asset et ses dépendances : ses matériaux et leurs textures. Laissez tout coché, puis validez.
5. Choisissez le dossier `Content` de votre projet : `C:\TRL01\Projets\TRL01_Imagerie\Content`.
6. Ouvrez ensuite `Studios/Models/HalfDome`. Sélectionnez `SM_HalfDome`, puis `MI_HalfDomeFloor_Dark` avec `Ctrl` + clic, et migrez-les de la même façon, vers le même dossier.
7. *File > Open Project...*, puis `TRL01_Imagerie`.
Les dossiers `ConceptCar` et `Studios` sont arrivés dans le Content Browser de votre projet.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_migrate_dialog_unreal.jpg"
caption: "Figure 1.39 : La liste des assets à migrer : SM_HalfDome, ses instances de matériau, son matériau parent et ses textures."
title: "Un asset et toutes ses dépendances"
---
Vous n'avez sélectionné que deux assets, mais la liste en compte davantage : le matériau parent des instances et les textures qu'il utilise. Migrate les ajoute d'office, pour que le cyclo s'affiche correctement dans le projet d'arrivée.
```

> [!WARNING]
> La destination de *Migrate...* est toujours le dossier `Content` du projet d'arrivée, et non le dossier du projet lui-même. Fermez aussi le projet d'arrivée avant de migrer : un éditeur ouvert sur ce projet ne verrait pas les nouveaux assets.

### Déplacer et renommer sans rien casser
Les assets migrés gardent le chemin de leur projet d'origine. Le dossier `ConceptCar` reste où il est : c'est le contenu d'Epic Games, et on n'y touche pas. Le cyclo, lui, est arrivé dans `Studios/Models/...` : rangez-le dans votre arborescence :
1. Glissez le dossier `HalfDome` sur le dossier `TRL01/Environment`, puis choisissez *Move Here*.
2. Ouvrez `Studios/Models/Textures/Metal`, sélectionnez ses deux textures, glissez-les sur `TRL01/Environment/HalfDome`, puis *Move Here*.
3. Gardez les noms : le contenu d'Epic Games ne se renomme pas. Pour vous exercer à renommer, créez un dossier `essai` dans `TRL01`, renommez-le `Essai` avec `F2`, puis supprimez-le.
4. Enregistrez avec *Save All* (`Ctrl + Shift + S`).

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_move_here_menu_unreal.jpg"
caption: "Figure 1.40 : Le menu qui s'ouvre après un glisser sur un dossier : Move Here pour déplacer, Copy Here pour copier."
title: "Déplacer, pas copier"
---
Move Here déplace l'asset et met à jour les assets qui l'utilisent. Copy Here en ferait un doublon indépendant, qui n'est presque jamais ce que l'on veut. En cas d'erreur, Ctrl + Z annule le déplacement.
```

### Les redirecteurs
Quand vous déplacez ou renommez un asset utilisé par d'autres, Unreal Engine laisse à son ancienne place un **redirecteur** : un petit asset invisible qui renvoie vers la nouvelle adresse. Il évite de casser un lien oublié. Une fois le rangement fini, on fait le ménage :
1. Ouvrez le menu des filtres du Content Browser et activez *Show Redirectors* : les redirecteurs apparaissent dans `Studios`.
2. Faites un clic droit sur le dossier `Studios`, puis *Update Redirector References*. Les assets qui utilisaient l'ancienne adresse pointent maintenant vers la nouvelle, et les redirecteurs disparaissent.
3. Le dossier `Studios` est vide : supprimez-le (clic droit, *Delete*).
4. Désactivez *Show Redirectors*.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_update_redirector_references_unreal.jpg"
caption: "Figure 1.41 : Le menu contextuel du dossier Studios, avec la commande Update Redirector References."
title: "Faire le ménage après un rangement"
---
La commande agit sur tous les redirecteurs du dossier et de ses sous-dossiers. Dans d'anciennes versions d'Unreal Engine, elle s'appelait Fix Up Redirectors. Prenez l'habitude de la lancer après chaque série de déplacements, avant de supprimer un dossier.
```

```quiz
question: "Vous devez déplacer un matériau utilisé par plusieurs maillages. Quelle est la bonne méthode ?"
options:
  - "Le déplacer dans l'Explorateur Windows, dans le dossier Content"
  - "Le glisser sur le nouveau dossier dans le Content Browser, Move Here, puis Update Redirector References sur l'ancien dossier"
  - "Le copier avec Copy Here, puis supprimer l'original"
  - "Le migrer vers le même projet avec Migrate"
correctIndices:
  - 1
explanation: "Le déplacement se fait toujours **dans le Content Browser**, avec **Move Here** : l'éditeur met à jour les références et laisse un redirecteur. **Update Redirector References** fait ensuite le ménage. Dans l'Explorateur, les références seraient cassées."
```

```quiz
question: "Vous créez le niveau du studio pour le chapitre 4. Où le rangez-vous, et sous quel nom ?"
options:
  - "À la racine de Content, sous le nom Studio"
  - "Dans TRL01/Maps, sous le nom L_Studio"
  - "Dans TRL01/Environment, sous le nom SM_Studio"
  - "Dans TRL01/Maps, sous le nom L_Plateau"
correctIndices:
  - 1
explanation: "Les niveaux se rangent dans **TRL01/Maps** et portent le préfixe **L_** : `L_Studio`. Le préfixe SM_ est réservé aux maillages, et `L_Plateau` est déjà le niveau de votre projet, dont les autres niveaux sont des copies."
```

## 7. Placer et manipuler des objets

> [!NOTE]
> Où l'on en est : le projet est rangé et votre niveau `L_Decouverte` est ouvert. Vous allez maintenant y placer des objets et les régler au millimètre. À la fin de cette section, vous saurez placer, transformer, aimanter, faire pivoter et hiérarchiser des objets : tout ce qu'il faut pour l'atelier de fin de journée.

### Placer des formes simples
Le moteur fournit cinq formes simples : *Cube*, *Sphere*, *Cylinder*, *Cone* et *Plane*. Pour en placer une :
1. Ouvrez le panneau *Place Actors* (*Window > Place Actors*), catégorie *Shapes*.
2. Glissez la forme dans la vue 3D, à l'endroit voulu. Elle se pose sur la surface visée.
3. Relâchez : un nouvel acteur apparaît dans l'Outliner, et ses propriétés s'affichent dans *Details*.
Le bouton d'ajout rapide de la barre d'outils principale propose les mêmes formes dans un menu. Vous pouvez aussi glisser un asset du Content Browser dans la vue : `SM_HalfDome` devient un acteur du niveau.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_place_shapes_drag_unreal.jpg"
caption: "Figure 1.42 : Un Cube glissé depuis la catégorie Shapes du panneau Place Actors vers la vue 3D."
title: "Glisser pour placer"
---
Pendant le glisser, un aperçu de la forme suit le curseur et se pose sur la surface survolée : le sol, ou un autre objet. Au relâchement, la forme est sélectionnée, prête à être réglée.
```

> [!NOTE]
> Les formes du moteur mesurent 1 m de côté ou de diamètre, avec leur pivot en leur centre. Leur échelle se lit donc en mètres : une échelle de `0.6` donne 600 mm, une échelle de `0.04` donne 40 mm. C'est pratique pour un gabarit.

### Sélectionner et nommer
Un clic dans la vue ou dans l'Outliner sélectionne un acteur. `Ctrl` + clic ajoute ou retire un acteur de la sélection. `Échap` vide la sélection.

Nommez chaque acteur dès sa création : dans l'Outliner, sélectionnez-le et appuyez sur `F2`, ou double-cliquez lentement sur son nom. Un niveau où tout s'appelle `Cube`, `Cube2` et `Cube3` devient vite illisible.

### Les trois outils de transformation
Trois outils déplacent, tournent et mettent à l'échelle l'acteur sélectionné. Chacun a son raccourci et son gizmo dans la vue :
- `W` : déplacer (*Translate*), avec des flèches ;
- `E` : tourner (*Rotate*), avec des arcs ;
- `R` : mettre à l'échelle (*Scale*), avec des cubes au bout des axes.
La barre d'espace passe d'un outil au suivant. Les couleurs des axes sont constantes : X en rouge, Y en vert, Z en bleu. Dans Unreal Engine, **Z est l'axe vertical**. Glissez un axe pour agir dans sa seule direction, ou le carré entre deux axes pour agir dans leur plan.

![Figure 1.43 : Les trois gizmos sur le même cube : déplacement à gauche, rotation au centre, échelle à droite. X en rouge, Y en vert, Z en bleu.](assets/images/placeholder_gizmos_translate_rotate_scale_unreal.jpg)

### Saisir une valeur au millimètre
Pour une valeur précise, utilisez la catégorie *Transform* du panneau *Details* :
- *Location* : la position, en centimètres. Tapez l'unité : `420mm`, `1.2m`.
- *Rotation* : les angles en degrés, autour de X, de Y et de Z.
- *Scale* : l'échelle, sans unité. Le cadenas, à droite, garde les proportions quand vous changez une seule valeur.
Une petite flèche apparaît à droite d'une valeur modifiée : un clic la remet à sa valeur par défaut.

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_details_transform_units_unreal.jpg"
caption: "Figure 1.44 : La catégorie Transform du panneau Details : Location en centimètres, Rotation en degrés, Scale avec son cadenas, et la flèche de remise à zéro."
title: "Les champs de transformation"
---
La capture montre un cube réglé à 400 mm de côté, avec une échelle de 0,4, et posé au sol, avec Location Z à 20 cm. Pour changer une valeur à la souris, faites glisser le pointeur sur le champ, bouton gauche maintenu. Pour une valeur exacte, cliquez dans le champ et tapez-la.
```

### Monde ou local
Par défaut, le gizmo suit les axes du monde. Sur un objet tourné, vous pouvez lui faire suivre les axes propres de l'objet : c'est le repère local. Le bouton du repère, dans la barre de la vue 3D, bascule entre *World* et *Local* ; le raccourci est `Ctrl` + la touche située sous `Échap` (`²` sur un clavier AZERTY). Pour avancer une pièce inclinée dans son propre axe, passez en *Local*.

### Aimanter
Trois aimantations sont actives par défaut, dans la barre de la vue 3D. Chacune a son bouton et un menu pour choisir son pas :
- *Grid Snap* : les déplacements avancent par pas, 10 cm par défaut ;
- *Rotation Snap* : les rotations avancent par pas, en degrés ;
- *Scale Snap* : l'échelle avance par pas.
Maintenez `X` pendant un geste pour inverser l'aimantation de l'outil en cours, le temps du geste. Deux autres gestes posent un objet sur un autre :
- `End` (*Snap to Floor*) pose l'acteur sélectionné sur la surface située sous lui ;
- *Surface Snapping* (`Z`) colle l'objet aux surfaces pendant qu'on le glisse.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_snapping_toolbar_unreal.jpg"
caption: "Figure 1.45 : Les aimantations de la barre de la vue 3D, avec le menu des pas de Grid Snap ouvert."
title: "Des pas réguliers"
---
Les boutons allumés indiquent les aimantations actives. Le chiffre affiché à côté de chacun est le pas en cours ; un clic sur ce chiffre ouvre la liste des pas. Les valeurs tapées dans Details ne sont jamais aimantées : la saisie reste exacte.
```

### Déplacer le pivot
Le pivot est le point autour duquel un objet tourne et grandit. Pour les formes du moteur, il est au centre. Pour faire pivoter une porte de train sur ses gonds ou un volet d'aile sur sa charnière, il faut le déplacer :
1. Maintenez `Alt`, puis glissez le centre du gizmo avec le bouton du milieu de la souris : le pivot se déplace, l'objet ne bouge pas.
2. Tournez l'objet : il pivote autour du nouveau point.
3. Pour garder ce pivot, faites un clic droit sur l'objet, puis *Pivot > Set as Pivot Offset*.
Sans cette dernière étape, le pivot revient au centre dès que vous changez de sélection. Ce pivot sert à placer un objet à la main. Pour une animation, comme la tournette de la ConceptCar au chapitre 6, il ne suffit pas : on attache les pièces à un *Empty Actor* placé sur l'axe, comme dans l'atelier.

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_pivot_offset_menu_unreal.jpg"
caption: "Figure 1.46 : Un cylindre couché, son pivot déplacé à une extrémité, et le menu contextuel Pivot avec Set as Pivot Offset."
title: "Un pivot à sa place"
---
Le pivot a été glissé au bout du cylindre : le gizmo s'y affiche désormais. Le sous-menu Pivot permet de garder ce point comme pivot de l'acteur, ou de revenir au pivot d'origine. Pensez à une porte de train sur ses gonds, à un volet d'aile, au couvercle d'un appareil.
```

### Dupliquer
Deux gestes dupliquent l'acteur sélectionné :
- `Ctrl + D` : une copie apparaît au même endroit, déjà sélectionnée ;
- `Alt` en glissant le gizmo : la copie suit la souris, l'original reste en place.
Renommez la copie tout de suite avec `F2`.

### Attacher : la hiérarchie
Un objet réel est un assemblage : un bogie porte ses roues, une aile porte ses volets. Dans Unreal Engine, on attache un acteur enfant à un acteur parent. Quand le parent bouge, tourne ou grandit, l'enfant suit.

Pour attacher, glissez l'enfant sur le parent dans l'Outliner : il s'affiche en retrait sous son parent. Le raccourci `Alt + B` attache les acteurs sélectionnés au dernier sélectionné. Pour détacher, glissez l'enfant hors de son parent, sur une zone vide de l'Outliner.

Le meilleur parent est souvent un acteur sans forme : l'*Empty Actor*, dans la catégorie *Basic* de *Place Actors*. Placé au bon endroit, il sert de racine ou de pivot à tout un ensemble.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_outliner_attach_hierarchy_unreal.jpg"
caption: "Figure 1.47 : Dans l'Outliner, trois caisses attachées à un Empty Actor nommé Pile : elles s'affichent en retrait sous leur parent."
title: "Une racine pour tout un ensemble"
---
La flèche à gauche de Pile replie ou déplie ses enfants. Déplacez Pile : les trois caisses suivent, en gardant leurs positions relatives. Les champs Location des enfants s'expriment alors par rapport à leur parent.
```

> [!IMPORTANT]
> Attachez vos pièces à un *Empty Actor*, à l'échelle 1, plutôt qu'à une forme mise à l'échelle. Un enfant hérite de l'échelle de son parent : attachée à un podium d'échelle 5,2 × 5,2 × 0,1, une voiture tournée se déformerait.

### Masquer et ranger
- `H` masque les acteurs sélectionnés ; `Ctrl + H` (*Show All*) réaffiche tout. L'œil de l'Outliner fait de même, acteur par acteur.
- Les dossiers de l'Outliner rangent les acteurs par thème, sans créer de hiérarchie : clic droit dans l'Outliner pour en créer un, puis glissez-y les acteurs.
- `Ctrl + G` regroupe les acteurs sélectionnés en un groupe. C'est commode pour un déplacement ponctuel, mais l'attache à un *Empty Actor* reste plus claire.

> [!CAUTION]
> La pile de caisses, dans `L_Decouverte`. Placez trois cubes et nommez-les `Caisse_A`, `Caisse_B` et `Caisse_C`. Réglez-les à 400 mm, 300 mm et 200 mm de côté, avec *Scale*. Empilez-les, centrées, en tapant leur *Location* Z avec l'unité : `200mm`, `550mm`, `800mm`. Tournez la plus petite de 45° autour de Z. Attachez les trois caisses à un *Empty Actor* nommé `Pile`, puis déplacez `Pile` de `1m` en X : tout doit suivre. Enregistrez avec `Ctrl + S`.

```quiz
question: "Vous voulez un podium de 5,2 m de diamètre et de 10 cm d'épaisseur, à partir de la forme Cylinder du moteur. Quelle échelle tapez-vous ?"
options:
  - "520, 520, 10"
  - "5.2, 5.2, 0.1"
  - "52, 52, 1"
  - "0.52, 0.52, 0.01"
correctIndices:
  - 3
explanation: "Les formes du moteur mesurent **1 m**. Leur échelle se lit donc en mètres : `5.2, 5.2, 0.1` donne 5,2 m de diamètre et 10 cm d'épaisseur. Une échelle de 520 donnerait un podium de 520 m."
```

```quiz
question: "Vous voulez que la ConceptCar et son podium tournent ensemble, autour du centre du podium. Que faites-vous ?"
options:
  - "Vous les sélectionnez ensemble avant chaque rotation"
  - "Vous les attachez à un même Empty Actor posé au centre, dans l'Outliner"
  - "Vous les rangez dans un dossier de l'Outliner"
  - "Vous activez Rotation Snap"
correctIndices:
  - 1
explanation: "Seule l'**attache** crée une hiérarchie : les enfants suivent leur parent quand il bouge ou pivote. Un **dossier de l'Outliner** range les acteurs, sans aucun effet sur leurs mouvements."
```

## 8. Atelier : la mise en place sur le plateau

> [!NOTE]
> Où l'on en est : vous savez naviguer, ranger, placer et régler des objets, et la ConceptCar est dans votre projet. Vous allez d'abord la poser sur le plateau de votre projet. Puis, pour la présenter, vous préparerez sa mise en place : un podium qui tourne, quelques éléments de décor, des points de vue, dans un niveau à vous, né du plateau. Aucune notion nouvelle : vous réinvestissez toute la journée, sans ajouter ni lumière ni matériau. Le plateau reste éclairé comme il est.

![Figure 1.48 : La mise en place terminée dans le niveau L_MiseEnPlace : la ConceptCar sur son podium, deux panneaux de présentation de part et d'autre, en Game View.](assets/images/placeholder_mise_en_place_plateau_unreal.jpg)

### La hiérarchie de la mise en place
La mise en place s'organise autour d'un pivot, comme une table tournante de salon automobile :
- `Tournette`, un *Empty Actor* posé au sol, sous le centre de la voiture : la racine. Tournez-la, et tout ce qui lui est attaché tourne avec elle.
- Sous elle : `Podium`, un cylindre de 5,2 m de diamètre, et `ConceptCar`.
- Les panneaux de présentation, hors de la hiérarchie : ils ne tournent pas.
Au chapitre 6, vous ferez tourner la ConceptCar sur elle-même de la même façon, pour la séquence de présentation.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_mise_en_place_outliner_unreal.jpg"
caption: "Figure 1.49 : La hiérarchie de la mise en place dans l'Outliner : Tournette porte le podium et la ConceptCar ; les panneaux sont rangés dans un dossier."
title: "Un pivot pour tout l'ensemble"
---
L'Empty Actor Tournette fait tout le travail. Le podium et la voiture lui sont attachés : une seule valeur de rotation les fait tourner ensemble, autour du même centre. La voiture n'est pas attachée au podium : un cylindre mis à l'échelle déformerait tout ce qu'on lui attache.
```

### Les cotes
Toutes les positions se tapent avec leur unité dans *Location*. Les échelles se lisent en mètres, puisque les formes mesurent 1 m :
- `Tournette` : *Empty Actor* ; *Location* : les X et Y de la ConceptCar, et Z à 0. Sur le plateau, la voiture est à l'origine, sans rotation : son avant regarde vers +X et son flanc gauche vers −Y. `Tournette` va donc en 0, 0, 0.
- `Podium` : *Cylinder* ; *Scale* 5.2, 5.2, 0.1 ; *Location* celle de `Tournette`, avec Z à `50mm`. Il mesure 5,2 m de diamètre et 10 cm d'épaisseur : les coins de la voiture, à 2,53 m du centre, restent au-dessus du podium pendant la rotation.
- `ConceptCar` : montée de 10 cm, pour se poser sur le podium. Si sa *Location* Z vaut 0, tapez `100mm`.
- `Panneau_G` et `Panneau_D` : *Cube* ; *Scale* 0.05, 1.2, 2.4. Ce sont des panneaux de 5 cm d'épaisseur, 1,2 m de large et 2,4 m de haut, posés au sol de part et d'autre de la voiture, à environ 3,5 m de son centre, et tournés de 30° vers elle.

### La marche à suivre
1. Ouvrez `L_Plateau`. Depuis le Content Browser, glissez `SM_AutomotiveTP_Car`, dans `ConceptCar/Car`, jusque dans la vue 3D.
2. Dans *Details*, réglez sa *Location* à 0, 0, 0 et sa *Rotation* à 0, 0, 0, puis nommez l'acteur `ConceptCar` avec `F2`. Son avant regarde vers +X, son flanc gauche vers −Y.
3. Enregistrez `L_Plateau` avec `Ctrl + S` : c'est l'état de votre projet pour la suite de la semaine.
4. *Save Current Level As...* dans `TRL01/Maps`, sous le nom `L_MiseEnPlace`. La suite de l'atelier se fait dans ce niveau.
5. Sélectionnez `ConceptCar` et lisez sa *Location* : c'est le centre de la voiture, au sol.
6. Placez un *Empty Actor*, nommez-le `Tournette`, et posez-le à ces X et Y, Z à 0.
7. Placez le podium, à ses cotes, centré sur `Tournette`.
8. Montez la ConceptCar de 10 cm : elle se pose sur le podium.
9. Attachez dans l'Outliner le podium et la ConceptCar à `Tournette`.
10. Réglez la *Rotation* Z de `Tournette` à `45` : la voiture et le podium tournent ensemble, sans que la voiture glisse. Revenez à 0.
11. Enregistrez quatre signets, aux places que le chapitre 5 donnera à ses caméras : `Ctrl + 1` pour la vue héros, depuis la diagonale avant gauche du plateau, à environ 11,5 m de la voiture, l'œil à 55 cm du sol ; `Ctrl + 2` pour le profil, face au flanc gauche, à environ 9,5 m, à hauteur de caisse ; `Ctrl + 3` pour le détail, devant la voiture à gauche, à environ 6,5 m de la roue avant gauche, l'œil à 45 cm du sol ; `Ctrl + 4` pour la vue de dessus, au zénith, à environ 22 m. Un signet n'a pas de focale : la vue de travail ne montre pas exactement le cadre de la future image, et le chapitre 5 posera une vraie caméra à cette place, légèrement inclinée pour la vue héros.
12. Enregistrez avec `Ctrl + S`.

> [!TIP]
> Placez chaque pièce avant de l'attacher : une fois attachée, sa *Location* s'exprime par rapport à son parent, et les cotes de la liste ne s'appliquent plus telles quelles. Si vous devez corriger une pièce déjà attachée, détachez-la, corrigez, puis rattachez-la.

> [!CAUTION]
> Pour aller plus loin, par paliers. ★ Ajoutez les deux panneaux de présentation : posez-les au sol avec `End`, et tournez-les de 30° avec *Rotation Snap*. Rangez-les dans un dossier d'Outliner nommé `MiseEnPlace`, avec `Tournette`. Passez en *Game View* (`G`) et rappelez vos quatre signets : choisissez la vue héros que vous proposeriez à un client. ★★ Ajoutez deux plots devant le podium : *Cylinder*, *Scale* 0.3, 0.3, 0.9, le second par duplication avec `Alt` en glissant le gizmo, posés avec `End`. Puis vérifiez le centre de la tournette : en vue de dessus (`Alt + J`), réglez la *Rotation* Z de `Tournette` à `90` ; la voiture doit rester sur le podium. ★★★ Composez la mise en place d'un objet de votre secteur, avec des formes simples : un siège de train sur son socle tournant, une maquette de nacelle d'avion sur un présentoir, un appareil électroménager entre deux panneaux.

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_mise_en_place_tournette_unreal.jpg"
caption: "Figure 1.50 : La mise en place vue de dessus, après une rotation de 45° de Tournette : la ConceptCar et le podium ont tourné ensemble, autour du même centre."
title: "Une hiérarchie qui travaille pour vous"
---
Une seule valeur a changé : la rotation de Tournette. La voiture et le podium ont suivi, sans être touchés, et les panneaux sont restés en place. C'est ce mouvement que vous animerez au chapitre 6.
```

### Le corrigé et la reprise
Le corrigé de l'atelier est la liste des cotes ci-dessus et la figure de la mise en place. L'atelier ne dépend d'aucun fichier : si vous avez perdu votre travail, repartez de `L_Plateau`.

> [!NOTE]
> Demain, vous repartez de votre projet du jour. S'il est perdu, réinstallez le projet de départ (`TRL01_ch1_projet.zip`, section 1), puis refaites les gestes du jour : la navigation en AZERTY (section 4), le plugin *USD Importer* et les unités (section 5), l'arborescence et la migration de la ConceptCar et du cyclo depuis `TRL01_PhotoStudio` (section 6), et la ConceptCar posée dans `L_Plateau` (début de l'atelier).

```quiz
question: "Dans votre mise en place, vous réglez la Rotation Z de Tournette à 90. Qu'est-ce qui tourne ?"
options:
  - "Seulement Tournette, qui n'a pas de forme visible"
  - "La ConceptCar et le podium, ensemble, autour du centre"
  - "La ConceptCar seule, autour de son propre pivot"
  - "Tout le plateau, mur et panneaux compris"
correctIndices:
  - 1
explanation: "Les enfants suivent leur parent. Le **podium** et la **ConceptCar** sont attachés à `Tournette` : ils tournent ensemble, autour de son centre. Le mur, le sol et les panneaux ne lui sont pas attachés : ils ne bougent pas."
```
