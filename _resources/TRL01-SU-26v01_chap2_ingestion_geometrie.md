## 1. Import polygonal : FBX et USD

> [!NOTE]
> Ce chapitre part du projet `TRL01_Imagerie` ouvert et équipé au chapitre 1 : le plateau `L_Plateau`, la ConceptCar, les plugins d'import actifs, *USD Importer* compris. Il réutilise l'Outliner, le panneau *Details*, le Content Browser, la nomenclature, *Save Current Level As*, l'attache à un parent et la navigation en `Z` `Q` `S` `D` : ils servent ici sans être redits. Les captures et les libellés correspondent à Unreal Engine 5.8, avec l'interface en anglais.

### Où l'on en est
Au chapitre 1, vous avez ouvert le projet de la semaine, vous l'avez équipé pour recevoir des données et rangé. Sur le plateau, la ConceptCar vous attend. Aujourd'hui, des données arrivent de l'extérieur, comme dans un vrai projet : des pièces polygonales exportées de Blender, une roue en USD, une pièce de CAO en CATIA et en STEP.

Le travail d'un imageur commence presque toujours ainsi, avec des fichiers qui ne viennent pas de lui : la maquette numérique d'une rame de train, le modèle polygonal d'une cabine d'avion, la CAO d'un appareil électroménager. Ce chapitre vous apprend à les recevoir. En fin de journée, l'atelier vous met en situation de production : vous recevez une voiture complète, la Yaris, et vous la préparez.

À la fin de la journée, vous savez :
- lire un asset dans le *Static Mesh Editor* : ses dimensions, ses triangles, ses emplacements de matériaux ;
- choisir le bon chemin d'import, Interchange ou Datasmith, selon le format ;
- importer un FBX ou un USD sans erreur d'échelle, d'axe, de pivot ni de normales, et donner la recette d'export à un collègue qui travaille sous Blender ;
- importer une CAO en CATIA ou en STEP, régler sa tessellation, lire sa hiérarchie et la réimporter ;
- nettoyer et réparer : faire tourner une pièce sur son pivot, fusionner, corriger un pivot ou des normales ;
- activer Nanite, le contrôler, et traiter à part les pièces transparentes.

![Figure 2.1 : Le but du jour. À gauche, la pièce CTC-02 du NIST importée depuis CATIA, en vue Nanite Visualization > Triangles. À droite, la Yaris de l'atelier, posée à la place de la ConceptCar sur le plateau.](assets/images/placeholder_ch2_objectif_unreal.jpg)

### Deux fils dans la journée
Les gestes du jour s'apprennent sur des données simples : la ConceptCar du plateau, cinq petits fichiers à diagnostiquer, une roue, une pièce de CAO. L'atelier les réinvestit sur une voiture de production, la Yaris : dix millions de triangles, une vraie hiérarchie, des verres transparents. Vous lancerez son import juste avant le déjeuner, pour qu'il tourne pendant la pause.

### Recette · Préparer la journée
Avant le premier import, vérifiez votre poste.
- **1.** Ouvrez le projet `TRL01_Imagerie`, puis le niveau `L_Plateau`. Dans le Content Browser, les dossiers `TRL01/Yaris/Polygonal` et `TRL01/Echantillons` existent, encore vides.
- **2.** Ouvrez *Edit > Plugins* et cherchez *Datasmith CAD Importer*, puis *USD Importer* : le premier est actif d'origine dans le projet de base, le second depuis le chapitre 1.
- **3.** Copiez les fichiers du chapitre dans le dossier d'exercices de la semaine, **hors du projet** et hors de OneDrive : `C:\TRL01\Exercices\ch2\`.
Contrôle : les deux plugins sont actifs, et vos fichiers sont rangés dans un dossier qui ne bougera plus de la semaine.

> [!WARNING]
> Ne déplacez plus votre dossier d'exercices. Unreal Engine retient le chemin de chaque fichier importé : c'est lui qu'il relit pour une mise à jour.

Votre projet manque ou est abîmé ? Repartez du projet de base, puis refaites la recette du chapitre 1 : l'activation d'*USD Importer* et le cyclo.

```resource
title: "Le projet de base"
description: "Le projet TRL01_Imagerie tel que livré avant le jour 1. À extraire dans votre dossier des projets de la semaine, éditeur fermé. Recopiez ensuite la ConceptCar depuis TRL01_PhotoStudio, puis refaites la recette du chapitre 1 : l'activation d'USD Importer et le cyclo."
fileName: "TRL01_ch1_projet.zip (taille à venir)"
downloadUrl: "https://github.com/M-Juguet/VIVFormation_Support_UnrealEngineImagery/releases/download/exercices/TRL01_ch1_projet.zip"
```

### Les données de la Yaris
Les données de la Yaris viennent d'un constructeur : elles ne sont pas publiques. Elles arrivent dans une seule archive protégée par un mot de passe. Elle contient le FBX de la voiture, pour l'atelier, et deux jeux de fichiers pour les gestes de la section 1 : les cinq fichiers à diagnostiquer, tirés de la Yaris, et une roue en USD. Le formateur vous donne le mot de passe à l'ouverture du jour : vous en avez besoin dès cette section.

```resource
title: "Les données de la Yaris"
description: "Le FBX de la Yaris préparée, les fichiers à diagnostiquer et la roue en USD. Archive protégée : le formateur vous donne le mot de passe en séance. Ouvrez-la avec 7-Zip."
fileName: "TRL01_ch2_yaris.7z (taille à venir)"
downloadUrl: "https://drive.google.com/drive/folders/TRL01_YARIS_A_DEFINIR"
```

### Recette · Extraire l'archive de la Yaris
7-Zip est installé sur votre poste depuis la préparation de la semaine.
- **1.** Copiez `TRL01_ch2_yaris.7z` dans `C:\TRL01\Exercices\ch2\`.
- **2.** Dans l'explorateur de Windows, clic droit sur l'archive, puis *7-Zip > Extraire les fichiers...* Sous Windows 11, 7-Zip est dans *Afficher d'autres options*.
- **3.** Comme destination, gardez ou tapez `C:\TRL01\Exercices\ch2\`, sans sous-dossier.
- **4.** Tapez le mot de passe donné par le formateur, puis *OK*.
Contrôle : le dossier `C:\TRL01\Exercices\ch2\` contient `TRL01_ch2_yaris.fbx`, `TRL01_ch2_roue.usd` et les cinq fichiers `TRL01_ch2_diag_…`.

> [!IMPORTANT]
> Le mot de passe vaut pour toute la semaine : les paquets de secours de la Yaris l'utilisent aussi. Ne l'écrivez pas dans un fichier partagé, et ne diffusez pas les fichiers extraits : ces données restent dans la salle.

### Lire un asset : le Static Mesh Editor
Avant d'importer, apprenez à lire un maillage. Un double-clic sur un *Static Mesh* du Content Browser ouvre le *Static Mesh Editor* : une vue de la pièce seule, et un panneau *Details* qui donne ses mesures et ses réglages. Il vous servira toute la journée pour contrôler vos imports.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_static_mesh_editor_conceptcar_unreal.jpg"
caption: "Figure 2.2 : Le Static Mesh Editor de SM_AutomotiveTP_Car. En haut à gauche, le nombre de triangles ; dans Details, Approx Size, les cinq emplacements de matériaux et la rubrique Nanite Settings."
title: "Le Static Mesh Editor"
---
En haut à gauche de la vue, l'éditeur affiche le nombre de triangles et de sommets de la pièce.

Le panneau *Details* donne ses dimensions (*Approx Size*), ses emplacements de matériaux (*Material Slots*) et ses réglages Nanite (*Nanite Settings*).
```

### Recette · Lire la ConceptCar
La ConceptCar est un asset d'Epic : on la regarde, on ne la modifie jamais.
- **1.** Dans le Content Browser, ouvrez `ConceptCar/Car/`, puis double-cliquez sur `SM_AutomotiveTP_Car`.
- **2.** Lisez son nombre de triangles, en haut à gauche de la vue : environ 125 000.
- **3.** Dans *Details*, lisez *Approx Size* : environ 439 × 205 × 148 cm.
- **4.** Dépliez *Material Slots* : cinq emplacements, dont `CarPaint`, `Metal` et `TireRubber`.
- **5.** Repérez la rubrique *Nanite Settings* : *Enable Nanite Support* est décoché. Ne touchez à rien.
- **6.** Fermez l'éditeur. S'il demande d'enregistrer, répondez *Don't Save*.
Contrôle : vous savez dire la taille de la voiture, son nombre de triangles et ses emplacements de matériaux.

> [!WARNING]
> N'enregistrez jamais une modification d'un asset d'Epic, ici la ConceptCar : le chapitre 3 compare vos matériaux aux siens, et une copie neuve se refait depuis `TRL01_PhotoStudio`. Si un astérisque apparaît sur l'onglet de l'éditeur, fermez-le avec *Don't Save*.

### Deux chemins d'import
Unreal Engine 5.8 importe les fichiers par deux chemins, selon leur nature.

**Interchange** est le chemin par défaut. Il importe les maillages polygonaux et les images : FBX, OBJ, glTF, et USD avec le plugin *USD Importer*. Il passe par le bouton *Import* du Content Browser, ou par *File > Import Into Level*.

**Datasmith** importe des scènes entières, avec leur hiérarchie : la CAO (STEP, CATIA, Alias…) et les logiciels d'architecture. Il passe par la barre d'outils.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_content_browser_import_button_unreal.jpg"
caption: "Figure 2.3 : Le bouton Import, en haut du Content Browser. Il ouvre l'explorateur de fichiers de Windows."
title: "Le bouton Import du Content Browser"
---
Le bouton *Import* du Content Browser importe un fichier dans le dossier ouvert. Les assets sont créés, mais rien n'est placé dans le niveau : vous glissez ensuite les assets dans la vue 3D.

*File > Import Into Level* fait les deux à la fois : il crée les assets et place les pièces dans le niveau, à leur position dans le fichier.
```

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_toolbar_datasmith_menu_unreal.jpg"
caption: "Figure 2.4 : Le menu Create de la barre d'outils, sous-menu Datasmith, avec File Import."
title: "Le menu Datasmith de la barre d'outils"
---
Datasmith se trouve dans la barre d'outils, en haut de l'éditeur : *Create > Datasmith > File Import*.

Il demande un fichier, puis le dossier du projet où ranger les assets. Il place ensuite toute la scène dans le niveau, avec sa hiérarchie.
```

> [!TIP]
> Glisser un fichier depuis l'explorateur de Windows dans le Content Browser fait la même chose que le bouton *Import* : les assets arrivent dans le dossier ouvert. C'est le geste le plus rapide pour une image ou une pièce seule.

### Les formats du jour
Voici le chemin de chaque format utilisé aujourd'hui :
- **FBX**, depuis Blender : Interchange.
- **USD** (`.usd`, `.usda`, `.usdc`, `.usdz`) : le plugin *USD Importer*.
- **STEP** (`.step`, `.stp`) : Datasmith.
- **CATIA V5** (`.CATPart`, `.CATProduct`) : Datasmith.
- **Alias** (`.wire`) : Datasmith, sur un poste où Alias est installé.
Retenez la règle : un maillage passe par Interchange, une CAO par Datasmith.

### Recette · Un niveau d'essai
Les premiers imports sont des essais : faites-les à part, pour garder le plateau propre.
- **1.** Dans `L_Plateau`, *File > Save Current Level As...* : `L_Essai_Import`, dans `TRL01/Maps/`.
- **2.** Dans ce niveau d'essai, sélectionnez la ConceptCar et supprimez-la (`Suppr`). Seul l'acteur disparaît, dans ce niveau : l'asset reste intact, et `L_Plateau` garde sa voiture.
- **3.** Dans le Content Browser, créez le dossier `TRL01/Yaris/Polygonal/Essais/` et ouvrez-le.
Contrôle : `L_Essai_Import` est ouvert, avec le plateau sans voiture, et le dossier `Essais` est le dossier courant du Content Browser.

### Un premier import FBX : le rétroviseur
Pour comprendre les réglages, partez d'une petite pièce réelle : le rétroviseur gauche de la Yaris. Il mesure environ 24 × 32 × 21 cm, et sa place sur la voiture est connue : à gauche, à environ un mètre du sol. Une erreur d'échelle, d'orientation ou de position s'y voit au premier regard.

L'archive extraite en début de journée a déposé cinq FBX à diagnostiquer dans votre dossier d'exercices : le rétroviseur sain, qui sert de référence, trois rétroviseurs fautifs, et une roue au pivot mal placé.
- `TRL01_ch2_diag_retro_ok.fbx` : le rétroviseur gauche, exporté avec la recette de ce chapitre ;
- `TRL01_ch2_diag_retro_echelle.fbx` : écrit à la mauvaise taille ;
- `TRL01_ch2_diag_retro_y_up.fbx` : exporté en Y-Up ;
- `TRL01_ch2_diag_retro_normales.fbx` : normales inversées ;
- `TRL01_ch2_diag_roue_pivot.fbx` : la roue avant gauche, avec son pivot à l'origine de la voiture.

### La fenêtre d'import d'Interchange
Un import par Interchange ouvre la fenêtre *Interchange Pipeline Configuration*. Elle présente les réglages du pipeline, la recette qu'Interchange applique au fichier.

![Figure 2.5 : La fenêtre Interchange Pipeline Configuration, pour un FBX. À gauche, la pile de pipelines ; au centre, les rubriques Common, Common Meshes et Static Meshes ; en haut à droite, le menu … des réglages du traducteur FBX.](assets/images/placeholder_interchange_import_dialog_unreal.jpg)

Les réglages sont rangés en rubriques :
- *Common* : les réglages communs à tous les assets, dont *Offset Uniform Scale* ;
- *Common Meshes* : ceux de tous les maillages, dont *Bake Meshes* et *Recompute Normals* ;
- *Static Meshes* : ceux des maillages fixes, dont *Combine Static Meshes* et *Build Nanite*.

Le bouton *Basic Layout* bascule entre une présentation simplifiée et la présentation complète. Les réglages d'axe et d'unité propres au FBX (*Convert Scene*, *Force Front X Axis*, *Convert Scene Unit*) sont derrière le menu `…`, en haut à droite.

Ne changez que ce que vous comprenez : les réglages par défaut conviennent à la plupart des fichiers. Ce chapitre vous montre ceux qui comptent pour l'imagerie : l'unité, l'échelle, les axes, le pivot et les normales.

### Recette · Importer et mesurer le rétroviseur
Dans le niveau d'essai, dossier `Essais` ouvert :
- **1.** Cliquez sur *Import* et choisissez `TRL01_ch2_diag_retro_ok.fbx`.
- **2.** Dans la fenêtre d'Interchange, rubrique *Common*, tapez `SM_Retro_OK` dans *Asset Name* : sans nom, un fichier d'une seule pièce donne son propre nom à l'asset. Ne changez rien d'autre ; repérez seulement la case *Build Nanite*, cochée : vous y reviendrez en section 4. Cliquez sur *Import*.
- **3.** L'asset `SM_Retro_OK` apparaît. Ouvrez-le dans le *Static Mesh Editor*, comme la ConceptCar.
- **4.** Lisez ses dimensions (figure 2.6), puis fermez l'éditeur.
- **5.** Glissez l'asset dans la vue 3D. Dans *Details*, tapez `0` dans les trois champs de *Location*.
Contrôle : le rétroviseur mesure environ 24 × 32 × 21 cm. Il se place à gauche de l'origine, à environ un mètre du sol, sa coque tournée vers l'avant (l'axe X, rouge) : là où il serait sur une voiture posée à l'origine. Il garde la place qu'il avait dans le fichier : vous verrez pourquoi avec le pivot.

![Figure 2.6 : Le Static Mesh Editor du rétroviseur. Dans le panneau Details, Approx Size donne ses dimensions : environ 24 × 32 × 21 cm.](assets/images/placeholder_static_mesh_editor_approx_size_unreal.jpg)

> [!TIP]
> Unreal Engine travaille en centimètres. Si vous avez choisi les millimètres comme unité d'affichage au chapitre 1, les mêmes dimensions s'affichent en millimètres.

### L'échelle : Convert Scene Unit
Un FBX déclare son unité : le mètre, le centimètre, le pouce… Unreal Engine travaille en centimètres. La case *Convert Scene Unit*, cochée par défaut, convertit l'unité du fichier en centimètres.

Le rétroviseur de référence est écrit en mètres, comme Blender. Sans conversion, Unreal Engine lit ses valeurs comme des centimètres : le rétroviseur arrive cent fois trop petit, avec 0,24 cm de long au lieu de 24 cm.

![Figure 2.7 : Le même rétroviseur importé deux fois. À gauche, avec Convert Scene Unit décoché : 0,24 cm de long, à peine visible. À droite, avec la case cochée : 24 cm. En médaillon, la case dans le menu … de la fenêtre d'import.](assets/images/placeholder_fbx_convert_scene_unit_unreal.jpg)

### Un fichier à la mauvaise taille : Offset Uniform Scale
Le fichier `TRL01_ch2_diag_retro_echelle.fbx` arrive cent fois trop petit, même avec *Convert Scene Unit* coché. Ce n'est plus une question de conversion : le fichier lui-même a été écrit trop petit, et Unreal Engine ne peut pas le deviner.

Pour dépanner, la rubrique *Common* propose *Offset Uniform Scale* : 100 multiplie la taille par cent. Le vrai remède reste un nouvel export, fait avec la recette donnée plus bas.

> [!IMPORTANT]
> Corrigez toujours la taille d'une pièce à l'import, ou dans l'asset (section 3), jamais par le champ *Scale* de l'acteur. Une pièce garde une *Scale* de 1 sur les trois axes : au chapitre 3, les finitions se projettent dans l'espace de chaque pièce, et une échelle laissée sur l'acteur les étirerait.

### Les axes : Y-Up ou Z-Up
Dans Unreal Engine et dans Blender, l'axe vertical est Z. Dans d'autres logiciels, comme Maya, c'est Y. Un FBX déclare donc son repère : son axe vertical et son axe avant.

La case *Convert Scene*, cochée par défaut, lit ce repère et le convertit dans celui d'Unreal Engine. Le fichier `TRL01_ch2_diag_retro_y_up.fbx` a été exporté en Y-Up. Sans conversion, il arrive couché ; avec, il arrive debout.

![Figure 2.8 : Le rétroviseur Y-Up importé deux fois. À gauche, avec Convert Scene décoché : il est couché sur le dos. À droite, avec la case cochée : il est debout, comme sur une voiture.](assets/images/placeholder_fbx_convert_scene_y_up_unreal.jpg)

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_fbx_force_front_x_axis_unreal.jpg"
caption: "Figure 2.9 : Force Front X Axis coché sur le rétroviseur de référence : il a tourné d'un quart de tour, sa coque ne regarde plus vers X."
title: "Force Front X Axis"
---
*Force Front X Axis* fait de l'axe X l'avant du fichier. Il sert pour des fichiers dont l'avant est déclaré sur X.

Avec la recette de Blender de ce chapitre, laissez-le décoché : cochée, la case fait tourner la pièce d'un quart de tour.
```

### Recette · Diagnostiquer l'échelle et les axes
Dans le dossier `Essais` :
- **1.** Importez `TRL01_ch2_diag_retro_ok.fbx` une seconde fois, avec *Convert Scene Unit* décoché (menu `…`). Dans *Asset Name*, rubrique *Common*, tapez `SM_Retro_Essai` : sinon, l'import remplacerait `SM_Retro_OK`. Constatez sa taille, puis supprimez cet asset.
- **2.** Importez `TRL01_ch2_diag_retro_echelle.fbx` avec les réglages par défaut : il est cent fois trop petit. Supprimez-le, puis importez-le de nouveau avec *Offset Uniform Scale* à 100.
- **3.** Importez `TRL01_ch2_diag_retro_y_up.fbx` avec *Convert Scene* décoché : il est couché. Supprimez-le, puis importez-le de nouveau avec la case cochée.
- **4.** Posez les deux rétroviseurs corrigés à côté de `SM_Retro_OK`.
Contrôle : trois rétroviseurs identiques en taille et en orientation, alignés.

> [!TIP]
> Pour essayer un autre réglage, le plus simple est de supprimer l'asset d'essai et de l'importer de nouveau. Un réimport reprend les réglages du premier import.

### Le pivot de l'asset : Bake Meshes
Le pivot d'un asset est le point autour duquel il tourne : c'est là que s'affiche le gizmo. À l'import, la case *Bake Meshes*, dans *Common Meshes*, décide où il tombe.
- **Coché**, par défaut : le maillage reçoit sa position dans le fichier. Le pivot de l'asset tombe à l'origine du fichier. Les pièces d'un même fichier s'empilent alors à leur place autour de l'origine, mais elles tournent toutes autour d'elle.
- **Décoché** : chaque pièce garde l'origine qu'elle avait dans Blender. Son pivot est là où l'infographiste l'a placé : pour le rétroviseur, à son pied, contre la portière.

![Figure 2.10 : Deux rétroviseurs sélectionnés. À gauche, importé avec Bake Meshes coché : le gizmo est à l'origine du fichier, au sol, loin de la pièce. À droite, avec la case décochée : le gizmo est au pied du rétroviseur.](assets/images/placeholder_fbx_bake_meshes_pivot_unreal.jpg)

### Un pivot loin de la pièce
*Bake Meshes* ne sauve pas tout. Le fichier `TRL01_ch2_diag_roue_pivot.fbx` contient la roue avant gauche de la Yaris, exportée avec l'origine de la voiture comme origine d'objet : son pivot est au sol, entre les roues, à plus d'un mètre de la roue. Coché ou décoché, *Bake Meshes* garde ce pivot, puisque c'est celui du fichier.

Faites tourner cette roue : elle décrit un grand cercle, au lieu de tourner sur son axe. C'est le défaut le plus courant d'une pièce extraite d'un modèle complet. Vous le réparerez en section 3, avec l'outil *Edit Pivot*.

![Figure 2.11 : La roue fautive sélectionnée : son gizmo est au sol, à l'origine de la voiture, loin de la roue.](assets/images/placeholder_yaris_diag_roue_pivot_unreal.jpg)

### Les normales : Recompute Normals
Les normales indiquent, en chaque point, l'orientation de la surface. Ce sont elles qui rendent une surface lisse ou facettée sous la lumière. Dans les données de la Yaris, elles ont été réglées avec soin : surfaces lisses, arêtes vives là où le dessin le veut.

La case *Recompute Normals*, cochée par défaut, ignore les normales du fichier et les recalcule. Ce réglage soigné est alors perdu. Décochez-la pour garder les normales du fichier.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_fbx_recompute_normals_option_unreal.jpg"
caption: "Figure 2.12 : La rubrique Common Meshes de la fenêtre d'import : Bake Meshes, puis, dans Build, la case Recompute Normals."
title: "La case Recompute Normals"
---
*Recompute Normals* se trouve dans la rubrique *Common Meshes*, sous *Build*.

Pour une pièce dont les normales ont été réglées avec soin, décochez-la. Pour un fichier dont les normales sont fausses ou absentes, laissez-la cochée : Unreal Engine les recalcule.
```

![Figure 2.13 : La coque du rétroviseur, de près, en vue Lit. À gauche, normales recalculées : le reflet se casse en facettes et en vagues. À droite, normales du fichier : le reflet glisse sans rupture, et l'arête de la coque reste vive.](assets/images/placeholder_fbx_normals_comparison_unreal.jpg)

### Des normales inversées
Une face a un endroit et un envers. Unreal Engine ne dessine que l'endroit : vue de l'envers, une face disparaît. Dans `TRL01_ch2_diag_retro_normales.fbx`, toutes les faces ont été retournées dans Blender. Le rétroviseur arrive à l'envers : vous voyez à travers sa coque, et l'intérieur apparaît comme une pièce creuse.

*Recompute Normals* ne répare pas ce défaut : il recalcule les normales dans le sens des faces, qui reste faux. Le vrai remède est un nouvel export, après *Mesh > Normals > Recalculate Outside* dans Blender. Dans Unreal Engine, l'outil *Normals* du Modeling Mode les retourne : vous le ferez en section 3.

![Figure 2.14 : Le rétroviseur aux normales inversées, en vue Lit : la coque semble transparente, on voit l'intérieur des pièces à travers elle.](assets/images/placeholder_yaris_diag_normales_inversees_unreal.jpg)

### Recette · Pivots et normales
Dans le dossier `Essais` :
- **1.** Importez `TRL01_ch2_diag_retro_ok.fbx` avec *Bake Meshes* décoché. Dans *Asset Name* (rubrique *Common*), tapez `SM_Retro_Pivot`.
- **2.** Posez-le dans le niveau, à la *Location* 0, et sélectionnez-le : le gizmo est au pied du rétroviseur, posé sur l'origine. Faites-le tourner, puis `Ctrl + Z`. Faites tourner `SM_Retro_OK` : il tourne autour de l'origine, loin de lui.
- **3.** Importez `TRL01_ch2_diag_roue_pivot.fbx` avec les réglages par défaut, sous le nom `SM_Roue_Pivot`. Posez-la à la *Location* 0, faites-la tourner autour de Y, puis `Ctrl + Z`.
- **4.** Importez `TRL01_ch2_diag_retro_ok.fbx` encore deux fois, avec *Recompute Normals* coché puis décoché, sous les noms `SM_Retro_Recalcule` et `SM_Retro_Fichier`. Posez-les côte à côte et approchez-vous de la coque, en vue *Lit*.
- **5.** Importez `TRL01_ch2_diag_retro_normales.fbx` sous le nom `SM_Retro_Normales`, posez-le et tournez autour.
Contrôle : vous savez dire où est le pivot de chaque pièce, lequel des deux rétroviseurs garde les normales du fichier, et pourquoi le dernier semble creux. Gardez `SM_Roue_Pivot` et `SM_Retro_Normales` : la section 3 les répare.

> [!WARNING]
> Des facettes sur une pièce lisse ont deux causes possibles : *Recompute Normals* était coché, ou l'export de Blender n'a pas écrit les normales. Une pièce qui semble creuse a des normales inversées. La recette ci-dessous évite les trois.

### La recette d'export de Blender
Un bon import commence par un bon export. Si vous travaillez avec un infographiste qui utilise Blender, donnez-lui cette recette. C'est elle qui a préparé les fichiers de la Yaris. Elle s'applique dans la fenêtre *File > Export > FBX (.fbx)* de Blender :
- **Include :** *Limit to* > *Selected Objects* ; *Object Types* : *Empty* et *Mesh* seulement.
- **Transform :** *Scale* 1,00 ; *Apply Scalings* : *FBX Units Scale* ; *Forward* : *-Y Forward* ; *Up* : *Z Up* ; *Apply Unit* et *Use Space Transform* cochés ; *Apply Transform* décoché.
- **Geometry :** *Apply Modifiers* coché ; *Smoothing* : *Normals Only*.
- **Armature :** *Add Leaf Bones* décoché.
- **La scène Blender :** *Unit Scale* à 1, l'unité de longueur au choix (le millimètre convient très bien) ; l'avant de l'objet vers +X ; chaque maillage nommé avec le préfixe `SM_`, son échelle appliquée (`Ctrl + A > Scale`, *Scale* à 1), son origine placée là où la pièce doit tourner ; les faces à l'endroit (*Recalculate Outside*).
Avec *-Y Forward* et *Z Up*, le fichier garde le repère de Blender, celui d'Unreal Engine à une symétrie près : il n'y a rien à convertir. Côté Unreal Engine, gardez *Convert Scene* et *Convert Scene Unit* cochés, *Force Front X Axis* décoché, et décochez *Recompute Normals*.

![Figure 2.15 : La fenêtre Export FBX de Blender 5.3, réglée selon la recette : Selected Objects, Empty et Mesh, FBX Units Scale, -Y Forward, Z Up, Apply Modifiers, Normals Only.](assets/images/placeholder_blender_fbx_export_recipe_unreal.jpg)

> [!NOTE]
> Les réglages d'usine de Blender (*-Z Forward*, *Y Up*, *All Local*) fonctionnent aussi : *Convert Scene* et *Convert Scene Unit* rattrapent le repère et l'unité. La recette évite seulement les conversions, et les rotations de 90° qu'elles laissent parfois sur les pièces.

### Import Into Level : une scène à sa place
Le bouton *Import* crée des assets. *File > Import Into Level* importe un fichier comme une scène : il crée les assets dans le dossier choisi, puis place chaque pièce dans le niveau, à sa position, avec sa hiérarchie. Il sert pour un FBX comme pour un USD. Il utilise d'autres pipelines que le bouton *Import* (*Default Scene Assets Pipeline* et *Default Scene Level Pipeline*), mais vous y retrouvez les mêmes rubriques.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_file_import_into_level_unreal.jpg"
caption: "Figure 2.16 : Le menu File de l'éditeur : Import Into Level."
title: "File > Import Into Level"
---
*Import Into Level* se trouve dans le menu *File* de l'éditeur.

Il demande d'abord le fichier, puis le dossier du projet où ranger les assets. La fenêtre d'import s'ouvre ensuite.
```

### USD : un format de scène ouvert
USD (*Universal Scene Description*) est un format ouvert, né dans le cinéma d'animation. Il décrit une scène entière : des maillages, une hiérarchie, des matériaux. Les studios et l'industrie s'en servent de plus en plus pour échanger des données entre logiciels. Ses fichiers portent l'extension `.usd`, `.usda` (texte), `.usdc` (binaire) ou `.usdz` (archive).

Un fichier USD déclare son unité (*metersPerUnit*) et son axe vertical (*upAxis*). Unreal Engine les lit et convertit la scène tout seul, en centimètres et en Z vertical. Il faut seulement que le plugin *USD Importer* soit actif.

Le fichier d'exercice, `TRL01_ch2_roue.usd`, vient de l'archive de la Yaris : c'est la roue avant gauche, pneu et jante, exportée de Blender en USD, en Y-Up. Elle est organisée comme une petite scène : une racine, `Roue_USD`, au centre de la roue, et deux pièces, `Pneu_USD` et `Jante_USD`.

![Figure 2.17 : La roue importée en USD dans L_Essai_Import : debout, son axe selon Y, à 31,1 cm du sol. En médaillon, la fenêtre d'import USD ; à droite, l'Outliner avec Roue_USD, Pneu_USD et Jante_USD.](assets/images/placeholder_usd_roue_import_unreal.jpg)

### Recette · La roue en USD
Dans le niveau d'essai `L_Essai_Import` :
- **1.** *File > Import Into Level*, puis choisissez `TRL01_ch2_roue.usd`.
- **2.** Comme dossier de destination, choisissez `TRL01/Yaris/Polygonal/Essais/`.
- **3.** Gardez les réglages par défaut, puis importez.
- **4.** Dans l'Outliner, dépliez `Roue_USD`. Sélectionnez-la et lisez sa position dans *Details*.
Contrôle : la roue est debout, et non couchée, alors que le fichier est en Y-Up : Unreal Engine a converti l'axe tout seul. Son centre est à environ 127,8 cm devant l'origine, 75,8 cm à gauche (Y = −75,8 cm) et 31,1 cm du sol ; ses deux pièces sont sous `Roue_USD`. Gardez-la : la section 3 s'en sert.

> [!TIP]
> Le *USD Stage Editor* (*Window > Virtual Production > USD Stage*) ouvre un fichier USD sans l'importer : la scène reste liée au fichier. C'est utile pour consulter une grosse scène. Pour l'imagerie de ce chapitre, l'import suffit.

> [!NOTE]
> **Ailleurs.** Les mêmes réglages servent pour un siège de train modélisé par un infographiste (FBX), l'aménagement d'une cabine d'avion échangé en USD entre deux studios, ou la coque d'une enceinte connectée sculptée dans Blender par un designer produit.

```quiz
question: "Un rétroviseur de 24 cm arrive dans Unreal Engine avec 0,24 cm de long. Quel réglage vérifier d'abord ?"
options:
  - "Convert Scene Unit"
  - "Force Front X Axis"
  - "Recompute Normals"
  - "Build Nanite"
correctIndices:
  - 0
explanation: "Convert Scene Unit convertit l'unité déclarée par le fichier en centimètres. Décochée, un fichier écrit en mètres arrive cent fois trop petit. Si la case est cochée et que la pièce reste fausse, c'est le fichier qui a été écrit à la mauvaise taille : Offset Uniform Scale dépanne."
```

```quiz
question: "Une pièce, lisse dans Blender, montre des facettes dans Unreal Engine. Quelle case décocher à l'import ?"
options:
  - "Bake Meshes"
  - "Recompute Normals"
  - "Convert Scene"
  - "Combine Static Meshes"
correctIndices:
  - 1
explanation: "Recompute Normals, cochée par défaut, ignore les normales du fichier et les recalcule. Décochée, elle garde les normales de Blender et leur lissage, à condition que l'export les ait écrites (Smoothing : Normals Only)."
```

```quiz
question: "Quel chemin d'import prend un fichier STEP ?"
options:
  - "Interchange, par le bouton Import du Content Browser"
  - "Le plugin USD Importer"
  - "Datasmith"
  - "File > Import Into Level, avec le pipeline par défaut"
correctIndices:
  - 2
explanation: "Le STEP est une CAO : il passe par Datasmith (plugin Datasmith CAD Importer), comme CATIA et Alias. Interchange importe les maillages polygonaux, comme le FBX."
```

```quiz
question: "Une roue importée tourne autour d'un point situé à plus d'un mètre d'elle. Que s'est-il passé ?"
options:
  - "Convert Scene était décoché"
  - "Son pivot est à l'origine du fichier, loin de la pièce"
  - "Recompute Normals était coché"
  - "Nanite est actif sur elle"
correctIndices:
  - 1
explanation: "Une pièce tourne autour de son pivot. Avec Bake Meshes coché, ou si l'origine de l'objet était déjà celle de la voiture, le pivot tombe à l'origine du fichier. L'outil Edit Pivot du Modeling Mode le replace sur la pièce (section 3)."
```

> [!CAUTION]
> **Défi.** Importez `TRL01_ch2_diag_retro_y_up.fbx` avec *Convert Scene* décoché, puis redressez-le avec *Offset Rotation* seulement (rubrique *Common*). Quelle rotation faut-il ? Expliquez ensuite pourquoi la conversion du fichier vaut mieux qu'une correction à la main.

## 2. Import CAO avec Datasmith

### Où l'on en est
Vous savez importer et contrôler des maillages polygonaux. La CAO arrive autrement : un bureau d'études vous envoie une pièce en CATIA, ou en STEP s'il n'a pas mieux. Dans cette section, vous importez une pièce mécanique réelle avec Datasmith, vous réglez la finesse de ses surfaces, puis vous la réimportez avec d'autres réglages. Avant le déjeuner, vous lancez aussi l'import de la Yaris, pour l'atelier.

### La CAO n'est pas un maillage
Un logiciel de CAO décrit des surfaces exactes, par des équations : des surfaces NURBS, assemblées en volumes (on parle de B-Rep). Un cercle y est un vrai cercle. Unreal Engine, lui, n'affiche que des triangles.

À l'import, Datasmith convertit donc chaque surface en triangles : c'est la **tessellation**. Plus il y a de triangles, plus la pièce est fidèle, et plus elle est lourde. Vous réglez cet équilibre.

![Figure 2.18 : Schéma. À gauche, une surface CAO exacte, avec ses courbes de construction. À droite, la même surface après tessellation : des triangles, serrés dans les courbures, larges sur les zones planes.](assets/images/placeholder_cad_brep_vs_mesh_unreal.jpg)

### Surfacique ou solide
Les données de CAO arrivent sous deux formes :
- **surfaciques**, quand elles viennent du design : des surfaces de style, parfois non cousues entre elles, comme dans Alias ;
- **solides**, quand elles viennent de l'ingénierie : des volumes fermés, comme dans CATIA, ou dans un STEP exporté d'un logiciel de CAO mécanique.
Datasmith lit les deux. Les surfaces non cousues demandent seulement un réglage de plus, vu avec Alias.

### La pièce du NIST
La pièce du jour est une pièce d'essai publique du NIST (*National Institute of Standards and Technology*, États-Unis), créée pour tester les échanges de données CAO : la pièce CTC-02, un carter usiné d'environ 68 × 86 × 40 cm, avec ses perçages, ses chanfreins et ses congés. Elle est livrée en CATIA V5-6 R2019 et en STEP AP242 : vous importerez les deux.

```resource
title: "La pièce CTC-02 du NIST, en CATIA et en STEP"
description: "La pièce d'essai CTC-02 (Combined Test Case 2) du projet MBE PMI Validation and Conformance Testing du NIST, en CATPart (CATIA V5-6 R2019) et en STEP AP242, en millimètres, avec un fichier LISEZMOI qui cite sa source. Les modèles du NIST s'utilisent sans restriction ; le NIST remercie qu'on le cite. Décompressez l'archive dans votre dossier d'exercices."
fileName: "TRL01_ch2_nist_catia.zip (taille à venir)"
downloadUrl: "https://github.com/M-Juguet/VIVFormation_Support_UnrealEngineImagery/releases/download/exercices/TRL01_ch2_nist_catia.zip"
```

### Recette · Le niveau des échantillons
Les données d'essai ne vont pas sur le plateau de la ConceptCar : elles ont leur niveau et leur dossier.
- **1.** Ouvrez `L_Plateau`, puis *File > Save Current Level As...* : `L_Echantillons`, dans `TRL01/Maps/`.
- **2.** Dans ce niveau, supprimez l'acteur de la ConceptCar : les pièces du NIST tomberont à sa place.
- **3.** Dans le Content Browser, créez le dossier `TRL01/Echantillons/NIST_CTC02/`.
Contrôle : `L_Echantillons` est ouvert, avec le plateau, son éclairage et son exposition, sans voiture.

### La fenêtre d'import de Datasmith
*Create > Datasmith > File Import* demande le fichier, puis le dossier du projet où ranger les assets. La fenêtre *Datasmith Import Options* s'ouvre ensuite.

![Figure 2.19 : La fenêtre Datasmith Import Options pour un fichier CATIA. En haut, la rubrique Process ; en dessous, Geometry & Tessellation Options, avec Chord Tolerance ; la flèche de la rubrique déplie les options avancées.](assets/images/placeholder_datasmith_import_dialog_unreal.jpg)

Deux rubriques comptent pour l'imagerie :
- *Process* choisit ce que l'on importe : *Geometry*, *Materials & Textures*, *Lights*, *Cameras*, *Animations*. Pour une CAO, gardez la géométrie et les matériaux ; décochez les lumières et les caméras, que la CAO n'a pas ;
- *Geometry & Tessellation Options* règle la tessellation : vous y venez juste après.

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_datasmith_import_folder_unreal.jpg"
caption: "Figure 2.20 : La fenêtre Choose a location in your project : le dossier TRL01/Echantillons/NIST_CTC02 est sélectionné."
title: "Le dossier de destination"
---
Avant les options, Datasmith demande où ranger les assets. Choisissez `TRL01/Echantillons/NIST_CTC02`.

Un clic droit dans cette fenêtre crée un dossier, si besoin.
```

### Ce que Datasmith crée
Un import Datasmith crée deux choses : des assets dans le Content Browser, et une hiérarchie d'acteurs dans le niveau.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_datasmith_scene_asset_unreal.jpg"
caption: "Figure 2.21 : Le dossier NIST_CTC02 après l'import : la Datasmith Scene, au nom du fichier, et les dossiers Geometries et Materials."
title: "Dans le Content Browser"
---
La **Datasmith Scene** est un asset qui garde tout l'import : la liste des assets, la hiérarchie, les réglages, le chemin du fichier source. C'est par elle que l'on met à jour l'import.

Les maillages sont dans le dossier *Geometries*, les matériaux provisoires dans *Materials*.
```

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_datasmith_scene_actor_outliner_unreal.jpg"
caption: "Figure 2.22 : L'Outliner après l'import : le Datasmith Scene Actor, au nom du fichier, puis l'arbre de la CAO jusqu'aux pièces de CTC-02."
title: "Dans le niveau"
---
Dans l'Outliner, le **Datasmith Scene Actor** porte le nom du fichier. C'est la racine de la hiérarchie recréée dans le niveau.

Sous lui, l'arbre de la CAO : la racine du produit, puis ses pièces et ses corps.
```

### Les données de l'ingénierie : CATIA
CATIA V5 est le logiciel de CAO de nombreux bureaux d'études : ferroviaire, aéronautique, industrie. Datasmith lit ses fichiers jusqu'à la version V5-6 R2024, **sans que CATIA soit installé**.
- **Le CATPart** contient une pièce : c'est le format à demander pour une pièce seule.
- **Le CATProduct** contient un assemblage. Il ne contient pas la géométrie : il pointe vers ses CATPart. Demandez-les tous, dans un même dossier, puis importez le CATProduct : Datasmith suit les liens.
- **Le `.cgr`** est une représentation déjà maillée : il ne se retesselle pas. Évitez-le.

### Recette · Importer CTC-02 depuis CATIA
Dans `L_Echantillons` :
- **1.** *Create > Datasmith > File Import*, puis choisissez le fichier `.CATPart` de l'archive.
- **2.** Comme dossier, choisissez `TRL01/Echantillons/NIST_CTC02`.
- **3.** Dans *Process*, gardez *Geometry* et *Materials & Textures* ; décochez *Lights* et *Cameras*.
- **4.** Laissez la tessellation par défaut, puis cliquez sur *Import*. Attendez la fin de la barre de progression, en bas à droite.
- **5.** Dans l'Outliner, dépliez le Datasmith Scene Actor jusqu'aux pièces. Cadrez la pièce (`F`).
- **6.** Si la pièce traverse le sol, sélectionnez le Datasmith Scene Actor et montez-le dans *Details*, jusqu'à ce qu'elle se pose sur le sol.
Contrôle : la pièce est importée sans CATIA sur le poste. Elle mesure environ 68 × 86 × 40 cm, avec ses perçages et ses chanfreins, posée sur le plateau. Ses assets sont dans `Echantillons/NIST_CTC02`.

![Figure 2.23 : La pièce CTC-02 du NIST importée depuis son CATPart dans L_Echantillons, posée sur le sol du plateau, avec sa hiérarchie dans l'Outliner.](assets/images/placeholder_nist_catpart_import_unreal.jpg)

> [!WARNING]
> L'import d'une CAO prend du temps : laissez travailler. Les teintes de la CAO sont provisoires : elles servent seulement à distinguer les pièces.

### Consignes · Explorer la hiérarchie
À vous, dans l'Outliner et dans la vue 3D :
- cliquez sur la pièce dans la vue : elle se sélectionne dans l'Outliner, sous le Datasmith Scene Actor ;
- dépliez l'arbre et comptez ses niveaux : la racine du produit, puis la pièce, puis ses corps ;
- dans le Content Browser, dossier *Geometries*, comptez les assets, puis ouvrez l'un d'eux dans le *Static Mesh Editor* et lisez son nombre de triangles.
Contrôle : vous savez dire ce que porte chaque niveau de l'arbre, et combien de triangles compte la pièce.

> [!NOTE]
> Un niveau de l'arbre sans géométrie est un acteur vide : il porte seulement une position, et entraîne ses enfants. Une pièce répétée dans un assemblage, comme une vis, n'est importée qu'une fois : ses copies sont des acteurs qui partagent un seul asset.

### La tessellation : Chord Tolerance
*Chord Tolerance* est l'écart maximal autorisé entre un triangle et la surface vraie. Plus elle est petite, plus les triangles collent à la courbe, et plus ils sont nombreux. Par défaut, elle vaut 0,2 cm, soit 2 mm.

C'est le réglage principal : celui que vous réduisez pour une pièce vue de près.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_tessellation_chord_tolerance_unreal.jpg"
caption: "Figure 2.24 : Schéma de la Chord Tolerance : la flèche entre l'arc de la surface vraie et la corde du triangle. Plus la flèche permise est petite, plus les cordes sont courtes."
title: "La flèche de la corde"
---
Le mot vient de la géométrie : la corde est le segment qui joint deux points d'un arc. La *Chord Tolerance* fixe l'écart maximal entre l'arc et sa corde.

Sur une grande pièce plate, elle crée peu de triangles ; sur un petit rayon, elle en crée beaucoup.
```

### Normal Tolerance et Max Edge Length
Deux autres réglages complètent la *Chord Tolerance*. Ils sont dans les options avancées : dépliez la rubrique avec sa petite flèche.

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_datasmith_tessellation_advanced_unreal.jpg"
caption: "Figure 2.25 : Les options avancées de Geometry & Tessellation Options : Max Edge Length, Normal Tolerance, Stitching Technique."
title: "Les options avancées"
---
*Normal Tolerance* est l'angle maximal entre deux triangles voisins : 20° par défaut. Plus il est petit, plus les arrondis sont doux, surtout sur les petits rayons.

*Max Edge Length* est la longueur maximale d'une arête. À 0, la valeur par défaut, elle n'a pas de limite.
```

### Des valeurs de départ pour l'imagerie
Ces valeurs sont indicatives. Elles se règlent selon la distance de la caméra :
- **Vue d'ensemble :** *Chord Tolerance* 0,2 cm, *Normal Tolerance* 20° : les valeurs par défaut.
- **Pièce vue de près :** *Chord Tolerance* 0,05 cm, *Normal Tolerance* 15°.
- **Pièce de premier plan, aux reflets nets :** *Chord Tolerance* 0,02 cm, *Normal Tolerance* 10°.
- **Max Edge Length :** laissez 0. Sur une grande surface peu courbée dont les longs triangles fins font trembler les reflets, essayez 5 à 10 cm.
Une valeur plus fine ne se voit pas toujours : comparez toujours avant et après.

### Voir les triangles : Wireframe
La vue *Wireframe* (`Alt + 2`), vue au chapitre 1, montre les triangles de chaque pièce. `Alt + 4` revient en vue *Lit*. C'est l'outil de contrôle de la tessellation.

![Figure 2.26 : Un perçage de CTC-02 en vue Wireframe. À gauche, la tessellation par défaut : de longs triangles, un cercle polygonal. À droite, après retessellation à 0,02 cm et 10° : des triangles serrés, un cercle rond.](assets/images/placeholder_tessellation_wireframe_comparison_unreal.jpg)

### Retesseller sans réimporter
Une pièce trop facettée se retesselle après l'import, sans relire le fichier source. Dans le Content Browser, sélectionnez ses maillages dans le dossier *Geometries*, puis clic droit, *Datasmith > Retessellate*. Les mêmes réglages de tessellation s'affichent ; ils ne s'appliquent qu'aux pièces sélectionnées.

![Figure 2.27 : À gauche, le clic droit sur un maillage du dossier Geometries : Datasmith > Retessellate. À droite, la fenêtre des options de retessellation.](assets/images/placeholder_datasmith_retessellate_unreal.jpg)

> [!NOTE]
> La retessellation n'existe que pour les maillages importés d'une CAO par Datasmith : elle repart des surfaces exactes, gardées avec l'asset. Un maillage FBX, comme le rétroviseur, n'a pas de surfaces exactes : il ne se retesselle pas.

### Recette · Retesseller la pièce
Dans le Content Browser, dossier `NIST_CTC02`, puis *Geometries* :
- **1.** Passez la vue 3D en *Wireframe* (`Alt + 2`) et cadrez un perçage de la pièce.
- **2.** Ouvrez le maillage de la pièce dans le *Static Mesh Editor* : notez le nombre de triangles. Fermez l'éditeur.
- **3.** Clic droit sur ce maillage, puis *Datasmith > Retessellate*. *Chord Tolerance* : 1 cm ; dépliez les options avancées : *Normal Tolerance* : 30°. Validez : les perçages deviennent polygonaux, les facettes se voient en *Lit*.
- **4.** Retessellez de nouveau, cette fois avec *Chord Tolerance* 0,02 cm et *Normal Tolerance* 10°.
- **5.** Comparez en *Wireframe*, puis en *Lit* (`Alt + 4`), de près, et notez le nouveau nombre de triangles.
Contrôle : en *Lit*, de près, les perçages sont ronds, sans facettes ; vous savez combien de triangles la finesse a coûtés.

> [!WARNING]
> Une *Chord Tolerance* trop petite, comme 0,005 cm, crée des millions de triangles et une longue attente, sans gain visible. Nanite absorbe la densité à l'affichage (section 4), mais pas le temps d'import ni la place sur le disque.

### Mettre à jour : le réimport
Une CAO change souvent pendant que vous préparez les images : le bureau d'études corrige une pièce, ou vous voulez une tessellation plus fine sur toute la scène. La Datasmith Scene permet de mettre l'import à jour sans tout recommencer. Clic droit sur la Datasmith Scene :
- *Reimport* relit le même fichier, avec des réglages que vous pouvez changer ;
- *Reimport With New File* change de fichier, quand la nouvelle version porte un autre nom.

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_datasmith_reimport_menu_unreal.jpg"
caption: "Figure 2.28 : Le clic droit sur la Datasmith Scene : Reimport et Reimport With New File."
title: "Les commandes de réimport"
---
La fenêtre d'options s'ouvre de nouveau, avec les réglages du premier import. Sa rubrique *Sync Current Level Actors* met aussi à jour les acteurs du niveau : gardez *Datasmith Scene Actors* coché.

Si les acteurs n'ont pas suivi, sélectionnez le Datasmith Scene Actor : *Details*, rubrique *Datasmith*, *Update actors from Scene*.
```

### Ce que le réimport garde
Le réimport met à jour ce qui vient du fichier : la géométrie, les pièces ajoutées ou retirées, la hiérarchie. Il garde ce que vous avez changé dans Unreal Engine et qu'il sait suivre : la position d'un acteur, le matériau affecté à une pièce. La pièce que vous avez posée sur le sol y reste.

*Retessellate* agit sur les pièces que vous sélectionnez. Le réimport, lui, applique ses réglages de tessellation à toute la scène.

### Recette · Réimporter avec une autre tessellation
- **1.** Dans le Content Browser, dossier `NIST_CTC02`, clic droit sur la Datasmith Scene, puis *Reimport*.
- **2.** Dans la fenêtre d'options, réglez la tessellation d'une pièce vue de près : *Chord Tolerance* 0,05 cm, *Normal Tolerance* 15°.
- **3.** Vérifiez que *Datasmith Scene Actors* est coché, puis importez.
- **4.** Comparez la pièce en *Wireframe* et relevez son nombre de triangles.
Contrôle : toute la pièce a pris la nouvelle tessellation, et elle est restée posée sur le sol, là où vous l'aviez montée.

![Figure 2.29 : CTC-02 en vue Wireframe, avant et après le réimport à 0,05 cm et 15° : les mêmes pièces, plus finement tessellées, à la même place.](assets/images/placeholder_nist_reimport_tessellation_unreal.jpg)

> [!TIP]
> Quand le bureau d'études envoie une pièce modifiée sous le même nom et au même endroit, *Reimport* la relit ; sous un autre nom, *Reimport With New File*. Si vous avez apporté vos propres données, essayez-le sur elles.

### Mise en situation · Lancer l'import de la Yaris
L'atelier de fin de journée vous fait préparer une voiture de production. Son import dure plusieurs minutes : lancez-le maintenant, il tournera pendant le déjeuner. Vous utilisez *Import Into Level* et la fenêtre d'Interchange, comme pour la roue USD.

### Recette · Lancer l'import de la Yaris (10 minutes)
- **1.** Ouvrez `L_Plateau`, puis *File > Save Current Level As...* : `L_Yaris`, dans `TRL01/Maps/`.
- **2.** Dans `L_Yaris`, sélectionnez la ConceptCar. Vérifiez sa *Location* et sa *Rotation* : elle est à l'origine, sans rotation, l'avant vers +X. La Yaris arrivera à sa place, dans le même repère. Puis supprimez l'acteur.
- **3.** *File > Import Into Level*, puis choisissez `TRL01_ch2_yaris.fbx`. Comme dossier de destination, choisissez `TRL01/Yaris/Polygonal/`.
- **4.** Dans la fenêtre d'Interchange, décochez *Recompute Normals*. Laissez le reste par défaut, *Build Nanite* compris, puis cliquez sur *Import*.
- **5.** Laissez travailler pendant le déjeuner. Ne fermez pas l'éditeur.
Contrôle : au retour, la Yaris est dans `L_Yaris`, sur le plateau, et ses assets sont dans `Yaris/Polygonal`.

> [!WARNING]
> Dix millions de triangles prennent du temps à importer, puis à préparer pour Nanite. Ne cliquez pas ailleurs pendant l'import, et n'importez pas le fichier deux fois. Si l'éditeur semble figé, regardez la barre de progression : il travaille.

### Le même modèle en STEP AP242
Le STEP est le format d'échange de la CAO : tous les logiciels l'écrivent. Sa version AP242 transporte la géométrie exacte, l'assemblage, les couleurs, et parfois les cotes et les tolérances. C'est le format à demander quand le natif n'est pas possible.

### Recette · Comparer le STEP au CATPart
Dans `L_Echantillons` :
- **1.** Créez le dossier `TRL01/Echantillons/NIST_CTC02_STEP/`.
- **2.** *Create > Datasmith > File Import*, puis choisissez le fichier STEP de CTC-02, dans le même dossier d'exercices.
- **3.** Comme dossier, choisissez `NIST_CTC02_STEP`. Tessellation : 0,05 cm et 15°, comme le réimport du CATPart. Importez.
- **4.** Déplacez le nouveau Datasmith Scene Actor sur le côté, pour poser les deux pièces côte à côte.
- **5.** Comparez leurs arbres dans l'Outliner, leurs teintes et leurs nombres de triangles.
Contrôle : vous savez dire ce que le STEP garde du CATPart, et ce qui change.

![Figure 2.30 : CTC-02 importée deux fois, depuis le CATPart et depuis le STEP AP242, posées côte à côte sur le plateau, avec leurs deux arbres dans l'Outliner.](assets/images/placeholder_nist_step_catia_comparaison_unreal.jpg)

### Ce qu'il faut demander au bureau d'études
Pour une image de qualité, demandez :
- le format natif (CATPart et CATProduct), ou un STEP AP242 si le natif n'est pas possible ;
- l'assemblage complet, avec tous ses fichiers dans un même dossier ;
- l'unité et le repère du fichier, en une phrase ;
- jamais un maillage exporté (STL, `.cgr`, FBX tiré de la CAO) : il ne se retesselle pas.
Datasmith lit aussi l'IGES, le JT, le Parasolid, Creo, NX et Inventor : la même règle s'applique.

> [!TIP]
> Vous travaillez avec CATIA ou un autre logiciel de CAO ? Si vous avez apporté un fichier d'essai non confidentiel, en CATIA ou en STEP, importez-le de la même façon, dans un dossier à son nom sous `TRL01/Echantillons/`. Vos données Alias s'importent ici en STEP, exporté depuis Alias avant la formation : un `.wire` demande Alias sur le poste, et seul le formateur l'installe, à la demande.

### Alias, à la demande
Cet encart ne se pratique que si le formateur a installé Alias sur son poste.

Alias est le logiciel de modélisation de surfaces du design automobile et produit. Ses fichiers `.wire` contiennent des surfaces de style, souvent non cousues entre elles.

Datasmith importe le `.wire`, à une condition : **Alias doit être installé sur le poste**, dans une version compatible avec le fichier. Datasmith utilise une bibliothèque installée avec Alias pour lire le fichier. Sans Alias, le format n'est pas proposé. Sur un poste sans Alias, la voie reste l'export en STEP depuis Alias.

Des surfaces non cousues donnent des fentes et des normales incohérentes. *Stitching Technique*, dans les options avancées, les recoud avant la tessellation :
- *Stitching None* : aucune couture ;
- *Stitching Heal* : recoud les surfaces d'un même corps ;
- *Stitching Sew* : relie aussi des corps qui se touchent, ce qui peut changer le nombre de pièces.

![Figure 2.31 : Une surface de style Alias, importée deux fois. À gauche, sans couture : une fente fine entre deux surfaces, et un reflet qui saute. À droite, avec Stitching Heal : une surface continue.](assets/images/placeholder_alias_wire_import_unreal.jpg)

> [!NOTE]
> **Ailleurs.** Un bogie ou l'aménagement d'une voiture de train arrive en CATIA V5. Un siège passager ou un panneau de cabine d'avion arrive en STEP AP242, depuis un fournisseur. La coque d'un aspirateur ou d'un appareil photo arrive en Alias, depuis le studio de design.

```quiz
question: "Les perçages d'une pièce CAO montrent des facettes de près. Quel réglage de tessellation réduire ?"
options:
  - "Max Edge Length, à 0"
  - "Stitching Technique, sur Stitching None"
  - "Chord Tolerance"
  - "Offset Uniform Scale"
correctIndices:
  - 2
explanation: "Chord Tolerance est l'écart maximal entre un triangle et la surface vraie. Plus elle est petite, plus les perçages sont ronds. Normal Tolerance, plus petite, aide aussi sur les petits rayons. Datasmith > Retessellate l'applique sans réimporter."
```

```quiz
question: "Vous voulez une tessellation plus fine sur toutes les pièces d'une CAO déjà importée. Quel geste fait tout en une fois ?"
options:
  - "Ouvrir chaque maillage et changer son nombre de triangles"
  - "Reimport de la Datasmith Scene, avec la nouvelle tessellation"
  - "Offset Uniform Scale dans la fenêtre d'Interchange"
  - "Supprimer les acteurs, puis les glisser de nouveau dans le niveau"
correctIndices:
  - 1
explanation: "Le réimport applique ses réglages à toute la Datasmith Scene, et garde ce que vous avez changé dans Unreal Engine, comme la position des acteurs. Datasmith > Retessellate, lui, ne traite que les maillages sélectionnés."
```

```quiz
question: "Le bureau d'études envoie une nouvelle version du STEP, sous un autre nom. Que faites-vous ?"
options:
  - "Clic droit sur la Datasmith Scene, Reimport With New File"
  - "Importer le nouveau fichier dans un autre dossier, puis remplacer les pièces à la main"
  - "Supprimer le dossier de la pièce et tout recommencer"
  - "Importer le nouveau fichier par le bouton Import d'Interchange"
correctIndices:
  - 0
explanation: "Reimport With New File met à jour l'import existant avec le nouveau fichier : les assets et les acteurs suivent. Reimport sert quand le fichier a été remplacé au même endroit, sous le même nom."
```

```quiz
question: "Quels fichiers CATIA demander pour un assemblage ?"
options:
  - "Un fichier .cgr"
  - "Un seul CATPart"
  - "Le CATProduct, avec tous ses CATPart dans le même dossier"
  - "Un FBX exporté de CATIA"
correctIndices:
  - 2
explanation: "Le CATProduct décrit l'assemblage mais ne contient pas la géométrie : il pointe vers ses CATPart. Le .cgr et le FBX sont des maillages déjà calculés, qui ne se retessellent pas."
```

> [!CAUTION]
> **Défi.** Importez une troisième fois le STEP de CTC-02, dans un dossier `Echantillons/NIST_CTC02_Essai`, avec *Max Edge Length* à 5 cm. Comparez en *Wireframe* les grandes faces planes des deux imports STEP : que change cette limite ? Puis supprimez l'essai et son dossier.

## 3. Nettoyage : hiérarchie, réparations et fusions

### Où l'on en est
Vos imports sont faits : des pièces polygonales dans `L_Essai_Import`, la pièce du NIST dans `L_Echantillons`, et la Yaris qui a fini son import dans `L_Yaris`. Il reste à préparer ces pièces pour l'image et l'animation. Dans cette section, vous faites tourner une roue sur son pivot, vous réparez les pièces fautives du matin, puis vous fusionnez et vous rangez.

### La hiérarchie et le pivot d'un ensemble
Le pivot d'un acteur est son origine. C'est autour d'elle que tourne l'acteur, avec tous ses enfants. La roue USD en donne l'exemple : sa racine, `Roue_USD`, est un acteur sans géométrie, au centre de la roue, sans rotation propre. Le pneu et la jante y sont attachés. En tournant autour de Y, `Roue_USD` fait tourner toute la roue sur son axe.

La ConceptCar, elle, est un seul maillage : elle tourne d'un bloc autour de son propre pivot. C'est ce que fera sa tournette au chapitre 6.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_select_menu_all_descendants_unreal.jpg"
caption: "Figure 2.32 : Le menu Select de l'éditeur, sous-menu Hierarchy : Select Immediate Children et Select All Descendants, avec son raccourci."
title: "Sélectionner toute une hiérarchie"
---
*Select > Hierarchy > Select All Descendants* (`Ctrl + Maj + D`) ajoute à la sélection tous les descendants des acteurs sélectionnés : enfants, petits-enfants, et ainsi de suite.

`Ctrl + D` copie alors l'ensemble, à la même place.
```

### Recette · Faire tourner la roue
Dans `L_Essai_Import` :
- **1.** Sélectionnez `Roue_USD` : le gizmo est au centre de la roue.
- **2.** Dans *Details*, *Rotation* Y : tapez `-90`. La roue tourne d'un quart de tour sur son axe, le haut du pneu vers l'avant. Puis tapez `-360` : un tour complet, comme si la voiture avançait.
- **3.** Remettez *Rotation* Y à `0`.
Contrôle : la roue tourne sur son axe, pneu et jante ensemble, puis revient à 0.

![Figure 2.33 : Roue_USD sélectionnée, Rotation Y à −90° : le pneu et la jante ont tourné d'un quart de tour autour de l'axe de la roue.](assets/images/placeholder_usd_roue_pivot_rotation_unreal.jpg)

> [!TIP]
> Pourquoi négatif ? Une rotation positive autour de Y bascule le haut de la pièce vers l'arrière. Une roue qui avance tourne donc en négatif : −360° par tour. Au chapitre 6, le Sequencer animera ces mêmes valeurs.

### Le côté droit : tourner, jamais retourner
Une roue droite n'est pas une roue gauche retournée en miroir. Une *Scale* de −1 en Y donnerait un marquage de flanc illisible, des finitions retournées, et une roue qui tournerait à l'envers. On copie la roue gauche, puis on **tourne ses pièces de 180° autour de Z** : même pièce, à l'échelle 1, la face extérieure vers l'extérieur. La racine de la copie, elle, ne tourne pas : ainsi, une même valeur de rotation fait tourner les deux roues dans le même sens.

### Recette · Une roue pour le côté droit
- **1.** Sélectionnez `Roue_USD`, puis `Ctrl + Maj + D` : le pneu et la jante s'ajoutent à la sélection.
- **2.** `Ctrl + D` : la copie est créée à la même place, toute sélectionnée. Dans l'Outliner, cliquez sur la racine de la copie seule, puis renommez-la `Roue_USD_Droite` (`F2`).
- **3.** Sur cette racine seule, dans *Details* : *Location* Y à `75.8cm`, de l'autre côté de l'origine. Sa *Rotation* reste à 0.
- **4.** Sélectionnez le pneu et la jante de la copie, sous `Roue_USD_Droite` : *Rotation* Z à `180`. Leur face extérieure regarde maintenant vers l'extérieur, du côté droit.
- **5.** Tapez `-90` dans la *Rotation* Y de `Roue_USD`, puis de `Roue_USD_Droite` : les deux roues tournent dans le même sens. Remettez `0`.
Contrôle : deux roues symétriques, à l'échelle 1, la face extérieure vers l'extérieur, qui tournent dans le même sens pour la même valeur.

![Figure 2.34 : La roue USD et sa copie droite, vues de dessus. Dans Details, le pneu de la copie : Rotation Z = 180°, Scale 1, 1, 1 ; sa racine Roue_USD_Droite est en Y = 75,8 cm, sans rotation.](assets/images/placeholder_usd_roue_copie_droite_unreal.jpg)

### Consignes · La tournette de la ConceptCar
À vous, dans `L_Plateau` : sélectionnez la ConceptCar ; sa *Rotation* Z vaut 0, l'avant vers +X. Tapez `90`, puis remettez `0`. Regardez où est son gizmo : c'est son pivot, au sol. Au chapitre 6, la voiture fera un demi-tour autour de lui.
Contrôle : la voiture a tourné sur place, autour de son pivot, puis elle est revenue à sa place. N'enregistrez pas `L_Plateau` si vous l'avez changé par erreur.

### Réparer un asset : le Modeling Mode
Les pièces fautives du matin se réparent dans Unreal Engine, sans repasser par Blender. Le Modeling Mode regroupe des outils qui modifient les assets. Vous en utilisez trois, et aucun ne modélise : ils corrigent.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_modeling_mode_xform_palette_unreal.jpg"
caption: "Figure 2.35 : Le Modeling Mode, palette XForm : les outils Transform, Align, Pivot, PivotAct et BakeRS."
title: "Le Modeling Mode, palette XForm"
---
Le Modeling Mode s'ouvre depuis le menu des modes, dans la barre d'outils. Ses outils sont rangés en palettes.

La palette *XForm* regroupe les outils de transformation. *Pivot* est l'outil *Edit Pivot*.
```

### Le pivot d'un asset : Edit Pivot
Le pivot temporaire du chapitre 1 (`Alt` + clic molette) ne dure que le temps d'une manipulation. Pour déplacer le pivot d'un asset pour de bon, le Modeling Mode propose l'outil *Edit Pivot*.

*Edit Pivot* modifie **l'asset** : le maillage est décalé pour que le pivot tombe au nouvel endroit. Toutes les copies de cet asset, dans tous les niveaux, changent avec lui.

Les boutons placent le pivot sur la boîte qui entoure la pièce : *Center* au centre, *Bottom* au centre du dessous, et ainsi de suite. Vous pouvez aussi glisser le gizmo à la main, ou l'aimanter sur une surface.

![Figure 2.36 : L'outil Edit Pivot sur la roue fautive. Le gizmo du pivot, déplaçable ; à gauche, les boutons Center, Bottom, Top, Left, Right, Front, Back et World Origin ; en bas de la vue, Accept et Cancel.](assets/images/placeholder_edit_pivot_tool_unreal.jpg)

### Recette · Recentrer le pivot de la roue fautive
Dans `L_Essai_Import`, la roue `SM_Roue_Pivot` tourne autour de l'origine de la voiture.
- **1.** Sélectionnez-la et faites-la tourner : elle décrit un grand cercle. `Ctrl + Z`.
- **2.** Passez en Modeling Mode, palette *XForm*, outil *Pivot*.
- **3.** Cliquez sur *Center* : le gizmo saute au centre de la roue, sur son axe.
- **4.** Cliquez sur *Accept*, ou appuyez sur `Entrée`.
- **5.** Revenez au mode de sélection, puis faites tourner la roue autour de Y. `Ctrl + Z`.
Contrôle : la roue tourne sur son axe, sans se déplacer.

> [!WARNING]
> N'utilisez jamais *Edit Pivot* sur un asset partagé par plusieurs pièces, comme le pneu de la roue USD et de sa copie : toutes les copies bougeraient. Jamais non plus sur un asset d'Epic, comme la ConceptCar. Ne le confondez pas avec *Set as Pivot Offset* (clic droit sur l'acteur, menu *Pivot*), qui ne change que la position du gizmo dans l'éditeur.

### Retourner des normales : l'outil Normals
L'outil *Normals* (bouton *Nrmls*) recalcule ou répare les normales d'un asset. Sa case *Invert Normals* retourne toutes les faces : l'endroit devient l'envers. C'est le remède au rétroviseur creux du matin.

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_modeling_mode_normals_tool_unreal.jpg"
caption: "Figure 2.37 : L'outil Normals du Modeling Mode, palette Attribs : les cases Recompute Normals, Fix Inconsistent Normals et Invert Normals, puis Accept."
title: "L'outil Normals"
---
L'outil *Normals* est dans la palette *Attribs* du Modeling Mode.

*Fix Inconsistent Normals* retourne seulement les faces qui contredisent leurs voisines : utile quand une partie de la pièce est à l'envers.
```

### Recette · Remettre le rétroviseur à l'endroit
Dans `L_Essai_Import`, sélectionnez `SM_Retro_Normales`, le rétroviseur creux.
- **1.** Modeling Mode, palette *Attribs*, outil *Nrmls*.
- **2.** Cochez *Invert Normals* : l'aperçu montre la coque pleine.
- **3.** Cliquez sur *Accept*.
Contrôle : le rétroviseur a la même apparence que `SM_Retro_OK`, sous tous les angles.

### L'échelle des pièces : toujours 1
Chaque acteur doit garder une *Scale* de 1, 1, 1 dans *Details*. Au chapitre 3, les finitions se projettent dans l'espace de chaque pièce : une échelle de 1,2 sur un acteur étirerait son grain de 20 %, et une échelle différente selon les axes le déformerait.

Une taille à corriger se corrige donc à l'import (*Offset Uniform Scale*, section 1), ou se fige dans l'asset avec l'outil *Bake Transform* du Modeling Mode.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_bake_transform_tool_unreal.jpg"
caption: "Figure 2.38 : L'outil Bake Transform (bouton BakeRS) du Modeling Mode : Bake Rotation, Bake Scale sur Bake Full Scale, Recenter Pivot, puis Accept."
title: "Bake Transform"
---
*Bake Transform* (bouton *BakeRS*, palette *XForm*) intègre la rotation et l'échelle de l'acteur dans l'asset : l'acteur repasse à une *Scale* de 1 et une rotation de 0, et la pièce ne change pas d'aspect.

Comme *Edit Pivot*, il modifie l'asset : jamais sur un asset partagé par plusieurs pièces, ni sur un asset d'Epic.
```

### Recette · Vérifier l'échelle d'une hiérarchie
Dans `L_Essai_Import`, dans l'Outliner :
- **1.** Sélectionnez `Roue_USD` et `Roue_USD_Droite`, puis `Ctrl + Maj + D` : tous leurs descendants s'ajoutent à la sélection.
- **2.** Dans *Details*, lisez *Scale* : 1, 1, 1 partout. Une valeur remplacée par *Multiple Values* signale au moins un acteur à l'échelle différente.
- **3.** S'il y en a un, cherchez-le en sélectionnant les acteurs un par un, puis corrigez-le avec *BakeRS*.
Contrôle : *Scale* vaut 1, 1, 1 sur les deux roues et leurs pièces. Vous referez ce contrôle sur la Yaris, en atelier.

### Fusionner : Merge Actors
Plusieurs pièces qui ne bougeront jamais séparément peuvent devenir une seule : un seul acteur, un seul asset. Chaque matériau garde son emplacement dans l'asset fusionné.

*Actor > Merge Actors* ouvre la fenêtre de fusion. Le type *Merge* assemble les maillages sélectionnés en un nouvel asset. *Pivot Type* choisit son pivot : *Automatic* (celui du premier acteur), *World Origin* ou *Custom*, à une position que vous tapez. *Replace Source Actors* remplace les acteurs d'origine par le nouvel acteur.

![Figure 2.39 : La fenêtre Merge Actors, type Merge, réglée pour le pneu et la jante de la roue USD : Pivot Type sur Custom, la position du centre de la roue, Replace Source Actors coché.](assets/images/placeholder_merge_actors_window_unreal.jpg)

### Recette · La roue USD en une pièce
Une roue qui tournera d'un bloc peut devenir un seul asset, avec son pivot au centre.
- **1.** Sélectionnez `Roue_USD` et lisez sa *Location* dans *Details* : X = 127,8 cm, Y = −75,8 cm, Z = 31,1 cm.
- **2.** Sous `Roue_USD`, sélectionnez `Pneu_USD` et `Jante_USD`.
- **3.** *Actor > Merge Actors*, type *Merge*. *Pivot Type* : *Custom* ; tapez la position lue à l'étape 1. Cochez *Replace Source Actors*.
- **4.** Cliquez sur *Merge Actors* ; nommez l'asset `SM_Roue_USD`, dans le dossier `TRL01/Yaris/Polygonal/Essais`.
- **5.** Renommez le nouvel acteur `Roue_Fusionnee` (`F2`) et glissez-le sur `Roue_USD`.
Contrôle : un seul acteur pour la roue gauche, son gizmo au centre de la roue ; un seul asset `SM_Roue_USD`, avec les emplacements du pneu et de la jante.

### Ranger le Content Browser
Les assets sont rangés par origine : `Yaris/Polygonal` pour ce qui vient de Blender et de l'USD, `Echantillons` pour les données d'essai. Les essais du matin ont servi : le dossier `Essais` peut être vidé, sauf si vous voulez garder vos pièces réparées.

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_content_browser_ch2_folders_unreal.jpg"
caption: "Figure 2.40 : Le Content Browser rangé : TRL01/Yaris/Polygonal, avec les assets SM_ de la Yaris ; TRL01/Echantillons, avec NIST_CTC02 et NIST_CTC02_STEP ; ConceptCar, intact."
title: "Un dossier par origine"
---
Après un déplacement ou une suppression, faites un clic droit sur `TRL01`, puis *Update Redirector References*, comme au chapitre 1.

Les maillages de la CAO gardent le nom de la pièce, sans préfixe : ne les renommez pas.
```

> [!WARNING]
> Ne renommez pas les assets importés par Datasmith. C'est une exception assumée à la nomenclature du chapitre 1 : le réimport retrouve ces assets par leur nom, et un asset renommé risque d'être recréé en double. Le préfixe `SM_` s'applique aux assets que vous créez, comme `SM_Roue_USD`, et à ceux de Blender, nommés dès l'export.

> [!NOTE]
> **Ailleurs.** La même méthode prépare la porte coulissante d'un train, le train d'atterrissage d'un avion qui se replie, ou la molette d'un appareil photo qui tourne sur son axe.

```quiz
question: "Vous corrigez le pivot de Pneu_USD avec Edit Pivot. Le pneu de la copie droite bouge aussi. Pourquoi ?"
options:
  - "Ils sont dans le même dossier"
  - "Ils ont le même parent"
  - "Ils partagent le même asset"
  - "Nanite est actif sur eux"
correctIndices:
  - 2
explanation: "Edit Pivot modifie l'asset. La roue gauche et sa copie utilisent le même asset de pneu : elles changent toutes les deux. Pour faire tourner une pièce partagée, on la place sous un acteur pivot, qui laisse l'asset intact."
```

```quiz
question: "Une pièce importée est 20 % trop grande. Comment la corriger sans gêner les finitions du chapitre 3 ?"
options:
  - "Taper 0,8 dans le champ Scale de l'acteur"
  - "La réimporter avec Offset Uniform Scale, ou figer l'échelle dans l'asset avec Bake Transform"
  - "Lui appliquer Edit Pivot, bouton Center"
  - "La fusionner avec une autre pièce par Merge Actors"
correctIndices:
  - 1
explanation: "Les finitions du chapitre 3 se projettent dans l'espace de chaque pièce : une échelle laissée sur l'acteur les étirerait. La taille se corrige à l'import, ou se fige dans l'asset avec Bake Transform, et l'acteur garde une Scale de 1."
```

```quiz
question: "Pour la roue droite, pourquoi tourner les pièces de la copie de 180° autour de Z plutôt que de la retourner par une Scale Y de −1 ?"
options:
  - "Parce qu'une échelle négative est interdite par Unreal Engine"
  - "Pour que le marquage du flanc reste lisible, que l'échelle reste à 1 et qu'une même rotation fasse tourner les deux roues dans le même sens"
  - "Pour que Nanite accepte la roue"
  - "Pour que la roue droite soit plus légère"
correctIndices:
  - 1
explanation: "Une échelle négative ferait une roue en miroir : marquage illisible, finitions retournées, et une roue qui tournerait à l'envers. La rotation de 180° garde la même roue, à l'échelle 1, tournée vers l'extérieur."
```

> [!CAUTION]
> **Défi.** Importez de nouveau `TRL01_ch2_diag_roue_pivot.fbx`, sous le nom `SM_Roue_Pivot_B`. Au lieu d'*Edit Pivot*, utilisez l'outil *Pivot Actor* (bouton *PivotAct*, palette *XForm*) : sélectionnez la roue, placez le gizmo au centre de la roue, puis *Accept*. Un acteur vide est créé, parent de la roue. Faites-le tourner autour de Y. Laquelle des deux méthodes garde l'asset intact ?

## 4. Nanite et pièces transparentes

### Où l'on en est
Vos pièces sont propres et rangées. Il reste à les rendre légères à afficher, même très finement tessellées. C'est le rôle de Nanite, vu en théorie au chapitre 1. Dans cette section, vous le contrôlez sur le plateau, vous l'activez sur la pièce du NIST, et vous apprenez pourquoi les pièces transparentes restent à part.

### Nanite en pratique
Nanite affiche des maillages de millions de triangles en ne calculant que ce que l'écran peut montrer : beaucoup de triangles de près, peu de loin. Pour l'imagerie, c'est ce qui permet de garder une voiture complète ou une CAO finement tessellée sans ralentir la vue.

Nanite s'active asset par asset :
- **la ConceptCar** n'est pas en Nanite : avec environ 125 000 triangles, elle s'en passe très bien ;
- **les assets importés par Interchange** sont en Nanite si *Build Nanite* était coché, ce qui est le cas par défaut ;
- **la fenêtre de Datasmith** n'a pas cette option : la pièce du NIST arrive sans Nanite.

### Activer Nanite sur plusieurs assets
Nanite s'active dans le Content Browser, sur plusieurs assets à la fois, ou dans le *Static Mesh Editor*, pour un seul. Activez-le seulement sur vos propres assets, jamais sur ceux d'Epic.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_content_browser_nanite_enable_unreal.jpg"
caption: "Figure 2.41 : Le clic droit sur une sélection de Static Mesh, dans le Content Browser : Nanite > Enable."
title: "Dans le Content Browser"
---
Sélectionnez les maillages, faites un clic droit, puis *Nanite > Enable*. *Disable*, dans le même menu, le désactive.

Pour ne sélectionner que les maillages d'un dossier, filtrez le Content Browser sur *Static Mesh*.
```

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_static_mesh_nanite_settings_unreal.jpg"
caption: "Figure 2.42 : Le Static Mesh Editor d'une pièce du NIST, rubrique Nanite Settings : Enable Nanite Support, Fallback Target, Fallback Relative Error, et le bouton Apply Changes."
title: "Dans le Static Mesh Editor"
---
Dans le *Static Mesh Editor*, la rubrique *Nanite Settings* porte la case *Enable Nanite Support*.

Après un changement, cliquez sur *Apply Changes* : Unreal Engine reconstruit l'asset.
```

### Voir Nanite
Le menu des modes d'affichage de la vue 3D propose *Nanite Visualization*, avec plusieurs vues. Trois servent tous les jours :
- *Mask* : en vert, ce que Nanite dessine ; en rouge, le reste ;
- *Triangles* : chaque triangle d'une couleur, pour voir la densité ;
- *Clusters* : les groupes de triangles que Nanite affiche ou simplifie selon la distance.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_viewport_nanite_visualization_menu_unreal.jpg"
caption: "Figure 2.43 : Le menu des modes d'affichage de la vue 3D : Nanite Visualization et ses vues, dont Overview, Mask, Triangles et Clusters."
title: "Le menu Nanite Visualization"
---
Le menu des modes d'affichage est celui de *Lit* et *Wireframe*, en haut de la vue 3D.

Pour revenir à la vue normale, choisissez *Lit* (`Alt + 4`).
```

### Recette · Nanite sur la pièce du NIST
- **1.** Ouvrez `L_Plateau` et passez en *Nanite Visualization > Mask* : la ConceptCar est rouge. Elle n'est pas en Nanite, et n'en a pas besoin.
- **2.** Ouvrez `L_Echantillons`, toujours en vue *Mask* : les deux imports de CTC-02 sont rouges.
- **3.** Dans le Content Browser, ouvrez `Echantillons/NIST_CTC02`, puis *Geometries*. Filtrez sur *Static Mesh* et sélectionnez tous les maillages (`Ctrl + A`). Clic droit, *Nanite > Enable*. Faites de même dans `NIST_CTC02_STEP`.
- **4.** Passez en vue *Triangles*, puis éloignez-vous et rapprochez-vous de la pièce.
Contrôle : les deux pièces sont vertes en *Mask*. En *Triangles*, la densité diminue quand vous vous éloignez.

![Figure 2.44 : La vue Mask. À gauche, L_Plateau : la ConceptCar en rouge, hors de Nanite. À droite, L_Echantillons après la recette : les deux pièces du NIST en vert.](assets/images/placeholder_nanite_mask_plateau_echantillons_unreal.jpg)

### Ce que Nanite ne dessine pas
Nanite dessine les matériaux opaques et masqués (*Masked*), comme une grille ajourée. Il ne dessine pas les matériaux **translucides**, comme un verre clair ou une optique. Si un seul emplacement d'une pièce Nanite reçoit un matériau translucide, toute la pièce quitte Nanite : l'*Output Log* affiche un avertissement, et Unreal Engine la dessine avec son maillage de repli, simplifié. La règle est donc simple : **pas de Nanite sur les pièces transparentes, et les verres dans des pièces à part.**

La ConceptCar contourne la question : ses vitres portent un matériau opaque, noir et brillant, qui imite un verre sombre. Une vraie voiture de production a des verres transparents. C'est le cas de la Yaris de l'atelier : ses verres sont déjà séparés, dans trois assets, que vous sortirez de Nanite.

### Le maillage de repli
Chaque asset Nanite garde un **maillage de repli** (*fallback*), simplifié. Unreal Engine s'en sert quand Nanite ne peut pas dessiner la pièce. Par défaut, il sert aussi au ray tracing : les reflets et les ombres ray tracés d'une pièce Nanite sont calculés sur ce maillage simplifié.

Pour une pièce de premier plan dont un reflet ou une ombre montre des facettes, réglez dans *Nanite Settings* : *Fallback Target* sur *Relative Error*, puis *Fallback Relative Error* plus petit que 1, la valeur par défaut. À 0, le repli garde tout le maillage.

![Figure 2.45 : La pièce CTC-02 dans le Static Mesh Editor. À gauche, le maillage Nanite complet ; à droite, son maillage de repli, affiché par Show > Nanite Fallback.](assets/images/placeholder_nanite_fallback_comparison_unreal.jpg)

### Consignes · Lire le repli
À vous, sur le maillage de CTC-02 : ouvrez-le dans le *Static Mesh Editor*, lisez sa rubrique *Nanite Settings*, puis notez le nombre de triangles affiché en haut à gauche, avec et sans *Show > Nanite Fallback* (`Ctrl + N`).
Contrôle : vous savez dire combien de triangles garde le maillage de repli.

> [!NOTE]
> Le chapitre 4 revient sur ce point avec l'éclairage : si une ombre ou un reflet montre des facettes sur une pièce lisse, pensez au maillage de repli.

> [!NOTE]
> **Ailleurs.** La maquette numérique complète d'un train, avec ses millions de triangles, s'affiche en Nanite. Les hublots d'une cabine d'avion, l'écran d'un appareil photo ou la vitre d'un four gardent leur verre hors de Nanite.

```quiz
question: "Pourquoi garder les glaces des phares d'une voiture hors de Nanite ?"
options:
  - "Elles ont trop peu de triangles pour Nanite"
  - "Leur matériau est translucide, et Nanite ne dessine pas le translucide"
  - "Nanite ne gère pas les pièces venues de Blender"
  - "Elles sont trop petites pour être vues"
correctIndices:
  - 1
explanation: "Nanite dessine les matériaux opaques et masqués. Une pièce en Nanite qui reçoit un matériau translucide quitte Nanite, avec un avertissement, et s'affiche avec son maillage simplifié. Hors de Nanite, elle garde toute sa géométrie."
```

```quiz
question: "En vue Nanite Visualization > Mask, la ConceptCar apparaît en rouge. Qu'est-ce que cela signifie ?"
options:
  - "Elle a une erreur de normales"
  - "Elle a trop de triangles"
  - "Elle n'est pas dessinée par Nanite"
  - "Son matériau est manquant"
correctIndices:
  - 2
explanation: "La vue Mask montre en vert ce que Nanite dessine, en rouge le reste. La ConceptCar n'a pas Nanite activé : avec environ 125 000 triangles, elle n'en a pas besoin."
```

```quiz
question: "Par défaut, sur quel maillage le ray tracing calcule-t-il les reflets d'une pièce Nanite ?"
options:
  - "Sur sa géométrie Nanite complète"
  - "Sur son maillage de repli"
  - "Sur la surface CAO d'origine"
  - "Sur un maillage recalculé à chaque image"
correctIndices:
  - 1
explanation: "Par défaut, le ray tracing utilise le maillage de repli des pièces Nanite. Pour une pièce de premier plan, Fallback Relative Error plus petit donne un repli plus fidèle."
```

> [!CAUTION]
> **Défi.** Sur le maillage de CTC-02, réglez *Fallback Target* sur *Relative Error*, puis comparez le nombre de triangles du repli pour *Fallback Relative Error* à 1, puis à 0,2. Notez la valeur qui garde des perçages ronds sans trop alourdir l'asset.

### Atelier · La Yaris en production
Vous êtes imageur dans une agence. Le constructeur vous livre sa Yaris : dix millions de triangles, une hiérarchie, des verres transparents. Demain, l'équipe matériaux doit pouvoir l'habiller sans rien réparer. Vous avez 55 minutes pour la livrer, dans `L_Yaris`, sur le plateau, à la place de la ConceptCar.

Aucun geste nouveau : tout a été vu dans les sections 1 à 4. L'import a tourné pendant le déjeuner ; s'il a échoué, relancez-le tout de suite, avec la recette de la section 2.

### Ce que l'import a créé
Dans l'Outliner, la racine `TRL01_Yaris` porte toute la voiture. Chaque acteur porte le nom de sa pièce, sans préfixe ; chaque asset, dans `Yaris/Polygonal`, porte le préfixe `SM_` :
- `Carrosserie`, `Garnitures`, `Vitrages`, `Phares`, `Glaces_Phares`, `Feux_Arriere`, `Glaces_Feux_Arriere` et `Interieur` : un acteur et un asset chacun ;
- `Roue_AVG`, `Roue_AVD`, `Roue_ARG` et `Roue_ARD` : quatre acteurs sans géométrie, au centre de chaque roue, comme `Roue_USD` ;
- sous chaque roue, son pneu, sa jante et son frein : `Pneu_AVG`, `Jante_AVG`, `Frein_AVG`, et ainsi de suite.

Les quatre pneus partagent un seul asset, `SM_Pneu`. Les emplacements de matériaux portent déjà les noms que le chapitre 3 attend : `Peinture`, `Chrome`, `Verre_Clair`, `Pneu`…

![Figure 2.46 : La Yaris importée dans L_Yaris, sur le plateau, à la place de la ConceptCar. À droite, l'Outliner : TRL01_Yaris dépliée, avec Carrosserie, Garnitures, Vitrages, les phares, les feux, Interieur et les quatre roues.](assets/images/placeholder_yaris_import_into_level_unreal.jpg)

### Consignes · Vérifier et placer la Yaris
À vous, en volant autour de la voiture (clic droit maintenu, `Z` `Q` `S` `D`) :
- l'échelle : ouvrez `SM_Pneu` dans le *Static Mesh Editor* : *Approx Size* donne 62,2 cm de diamètre ;
- la hiérarchie : sélectionnez `Roue_AVG` ; sa *Location* est X = 127,8 cm, Y = −75,8 cm, Z = 31,1 cm ;
- l'orientation : l'avant de la voiture regarde vers +X, le volant est à gauche, du côté des Y négatifs ;
- le lissage : en vue *Lit*, les reflets glissent sur la carrosserie, sans facettes ;
- la place : sélectionnez `TRL01_Yaris` ; sa *Location* et sa *Rotation* valent 0, comme celles de la ConceptCar. La Yaris est à sa place sur le plateau, sans rien taper : son repère et celui du monde coïncident. Si vous l'avez déplacée par erreur, remettez ces valeurs à 0 ;
- l'échelle des acteurs : `TRL01_Yaris` sélectionnée, `Ctrl + Maj + D`, puis *Scale* : 1, 1, 1 partout.
Contrôle : une Yaris juste sur les six points, posée sur le plateau.

> [!NOTE]
> L'origine de la Yaris est au sol, au milieu de l'empattement, entre les roues avant et arrière, et non au milieu de la carrosserie : l'avant est à 208,3 cm de l'origine, l'arrière à 185,9 cm. C'est autour de cette origine qu'elle tournera au chapitre 6.

### Consignes · Les roues
Faites tourner `Roue_AVG`, puis `Roue_AVD` : *Rotation* Y à `-360`. Les deux roues avancent dans le même sens, pour la même valeur. Sélectionnez `Pneu_AVD` : sa *Rotation* vaut 180° sur Z, et sa *Scale* 1, 1, 1, comme votre roue USD droite. Remettez les rotations à 0.
Contrôle : les quatre roues tournent sur leur axe, dans le même sens, puis reviennent à 0.

![Figure 2.47 : Roue_AVG à −90° sur Rotation Y : le pneu, la jante et le disque ont tourné d'un quart de tour. Dans Details, Pneu_AVD : Rotation Z = 180°.](assets/images/placeholder_yaris_roue_pivot_rotation_unreal.jpg)

### Consignes · Nanite et les verres
Passez en vue *Mask* : toute la Yaris est verte, verres compris, car l'import a activé Nanite partout. Dans `Yaris/Polygonal`, sélectionnez `SM_Vitrages`, `SM_Glaces_Phares` et `SM_Glaces_Feux_Arriere`, puis *Nanite > Disable*.
Contrôle : en *Mask*, les vitrages et les glaces sont rouges, et seulement eux.

![Figure 2.48 : La Yaris en vue Mask, après les consignes : tout est vert, sauf les vitrages, les glaces des phares et celles des feux arrière, en rouge.](assets/images/placeholder_yaris_nanite_transparent_parts_unreal.jpg)

### Consignes · La liste de contrôle
Votre Yaris est livrable quand ces huit points sont justes :
1. la Yaris est complète dans `L_Yaris`, à la place de la ConceptCar, et la ConceptCar n'est plus dans ce niveau ;
2. tous les acteurs ont une *Scale* de 1, 1, 1 ;
3. les quatre roues tournent dans le même sens pour une même *Rotation* Y, puis sont revenues à 0 ;
4. Nanite est actif sur toutes les pièces opaques, et inactif sur les vitrages et les glaces ;
5. les assets de la Yaris sont tous dans `Yaris/Polygonal`, et rien d'autre de la Yaris n'est ailleurs ;
6. `L_Plateau` n'a pas changé : la ConceptCar y est toujours, et aucun asset d'Epic n'a été modifié ;
7. l'échantillon du NIST est dans `L_Echantillons`, en Nanite ;
8. tout est enregistré (*File > Save All*).
Pour finir, montrez à votre voisin la vue *Mask*, puis une roue qui tourne, annulée. Seul en salle ? Comparez votre vue *Mask* à la figure 2.48, puis montrez la roue qui tourne au formateur.

![Figure 2.49 : La Yaris livrée sur le plateau, en vue Lit, de trois quarts avant gauche.](assets/images/placeholder_yaris_ch2_livree_unreal.jpg)

### Consignes · Pour aller plus haut
Votre liste est complète ? Passez aux paliers :
- **★ :** sur `SM_Carrosserie`, réglez *Fallback Target* sur *Relative Error*, comparez les triangles du repli à 1, puis à 0,2, et regardez le reflet d'une portière dans le pare-brise. Puis le défi de la section 3 avec l'outil *Pivot Actor*.
- **★★ :** les quatre pièces du NIST ci-dessous, dans `L_Echantillons`.
  - Importez-les en STEP AP242 dans un dossier `Echantillons/NIST_FTC`.
  - Comparez deux tessellations sur la pièce la plus courbe, puis activez Nanite.
  - Rangez les quatre pièces côte à côte : chacune arrive à sa propre origine, et elles se superposent à l'import.

  Aucune modélisation : on importe, on règle, on range.
Contrôle : chaque palier se vérifie en vue *Mask* et dans le Content Browser.

```resource
title: "Palier ★★ : les pièces du NIST en STEP AP242"
description: "Les pièces d'essai FTC-07, FTC-08, FTC-09 et FTC-10 (Fully-Toleranced Test Cases) du projet MBE PMI Validation and Conformance Testing du NIST, en STEP AP242, en millimètres. Ces quatre pièces mécaniques sont conçues pour s'assembler, mais chacune est livrée à sa propre origine. Les modèles du NIST s'utilisent sans restriction ; le fichier LISEZMOI cite leur source."
fileName: "TRL01_ch2_nist_step.zip (taille à venir)"
downloadUrl: "https://github.com/M-Juguet/VIVFormation_Support_UnrealEngineImagery/releases/download/exercices/TRL01_ch2_nist_step.zip"
```

### Les paquets de secours
Le corrigé du chapitre sert aussi de point de départ au chapitre 3. Il existe en deux paquets, un par fil : le projet de la semaine, public, et la Yaris, protégée. Copiez le premier, puis le second : la Yaris s'appuie sur le dossier du premier.

```resource
title: "Paquet de secours : le projet en fin de chapitre 2"
description: "Le dossier TRL01 à la fin du chapitre 2, sans la Yaris : les échantillons du NIST et le niveau L_Echantillons, avec le corrigé L_Echantillons_Corrige. À copier dans le dossier Content du projet, éditeur fermé. La ConceptCar n'y est pas : elle reste celle de votre projet."
fileName: "TRL01_ch3_secours.zip (taille à venir)"
downloadUrl: "https://github.com/M-Juguet/VIVFormation_Support_UnrealEngineImagery/releases/download/exercices/TRL01_ch3_secours.zip"
```

```resource
title: "Paquet de secours : la Yaris en fin de chapitre 2"
description: "Le dossier TRL01 avec seulement la Yaris : TRL01/Yaris, le niveau de travail L_Yaris prêt à l'emploi et son corrigé L_Yaris_Corrige. À copier après le paquet du projet, éditeur fermé. Archive protégée : le formateur vous donne le mot de passe en séance. Ouvrez-la avec 7-Zip."
fileName: "TRL01_ch3_secours_yaris.7z (taille à venir)"
downloadUrl: "https://drive.google.com/drive/folders/TRL01_YARIS_A_DEFINIR"
```

> [!WARNING]
> Ne copiez un paquet de secours que si vous repartez du corrigé : il remplace les assets du même nom, donc votre propre travail. Si vous gardez votre travail, regardez le corrigé sur l'écran du formateur. Dans le paquet, les Datasmith Scenes pointent vers un fichier source qui n'est pas sur votre poste : pour un réimport, utilisez *Reimport With New File*.

### Pour ceux qui avancent vite
Chaque section propose un défi, et l'atelier deux paliers. En voici d'autres, par secteur :
- **Ferroviaire :** écrivez, pour un collègue qui modélise un siège de train dans Blender, la recette d'export complète : réglages, unité, repère, noms, origines, faces à l'endroit. Elle vous servira de mémo.
- **Aéronautique :** retessellez les quatre pièces du NIST à la même *Chord Tolerance*, puis comparez leurs nombres de triangles et repérez en *Wireframe* les zones les plus denses, comme on le ferait pour les ferrures d'une cabine.
- **Design produit :** dans un niveau d'essai, faites tourner la roue USD fusionnée sur elle-même, comme un objet sur un plateau de présentation.
- **USD :** ouvrez la roue dans le *USD Stage Editor* sans l'importer, et comparez avec l'import.

### Ce que vous avez en main
En fin de chapitre, votre projet contient :
- `L_Plateau` inchangé, avec la ConceptCar, que vous savez lire dans le *Static Mesh Editor* ;
- `L_Echantillons`, avec la pièce CTC-02 du NIST, importée depuis CATIA et depuis STEP, réimportée et en Nanite ;
- `L_Essai_Import`, avec vos pièces de diagnostic réparées et la roue USD ;
- `L_Yaris`, avec la Yaris de production à la place de la ConceptCar : sa hiérarchie, ses roues qui tournent, Nanite sur ses pièces opaques et ses verres hors de Nanite ;
- une *Scale* de 1 sur tous les acteurs, pour les finitions projetées du chapitre 3 ;
- des assets rangés par origine, avec des matériaux encore provisoires.

Au chapitre 3, la ConceptCar s'habille de vos propres matériaux : peinture multicouche, métal, caoutchouc, verre. En mise en situation, la même bibliothèque habillera la Yaris, emplacement par emplacement.
