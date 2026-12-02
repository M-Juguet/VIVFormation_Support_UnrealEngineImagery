## 1. Canaux PBR, master material et Material Instances

> [!NOTE]
> Ce chapitre se passe sur le plateau, dans le niveau `L_Plateau`, avec la ConceptCar. Il réutilise sans les redire le Content Browser, l'arborescence `TRL01/` et la nomenclature, *Place Actors*, l'Outliner et sa recherche, Details et la navigation au clavier (chapitre 1). En fin de journée, une mise en situation applique vos matériaux à la Yaris, importée au chapitre 2. Les captures et les libellés correspondent à Unreal Engine 5.8, avec l'interface en anglais.

### Où l'on en est
Depuis le premier jour, la ConceptCar attend sur le plateau, sous un ciel de jour, dans les matériaux d'Epic. Aujourd'hui, vous l'habillez de vos propres matériaux : une peinture vernie et métallisée, des jantes en aluminium brossé, des pneus et des plastiques noirs grainés, une vitre fumée, une signature sur les flancs et un peu de poussière. Demain, au chapitre 4, vous la mettrez en lumière, sur le plateau, dans un studio photo et au bord d'un parc.

Toute la journée repose sur un seul matériau de base, le **master material** `M_Master`. Vous le créez avec trois réglages, puis vous l'enrichissez de section en section. Chaque finition de la voiture en est une déclinaison, une **Material Instance**.

En fin de journée, pendant 1 h 30, une **mise en situation** vous fait appliquer cette bibliothèque à un modèle de production complet : la Yaris, avec une vingtaine d'emplacements de matériaux. C'est le travail réel ; rien de ce que vous y ferez n'est nécessaire pour la suite de la semaine.

À la fin de la journée, vous savez :
- lire un matériau par ses canaux PBR et choisir des valeurs plausibles ;
- construire un master material, en exposer les réglages et le décliner en instances ;
- poser un matériau sur un emplacement d'une pièce, sans toucher à l'asset ;
- importer des textures et poser une finition en projection triplanaire, sans dépliage ;
- poser un décal et doser l'usure ;
- régler un vernis et un verre ;
- situer Substrate, le nouveau moteur de matériaux d'Unreal Engine ;
- en mise en situation : habiller un modèle complet, et utiliser les UV préparés en amont pour la seule pièce qui en a besoin, le pneu.

![Figure 3.1 : Le but du chapitre : la ConceptCar habillée sur le plateau, sous le ciel de jour, en trois quarts avant. Peinture rouge cerise vernie, jantes en aluminium brossé, pneus grainés, signature sur le flanc, un peu de poussière en bas de caisse.](assets/images/placeholder_ch3_conceptcar_habillee_unreal.jpg)

> [!NOTE]
> **Substrate, en une phrase.** Votre projet utilise Substrate, le nouveau moteur de matériaux d'Unreal Engine, activé dans le projet de base comme dans le modèle *Automotive Product Design & Manufacturing* dont il est né. Vous travaillerez pourtant avec les réglages classiques : Unreal Engine 5.8 les traduit lui-même en Substrate. La section 5 montre ce qu'il change.

```resource
title: "Les outils du jour"
description: "Les fonctions de projection fournies, les masters de secours et la grille PBR de démonstration. Copiez le dossier TRL01 de l'archive dans le dossier Content de votre projet, éditeur fermé : il n'ajoute que des fichiers nouveaux."
fileName: "TRL01_ch3_outils.zip (taille à venir)"
downloadUrl: "https://github.com/M-Juguet/VIVFormation_Support_UnrealEngineImagery/releases/download/exercices/TRL01_ch3_outils.zip"
```

```resource
title: "Paquet de secours : le projet à la fin du chapitre 2"
description: "Le dossier TRL01 attendu en fin de chapitre 2, sans la Yaris : le plateau, les échantillons du NIST et leurs niveaux. La ConceptCar n'y est pas : c'est un contenu d'Epic, qui se copie depuis votre projet TRL01_PhotoStudio. À utiliser seulement si votre propre travail manque, d'après la recette Repartir du paquet de secours."
fileName: "TRL01_ch3_secours.zip (taille à venir)"
downloadUrl: "https://github.com/M-Juguet/VIVFormation_Support_UnrealEngineImagery/releases/download/exercices/TRL01_ch3_secours.zip"
```

### Recette · Repartir du paquet de secours
Seulement si votre projet est abîmé ou incomplet :
- **1.** Téléchargez `TRL01_ch3_secours.zip` (ressource ci-dessus).
- **2.** Fermez Unreal Engine, puis décompressez l'archive.
- **3.** Copiez le dossier `TRL01` extrait dans le dossier `Content` de votre projet. Windows propose de fusionner les dossiers et de remplacer les fichiers : acceptez.
- **4.** Si le dossier `Content\ConceptCar` manque, copiez-le depuis votre projet `TRL01_PhotoStudio`, comme dans la consigne de préparation.
- **5.** Suivez ensuite toute la recette « Installer les outils du jour ».
Contrôle : `L_Plateau` s'ouvre, avec la ConceptCar à sa place.

### Recette · Installer les outils du jour
Les outils du jour sont des assets Unreal Engine : ils se copient dans le projet, éditeur fermé.
- **1.** Téléchargez les outils du jour (ressource ci-dessus) et les textures du jour (ressource du début de la section 2) dans `C:\TRL01\Exercices\ch3\`. Fermez Unreal Engine, puis décompressez `TRL01_ch3_outils.zip`.
- **2.** Copiez son dossier `TRL01` dans le dossier `Content` de votre projet `TRL01_Imagerie`. Windows propose de fusionner les dossiers : acceptez. Aucun de vos fichiers n'est remplacé.
- **3.** Décompressez `TRL01_ch3_textures.zip` dans `C:\TRL01\Exercices\ch3\textures\`.
- **4.** Ouvrez le projet, puis le niveau `L_Plateau`.
- **5.** Dans la vue 3D, ouvrez le menu du mode d'affichage (*Lit*), puis *Exposure* : vérifiez que *Game Settings* est coché.
Contrôle : la ConceptCar est à sa place sur le plateau, et le dossier `Materials/Functions/` apparaît dans le Content Browser.

> [!WARNING]
> Le projet était ouvert pendant la copie : fermez-le, recopiez, puis rouvrez-le. Un dossier `TRL01 (2)` est apparu : la copie n'a pas fusionné les dossiers ; supprimez la copie et recommencez. La ConceptCar manque : le dossier `ConceptCar` n'a pas été copié avant le premier jour ; éditeur fermé, copiez `TRL01_PhotoStudio\Content\ConceptCar\` dans `TRL01_Imagerie\Content\`, puis rouvrez.

### La ConceptCar et ses cinq emplacements
La ConceptCar est un seul maillage, `SM_AutomotiveTP_Car`, avec cinq **emplacements de matériaux** : cinq zones de la surface qui reçoivent chacune leur matériau. Ils portent des noms anglais, donnés par Epic :
- `CarPaint`, la peinture de la carrosserie ;
- `Plastic_Black_FullGloss`, les vitrages, traités en noir brillant ;
- `Plastic_Black_Matte`, les plastiques noirs mats ;
- `Metal`, les pièces en métal, dont les jantes ;
- `TireRubber`, le caoutchouc des pneus.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_conceptcar_materiaux_epic_unreal.jpg"
caption: "Figure 3.2 : Details de l'acteur ConceptCar : la rubrique Materials et ses cinq éléments, CarPaint, Plastic_Black_FullGloss, Plastic_Black_Matte, Metal et TireRubber, avec les matériaux d'Epic."
title: "Les matériaux d'Epic"
---
Sélectionnez `ConceptCar` dans l'Outliner : la rubrique *Materials* de Details liste un élément par emplacement, avec le matériau qu'Epic y a mis.

Ces matériaux d'origine restent dans le projet, intacts. Ils vous serviront de **référence** : à chaque étape, vous comparerez votre matériau au leur.
```

> [!WARNING]
> Ne modifiez jamais un asset de la ConceptCar : ni ses matériaux, ni son maillage. C'est un contenu d'Epic, que tous les chapitres utilisent tel quel. Vous posez vos matériaux sur l'acteur, dans Details ; l'asset ne change pas.

### Une instance d'Epic
Epic travaille exactement comme vous allez le faire. La peinture d'origine de la ConceptCar, `MI_CarPaint`, est une instance d'un matériau de base, `M_CarPaint`. Elle n'en garde que quelques réglages : la couleur de la peinture, l'intensité et la répétition de ses paillettes.

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_mi_carpaint_epic_unreal.jpg"
caption: "Figure 3.3 : L'éditeur de MI_CarPaint, ouvert pour lecture : le parent M_CarPaint en tête de Details, puis PaintColor, FlakeIntensity et FlakeTiling."
title: "Lire sans modifier"
---
Un double-clic sur `MI_CarPaint`, dans `ConceptCar/Car/Assets/`, ouvre l'instance. Lisez, puis fermez sans rien toucher.

Ce soir, votre propre peinture sera construite de la même façon.
```

### Le PBR en une phrase
Un matériau **PBR** (*Physically Based Rendering*, rendu fondé sur la physique) décrit la surface, et seulement elle : sa couleur, sa nature métallique, sa rugosité, son relief fin. La lumière fait le reste. Un matériau bien réglé paraît donc juste sous toutes les lumières : sur le plateau aujourd'hui, comme dans un studio ou dans la rue demain.

### Les canaux
Les réglages d'un matériau PBR s'appellent des **canaux**. Quatre suffisent pour presque tout :
- **Base Color** : la couleur de la surface sous une lumière blanche, son albédo. Jamais de noir pur ni de blanc pur : aucun matériau réel ne les atteint.
- **Metallic** : 0 pour un plastique, une peinture, un caoutchouc ou un verre ; 1 pour un métal. Une valeur intermédiaire ne correspond presque à aucun matériau réel. Un métal n'a pas de couleur propre : sa *Base Color* donne la couleur de ses reflets.
- **Roughness** : la rugosité, de 0, le miroir, à 1, le mat. C'est le canal qui distingue un chrome d'un aluminium brossé.
- **Normal** : le relief fin, sans géométrie : un grain, des stries, une armure. Il arrive avec les textures, à la section 2.
Deux canaux se laissent à leur valeur par défaut : *Specular*, à 0,5, et *Ambient Occlusion*, qui reviendra avec le pneu de la Yaris.

![Figure 3.4 : La grille PBR posée à côté du flanc gauche de la ConceptCar, sur le plateau, sous le ciel de jour. Rangée arrière : Metallic 1 ; rangée avant : Metallic 0. De gauche à droite : Roughness 0 ; 0,1 ; 0,25 ; 0,5 ; 0,75 ; 1.](assets/images/placeholder_grille_pbr_unreal.jpg)

### Des valeurs de départ
Unreal Engine travaille en valeurs linéaires : une teinte sombre s'écrit avec un chiffre très bas. Ces valeurs sont indicatives ; composez votre propre gamme.
- **Chrome :** *Base Color* 0,9 ; *Metallic* 1 ; *Roughness* de 0,02 à 0,05.
- **Aluminium brossé ou usiné :** *Base Color* de 0,8 à 0,9 ; *Metallic* 1 ; *Roughness* de 0,3 à 0,4.
- **Fonte d'un disque de frein :** *Base Color* de 0,3 à 0,4 ; *Metallic* 1 ; *Roughness* 0,5.
- **Plastique noir grainé :** *Base Color* de 0,03 à 0,05 ; *Metallic* 0 ; *Roughness* de 0,5 à 0,7.
- **Caoutchouc :** *Base Color* de 0,02 à 0,04 ; *Metallic* 0 ; *Roughness* de 0,8 à 0,95.
- **Verre fumé, vu comme une surface opaque :** *Base Color* 0,02 ; *Metallic* 0 ; *Roughness* 0,02.
Les peintures vernies et les verres transparents viennent à la section 4.

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_buffer_visualization_menu_unreal.jpg"
caption: "Figure 3.5 : Option : le menu View Mode de la vue 3D, Buffer Visualization, et l'image de la rugosité de la scène."
title: "Option : voir un canal"
---
Le menu *View Mode* de la vue 3D, réglé d'habitude sur *Lit*, propose *Buffer Visualization* : la vue affiche un seul canal de toute la scène, par exemple *Roughness*.

C'est un outil de contrôle. Revenez en *Lit* pour juger un matériau.
```

### Recette · Lire les canaux
- **1.** Dans `ConceptCar/Car/Assets/`, ouvrez `M_Metal` : trois réglages, sur *Base Color*, *Metallic* et *Roughness*. Fermez sans rien modifier.
- **2.** Depuis `Materials/Demo/`, glissez `BP_Grille_PBR` dans la vue, à côté du flanc gauche de la voiture. Dans Details, réglez sa *Location* à 0 ; −400 ; 0 : la grille est à 4 m de l'axe de la voiture, parallèle à elle.
- **3.** Tournez autour de la grille : les reflets du ciel se resserrent sur les sphères de gauche et s'étalent sur celles de droite.
- **4.** Repérez la sphère la plus proche du métal de la ConceptCar, puis celle de son pneu.
- **5.** Sélectionnez la grille et supprimez-la (`Suppr`) : le plateau doit rester propre, il sert toute la semaine.
Contrôle : vous savez dire, pour le métal et pour le pneu de la ConceptCar, s'il s'agit d'un métal et si la surface est polie ou mate.

### Créer un matériau
Un matériau est un asset du Content Browser. Il se crée par un clic droit dans un dossier, menu *Material*.

Le premier matériau de la journée s'appelle `M_Master` et se range dans `Materials/Master/`. Le préfixe `M_` désigne un matériau, comme vous l'avez vu au chapitre 1.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_content_browser_new_material_unreal.jpg"
caption: "Figure 3.6 : Le clic droit dans le dossier Materials/Master du Content Browser : Material, en tête de la création d'assets."
title: "Le menu Material"
---
Ouvrez `Materials/Master/`, faites un clic droit dans la zone vide, puis *Material*. Nommez aussitôt le nouvel asset `M_Master`.

Un double-clic ouvre le Material Editor.
```

### Le Material Editor
Le Material Editor décrit un matériau sous forme de **graphe** : des nœuds reliés entre eux, qui calculent les canaux. Ses zones :
- la barre d'outils, avec *Save* et *Apply* ;
- la vue d'aperçu, en haut à gauche : une sphère qui montre le matériau ;
- Details, en bas à gauche : les réglages du matériau, ou du nœud sélectionné ;
- le graphe, au centre ;
- la *Palette*, à droite : la liste des nœuds.
Dans Details, trois réglages fixent la nature du matériau : *Material Domain* (*Surface*), *Blend Mode* (*Opaque*) et *Shading Model* (*Default Lit*). Vous les laissez ainsi jusqu'à la section 3.

![Figure 3.7 : Le Material Editor : la barre d'outils avec Save et Apply, la vue d'aperçu en haut à gauche, Details en bas à gauche, le graphe au centre et la Palette à droite.](assets/images/placeholder_material_editor_overview_unreal.jpg)

### Le nœud de sortie
Le grand nœud du graphe est le **nœud de sortie** : ce qui arrive sur ses entrées est ce que la pièce affiche. Vous y retrouvez les canaux : *Base Color*, *Metallic*, *Specular*, *Roughness*, *Normal*, *Ambient Occlusion*, et d'autres. Certaines entrées sont grisées : elles dépendent du *Shading Model* et du *Blend Mode*.

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_main_material_node_unreal.jpg"
caption: "Figure 3.8 : Le nœud de sortie d'un nouveau matériau : Base Color, Metallic, Specular, Roughness et les autres entrées classiques, certaines grisées, puis Front Material."
title: "Les entrées du nœud de sortie"
---
Une entrée porte un nom qui ne figure pas dans les tutoriels plus anciens : *Front Material*. Elle sert à Substrate.

Laissez-la vide jusqu'à la section 5 : tant qu'elle est libre, le matériau garde ses entrées classiques.
```

### Ajouter un nœud et le relier
Un nœud se crée de deux façons :
- un clic droit dans le graphe ouvre la recherche : tapez le nom du nœud ;
- une touche maintenue, puis un clic gauche, crée un nœud courant à l'endroit du clic.
Pour relier deux nœuds, glissez d'une sortie, à droite d'un nœud, vers une entrée, à gauche d'un autre. `Alt + clic` sur un lien le coupe.

![Figure 3.9 : Trois constantes reliées au nœud de sortie : un Constant3Vector sur Base Color, une Constant sur Metallic, une autre sur Roughness. L'aperçu montre une peinture unie.](assets/images/placeholder_constant_nodes_unreal.jpg)

> [!TIP]
> Les touches à maintenir, puis clic gauche dans le graphe : `1` une *Constant* (un nombre), `3` un *Constant3Vector* (une couleur), `S` un *Scalar Parameter*, `V` un *Vector Parameter*, `T` un *Texture Sample*, `M` un *Multiply*, `L` un *Lerp*, `O` un *OneMinus*, `U` un *TexCoord*. Sur un clavier AZERTY, les chiffres sont les touches de la rangée du haut, sans Maj : la touche `&` pour 1, la touche `"` pour 3.

### Compiler : Apply
Unreal Engine transforme le graphe en un programme pour la carte graphique, un **shader**. Le bouton *Apply* lance cette compilation et met à jour le matériau dans la scène. *Save* l'enregistre.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_apply_compile_shaders_unreal.jpg"
caption: "Figure 3.10 : Le bouton Apply de la barre d'outils, et la notification de compilation des shaders, en bas à droite de l'éditeur."
title: "Apply et la compilation"
---
Pendant la compilation, une notification compte les shaders restants, en bas à droite. La première compilation d'un matériau peut prendre une minute ou plus.

C'est l'une des raisons d'être des instances : elles se règlent sans recompiler.
```

### Poser un matériau sur un emplacement
Sélectionnez `ConceptCar`. Dans Details, la rubrique *Materials* liste un élément par emplacement, avec son nom. Choisissez un matériau dans la liste d'un élément : la zone correspondante de la voiture le prend aussitôt.

À droite de l'élément, une flèche de retour remet le matériau d'origine, celui d'Epic. C'est votre outil de comparaison : un clic pour voir la référence, un choix dans la liste pour revenir au vôtre.

### Recette · Le premier matériau
Sur votre poste, dans le Content Browser :
- **1.** Dans `Materials/Master/`, créez un matériau et nommez-le `M_Master`. Ouvrez-le.
- **2.** `3` + clic : un *Constant3Vector*. Reliez sa sortie à *Base Color*, puis double-cliquez dessus et choisissez une teinte de carrosserie.
- **3.** `1` + clic, deux fois : deux *Constant*. Reliez la première à *Metallic*, à 0 ; la seconde à *Roughness*, à 0,4.
- **4.** *Apply*, puis *Save*.
- **5.** Sélectionnez `ConceptCar`. Dans Details, rubrique *Materials*, trouvez l'élément `CarPaint` et choisissez `M_Master`.
- **6.** Cliquez sur la flèche de retour de l'élément : la peinture d'origine d'Epic revient. Choisissez de nouveau `M_Master`.
Contrôle : la carrosserie prend une peinture unie.

> [!WARNING]
> Le lien refuse de se faire : on relie une sortie à une entrée, jamais deux entrées. Rien ne change dans la vue : *Apply* a été oublié. La touche `1` ne crée rien : en AZERTY, c'est la touche `&`, sans Maj. Un nœud perdu hors de l'écran : la touche `Origine` recadre le graphe sur tous les nœuds.

### Des paramètres
Une constante est figée dans le matériau. Pour la régler dans une instance, il faut la transformer en **paramètre** : un réglage nommé, que les instances peuvent changer.

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_convert_to_parameter_menu_unreal.jpg"
caption: "Figure 3.11 : Le clic droit sur une constante : Convert to Parameter."
title: "Convert to Parameter"
---
Un clic droit sur une constante, puis *Convert to Parameter* : la constante devient un paramètre, avec sa valeur.

Nommez-le aussitôt. Les touches `S` et `V` + clic créent directement un paramètre nombre ou couleur.
```

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_parameter_details_unreal.jpg"
caption: "Figure 3.12 : Details d'un Scalar Parameter : Parameter Name, Group, Default Value, Slider Min et Slider Max."
title: "Nom, groupe et valeurs"
---
Dans Details, *Parameter Name* donne le nom, *Group* range le paramètre dans un groupe, *Default Value* fixe sa valeur. *Slider Min* et *Slider Max* bornent le curseur des instances.

Choisissez des noms sans accent, comme `Rugosite`. Un chiffre en tête du groupe, comme `1 Couleur`, fixe l'ordre d'affichage.
```

### Recette · Des paramètres
Dans `M_Master` :
- **1.** Clic droit sur le *Constant3Vector* > *Convert to Parameter*. Nommez-le `Teinte`, groupe `1 Couleur`.
- **2.** Faites de même avec les deux *Constant* : `Metallique` et `Rugosite`, groupe `2 Surface`, *Slider Min* 0 et *Slider Max* 1.
- **3.** *Apply*, puis *Save*.
Contrôle : la carrosserie n'a pas changé, mais les trois nœuds portent un nom. C'est voulu : le paramètre sert aux instances.

### Les Material Instances
Une **Material Instance** est une déclinaison d'un matériau : elle en reprend tout le graphe et ne change que les valeurs de ses paramètres. Le matériau d'origine devient son **parent**.

Changer une valeur dans une instance ne recompile rien : le changement est immédiat. Un master et des dizaines d'instances, c'est la manière normale de travailler dans Unreal Engine, et c'est celle d'Epic pour la ConceptCar. Pour vous, ce sera une instance par emplacement de matériau.

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_create_material_instance_menu_unreal.jpg"
caption: "Figure 3.13 : Le clic droit sur M_Master dans le Content Browser : Create Material Instance."
title: "Create Material Instance"
---
Un clic droit sur `M_Master`, puis *Create Material Instance*. L'instance apparaît à côté : renommez-la avec le préfixe `MI_`, puis rangez-la dans `Materials/Instances/`.

Pour en faire une autre, plus vite : clic droit sur une instance, *Duplicate*, puis changez ses valeurs.
```

![Figure 3.14 : L'éditeur de MI_Peinture : les groupes 1 Couleur et 2 Surface, les cases cochées des paramètres surchargés, et le parent M_Master en tête de Details.](assets/images/placeholder_material_instance_editor_unreal.jpg)

### Surcharger un paramètre
L'éditeur d'instance montre les paramètres du parent, rangés par groupes. Cocher la case d'un paramètre le **surcharge** : l'instance garde sa propre valeur. Une case décochée suit la valeur du parent.

### Recette · La première instance
- **1.** Clic droit sur `M_Master` > *Create Material Instance*. Renommez l'instance `MI_Peinture` et rangez-la dans `Materials/Instances/`.
- **2.** Ouvrez-la. Cochez `Teinte`, `Metallique` et `Rugosite`, puis réglez : le rouge cerise (0,45 ; 0,02 ; 0,03), 0, 0,4.
- **3.** Posez `MI_Peinture` sur l'élément `CarPaint` de `ConceptCar`, à la place de `M_Master`.
Contrôle : la teinte change dès que vous bougez un curseur, sans compilation.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_details_materials_conceptcar_unreal.jpg"
caption: "Figure 3.15 : Details de ConceptCar : MI_Peinture sur l'élément CarPaint, et la flèche de retour au matériau d'Epic, à droite de l'élément."
title: "Comparer avec la référence"
---
La flèche de retour remet `MI_CarPaint`, la peinture d'Epic. Comparez, puis choisissez de nouveau `MI_Peinture`.

Faites ce va-et-vient à chaque étape de la journée : c'est ainsi qu'on juge un matériau.
```

### Consignes · Les cinq emplacements
À vous, d'après les valeurs de départ :
- `MI_Alu_Brosse` sur `Metal` : *Teinte* 0,85, *Metallique* 1, *Rugosite* 0,35. Un aluminium encore lisse : ses stries arrivent à la section 2 ;
- `MI_Caoutchouc` sur `TireRubber` : *Teinte* 0,03, *Metallique* 0, *Rugosite* 0,9 ;
- `MI_Plastique_Noir` sur `Plastic_Black_Matte` : *Teinte* 0,03, *Metallique* 0, *Rugosite* 0,6. Son grain arrive à la section 2 ;
- `MI_Verre_Fume` sur `Plastic_Black_FullGloss`, les vitrages : *Teinte* 0,02, *Metallique* 0, *Rugosite* 0,02. Un verre fumé vu comme une surface opaque et brillante, comme celui d'Epic. La section 4 explique pourquoi il reste opaque.
Pour chaque emplacement, comparez avec le matériau d'Epic par la flèche de retour, puis remettez votre instance. Contrôle : cinq instances dans `Materials/Instances/` ; les cinq éléments de `ConceptCar` portent vos instances, aucun ne garde `M_Master` ni un matériau d'Epic. Enregistrez tout.

> [!WARNING]
> Une valeur changée ne fait rien : la case du paramètre n'est pas cochée. L'instance a été créée dans `Master/` : déplacez-la, puis *Update Redirector References* sur le dossier. La mauvaise zone a changé : vérifiez le nom de l'élément. *Save All* propose d'enregistrer un asset du dossier `ConceptCar` : un matériau d'Epic a été modifié par erreur ; décochez-le et ne l'enregistrez pas. Ne posez jamais un matériau dans le Static Mesh Editor de la ConceptCar : ce serait modifier l'asset d'Epic.

> [!NOTE]
> **Ailleurs.** Un constructeur ferroviaire décline une livrée en dizaines de teintes ; un fabricant d'électroménager, une gamme de coloris ; un aménageur de cabines d'avion, une gamme de revêtements. Un master et ses instances font exactement cela : un seul graphe, une instance par teinte.

```quiz
question: "Le métal de la ConceptCar ressemble à du plastique gris. Quel réglage corriger ?"
options:
  - "Roughness à 0"
  - "Metallic à 1"
  - "Une Base Color plus claire"
  - "Specular à 1"
correctIndices:
  - 1
explanation: "Metallic dit si la surface est un métal. À 0, la pièce se comporte comme un plastique, quelle que soit sa couleur. Un métal se règle à 1, et sa Base Color donne la couleur de ses reflets."
```

```quiz
question: "Pourquoi une Material Instance se modifie-t-elle instantanément ?"
options:
  - "Elle utilise un moteur de rendu plus simple"
  - "Elle n'est pas enregistrée"
  - "Elle change seulement les valeurs des paramètres : le shader du parent est déjà compilé"
  - "Elle désactive Lumen pendant le réglage"
correctIndices:
  - 2
explanation: "L'instance reprend le graphe compilé de son parent et ne change que des valeurs. Seule une modification du graphe, dans le matériau parent, demande une compilation."
```

```quiz
question: "Que faut-il faire pour qu'un réglage du matériau soit modifiable dans ses instances ?"
options:
  - "Le ranger dans un groupe"
  - "Le régler à 0"
  - "Le convertir en paramètre"
  - "Cliquer sur Apply"
correctIndices:
  - 2
explanation: "Seuls les paramètres apparaissent dans les instances. Convert to Parameter transforme une constante en paramètre nommé ; le groupe ne sert qu'à ranger l'affichage."
```

> [!CAUTION]
> **Défi fil rouge.** Réglez chaque instance en tournant autour de la voiture, jusqu'à ce qu'elle soit au moins aussi crédible que le matériau d'Epic qu'elle remplace. ★ : `MI_Chrome` (*Teinte* 0,9, *Metallique* 1, *Rugosite* 0,03), essayée sur `Metal`, puis retirée : elle servira à la Yaris. ★★ : ouvrez `M_CarPaint` d'Epic, pour lecture seulement, et retrouvez la texture des paillettes et le réglage de sa répétition ; fermez sans enregistrer. Les défis servent aussi d'exercices complémentaires.

## 2. Finitions en projection triplanaire

> [!NOTE]
> Cette section part de `M_Master` et de ses instances (section 1). Elle utilise l'import par glisser-déposer et la pièce CTC-02 du NIST (chapitre 2), les formes de *Place Actors* et la manipulation (chapitre 1). Elle apporte les textures et leurs réglages, la projection triplanaire et une lecture guidée de ses fonctions.

### Pourquoi pas de dépliage
Pour poser une image sur une pièce, un logiciel doit savoir quel point de l'image va sur quel point de la surface. Le **dépliage UV** répond à cette question : il étale la surface à plat, comme un patron. C'est un travail long, fait dans le logiciel de modélisation.

La ConceptCar a des UV, mais on n'en connaît pas la qualité ; ceux d'une pièce issue de la CAO sont inutilisables. On ne compte donc pas sur eux. Pour une finition uniforme (un grain, des stries de brossage, un caoutchouc), on n'en a pas besoin : on **projette** la texture en 3D, depuis les trois axes. C'est la **projection triplanaire**, l'approche principale de ce chapitre.

### Un lot de textures PBR
Une finition réaliste s'appuie sur un **lot de textures** : plusieurs images du même échantillon de matière, une par canal.
- La **couleur** (`_BC`, *Base Color*) : une image en couleurs.
- La **rugosité** (`_R`) : une image en niveaux de gris.
- Les **normales** (`_N`) : une image bleu violet, qui code le relief fin.
- Parfois une image **ORM**, qui regroupe trois canaux en un : vous la verrez avec le pneu de la Yaris.
Chaque lot correspond à une taille réelle d'échantillon, par exemple 10 cm de caoutchouc. Elle guide le réglage de la projection.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_polyhaven_normal_dx_unreal.jpg"
caption: "Figure 3.16 : La page d'un lot de textures sur Poly Haven : la licence CC0, puis les cartes proposées, dont Normal (DX) et Normal (GL)."
title: "Où trouver des lots"
---
Poly Haven et ambientCG publient des lots en licence **CC0** : libres de droits, sans obligation de citer l'auteur, même pour un usage commercial. Fab, la boutique d'Epic, servira au chapitre 4 pour le décor ; aujourd'hui, vos textures viennent du paquet du jour.

Les normales existent en deux conventions. Unreal Engine lit la convention **DirectX** : prenez la carte *Normal (DX)*, notée `nor_dx` ou *NormalDX*.
```

```resource
title: "Les textures du jour"
description: "Trois dossiers d'images à importer : triplanaires (les finitions de la ConceptCar et de la Yaris, et le damier d'essai), decals (la signature des flancs et le numéro des plaques, fictifs) et pneu_uv (le marquage du flanc et la bande de roulement du pneu de la Yaris, pour la mise en situation). Les fichiers portent déjà leur nom d'asset. Décompressez l'archive dans le dossier TRL01 > Exercices > ch3 > textures du disque C."
fileName: "TRL01_ch3_textures.zip (taille à venir)"
downloadUrl: "https://github.com/M-Juguet/VIVFormation_Support_UnrealEngineImagery/releases/download/exercices/TRL01_ch3_textures.zip"
```

### Importer des textures
Une image devient une **texture** en entrant dans le projet. Glissez les fichiers, ou un dossier entier, depuis l'Explorateur de Windows dans le dossier `Textures/` du Content Browser. La fenêtre d'import s'ouvre, comme au chapitre 2 : *Import*.

Les fichiers du lot portent déjà leur nom d'asset, selon la nomenclature : le préfixe `T_`, le nom de la matière, puis le suffixe du canal, par exemple `T_Brosse_R`.

![Figure 3.17 : Le dossier triplanaires glissé dans Textures, et la fenêtre d'import qui s'ouvre.](assets/images/placeholder_texture_import_dialog_unreal.jpg)

### Les réglages d'une texture
Un double-clic sur une texture ouvre l'éditeur de texture. Deux réglages comptent :
- **sRGB** : coché pour une image de couleur ; décoché pour une image de données, comme une rugosité, un masque ou une ORM. Une donnée n'est pas une couleur : elle doit être lue telle quelle.
- **Compression Settings** : *Default (BC1 or BC3 with A)* pour une couleur, *Masks (no sRGB)* pour une rugosité ou un masque, *Normalmap (BC5)* pour des normales.
Unreal Engine reconnaît en général seul une carte de normales et la règle en *Normalmap*. Vérifiez-le toujours. Plus bas, *Texture Group* range la texture dans une famille de réglages, comme *World* ou *WorldNormalMap* : laissez-le tel quel aujourd'hui.

![Figure 3.18 : L'éditeur de texture de T_Brosse_R : la case sRGB décochée, le menu Compression Settings ouvert, et Texture Group plus bas.](assets/images/placeholder_texture_editor_srgb_compression_unreal.jpg)

### Recette · Importer les textures des finitions
- **1.** Glissez le dossier `triplanaires\` dans `Textures/`, puis validez l'import.
- **2.** Ouvrez chaque texture `_R` et `_Mask` : décochez *sRGB* et choisissez *Masks (no sRGB)* dans *Compression Settings*.
- **3.** Vérifiez que chaque texture `_N` est en *Normalmap (BC5)*.
- **4.** Enregistrez tout.
Contrôle : aucune texture de données n'a *sRGB* coché ; les normales sont en *Normalmap (BC5)*.

> [!WARNING]
> Une rugosité laissée en *sRGB* paraît trop mate. Une carte de normales en *Default* donne un relief faux, parfois inversé. Une texture importée au mauvais endroit : déplacez-la, puis *Update Redirector References* sur le dossier.

### Les UV d'une pièce CAO
Un **Texture Sample**, le nœud qui lit une texture, utilise par défaut les UV de la pièce. Sur une pièce issue de la CAO, ces UV sont générés à l'import, face par face : une texture s'y déforme, se découpe, change de taille d'une face à l'autre.

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_cad_uv_stretch_unreal.jpg"
caption: "Figure 3.19 : Le damier d'essai lu par un Texture Sample sur la pièce CTC-02 du NIST, posée un moment à côté de la voiture : il se déforme et se découpe d'une face à l'autre."
title: "Un damier sur des UV de CAO"
---
Un damier régulier révèle tout de suite des UV inutilisables : des cases étirées, coupées, de tailles différentes.

C'est le cas général des pièces CAO, et des données dont on ne connaît pas les UV : on les habille en projection triplanaire.
```

### La projection triplanaire : WorldAlignedTexture
Unreal Engine fournit une **fonction de matériau** qui projette une texture depuis les trois axes : *WorldAlignedTexture*. Une fonction de matériau est un petit graphe tout prêt, qui s'utilise comme un nœud.
- Son entrée *TextureObject* reçoit la texture, par un nœud *Texture Object*. Ce n'est pas un *Texture Sample* : la fonction lit elle-même la texture trois fois.
- Son entrée *TextureSize* fixe la taille d'une répétition de la texture, en centimètres, l'unité d'Unreal Engine.
- Sa sortie *XYZ Texture* donne le résultat des trois projections.
Chaque face reçoit la projection de l'axe qui lui fait face. Sur une pièce courbe, les trois projections se fondent l'une dans l'autre : l'entrée *ProjectionTransitionContrast* règle la largeur de ce fondu.

![Figure 3.20 : WorldAlignedTexture dans un matériau d'essai : un Texture Object (T_Damier_BC) sur TextureObject, une constante de 50 sur TextureSize, et la sortie XYZ Texture vers Base Color.](assets/images/placeholder_world_aligned_texture_node_unreal.jpg)

![Figure 3.21 : Le damier projeté sur une sphère de Place Actors. À gauche, ProjectionTransitionContrast faible : un fondu large et flou. À droite, contraste fort : des raccords nets.](assets/images/placeholder_triplanar_contrast_comparison_unreal.jpg)

### Recette · Le cube d'essai
- **1.** Placez un cube de *Place Actors* devant la ConceptCar, côté gauche : *Location* 500 ; −300 ; 50. Le cube mesure 100 cm et son pivot est au centre : il pose ainsi sur le sol.
- **2.** Dans `Materials/`, créez un matériau `M_Essai_Triplanaire` et ouvrez-le.
- **3.** Clic droit dans le graphe, recherchez *WorldAlignedTexture* et ajoutez-la. Ajoutez un nœud *Texture Object*, choisissez `T_Damier_BC` dans Details, et reliez-le à *TextureObject*.
- **4.** `1` + clic : une *Constant* de 50, reliée à *TextureSize*. Reliez *XYZ Texture* à *Base Color*. *Apply*, *Save*.
- **5.** Posez le matériau sur le cube. Essayez une taille de 25, puis de 100.
- **6.** Tournez le cube de 30°, puis déplacez-le. Regardez le damier.
Contrôle : le damier reste immobile pendant que le cube tourne et se déplace.

### Le piège : une texture qui glisse
*WorldAlignedTexture* projette la texture depuis les axes de la **scène**. Quand la pièce bouge, la texture reste en place, et la pièce glisse dessous.

Pour une pièce fixe, ce n'est pas grave. Mais la ConceptCar bougera : vendredi, une tournette la fera pivoter. Ses textures doivent la suivre.

![Figure 3.22 : Le cube tourné de 30°. À gauche, en projection sur les axes de la scène : le damier ne tourne pas avec lui. À droite, en projection sur les axes de la pièce : le damier suit le cube.](assets/images/placeholder_world_vs_local_projection_unreal.jpg)

### Lecture guidée : ce que fait une fonction triplanaire
Les outils du jour contiennent deux fonctions, dans `Materials/Functions/` :
- `MF_Triplanaire_Local` fait la même projection que *WorldAlignedTexture*, mais dans le repère de la pièce : la texture suit la pièce quand elle bouge. Ses réglages : `Texture` et `Taille`, en centimètres. Ses sorties : `Couleur`, et `R`, le seul canal rouge, pour une texture en niveaux de gris comme une rugosité ou un masque ;
- `MF_Triplanaire_Local_Normale` fait la même chose pour une carte de normales. Sa sortie, `Normale`, se branche sur *Normal*.
Le préfixe `MF_` désigne une fonction de matériau. Ces fonctions sont fournies : vous ne les construisez pas, mais vous pouvez les lire. Ouvrez `MF_Triplanaire_Local` : son graphe est rangé en quatre zones commentées, de gauche à droite.
- **1. La position dans le repère de la pièce.** Le nœud *Local Position* donne la position de chaque point de la surface, mesurée depuis l'origine de la pièce. La texture est accrochée à la pièce, pas à la scène.
- **2. La taille et les trois projections.** La position est divisée par `Taille` : une taille de 20 répète la texture tous les 20 cm. On en tire trois jeux de coordonnées, comme si l'on regardait la pièce de face, de côté et de dessus, et la texture est lue trois fois.
- **3. Le mélange selon la normale.** Chaque lecture pèse selon l'orientation de la surface : une face tournée vers le haut prend la lecture du dessus ; une surface en biais mélange deux ou trois lectures. `Contraste` règle la largeur du fondu.
- **4. La sortie.** Le mélange sort en `Couleur`, et son canal rouge en `R`.

![Figure 3.23 : MF_Triplanaire_Local ouverte : les quatre zones commentées, numérotées de 1 à 4, de la position locale jusqu'aux sorties Couleur et R.](assets/images/placeholder_mf_triplanaire_lecture_unreal.jpg)

### Recette · Lire la fonction, puis l'essayer
- **1.** Dans `Materials/Functions/`, ouvrez `MF_Triplanaire_Local`.
- **2.** Retrouvez les quatre zones, puis l'endroit où `Taille` divise la position.
- **3.** Fermez la fonction sans rien modifier.
- **4.** Dans `M_Essai_Triplanaire`, remplacez *WorldAlignedTexture* par `MF_Triplanaire_Local`, glissée depuis le Content Browser : `T_Damier_BC` sur `Texture`, 50 sur `Taille`, `Couleur` sur *Base Color*. *Apply*.
- **5.** Tournez le cube d'essai.
Contrôle : le damier tourne avec le cube. Vous savez dire où se règle la taille et où se fait le mélange.

> [!WARNING]
> Vous avez modifié la fonction par erreur : fermez-la sans enregistrer. Si c'est déjà enregistré, recopiez le paquet des outils du jour, éditeur fermé : il remet la fonction d'origine.

### Le master triplanaire
Le master reçoit maintenant ses textures, comme paramètres. Un paramètre de texture se crée avec le nœud **Texture Object Parameter**. Dans le graphe, il s'affiche sous le nom « Param Tex Object ». La chaîne de la couleur :
- `Texture_Couleur`, un *Texture Object Parameter* ;
- `MF_Triplanaire_Local`, avec le paramètre `Taille` ;
- un *Multiply* par `Teinte` ;
- puis *Base Color*.
La rugosité et les normales suivent le même chemin.

Les textures par défaut sont **neutres** : blanc pour la couleur et la rugosité (`WhiteSquareTexture`), normale plate pour le relief (`FlatNormal`). Blanc multiplié par la teinte donne la teinte : les instances de la section 1 ne changent donc pas d'aspect.

![Figure 3.24 : M_Master après la séquence : trois chaînes, pour la couleur, la rugosité et les normales, toutes réglées par le même paramètre Taille.](assets/images/placeholder_master_triplanar_graph_unreal.jpg)

### Recette · Le master triplanaire
Dans `M_Master` :
- **1.** Ajoutez un *Texture Object Parameter* nommé `Texture_Couleur`, groupe `1 Couleur`, avec `WhiteSquareTexture` comme texture par défaut. Ajoutez un *Scalar Parameter* `Taille`, groupe `3 Projection`, valeur 20.
- **2.** Ajoutez `MF_Triplanaire_Local` : glissez-la depuis le Content Browser dans le graphe. Reliez `Texture_Couleur` à `Texture` et `Taille` à `Taille`.
- **3.** `M` + clic : un *Multiply*. Reliez `Couleur` à l'une de ses entrées et `Teinte` à l'autre, puis la sortie du *Multiply* à *Base Color*.
- **4.** La rugosité : un *Texture Object Parameter* `Texture_Rugosite` (groupe `2 Surface`, `WhiteSquareTexture`), une seconde `MF_Triplanaire_Local` avec le même `Taille`, sa sortie `R`, puis un *Multiply* par `Rugosite` vers *Roughness*.
- **5.** Les normales : un *Texture Object Parameter* `Texture_Normale` (groupe `2 Surface`, `FlatNormal`), `MF_Triplanaire_Local_Normale` avec le même `Taille`, vers *Normal*.
- **6.** *Apply*, puis *Save*.
Contrôle : la ConceptCar n'a pas changé d'aspect, et `M_Master` n'a qu'un seul paramètre `Taille`.

> [!TIP]
> Vous êtes bloqué, ou votre master ne compile plus ? Les outils du jour contiennent `M_Master_Secours`, le master complet de la journée. Ouvrez chacune de vos instances et choisissez `M_Master_Secours` dans *Parent*, en tête de Details : elles gardent leurs valeurs et vous rejoignez le groupe.

> [!WARNING]
> La fonction refuse le lien : vous avez créé un *Texture Sample Parameter 2D*, et non un *Texture Object Parameter*. Les trois projections ont des tailles différentes : il y a deux paramètres `Taille` ; reliez le même nœud aux trois fonctions. La rugosité paraît fausse : la texture est restée en *sRGB*.

### Une finition, une instance
Les textures se choisissent maintenant dans les instances, comme une teinte. Une finition, c'est une instance : ses textures, une taille en centimètres, une teinte et une rugosité.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_instance_texture_parameters_unreal.jpg"
caption: "Figure 3.25 : L'instance MI_Alu_Brosse : les textures de brossage choisies dans leurs paramètres, et Taille à 20."
title: "Les textures dans l'instance"
---
Cochez un paramètre de texture, puis choisissez la texture dans la liste.

`Taille` se règle d'après la taille réelle de l'échantillon : 20 cm pour le brossé, 10 cm pour le caoutchouc, 2 cm pour le grain d'un plastique.
```

### La teinte multiplie la texture
Dans `M_Master`, la couleur projetée est multipliée par `Teinte`, et la rugosité projetée par `Rugosite`. Deux cas se présentent :
- **la texture n'a pas de couleur,** comme le brossé, qui n'a qu'une rugosité et des normales : `Teinte` donne la couleur, comme avant ;
- **la texture a sa couleur,** comme le caoutchouc : réglez `Teinte` à 1, le blanc, pour la garder telle quelle. Une teinte de 0,03 multiplierait la couleur de la texture, et le pneu deviendrait noir pur.
De même, `Rugosite` à 1 garde la rugosité de la texture ; plus bas, elle la rend plus brillante.

### Recette · L'aluminium brossé
- **1.** Ouvrez `MI_Alu_Brosse`.
- **2.** `Texture_Rugosite` = `T_Brosse_R`, `Texture_Normale` = `T_Brosse_N`, `Taille` 20. Gardez `Teinte` 0,85, `Metallique` 1, `Rugosite` 0,35.
- **3.** Approchez-vous d'une jante et tournez autour.
Contrôle : un brossé fin et régulier ; vues de côté, les stries courent dans la longueur de la voiture.

### Consignes · Le caoutchouc et le plastique grainés
À vous, sur `MI_Caoutchouc` :
- `Texture_Couleur` = `T_Caoutchouc_BC`, `Texture_Rugosite` = `T_Caoutchouc_R`, `Texture_Normale` = `T_Caoutchouc_N` ;
- `Taille` 10 ;
- `Teinte` 1 et `Rugosite` 1 : la texture donne la couleur et la rugosité.
Puis sur `MI_Plastique_Noir` : `Texture_Rugosite` = `T_Grain_R`, `Texture_Normale` = `T_Grain_N`, `Taille` 2. Gardez `Teinte` 0,03 et `Rugosite` 0,6 : le grain n'a pas de texture de couleur.
Puis faites le tour de la voiture, et supprimez le cube d'essai : le plateau doit rester propre. `M_Essai_Triplanaire` reste dans `Materials/`. Contrôle : le pneu et les plastiques noirs mats montrent un grain fin, sans raccord visible ; le cube n'est plus dans l'Outliner. Enregistrez tout.

![Figure 3.26 : Trois finitions triplanaires de la ConceptCar en gros plan : la jante en aluminium brossé, le flanc du pneu en caoutchouc grainé, un plastique noir mat grainé.](assets/images/placeholder_finitions_triplanaires_conceptcar_unreal.jpg)

> [!WARNING]
> Un pneu presque noir et sans grain : `Teinte` est restée à 0,03 et multiplie la couleur de la texture ; passez-la à 1. Un motif géant ou minuscule : `Taille` est en centimètres. Une pièce sombre et brillante : sa texture de rugosité n'est pas choisie, ou `Rugosite` est trop basse. Des stries qui changent de sens sur une face très inclinée : la projection de côté y passe le relais à une autre ; c'est normal sur les bords.

> [!NOTE]
> **Ailleurs.** La projection triplanaire habille un plancher de voiture de train en caoutchouc strié, un capot de turboréacteur en composite, la coque grainée d'une enceinte, le boîtier brossé d'un appareil photo. Toutes ces pièces arrivent de la CAO, sans dépliage.

```quiz
question: "Vendredi, la ConceptCar tournera sur sa tournette. Pourquoi ses textures glisseraient-elles avec une projection sur les axes de la scène ?"
options:
  - "La voiture n'a pas d'UV"
  - "La projection est fixée dans la scène, pas sur la pièce"
  - "La texture est trop petite"
  - "Nanite déplace les sommets"
correctIndices:
  - 1
explanation: "WorldAlignedTexture projette depuis les axes de la scène : quand la pièce tourne, elle glisse sous une texture immobile. MF_Triplanaire_Local projette depuis la position locale, dans le repère de la pièce, et la texture la suit."
```

```quiz
question: "Quelle texture doit avoir sRGB décoché ?"
options:
  - "La couleur du caoutchouc"
  - "Le damier d'essai"
  - "La rugosité du caoutchouc"
  - "Aucune : sRGB se laisse toujours coché"
correctIndices:
  - 2
explanation: "Une rugosité, un masque ou une ORM sont des données : elles doivent être lues telles quelles, sans la correction réservée aux couleurs. sRGB reste coché pour les images de couleur."
```

```quiz
question: "Quelle carte de normales choisir sur Poly Haven pour Unreal Engine ?"
options:
  - "Normal (GL)"
  - "Normal (DX)"
  - "Displacement"
  - "Peu importe, Unreal Engine convertit"
correctIndices:
  - 1
explanation: "Unreal Engine lit les normales dans la convention DirectX. Une carte en convention OpenGL (GL) donne un relief inversé : les creux paraissent en bosse."
```

> [!CAUTION]
> **Défi fil rouge.** Réglez `Taille` du brossé pour que les stries se devinent à un mètre et se lisent de près. ★ : comparez le pneu et les plastiques noirs grainés avec le `M_TireRubber` d'Epic, par la flèche de retour, et dites ce que le grain apporte. ★★ : ajoutez à `M_Master` un réglage `Rotation_Motif`, avec la fonction *CustomRotator*, pour tourner un motif ; ou relisez `MF_Triplanaire_Local_Normale` zone par zone, et dites ce qui change pour des normales.

## 3. Décals et masques d'usure

> [!NOTE]
> Cette section part de `M_Master`, de ses paramètres et de sa projection triplanaire (sections 1 et 2). Elle utilise *Place Actors*, la manipulation et la hiérarchie de l'Outliner (chapitres 1 et 2). Elle apporte le matériau de décal, le *Decal Actor*, le masque, le nœud *Lerp* et un dégradé de hauteur.

### Le décal : une image projetée
Un **décal** projette une image sur les surfaces qu'il touche, comme un tampon : une signature, un numéro, un marquage. Il ne change ni le matériau de la pièce, ni ses UV. On le pose, on l'oriente et on le dimensionne comme un objet.

Un décal a besoin de deux choses : un matériau de décal, et un acteur qui le projette, le *Decal Actor*. Les images de ce chapitre sont fictives : on ne reproduit aucun logo de marque.

### Un matériau de décal
Un matériau devient un matériau de décal par un réglage de Details : *Material Domain* = *Deferred Decal*. Avec *Blend Mode* = *Translucent*, l'image peut être découpée par son canal alpha.

La signature de la ConceptCar, « ÉDITION CONCEPT · TRL01 », est une image avec un canal **alpha** : blanc là où il y a le texte, transparent ailleurs. L'alpha se branche sur l'entrée *Opacity* du nœud de sortie.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_decal_material_domain_unreal.jpg"
caption: "Figure 3.27 : Details de M_Decal : Material Domain réglé sur Deferred Decal, Blend Mode sur Translucent."
title: "Material Domain : Deferred Decal"
---
*Material Domain* est le premier réglage de Details. *Surface*, sa valeur par défaut, habille une pièce ; *Deferred Decal* fait du matériau un décal.

Le nœud de sortie change d'entrées : *Opacity* apparaît.
```

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_decal_material_graph_unreal.jpg"
caption: "Figure 3.28 : Le graphe de M_Decal : le paramètre Texture_Decal, sa sortie RGB vers Base Color et sa sortie A vers Opacity ; le paramètre Rugosite vers Roughness."
title: "Le graphe du décal"
---
Un *Texture Sample* converti en paramètre, `Texture_Decal`, porte l'image. Sa sortie RGB donne la couleur, sa sortie A découpe le texte.

Un paramètre `Rugosite` règle la brillance du marquage, comme une encre satinée.
```

### Le Decal Actor
Le *Decal Actor* se trouve dans *Place Actors* : tapez « Decal » dans sa recherche. Glissé dans la vue, il montre une boîte et une flèche :
- la flèche indique la direction de projection : elle doit pointer vers la surface ;
- la boîte délimite la zone touchée : tout ce qui se trouve dedans reçoit le décal.
Dans Details, *Decal Material* reçoit le matériau, et *Decal Size* règle la taille de la boîte, en centimètres : la profondeur de projection et les deux côtés de l'image.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_place_actors_decal_unreal.jpg"
caption: "Figure 3.29 : Le panneau Place Actors : la recherche Decal et le Decal Actor."
title: "Trouver le Decal Actor"
---
Ouvrez *Place Actors* comme au chapitre 1, puis tapez « Decal ». Glissez le *Decal Actor* dans la vue, près de la surface à marquer.
```

![Figure 3.30 : La signature sur le flanc gauche de la ConceptCar, derrière la roue avant : la boîte de projection et sa flèche, tournée vers la carrosserie. À droite, Details avec Decal Material et Decal Size.](assets/images/placeholder_decal_actor_size_conceptcar_unreal.jpg)

### Le décal suit sa pièce
Un décal posé à côté d'une pièce reste à sa place quand la pièce bouge. Vendredi, la ConceptCar tournera sur une tournette : sa signature doit la suivre. Dans l'Outliner, glissez le décal sur `ConceptCar` : il devient son enfant, comme une pièce rattachée à son assemblage au chapitre 2.

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_decal_attach_outliner_unreal.jpg"
caption: "Figure 3.31 : L'Outliner : les deux décals de la signature rattachés à ConceptCar, en retrait sous elle."
title: "Rattacher le décal"
---
Glissez le décal sur la voiture, dans l'Outliner. Il s'affiche en retrait sous elle.

Déplacez la voiture : le décal suit. `Ctrl + Z` remet tout en place.
```

### Recette · La signature du flanc
- **1.** Glissez le dossier `decals\` dans `Decals/` : `T_Decal_Marquage` et `T_Decal_Plaque`. La seconde servira aux plaques de la Yaris.
- **2.** Dans `Materials/Master/`, créez `M_Decal`. Details : *Material Domain* = *Deferred Decal*, *Blend Mode* = *Translucent*.
- **3.** `T` + clic : un *Texture Sample*. Choisissez `T_Decal_Marquage`, puis convertissez-le en paramètre, nommé `Texture_Decal`. Reliez RGB à *Base Color* et A à *Opacity*.
- **4.** `S` + clic : un *Scalar Parameter* `Rugosite`, valeur 0,3, vers *Roughness*. *Apply*, *Save*.
- **5.** Créez l'instance `MI_Decal_Marquage`, rangez-la dans `Decals/` et choisissez `T_Decal_Marquage` dans `Texture_Decal`.
- **6.** Placez un *Decal Actor* contre le flanc gauche de la ConceptCar, le côté tourné vers −Y, derrière la roue avant : vers X = 60 cm et Z = 55 cm. Tournez-le pour que sa flèche pointe vers +Y, vers la carrosserie. *Decal Material* : `MI_Decal_Marquage`. Réglez *Decal Size* et la rotation, pour une signature d'environ 60 cm de long et 8 cm de haut, droite et nette.
- **7.** Dans l'Outliner, glissez le décal sur `ConceptCar`.
Contrôle : la signature se lit sur le flanc, sans déborder sur la vitre ni sur la roue. En déplaçant la voiture, elle suit.

### Consignes · Le flanc droit
À vous : la même signature sur le flanc droit. Dupliquez le décal (`Ctrl + D`), tournez la copie de 180° autour de Z pour que le texte se lise de ce côté, posez-la contre le flanc droit, côté +Y, la flèche vers −Y, puis rattachez-la à `ConceptCar`. Contrôle : la signature se lit sur les deux flancs ; les deux décals sont enfants de `ConceptCar`. Enregistrez tout.

> [!WARNING]
> Le décal ne s'affiche pas : la flèche pointe dans le vide, ou la boîte ne touche pas la surface. Le marquage déborde sur la roue : la boîte est trop profonde ; réduisez la profondeur, pas la largeur. Le texte est à l'envers sur le flanc droit : tournez le décal de 180° autour de Z. Un fond noir ou blanc autour du texte : la sortie A ne va pas dans *Opacity*. Le décal reste sur place quand la voiture bouge : il n'est pas rattaché.

> [!TIP]
> Une pièce ne doit pas recevoir de décal ? Sélectionnez-la et décochez *Receives Decals*, dans Details, rubrique *Rendering*, parmi les options avancées.

### Le masque et le nœud Lerp
Un **masque** est une image en niveaux de gris qui dit où mélanger deux finitions : noir, la première ; blanc, la seconde ; gris, un mélange. L'usure d'un objet se décrit ainsi : une finition propre, une finition sale, et un masque qui dit où la salissure apparaît.

Le nœud **Lerp** fait ce mélange (`L` + clic) :
- *A* : la finition propre, là où le masque est noir ;
- *B* : la finition sale, là où il est blanc ;
- *Alpha* : le masque.

![Figure 3.32 : Le principe du masque. Le nœud Lerp reçoit en A la couleur propre, en B la couleur de la salissure, en Alpha le masque. À droite, le résultat sur une sphère.](assets/images/placeholder_lerp_mask_principle_unreal.jpg)

### L'usure dans le master
L'usure entre dans `M_Master`, dans un nouveau groupe `4 Usure`. Le masque se compose de trois parties, multipliées entre elles :
- la texture `T_Salissure_Mask`, projetée par `MF_Triplanaire_Local` ;
- un **dégradé de hauteur**, donné par la fonction fournie `MF_Degrade_Hauteur` : il vaut 1 sous `Hauteur_Usure`, 0 au-dessus, avec un fondu de `Fondu_Usure`. Les deux réglages sont en centimètres, en hauteur dans le repère de la pièce, depuis son origine, au sol pour la ConceptCar. Par défaut, `Hauteur_Usure` vaut 10 000 : aucune limite ;
- le dosage `Usure`, à 0 par défaut.
Deux *Lerp* mélangent ensuite la couleur et la rugosité propres avec `Teinte_Usure` et `Rugosite_Usure`.

Comme `Usure` vaut 0, aucune instance ne change. La salissure se dose ensuite matériau par matériau, dans les instances. Le dégradé se mesure dans le repère de la pièce, comme la projection triplanaire : la salissure suit la voiture, sur sa tournette comme sur un podium.

![Figure 3.33 : Le groupe 4 Usure dans M_Master : le masque projeté, MF_Degrade_Hauteur, le dosage Usure, puis deux Lerp, l'un vers Base Color, l'autre vers Roughness.](assets/images/placeholder_master_usure_graph_unreal.jpg)

### Recette · L'usure dans le master
Dans `M_Master` :
- **1.** Ajoutez un *Texture Object Parameter* `Texture_Usure`, groupe `4 Usure`, texture par défaut `T_Salissure_Mask`, et un *Scalar Parameter* `Taille_Usure`, valeur 30.
- **2.** Ajoutez une `MF_Triplanaire_Local`, avec `Texture_Usure` et `Taille_Usure`. Prenez sa sortie `R`.
- **3.** Ajoutez `MF_Degrade_Hauteur`, avec deux *Scalar Parameter* : `Hauteur_Usure` (10 000) et `Fondu_Usure` (30).
- **4.** Un *Scalar Parameter* `Usure`, valeur 0, *Slider Min* 0, *Slider Max* 1. Deux *Multiply* : la sortie `R` par le dégradé, puis par `Usure`. C'est le masque.
- **5.** `L` + clic : un *Lerp*. *A* : la sortie du *Multiply* de `Teinte`, qui allait à *Base Color*. *B* : un *Vector Parameter* `Teinte_Usure` (gris-beige, 0,35 ; 0,30 ; 0,25). *Alpha* : le masque. Reliez le *Lerp* à *Base Color*.
- **6.** Un second *Lerp* pour la rugosité. *A* : la sortie du *Multiply* de `Rugosite`. *B* : un *Scalar Parameter* `Rugosite_Usure` (0,9). *Alpha* : le même masque. Reliez-le à *Roughness*.
- **7.** *Apply*, *Save*. Dans `MI_Peinture` : `Usure` 0,7, `Hauteur_Usure` 30, `Fondu_Usure` 20.
Contrôle : le bas de caisse se salit sur une trentaine de centimètres ; le haut de la voiture reste propre.

### Consignes · La poussière des roues
À vous :
- la poussière de frein sur `MI_Alu_Brosse` : `Usure` 0,4 ; `Teinte_Usure` brun sombre (0,12 ; 0,09 ; 0,07) ; `Rugosite_Usure` 0,8 ; `Hauteur_Usure` 70 et `Fondu_Usure` 20 : seules les pièces basses, les jantes, se patinent ;
- une poussière claire sur `MI_Caoutchouc` : `Usure` 0,3 ; `Teinte_Usure` gris beige (0,25 ; 0,22 ; 0,18).
Contrôle : les jantes portent une poussière brune, les pneus un voile clair, le haut de la voiture est propre. Enregistrez tout.

![Figure 3.34 : L'usure de la ConceptCar : à gauche, le bas de caisse sali, plus propre en montant ; à droite, la jante poudrée par la poussière de frein.](assets/images/placeholder_conceptcar_usure_comparison_unreal.jpg)

> [!WARNING]
> Tout devient beige : *A* et *B* sont échangés dans un *Lerp*. Toute la carrosserie se salit : `Hauteur_Usure` n'est pas cochée dans l'instance. L'usure ne se voit pas : `Usure` vaut 0, ou n'est pas cochée. Le dosage paraît brutal : `T_Salissure_Mask` est restée en *sRGB*. Votre master ne compile plus : passez vos instances sur `M_Master_Secours`.

> [!NOTE]
> **Ailleurs.** Les décals portent la livrée et les numéros d'un train, l'immatriculation et les marquages réglementaires d'un avion, la sérigraphie d'un appareil électroménager. Les masques d'usure patinent un marchepied de train ou le bas d'un fauteuil de cabine, juste ce qu'il faut pour que l'objet paraisse réel.

```quiz
question: "Quel réglage fait d'un matériau un décal ?"
options:
  - "Blend Mode sur Masked"
  - "Material Domain sur Deferred Decal"
  - "Shading Model sur Unlit"
  - "Cocher Two Sided"
correctIndices:
  - 1
explanation: "Material Domain décide de l'usage du matériau. Deferred Decal en fait un décal, que projette un Decal Actor. Blend Mode Translucent permet ensuite de découper l'image par son alpha."
```

```quiz
question: "Vendredi, la ConceptCar tournera sur sa tournette. Comment faire suivre la signature du flanc ?"
options:
  - "Agrandir la boîte du décal"
  - "Cocher Receives Decals sur la voiture"
  - "Rattacher le décal à ConceptCar dans l'Outliner"
  - "Copier le décal sur chaque image de l'animation"
correctIndices:
  - 2
explanation: "Un décal enfant de la voiture suit tous ses mouvements. Receives Decals autorise seulement une pièce à recevoir les décals ; il ne les déplace pas."
```

```quiz
question: "Dans un nœud Lerp, que donne l'entrée Alpha à 1 ?"
options:
  - "La valeur de A"
  - "La valeur de B"
  - "La moyenne de A et de B"
  - "Du noir"
correctIndices:
  - 1
explanation: "Lerp passe de A à B selon Alpha : A à 0, B à 1, un mélange entre les deux. Là où le masque est blanc, la finition sale (B) apparaît."
```

> [!CAUTION]
> **Défi fil rouge.** Signez les deux flancs, salissez le bas de caisse, poudrez les jantes. ★ : de la poussière seulement sur les faces tournées vers le haut, en multipliant le masque par la composante B (bleue) de *VertexNormalWS*. ★★ : une bande de livrée sur le capot, par un décal dont `Texture_Decal` reste blanche ; puis des projections de boue derrière les roues, par un second décal de salissure.

## 4. Matériaux complexes : peinture multicouche, métal brossé, verre

> [!NOTE]
> Cette section part de `M_Master`, de ses instances et de son usure (sections 1 à 3), et de `MF_Triplanaire_Local_Normale` (section 2). Elle apporte le vernis (*Clear Coat*), l'anisotropie, en option, et un second master, pour le verre.

### Une peinture multicouche
Une peinture de carrosserie a deux couches : une base colorée, souvent métallisée, et un **vernis** transparent par-dessus. On y voit deux reflets superposés : le reflet net du vernis, et dessous, le reflet plus diffus de la base.

Le *Shading Model* *Clear Coat* décrit exactement cela. Deux entrées s'ajoutent au nœud de sortie : *Clear Coat*, la présence du vernis, de 0 à 1, et *Clear Coat Roughness*, sa rugosité. La peinture d'Epic, `MI_CarPaint`, l'utilise déjà.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_shading_model_clear_coat_unreal.jpg"
caption: "Figure 3.35 : Details de M_Master : Shading Model réglé sur Clear Coat. Sur le nœud de sortie, les entrées Clear Coat et Clear Coat Roughness ne sont plus grisées."
title: "Shading Model : Clear Coat"
---
*Shading Model* se trouve dans Details du matériau. Passez-le de *Default Lit* à *Clear Coat* : les deux entrées du vernis s'activent sur le nœud de sortie.

Toutes les instances du master en héritent.
```

### Le vernis pour toutes les instances
Le vernis entre dans `M_Master`, dans un groupe `5 Vernis` : `Vernis`, 0 par défaut, et `Rugosite_Vernis`, 0,03. Comme `Vernis` vaut 0, le caoutchouc, le plastique, l'aluminium, le verre fumé et toutes les autres instances restent sans vernis. Seules les instances qui cochent `Vernis` en reçoivent un.

Un détail de réalisme : le vernis ne brille pas sous la boue. Le vernis est donc multiplié par l'inverse du masque d'usure, grâce au nœud *OneMinus* (`O` + clic) : là où la carrosserie est sale, le vernis disparaît.

### Recette · Le vernis du master
Dans `M_Master` :
- **1.** Dans Details, *Shading Model* = *Clear Coat*.
- **2.** `S` + clic : `Vernis`, groupe `5 Vernis`, valeur 0, *Slider Min* 0, *Slider Max* 1.
- **3.** `O` + clic : un *OneMinus* du masque d'usure. Un *Multiply* entre `Vernis` et ce *OneMinus*, vers *Clear Coat*.
- **4.** `S` + clic : `Rugosite_Vernis`, même groupe, valeur 0,03, vers *Clear Coat Roughness*.
- **5.** *Apply*, *Save*.
Contrôle : après la compilation, la ConceptCar n'a pas changé.

### La peinture métallisée
Une peinture métallisée contient de fines paillettes de métal. Sous le vernis, on l'imite avec un `Metallique` entre 0,5 et 0,7 : c'est l'exception assumée à la règle « 0 ou 1 » de la section 1, réservée à ce cas. La peinture d'Epic va plus loin, avec une vraie texture de paillettes ; un défi vous y mène.

![Figure 3.36 : Le capot et le toit de la ConceptCar, en MI_Peinture. À gauche, Vernis à 0 : une peinture satinée. À droite, Vernis à 1 : le reflet net du ciel court sur le capot, par-dessus la teinte pailletée.](assets/images/placeholder_peinture_vernis_conceptcar_unreal.jpg)

### Recette · La peinture de la ConceptCar
- **1.** Ouvrez `MI_Peinture`.
- **2.** Réglez `Metallique` 0,6, `Rugosite` 0,4, `Vernis` 1, `Rugosite_Vernis` 0,02.
- **3.** Tournez autour de la voiture, puis comparez `Vernis` à 0 et à 1. Gardez 1.
- **4.** Comparez avec la peinture d'Epic, par la flèche de retour de `CarPaint`, puis remettez `MI_Peinture`. Affinez `Rugosite` et `Metallique` si besoin.
Contrôle : la carrosserie montre deux reflets superposés : le net du vernis, le diffus et pailleté de la base. Le bas de caisse sali reste mat.

> [!WARNING]
> Les entrées *Clear Coat* restent grisées : le *Shading Model* n'a pas été changé, ou *Apply* a été oublié. Le vernis ne se voit pas : `Vernis` n'est pas cochée dans l'instance. Le bas de caisse brille encore : le *OneMinus* du masque n'est pas relié. La peinture d'Epic est restée sur la voiture : remettez `MI_Peinture`.

### Le métal brossé, de près
Approchez-vous d'une jante. Les stries de `T_Brosse_R` font varier la rugosité, celles de `T_Brosse_N` le relief : ensemble, elles étirent déjà le reflet en travers des stries. C'est ce qui fait « brossé ».

L'entrée *Anisotropy* du nœud de sortie va plus loin : elle étire le reflet lui-même, dans une direction. Cette direction suit les **tangentes** de la pièce, qui viennent de ses UV. Sur la ConceptCar, on ne connaît pas les UV : l'anisotropie est donc une option, à essayer et à juger.

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_alu_brosse_detail_unreal.jpg"
caption: "Figure 3.37 : Une jante de la ConceptCar en gros plan : les stries fines du brossé, et le reflet du ciel étiré en travers des stries."
title: "Les stries font le brossé"
---
Une rugosité un peu plus basse rend les stries plus lisibles ; une `Taille` plus petite les rend plus fines.

Jugez toujours de près, puis à un mètre : un brossé réussi se devine de loin et se lit de près.
```

### Consignes · Affiner le brossé
À vous, sur `MI_Alu_Brosse` :
- réglez `Rugosite` entre 0,3 et 0,45, et `Taille` si besoin ;
- option : ajoutez à `M_Master` un *Scalar Parameter* `Anisotropie`, groupe `6 Anisotropie`, valeur 0, *Slider Min* −1, *Slider Max* 1, vers *Anisotropy* ; puis essayez 0,5 dans `MI_Alu_Brosse`.
Contrôle : de près, le reflet des jantes s'étire en travers des stries ; `Anisotropie`, si vous l'avez ajoutée, est réglée ou revenue à 0.

> [!WARNING]
> Le reflet anisotrope part de travers, ou change de sens d'une face à l'autre : les tangentes de la pièce ne suivent pas les stries ; gardez `Anisotropie` à 0, les stries suffisent. L'ajout du paramètre recompile toutes les instances : patientez quelques dizaines de secondes.

### Le verre : un second master
Un verre laisse voir ce qui se trouve derrière lui : il ne peut pas partager le master opaque. Il a son propre master, `M_Verre`, avec trois réglages de Details :
- *Blend Mode* = *Translucent* : le matériau devient transparent, et son entrée *Opacity* dose la transparence ;
- *Lighting Mode* = *Surface ForwardShading* : le verre prend des reflets nets. La valeur par défaut, *Volumetric NonDirectional*, convient à la fumée, pas au verre : elle grise *Metallic*, *Specular* et *Roughness* ;
- *Refraction Method* = *Index Of Refraction From F0* : le verre dévie la lumière, comme un vrai verre.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_translucent_settings_unreal.jpg"
caption: "Figure 3.38 : Details de M_Verre : Blend Mode sur Translucent, Lighting Mode sur Surface ForwardShading et Refraction Method sur Index Of Refraction From F0."
title: "Les trois réglages du verre"
---
*Blend Mode* est en tête de Details. *Lighting Mode* et *Refraction Method* se trouvent plus bas, dans les rubriques *Translucency* et *Refraction*.

Changez *Lighting Mode* et regardez le nœud de sortie : *Metallic*, *Specular* et *Roughness* se réveillent.
```

### La réfraction
L'**indice de réfraction** mesure la déviation de la lumière : 1,5 pour le verre, 1,58 pour le polycarbonate d'une glace de phare. Avec *Index Of Refraction From F0*, Unreal Engine le déduit de l'entrée *Specular* : à sa valeur par défaut, 0,5, l'indice vaut 1,5. Vous n'avez rien à brancher.

### Recette · Le master du verre
- **1.** Dans `Materials/Master/`, créez `M_Verre` et ouvrez-le.
- **2.** Details : *Blend Mode* = *Translucent*, *Lighting Mode* = *Surface ForwardShading*, *Refraction Method* = *Index Of Refraction From F0*.
- **3.** Les paramètres : `Teinte` (groupe `1 Couleur`) vers *Base Color* ; `Opacite` (0,2) vers *Opacity* ; `Rugosite` (0,02) vers *Roughness*, ces deux-là dans le groupe `2 Surface`.
- **4.** Le relief : un *Texture Object Parameter* `Texture_Normale` (`FlatNormal`), `MF_Triplanaire_Local_Normale` avec un `Taille` (1), vers *Normal*.
- **5.** *Apply*, *Save*.
Contrôle : l'aperçu montre une sphère transparente avec un reflet net.

![Figure 3.39 : Le graphe de M_Verre : Teinte vers Base Color, Opacite vers Opacity, Rugosite vers Roughness, et la chaîne Texture_Normale, MF_Triplanaire_Local_Normale, Normal.](assets/images/placeholder_verre_graph_unreal.jpg)

### Recette · Le témoin de verre
Un verre se juge sur une vitre, avec quelque chose derrière. Faute de vitre transparente sur la ConceptCar, on en pose une devant elle, le temps de l'essai.
- **1.** Créez deux instances de `M_Verre` : `MI_Verre_Clair` (`Teinte` 1, `Opacite` 0,1, `Rugosite` 0) et `MI_Verre_Teinte` (`Teinte` 0,1, `Opacite` 0,6, `Rugosite` 0,02).
- **2.** Placez un cube de *Place Actors* devant le flanc gauche de la voiture. Réglez son *Scale* à 1 ; 0,01 ; 0,6 : une vitre de 100 × 60 cm, épaisse de 1 cm, parallèle au flanc. Mettez sa *Location* à 0 ; −250 ; 30 : la vitre est à 1,5 m du flanc et pose sur le sol, puisque le cube a son pivot au centre. Renommez-le `Temoin_Verre`.
- **3.** Posez `MI_Verre_Clair` sur le témoin, puis regardez la voiture à travers. Puis `MI_Verre_Teinte`.
- **4.** Supprimez le témoin : le plateau doit rester propre. Les deux instances restent dans la bibliothèque ; elles serviront à la Yaris.
Contrôle : à travers le verre clair, la voiture se voit nette, avec le reflet du ciel par-dessus ; à travers le verre teinté, elle s'assombrit.

![Figure 3.40 : Le témoin de verre devant le flanc gauche de la ConceptCar. À gauche, en MI_Verre_Clair : la voiture nette derrière un reflet léger. À droite, en MI_Verre_Teinte : la voiture assombrie.](assets/images/placeholder_temoin_verre_unreal.jpg)

### La vitre de la ConceptCar
Pourquoi ne pas poser `MI_Verre_Teinte` sur les vitres de la ConceptCar ? Un vitrage transparent laisse voir ce qu'il y a derrière lui : il demande un habitacle, modélisé et habillé. Epic a fait la vitre de la ConceptCar opaque : son `M_Glass` est un noir brillant, qui reflète le ciel sans rien laisser voir. Votre `MI_Verre_Fume` fait le même choix.

Le verre transparent sert sur une voiture qui a un habitacle : la Yaris, que vous habillerez en fin de journée.

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_conceptcar_vitre_opaque_unreal.jpg"
caption: "Figure 3.41 : Les vitres de la ConceptCar en MI_Verre_Fume : un verre teinté opaque, sombre et brillant, qui reflète le ciel."
title: "Un verre sombre et brillant"
---
Un verre sombre se juge à ses reflets : gardez `Rugosite` au plus bas, entre 0 et 0,05, pour que le ciel s'y dessine net.

Comparez avec le `M_Glass` d'Epic par la flèche de retour de l'élément `Plastic_Black_FullGloss`, puis remettez `MI_Verre_Fume`.
```

> [!WARNING]
> Un verre terne, sans reflet : *Lighting Mode* est resté sur *Volumetric NonDirectional*. Un verre invisible : `Opacite` vaut 0. Un verre trop sombre : la teinte est trop basse ; un verre clair garde une teinte proche de 1. Un verre translucide a été posé sur les vitres de la ConceptCar : remettez `MI_Verre_Fume`. Le témoin flotte ou s'enfonce dans le sol : sa *Location* Z n'est pas à 30.

> [!NOTE]
> **Ailleurs.** La livrée vernie d'un train, une nacelle de réacteur en composite, le boîtier brossé d'un appareil photo, le hublot d'une cabine, la glace d'un luminaire de design : ce sont les mêmes réglages, avec d'autres teintes et d'autres textures.

```quiz
question: "Quel Shading Model ajoute un vernis transparent par-dessus la teinte ?"
options:
  - "Default Lit"
  - "Subsurface"
  - "Clear Coat"
  - "Unlit"
correctIndices:
  - 2
explanation: "Clear Coat ajoute au nœud de sortie les entrées Clear Coat et Clear Coat Roughness : une couche de vernis, avec sa propre rugosité, par-dessus la base."
```

```quiz
question: "Après le passage du master en Clear Coat, pourquoi le pneu de la ConceptCar n'a-t-il pas changé ?"
options:
  - "Son instance garde Vernis à 0, la valeur par défaut"
  - "Le pneu n'a pas de texture de couleur"
  - "Il faut recréer son instance"
  - "Un caoutchouc ne peut pas recevoir de vernis"
correctIndices:
  - 0
explanation: "Un nouveau paramètre arrive dans toutes les instances avec sa valeur par défaut. Vernis valant 0, seules les instances qui le cochent et le montent reçoivent un vernis."
```

```quiz
question: "Votre verre est terne, sans reflet. Quel réglage corriger ?"
options:
  - "Opacity à 1"
  - "Metallic à 1"
  - "Lighting Mode sur Surface ForwardShading"
  - "Cocher Two Sided"
correctIndices:
  - 2
explanation: "Par défaut, un matériau translucide est éclairé comme une fumée (Volumetric NonDirectional), sans reflet net. Surface ForwardShading l'éclaire comme une surface, et réveille Roughness et Specular."
```

> [!CAUTION]
> **Défi fil rouge.** Vernissez la carrosserie, réglez le brossé, jugez les deux verres sur le témoin. ★ : le coloris B. Dupliquez `MI_Peinture` en `MI_Peinture_B`, un gris platine métallisé (0,35 ; 0,36 ; 0,38), `Metallique` 0,7, posez-le sur `CarPaint` pour comparer, puis remettez `MI_Peinture` : le rouge cerise reste la peinture de la semaine. ★ : une version dépolie du verre (`Rugosite` 0,3), sur le témoin. ★★ : le coloris C, carbone nu. `MI_Carbone`, avec `T_Carbone_BC`, `_R` et `_N`, `Taille` 2, `Teinte` 1, `Vernis` 1, `Rugosite_Vernis` 0,02, posé à l'essai sur `CarPaint` : regardez où les trois projections se raccordent sur une caisse courbe, puis remettez `MI_Peinture`. Ou des paillettes sous le vernis, avec `T_Paillettes_N` et le nœud *ClearCoatBottomNormal*.

## 5. Aperçu de Substrate

> [!NOTE]
> Cette section part du nœud de sortie et de son entrée *Front Material* (section 1), et de la peinture vernie (section 4). C'est un aperçu, en 20 minutes, sur la ConceptCar : aucun matériau de votre bibliothèque ne passe en Substrate.

### Substrate en deux phrases
**Substrate** est le nouveau cadre de matériaux d'Unreal Engine. Au lieu de choisir un *Shading Model* dans une liste, on décrit une surface par des **couches** physiques, les *slabs*, que l'on empile ou que l'on mélange : une base, un vernis, une poussière, un film fin. La documentation d'Epic le classe encore comme une fonction en *Beta*.

### Ce que Substrate fait déjà dans votre projet
Le projet de base active Substrate, comme le modèle *Automotive Product Design & Manufacturing* dont il est né. Vos matériaux de la journée utilisent pourtant les entrées classiques : Unreal Engine 5.8 les traduit en Substrate à la compilation, sans changer leur graphe. Il en va de même pour ceux d'Epic. La peinture vernie de la ConceptCar, la vôtre comme la sienne, est donc déjà rendue par Substrate.

Les tutoriels et la documentation « classiques » restent valables dans ce projet. Substrate devient visible seulement quand on branche l'entrée *Front Material*.

### Front Material et le Substrate Slab
*Front Material* est l'entrée du nœud de sortie qui reçoit un graphe Substrate. Dès qu'elle est branchée, les entrées classiques disparaissent : le matériau s'écrit désormais en couches.

La couche de base s'appelle **Substrate Slab**. Ses entrées principales : *Diffuse Albedo*, la couleur de la surface ; *F0*, la force du reflet de face ; *Roughness* ; *Normal*.

![Figure 3.42 : Un Substrate Slab branché sur Front Material : les entrées classiques du nœud de sortie ont disparu.](assets/images/placeholder_substrate_front_material_unreal.jpg)

### Empiler des couches : Substrate Vertical Layer
Le nœud **Substrate Vertical Layer** pose une couche sur une autre. Ses entrées : *Top*, la couche du dessus ; *Bottom*, celle du dessous ; *Top Thickness*, l'épaisseur du dessus. Une peinture vernie s'écrit ainsi : un *Slab* de vernis en *Top*, un *Slab* de peinture en *Bottom*.

Régler soi-même une couche de vernis transparente demande quelques nœuds de plus. Unreal Engine fournit donc des fonctions toutes prêtes, rangées dans la catégorie *Substrate Building Blocks*. L'une d'elles, `SMF_Coated` (*Substrate Coated Layer*), est exactement une peinture vernie. On règle ses entrées comme un matériau classique : *Base Color*, *Metallic*, *Roughness*, puis *Coat Roughness* et *Coat Color* pour le vernis. À l'intérieur, deux *Substrate Slab* sont empilés par un *Substrate Vertical Layer*.

![Figure 3.43 : La peinture en couches Substrate : la fonction SMF_Coated reliée à Front Material et, ouverte à côté, son intérieur : deux Substrate Slab empilés par un Substrate Vertical Layer.](assets/images/placeholder_substrate_vertical_layer_unreal.jpg)

### Recette · Une peinture en couches Substrate
- **1.** Dans `Materials/`, créez un matériau `M_Essai_Substrate` et ouvrez-le.
- **2.** Clic droit dans le graphe, recherchez *Substrate Slab* et reliez-le à *Front Material* : les entrées classiques disparaissent. Supprimez ce *Slab*.
- **3.** Clic droit, recherchez `SMF_Coated` et ajoutez la fonction. Réglez ses entrées : *Base Color*, un *Constant3Vector* rouge cerise (0,45 ; 0,02 ; 0,03) ; *Metallic* 0,6 ; *Roughness* 0,4 ; *Coat Roughness* 0,02.
- **4.** Reliez sa sortie à *Front Material*. *Apply*, *Save*.
- **5.** Double-cliquez sur le nœud `SMF_Coated` : retrouvez le *Substrate Vertical Layer* et ses deux *Substrate Slab*. Fermez la fonction sans la modifier.
- **6.** Posez `M_Essai_Substrate` sur l'élément `CarPaint` de `ConceptCar`, à la place de `MI_Peinture`, le temps de comparer.
Contrôle : le nœud de sortie n'a plus que *Front Material* et quelques entrées générales, et la ConceptCar montre une peinture vernie en couches.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_substrate_convert_menu_unreal.jpg"
caption: "Figure 3.44 : Le clic droit sur le nœud de sortie d'un matériau classique : le bouton Convert To Substrate."
title: "Convert To Substrate"
---
Un clic droit sur le nœud de sortie d'un matériau classique propose *Convert To Substrate* : le graphe est réécrit en couches Substrate.

D'après Epic, la conversion ne se défait pas, sauf par `Ctrl + Z` juste après. Ne l'essayez que sur une copie, jamais sur un master en service.
```

### Comparer
Tournez autour de la voiture en `M_Essai_Substrate`, puis remettez `MI_Peinture` sur `CarPaint` et refaites le tour. Les deux peintures se ressemblent : votre peinture classique est, elle aussi, rendue par Substrate. La différence est dans l'écriture : des couches que l'on peut multiplier, là où le *Clear Coat* s'arrête à un vernis.

![Figure 3.45 : La ConceptCar sous le même ciel : à gauche, en MI_Peinture, la peinture classique en Clear Coat ; à droite, en M_Essai_Substrate, la peinture en couches Substrate.](assets/images/placeholder_substrate_vs_clear_coat_unreal.jpg)

### Pour la suite
Les matériaux de la semaine restent classiques : ils suffisent à la ConceptCar comme à la Yaris. Substrate sert quand le *Clear Coat* ne suffit plus : une poussière sur un vernis, un film fin irisé, deux vernis superposés. Vérifiez que `CarPaint` porte de nouveau `MI_Peinture` ; les matériaux `M_Essai_` restent dans `Materials/`.

```quiz
question: "Dans ce projet, Substrate est actif. Que devient un matériau construit avec Base Color, Metallic et Roughness ?"
options:
  - "Il ne s'affiche plus"
  - "Il faut le convertir à la main"
  - "Il est traduit en Substrate à la compilation, sans changer de graphe"
  - "Il passe en Unlit"
correctIndices:
  - 2
explanation: "Unreal Engine 5.8 traduit lui-même les matériaux classiques en Substrate quand il les compile, les vôtres comme ceux d'Epic. Le graphe garde ses entrées classiques tant que Front Material reste vide."
```

```quiz
question: "Où se branche un nœud Substrate Slab ?"
options:
  - "Sur Base Color"
  - "Sur Emissive Color"
  - "Sur Front Material"
  - "Sur Normal"
correctIndices:
  - 2
explanation: "Front Material reçoit le graphe Substrate. Dès qu'elle est branchée, les entrées classiques du nœud de sortie disparaissent."
```

> [!CAUTION]
> **Défi fil rouge.** ★★ : ajoutez à votre peinture en couches un voile de poussière. Un *Substrate Horizontal Blend* mélange la sortie de `SMF_Coated` et un *Substrate Slab* mat, piloté par `T_Salissure_Mask`. Comparez avec l'usure de `M_Master`, puis remettez `MI_Peinture` sur la voiture.

## 6. Mise en situation : la Yaris habillée

> [!NOTE]
> Cette section est une **mise en situation** : un travail de production sur de véritables données, celles d'un constructeur, en 1 h 30. Elle réinvestit votre bibliothèque des sections 1 à 4 sur la Yaris complète, importée au chapitre 2 dans le niveau `L_Yaris`. Elle ajoute un seul geste propre aux données réelles : le pneu en projection UV. Rien de ce que vous y ferez n'est nécessaire pour la suite de la semaine.

### Une mise en situation
La ConceptCar a cinq emplacements de matériaux. Un modèle de production en a beaucoup plus : la Yaris en compte dix-neuf, répartis sur une dizaine de pièces, avec leurs noms fixés au chapitre 2 (*Peinture*, *Plastique_Noir*, *Chrome*, *Verre_Clair*…). L'habiller, c'est le travail réel d'un infographiste : appliquer une bibliothèque, vite et juste, emplacement par emplacement.

Vous avez tout ce qu'il faut : `M_Master`, `M_Verre`, `M_Decal` et leurs instances. Vous en réutilisez certaines telles quelles, vous en dupliquez d'autres.

```resource
title: "Paquet de secours : la Yaris du chapitre 2"
description: "La Yaris importée et rangée, dans L_Yaris prêt à l'emploi, à la fin du chapitre 2. Elle ne contient que la Yaris et son niveau : copiez-la seule si votre travail du jour est à jour, d'après la recette Repartir du paquet de secours de la Yaris. Archive protégée : le formateur vous donne le mot de passe en séance."
fileName: "TRL01_ch3_secours_yaris.7z (taille à venir)"
downloadUrl: "https://drive.google.com/drive/folders/TRL01_YARIS_A_DEFINIR"
```

### Recette · Repartir du paquet de secours de la Yaris
Seulement si votre Yaris du chapitre 2 manque. Faites-le pendant la pause qui précède la mise en situation :
- **1.** Téléchargez `TRL01_ch3_secours_yaris.7z` (ressource ci-dessus).
- **2.** Fermez Unreal Engine. Clic droit sur l'archive > *7-Zip* > *Extraire les fichiers...* (sous Windows 11, dans *Afficher d'autres options*), puis saisissez le mot de passe donné en séance.
- **3.** Copiez le dossier `TRL01` extrait dans le dossier `Content` de votre projet, en fusionnant les dossiers. Il ne contient que la Yaris et `L_Yaris` : votre travail du jour n'est pas touché.
- **4.** Ne recopiez pas `TRL01_ch3_secours.zip` : il remplacerait votre `L_Plateau` habillé par celui de la fin du chapitre 2.
Contrôle : `L_Yaris` s'ouvre, avec la Yaris dans ses matériaux d'import.

### Une bibliothèque, un modèle complet
Ouvrez `L_Yaris` et sélectionnez `Garnitures` : Details liste une dizaine d'éléments, chacun avec le nom de son emplacement. La méthode ne change pas : un emplacement, une instance, posée dans Details. La recherche de l'Outliner (« Jante », « Frein ») sélectionne les quatre roues d'un coup ; un seul choix dans Details les habille toutes.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_yaris_emplacements_details_unreal.jpg"
caption: "Figure 3.46 : Details de Garnitures, une pièce de la Yaris : une dizaine d'éléments, chacun avec le nom de son emplacement : Plastique_Noir, Chrome, Joint_Caoutchouc, Plaque, Logo, Etrier."
title: "Une dizaine d'emplacements"
---
Le nom de l'emplacement s'affiche à côté de l'élément. Vérifiez-le toujours avant de choisir : c'est lui qui dit quelle zone de la pièce change.

La liste de chaque élément propose tous les matériaux et toutes les instances du projet. Tapez quelques lettres pour filtrer.
```

### Une instance partagée
Posez `MI_Peinture` sur l'élément *Peinture* de `Carrosserie` : la Yaris prend le rouge cerise, verni, et même la salissure du bas de caisse. C'est la même instance que sur la ConceptCar : la changer change les deux voitures. C'est tout l'intérêt d'une bibliothèque, et sa limite : pour un coloris propre à une voiture, on duplique l'instance.

### Les verres de la Yaris
La Yaris a un habitacle : ses vitrages peuvent être transparents. Ils sont des pièces à part, sans Nanite, comme le chapitre 2 l'a voulu : `Vitrages`, `Glaces_Phares` et `Glaces_Feux_Arriere`. Nanite n'accepte que des matériaux opaques ou masqués ; un seul emplacement translucide ferait afficher toute une pièce Nanite sans Nanite, par un maillage de repli simplifié. Vos verres translucides se posent donc sur ces pièces à part ; les verres de l'habitacle, eux, restent opaques, sur *Interieur*.

### Consignes · La Yaris, emplacement par emplacement
Créez les instances qui manquent, par duplication d'une instance proche, et posez-les. Dans cet ordre :
- **Le socle :**
  - `MI_Peinture` sur *Peinture* (`Carrosserie`, et `Garnitures` s'il en a un) ;
  - `MI_Plastique_Noir`, celui de la ConceptCar, sur *Plastique_Noir* ;
  - `MI_Chrome` sur *Chrome* (`Garnitures`, `Phares`) : `Teinte` 0,9 ; `Metallique` 1 ; `Rugosite` 0,03 ;
  - `MI_Joint_Caoutchouc`, copie de `MI_Caoutchouc` sans usure, sur *Joint_Caoutchouc* ;
  - `MI_Verre_Clair` sur *Verre_Clair* et `MI_Verre_Teinte` sur *Verre_Teinte* (`Vitrages`) ;
  - `MI_Interieur` sur *Interieur* : `T_Grain_R` et `_N` ; `Taille` 3 ; `Teinte` 0,05 ; `Rugosite` 0,7 ;
  - `MI_Neutre_Provisoire` (`Teinte` 0,05 ; `Metallique` 0 ; `Rugosite` 0,5) sur les trois éléments émissifs : *Emissif_Feux_Jour* (`Phares`), *Emissif_Feux_Arriere* (`Feux_Arriere`) et *Emissif_Ecran* (`Interieur`). Ils s'allumeront au chapitre 4 : demain, vous ajouterez un groupe *Emission* à `M_Master`, et toutes ses instances en hériteront.
- **Puis :**
  - `MI_Reflecteur`, copie de `MI_Chrome` (`Teinte` 0,85 ; `Rugosite` 0,1), sur *Reflecteur* (`Phares`, `Feux_Arriere`) ;
  - `MI_Glace_Optique`, instance de `M_Verre` (`Teinte` 1 ; `Opacite` 0,1 ; `Texture_Normale` = `T_Prismes_N` ; `Taille` 1), sur `Glaces_Phares` ;
  - `MI_Feu_Rouge`, instance de `M_Verre` (`Teinte` 0,6 ; 0,02 ; 0,02 ; `Opacite` 0,5 ; `Rugosite` 0,05), sur `Glaces_Feux_Arriere`. Ce rouge ne s'allume pas : c'est le verre du feu ;
  - `MI_Logo` sur *Logo* : un chrome ordinaire, `Rugosite` 0,05, sur les emblèmes en géométrie du modèle, gardés tels quels. On ne crée aucun logo ;
  - `MI_Etrier` sur *Etrier* (`Garnitures`) : un rouge vif (0,5 ; 0,01 ; 0,01), `Rugosite` 0,35, `Vernis` 1 ;
  - `MI_Disque_Frein` sur *Disque_Frein* des quatre freins (recherche « Frein ») : `T_Usinage_R` ; `Taille` 60 ; `Teinte` 0,35 ; `Metallique` 1 ; `Rugosite` 0,7.
Contrôle : aucun emplacement du socle ne garde un matériau d'import. Enregistrez tout.

![Figure 3.47 : La Yaris habillée dans L_Yaris, en trois quarts avant : la peinture rouge cerise vernie, les plastiques grainés, les chromes, les vitrages clairs et teintés, les optiques des phares.](assets/images/placeholder_yaris_habillee_unreal.jpg)

> [!WARNING]
> La mauvaise zone a changé : vérifiez le nom de l'élément. Un verre translucide posé sur une pièce Nanite (`Carrosserie`, `Garnitures`, `Interieur`…) fait sortir toute la pièce de Nanite : les verres translucides vont sur `Vitrages`, `Glaces_Phares` et `Glaces_Feux_Arriere`. Un vitrage invisible d'un côté : c'est une simple surface ; cochez *Two Sided* dans `M_Verre`. Vous manquez de temps : tenez-vous-en au socle ; le reste est dans le corrigé.

### Les plaques
L'emplacement *Plaque* n'a pas d'UV : on ne peut pas y peindre un numéro. La solution tient en deux temps : `MI_Plaque` donne le fond blanc de la plaque, et un décal porte le numéro. Ce numéro est fictif, « TRL-01-UE », dans un format qu'aucune vraie plaque n'utilise.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_yaris_plaque_decal_unreal.jpg"
caption: "Figure 3.48 : La plaque arrière de la Yaris : le fond blanc de MI_Plaque et le numéro fictif TRL-01-UE, posé en décal."
title: "Un numéro en décal"
---
La boîte du décal est un peu plus petite que la plaque : environ 52 cm de large et 11 cm de haut.

Rattachez chaque décal à `Garnitures`, qui porte les plaques.
```

### Consignes · Les plaques
À vous :
- `MI_Plaque` (blanc 0,85, `Rugosite` 0,3) sur l'élément *Plaque* de `Garnitures` ;
- `MI_Decal_Plaque`, instance de `M_Decal` avec `T_Decal_Plaque`, puis un décal sur la plaque avant et un sur la plaque arrière, rattachés à `Garnitures`.
Contrôle : les deux plaques portent leur numéro, droit et lisible.

### La jante usinée
La jante d'origine de la Yaris reçoit un aluminium usiné : de fines stries en cercles autour de l'axe de la roue, laissées par le tour.

La texture `T_Usinage` dessine des cercles centrés sur le coin de l'image. L'origine de la jante, `SM_Jante`, est au centre de la roue : c'est le contrat du chapitre 2. Avec une taille de 100 cm, la projection vue de côté place le coin de l'image sur cette origine, et les cercles tournent autour de l'axe. Projeter, c'est aussi penser où tombe la texture. Sur la ConceptCar, un seul maillage n'a qu'une origine : impossible d'y centrer des cercles sur quatre roues, d'où son brossé.

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_yaris_jante_usinee_unreal.jpg"
caption: "Figure 3.49 : La jante d'origine de la Yaris en MI_Jante : les cercles d'usinage centrés sur l'axe de la roue."
title: "Des cercles centrés sur l'axe"
---
Tournez autour de la roue : le reflet tourne autour de l'axe.

Les disques de frein, eux aussi centrés sur la roue, prennent des cercles avec la même texture, en `Taille` 60.
```

### Recette · La jante usinée
- **1.** Créez l'instance `MI_Jante` à partir de `M_Master`.
- **2.** `Texture_Rugosite` = `T_Usinage_R`, `Texture_Normale` = `T_Usinage_N`, `Taille` 100, `Teinte` 0,85, `Metallique` 1, `Rugosite` 0,7.
- **3.** Dans l'Outliner, recherchez « Jante » : sélectionnez les quatre pièces, puis posez `MI_Jante` sur leur élément *Jante*.
Contrôle : sur chaque jante, les cercles d'usinage sont centrés sur l'axe de la roue.

> [!WARNING]
> Les cercles sont décentrés : l'origine de la jante n'est pas au centre de la roue, contrairement au contrat du chapitre 2 ; signalez-le, puis laissez les textures vides pour un aluminium lisse. Le numéro d'une plaque déborde sur le bouclier : la boîte du décal est trop profonde.

### Le pneu : quand et pourquoi l'UV
Certaines pièces ont besoin d'une texture qui suit leur forme exactement, à un endroit précis : un marquage moulé, une inscription, une mention de montage. Pour elles, on prépare des UV dans le logiciel de modélisation, puis on peint ou on cuit la texture sur ces UV.

C'est le cas du pneu de la Yaris : le marquage de son flanc (la marque inventée « TRL Touring », la dimension et la mention « OUTSIDE ») doit suivre le flanc, et la bande de roulement doit rester sur la bande. « OUTSIDE » dit comment monter le pneu : cette face vers l'extérieur, quel que soit le côté de la voiture. Ses UV ont été préparés dans Blender, avec ses textures. Dans Unreal Engine, il n'y a rien à déplier : on se sert des UV, c'est tout.

### Voir les UV d'une pièce
Un double-clic sur `SM_Pneu`, dans `Yaris/Polygonal/`, ouvre le Static Mesh Editor. Le bouton *UV* de la barre d'outils affiche les UV de la pièce, canal 0 : la bande de roulement et les deux flancs, étalés à plat.

`SM_Pneu` est un asset de la formation, pas d'Epic : vous pouvez y poser un matériau. Les quatre roues partagent ce maillage : posé une fois dans son Static Mesh Editor, le matériau habille les quatre pneus.

![Figure 3.50 : Le Static Mesh Editor de SM_Pneu : le bouton UV de la barre d'outils, le canal 0, et les UV du pneu sur la vue : la bande de roulement et les deux flancs.](assets/images/placeholder_static_mesh_editor_uv_pneu_unreal.jpg)

### Le Texture Sample et la texture ORM
Le **Texture Sample** lit une texture sur les UV du canal 0, sans aucun réglage : c'est son comportement par défaut. Glisser une texture depuis le Content Browser dans le graphe crée directement le nœud.

La texture **ORM** regroupe trois canaux en une seule image, un par couleur :
- R, le rouge : *Ambient Occlusion*, l'ombre des creux ;
- G, le vert : *Roughness* ;
- B, le bleu : *Metallic*, ici noir partout, car le pneu n'a pas de métal.
C'est une donnée, pas une couleur : *sRGB* décoché, *Compression Settings* en *Masks (no sRGB)*.

![Figure 3.51 : Le graphe de M_Pneu_UV : trois Texture Sample. T_Pneu_BC vers Base Color, T_Pneu_N vers Normal, et les sorties R, G et B de T_Pneu_ORM vers Ambient Occlusion, Roughness et Metallic.](assets/images/placeholder_pneu_uv_graph_unreal.jpg)

### Recette · Le pneu en UV
- **1.** Ouvrez `SM_Pneu`, puis cliquez sur *UV* : vérifiez que des UV s'affichent sur le canal 0. Gardez l'éditeur ouvert.
- **2.** Glissez le dossier `pneu_uv\` dans `Textures/`. Ouvrez `T_Pneu_ORM` : *sRGB* décoché, *Masks (no sRGB)*.
- **3.** Dans `Materials/Master/`, créez `M_Pneu_UV` et ouvrez-le.
- **4.** Glissez les trois textures du pneu dans le graphe : trois *Texture Sample*.
- **5.** Reliez `T_Pneu_BC` à *Base Color*, `T_Pneu_N` à *Normal*, puis les sorties R, G et B de `T_Pneu_ORM` à *Ambient Occlusion*, *Roughness* et *Metallic*. *Apply*, *Save*.
- **6.** Dans le Static Mesh Editor de `SM_Pneu`, rubrique *Material Slots*, posez `M_Pneu_UV` sur l'emplacement *Pneu* : les quatre roues le reçoivent d'un coup. Enregistrez.
Contrôle : le marquage se lit sur chaque flanc extérieur, droit et à l'endroit, des deux côtés de la voiture.

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_pneu_uv_result_unreal.jpg"
caption: "Figure 3.52 : Le flanc du pneu de la Yaris habillé en UV : la marque inventée TRL Touring, la dimension et la mention OUTSIDE suivent le flanc, à leur place."
title: "UV ou triplanaire ?"
---
Approchez-vous du pneu, puis d'un joint de vitre. Le pneu porte un marquage placé ; le joint, une matière uniforme.

Retenez la règle : une matière uniforme se projette ; un marquage placé demande des UV, préparés en amont.
```

> [!TIP]
> Option : pour répéter une texture sur les UV, ajoutez un nœud *TexCoord* (`U` + clic) relié à l'entrée *UVs* du *Texture Sample*. Ses réglages *UTiling* et *VTiling* comptent les répétitions. Le pneu n'en a pas besoin : sa texture est faite pour ses UV.

> [!WARNING]
> Le marquage est en miroir sur le côté droit : le pneu droit a été retourné par une échelle négative, ce que le chapitre 2 évite ; prenez le paquet de secours de la Yaris. Le bouton *UV* ne montre rien : le pneu a été importé sans ses UV. Le pneu est trop brillant : la sortie G de l'ORM ne va pas dans *Roughness*, ou *sRGB* est resté coché. `M_Pneu_UV` n'a aucun paramètre : c'est voulu, la pièce est unique. Ne posez jamais un matériau dans le Static Mesh Editor de la ConceptCar : ce geste ne vaut que pour les assets de la formation.

### La revue
Faites le tour de votre Yaris devant votre voisin : aucun emplacement du socle ne garde un matériau d'import, et les trois émissifs portent `MI_Neutre_Provisoire`. Enregistrez tout. Seul, comparez votre écran à la figure 3.47.

```quiz
question: "Pourquoi les vitrages de la Yaris sont-ils des pièces à part, sans Nanite ?"
options:
  - "Le verre n'a pas d'UV"
  - "Nanite n'accepte que des matériaux opaques ou masqués : un emplacement translucide ferait sortir toute la pièce de Nanite"
  - "Substrate refuse les verres"
  - "Lumen ne voit pas les verres"
correctIndices:
  - 1
explanation: "Sur une pièce Nanite, un seul emplacement translucide la fait afficher entière sans Nanite, par un maillage de repli simplifié. Le chapitre 2 a donc séparé les vitrages et les glaces, hors Nanite, et rendu opaques les verres de l'habitacle."
```

```quiz
question: "Dans une texture ORM, quel canal porte la rugosité ?"
options:
  - "R, le rouge"
  - "G, le vert"
  - "B, le bleu"
  - "A, l'alpha"
correctIndices:
  - 1
explanation: "ORM se lit dans l'ordre des couleurs : R pour l'occlusion (Ambient Occlusion), G pour la rugosité (Roughness), B pour le métal (Metallic)."
```

```quiz
question: "Quand préférer la projection UV à la projection triplanaire ?"
options:
  - "Toujours : elle est plus précise"
  - "Pour un caoutchouc uni"
  - "Pour un marquage qui doit suivre la forme, sur une pièce aux UV préparés en amont"
  - "Pour une pièce issue de la CAO"
correctIndices:
  - 2
explanation: "Les UV servent à placer une image à un endroit précis, comme le marquage d'un flanc de pneu. Ils se préparent dans le logiciel de modélisation. Une matière uniforme, ou une pièce sans UV exploitables, se projette en triplanaire."
```

```quiz
question: "Pourquoi les cercles d'usinage de la jante de la Yaris tournent-ils autour de l'axe de la roue ?"
options:
  - "La jante a des UV préparés"
  - "La projection se fait dans le repère de la pièce, dont l'origine est au centre de la roue"
  - "Un décal centre les cercles"
  - "Taille vaut 100"
correctIndices:
  - 1
explanation: "MF_Triplanaire_Local projette depuis la position locale. L'origine de SM_Jante est au centre de la roue : la projection de côté y place le centre des cercles de T_Usinage. La taille fixe seulement l'écart entre les répétitions."
```

> [!CAUTION]
> **Défi fil rouge.** Habillez chaque emplacement de la Yaris. ★ : convertissez les trois *Texture Sample* de `M_Pneu_UV` en paramètres, créez l'instance `MI_Pneu` et posez-la à la place du matériau ; ajoutez la poussière de frein sur `MI_Jante` (`Usure` 0,3, brun sombre). ★★ : une version dépolie du feu rouge (`Rugosite` 0,3), pour comparer ; ou un vitrage physiquement teinté, avec le *Shading Model* *Thin Translucent* et le nœud *Thin Translucent Material*, comme un hublot d'avion.

> [!NOTE]
> **Sans la Yaris.** Si l'archive protégée n'est pas disponible, poursuivez sur la ConceptCar, dans `L_Plateau`, avec les défis des sections 2 à 5 : le coloris B, le carbone nu, la bande de livrée, les paillettes sous le vernis. Chacun se pose à l'essai, se compare, puis se retire : `MI_Peinture` reste sur `CarPaint`.

```resource
title: "Fin du chapitre 3 et corrigé : le fil principal"
description: "Le dossier TRL01 attendu en fin de chapitre, sans la Yaris : L_Plateau avec la ConceptCar habillée et ses décals, toute la bibliothèque de matériaux, les textures et les décals. Le niveau L_Habillage_Corrige ajoute le cube d'essai, le témoin de verre et la peinture en couches Substrate. C'est aussi le paquet de secours du chapitre 4 : seulement si votre propre travail manque, copiez son dossier TRL01 dans Content, éditeur fermé. La ConceptCar n'y est pas : elle reste celle de votre projet."
fileName: "TRL01_ch4_secours.zip (taille à venir)"
downloadUrl: "https://github.com/M-Juguet/VIVFormation_Support_UnrealEngineImagery/releases/download/exercices/TRL01_ch4_secours.zip"
```

```resource
title: "Fin du chapitre 3 et corrigé : la Yaris"
description: "La Yaris habillée dans L_Yaris, une instance par emplacement, plaques numérotées et pneu en UV. Le niveau L_Yaris_Habillage_Corrige montre le corrigé. C'est aussi le paquet de secours de la Yaris pour le chapitre 4 : extrayez-le avec 7-Zip et copiez son dossier TRL01 dans Content, éditeur fermé, après le paquet du fil principal s'il vous le faut aussi. Archive protégée : le formateur vous donne le mot de passe en séance."
fileName: "TRL01_ch4_secours_yaris.7z (taille à venir)"
downloadUrl: "https://drive.google.com/drive/folders/TRL01_YARIS_A_DEFINIR"
```

### Pour ceux qui avancent vite
Ces défis servent aussi d'exercices complémentaires. Les défis ★ :
- `MI_Chrome` dès la section 1, essayée sur `Metal` ;
- la comparaison du grain avec les matériaux d'Epic ;
- la poussière sur les faces tournées vers le haut ;
- le coloris B, comparé puis retiré ;
- la version dépolie du verre, sur le témoin ;
- `MI_Pneu`, instance de `M_Pneu_UV`, et la poussière de frein sur la jante de la Yaris.

Les défis ★★ :
- **Peinture :** des paillettes sous le vernis, avec *ClearCoatBottomNormal* ; le coloris C, carbone nu ;
- **Ferroviaire :** une bande de livrée en décal, comme sur une rame ;
- **Aéronautique :** un vitrage physiquement teinté en *Thin Translucent*, comme un hublot, sur la Yaris ;
- **Projection :** `Rotation_Motif` dans `M_Master`, ou la lecture de `MF_Triplanaire_Local_Normale` ;
- **Substrate :** un voile de poussière par *Substrate Horizontal Blend* ;
- **Lecture :** la texture de paillettes de `M_CarPaint`, retrouvée sans rien modifier.

### La suite
Demain, au chapitre 4, la ConceptCar habillée reçoit trois éclairages : sur le plateau, dans un studio photo à éclairage artificiel, et au bord d'un parc, en ville. Vos matériaux seront jugés sous d'autres lumières : c'est là que le PBR montre son intérêt. En mise en situation, les feux et l'écran de la Yaris s'allumeront.
