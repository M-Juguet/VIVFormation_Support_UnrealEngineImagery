## 1. Valider les angles : High Resolution Screenshot

> [!NOTE]
> Ce chapitre part du plateau `L_Plateau`, de la ConceptCar habillée (chapitre 3) et des caméras réglées ce matin (chapitre 5). Il réutilise le Content Browser, la nomenclature et le pivot d'un acteur (chapitre 1), la capture de scène du chapitre 4 et le pilotage des caméras (chapitre 5) : ils servent ici sans être redits. Il apporte les réglages de la capture, le Sequencer, l'animation, la Movie Render Queue et les passes de rendu. Une mise en situation sur la Yaris, à la section 3, anime les roues d'une voiture de production. Les captures et les libellés correspondent à Unreal Engine 5.8, avec l'interface en anglais.

### Où l'on en est
Le plateau du projet de base, ouvert au jour 1, porte la ConceptCar. Vous l'avez habillée au jour 3, éclairée au jour 4, puis cadrée ce matin par quatre images composées : `CAM_Heros`, `CAM_Detail` et `CAM_Profil` sur le plateau, sous son ciel de jour, `CAM_Situation` au bord du parc. Cet après-midi, vous la mettez en mouvement et vous livrez ses visuels.

À la fin de l'après-midi, vous savez :
- régler *High Resolution Screenshot* pour valider un angle de vue en quelques secondes ;
- créer une Level Sequence, poser ses caméras et les monter avec la piste *Camera Cuts* ;
- animer une caméra et un objet par des clés, et choisir leur interpolation ;
- faire tourner la ConceptCar sur une tournette ;
- préparer une image fixe comme en production : une Level Sequence d'une image par caméra, mise en file dans la Movie Render Queue ;
- produire une image fixe en 4K et une courte séquence en haute définition, avec des temps de calcul courts ;
- enregistrer votre file de rendu pour la relancer ;
- comparer une image calculée avec Lumen et la même au *Path Tracer* ;
- exporter une image EXR multicouche avec des passes de rendu ;
- nommer et livrer vos fichiers ;
- en mise en situation : faire tourner les roues de la Yaris par sa hiérarchie.

En fin de journée, vous livrez quatre fichiers : l'image héros, la vidéo de présentation, l'image de détail et une image pour la retouche. Les voici, tels que le corrigé les produit.

![Figure 6.1 : Le but du chapitre : les livrables du corrigé. En haut, l'image héros de la ConceptCar sur le plateau, en 4K ; au milieu, trois images de la vidéo de présentation, la tournette puis le travelling ; en bas, l'image EXR et trois de ses couches : l'image, la profondeur et les identifiants d'objets.](assets/images/placeholder_conceptcar_visuels_cible_unreal.jpg)

```resource
title: "Paquet de secours du chapitre 6"
description: "L'état de fin du chapitre 5, fil principal : L_Plateau avec CAM_Heros, CAM_Detail et CAM_Profil réglées, L_Studio, L_Exterieur avec CAM_Situation, les matériaux et l'étalonnage. Utilisez-le seulement si votre projet n'est pas exploitable, avec la recette ci-dessous. Il ne contient ni la ConceptCar ni le cyclo, qui sont du contenu d'Epic : s'ils manquent, copiez-les de nouveau depuis TRL01_PhotoStudio, comme au chapitre 1."
fileName: "TRL01_ch6_secours.zip (taille à venir)"
downloadUrl: "https://github.com/M-Juguet/VIVFormation_Support_UnrealEngineImagery/releases/download/exercices/TRL01_ch6_secours.zip"
```

```resource
title: "Paquet de secours de la mise en situation"
description: "L'état de fin du chapitre 5 pour la Yaris : L_Yaris avec la voiture habillée, sa hiérarchie et ses roues, et les caméras du plateau copiées. Archive protégée : le formateur vous donne le mot de passe en séance. Elle s'installe après le paquet de secours du chapitre, s'il a servi, avec la recette ci-dessous. Elle ne sert qu'à la mise en situation de la section 3."
fileName: "TRL01_ch6_secours_yaris.7z (taille à venir)"
downloadUrl: "https://drive.google.com/drive/folders/TRL01_YARIS_A_DEFINIR"
```

```resource
title: "Corrigé du chapitre 6"
description: "L'état de fin du chapitre : le niveau L_Plateau_Presentation_Corrige avec la séquence LS_Plateau_Presentation_Corrige, les séquences d'une image LS_Fixe_Heros_Corrige, LS_Fixe_Detail_Corrige et LS_Fixe_Profil_Corrige, le graphe MRG_TRL01_Passes_Corrige et la file de rendu MRQ_TRL01_Livrables_Corrige. Éditeur fermé, extrayez l'archive et copiez le dossier TRL01 dans Content. Les noms finissent par _Corrige : ils n'écrasent pas votre travail."
fileName: "TRL01_ch6_corrige.zip (taille à venir)"
downloadUrl: "https://github.com/M-Juguet/VIVFormation_Support_UnrealEngineImagery/releases/download/exercices/TRL01_ch6_corrige.zip"
```

### Recette · Le point de départ
Vous repartez du projet de ce matin.
- **1.** Ouvrez votre projet `TRL01_Imagerie`, puis le niveau `L_Plateau`.
- **2.** Dans l'Outliner, retrouvez `CAM_Heros`, `CAM_Detail` et `CAM_Profil`.
Contrôle : les trois caméras sont dans l'Outliner, avec leurs réglages du chapitre 5. Si elles manquent, le paquet de secours vous remet au point de départ.

### Recette · Installer le paquet de secours, si besoin
Seulement si votre projet n'est pas exploitable : le paquet remplace vos fichiers qui portent le même nom. Faites-le pendant le déjeuner, éditeur fermé : une fois la séance lancée, la bascule coûte cinq minutes.
- **1.** Téléchargez `TRL01_ch6_secours.zip` dans `C:\TRL01\Exercices\ch6\`. Clic droit sur l'archive, *Extraire tout*.
- **2.** Éditeur fermé, copiez le dossier `TRL01` extrait dans le dossier `Content` de votre projet, en remplaçant les fichiers.
- **3.** Pour la mise en situation seulement, et toujours après le paquet précédent : téléchargez `TRL01_ch6_secours_yaris.7z` dans le même dossier. Clic droit sur l'archive, *7-Zip* > *Extraire les fichiers...* ; sous Windows 11, ce menu est dans *Afficher d'autres options*. Tapez le mot de passe que le formateur vous a donné, puis copiez le dossier `TRL01` extrait dans `Content`, en remplaçant les fichiers.
- **4.** Rouvrez le projet, puis `L_Plateau`.
Contrôle : les trois caméras du plateau sont dans l'Outliner. Les corrigés du chapitre s'installent de la même façon.

### Valider avant de calculer
Avant de lancer un rendu de plusieurs minutes, on valide l'angle de vue. Une capture de la vue, prise en quelques secondes, suffit pour en discuter avec un collègue ou un client.

Vous avez déjà utilisé *High Resolution Screenshot* au chapitre 4, avec ses réglages par défaut, pour garder une trace de vos éclairages. Cette section en règle les options, sur les caméras du matin.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_menu_camera_high_resolution_screenshot_unreal.jpg"
caption: "Figure 6.2 : Le menu de la caméra de la vue 3D, ouvert pendant le pilotage de CAM_Heros : dans les options, High Resolution Screenshot..."
title: "Où trouver l'outil"
---
Dans la barre de la vue 3D, ouvrez le menu de la caméra : il porte le nom de la vue, *Perspective* par défaut, ou celui de la caméra que vous pilotez.

L'entrée *High Resolution Screenshot...* est dans ses options, en bas du menu.
```

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_fenetre_high_resolution_screenshot_unreal.jpg"
caption: "Figure 6.3 : La fenêtre High Resolution Screenshot : Screenshot Size Multiplier à 2, les cases d'options, puis les boutons Capture et Open Screenshot Folder."
title: "Les réglages de la capture"
---
*Screenshot Size Multiplier* multiplie la taille de la vue, de 1 à 10. Une valeur de 2 suffit pour une validation.

La zone de capture se règle à la souris. *Capture* enregistre un PNG ; *Open Screenshot Folder* ouvre son dossier.
```

### Ce qu'il faut savoir de la capture
La capture est rapide, mais elle a des limites :
- elle reprend la vue telle qu'elle s'affiche : sans suréchantillonnage, et sans laisser à Lumen le temps de se stabiliser ;
- sa taille vaut celle de la vue, multipliée. Au-delà de 3, l'éditeur avertit que le pilote graphique peut planter ;
- les fichiers vont dans le dossier `Saved/Screenshots/WindowsEditor/` du projet ;
- la *Game View* (`G`), que vous connaissez, masque les icônes et les aides de l'éditeur : activez-la avant de capturer.
L'image finale, propre et en haute définition, passe par la Movie Render Queue, à la section 4.

### Recette · Deux captures de validation
- **1.** Dans `L_Plateau`, pilotez `CAM_Heros` (`Ctrl + Maj + P`, comme au chapitre 5), sans naviguer : chaque mouvement de souris déplacerait la caméra. Appuyez sur `G` pour la *Game View*.
- **2.** Menu de la caméra de la vue, *High Resolution Screenshot...*.
- **3.** *Screenshot Size Multiplier* : `2`. Cliquez sur *Capture*.
- **4.** Même geste avec `CAM_Detail`.
Contrôle : deux PNG dans `Saved/Screenshots/WindowsEditor/`, sans icône de l'éditeur. Corrigé : les captures de validation de l'archive des images du corrigé (section 5).

### Consignes · La vue de profil
À vous :
- pilotez `CAM_Profil` et capturez-la ;
- éjectez la caméra (*Stop Piloting Actor*), puis *Open Screenshot Folder* : vérifiez les trois PNG.
Contrôle : trois captures, une par caméra du plateau.

![Figure 6.4 : Les trois captures de validation du corrigé, côte à côte : la ConceptCar rouge cerise en vue héros, le détail en carré, et le profil gauche avec le décal de signature.](assets/images/placeholder_planche_validation_angles_unreal.jpg)

> [!WARNING]
> Des bandes noires dans la capture de `CAM_Detail` : la vue garde le rapport 1:1 de la caméra. Pour une validation, ce n'est pas gênant ; vous pouvez aussi régler la zone de capture sur l'image utile. Une capture qui ne correspond pas au cadre de la caméra : la caméra n'était pas pilotée, ou elle a bougé pendant le pilotage. Des reflets bruités sur la carrosserie ou des arêtes en escalier : c'est la limite de l'outil, et la section 4 y répond.

```quiz
question: "Vous voulez montrer un angle de vue à un collègue dans la minute. Quel outil choisissez-vous ?"
options:
  - "La Movie Render Queue"
  - "High Resolution Screenshot"
  - "Une capture d'écran de Windows"
  - "Quick Render sur une séquence"
correctIndices:
  - 1
explanation: "High Resolution Screenshot capture la vue en quelques secondes, à une taille supérieure à l'écran et sans les icônes de l'éditeur si la Game View est active. La Movie Render Queue sert à l'image finale."
```

```quiz
question: "Pourquoi l'image finale ne passe-t-elle pas par High Resolution Screenshot ?"
options:
  - "Parce que la capture ne peut pas dépasser la taille de l'écran"
  - "Parce que la capture reprend la vue telle quelle, sans suréchantillonnage ni temps de stabilisation pour Lumen"
  - "Parce que la capture ignore l'étalonnage du chapitre 5"
  - "Parce que la capture n'enregistre aucun fichier"
correctIndices:
  - 1
explanation: "La capture est la vue elle-même, agrandie. Elle suffit pour valider un angle. La Movie Render Queue calcule plusieurs échantillons par image et laisse Lumen se stabiliser : c'est elle qui produit l'image finale."
```

> [!CAUTION]
> Défis et exercices complémentaires. ★ Capturez `CAM_Situation` dans `L_Exterieur`. ★★ Une capture à fond transparent : la case *Use custom depth as mask* découpe l'image selon les objets qui écrivent dans la profondeur personnalisée. Cochez *Render CustomDepth Pass* sur l'acteur `ConceptCar` (panneau *Details*, rubrique *Rendering*), puis capturez. Cette notion n'est pas au programme.

## 2. La Level Sequence et le Sequencer

> [!NOTE]
> Cette section part du Content Browser, de la nomenclature et de la duplication d'un acteur (chapitre 1), et des caméras du chapitre 5, avec leurs principes de composition. Elle apporte la Level Sequence, la fenêtre du Sequencer, la cadence et la durée, l'ajout d'acteurs, la piste *Camera Cuts* et les caméras de la séquence.

### Ce qu'est une Level Sequence
Une Level Sequence décrit ce qui se passe dans le temps, dans un niveau : quelles caméras filment, et ce qui bouge. C'est un asset, rangé dans le Content Browser. Elle anime les acteurs du niveau sans les copier : la ConceptCar et les caméras restent celles du plateau.

On l'édite dans le Sequencer, l'éditeur de montage et d'animation d'Unreal Engine. Votre séquence de présentation s'appelle `LS_Plateau_Presentation` et se range dans `/Game/TRL01/Cinematics/`.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_cinematics_add_level_sequence_unreal.jpg"
caption: "Figure 6.5 : Le menu Cinematics de la barre d'outils, ouvert : Add Level Sequence."
title: "Créer une séquence"
---
*Cinematics > Add Level Sequence*, dans la barre d'outils, crée l'asset de la séquence et place un acteur de séquence dans le niveau.

Une fenêtre demande le nom et le dossier. Le Sequencer s'ouvre ensuite.
```

### La fenêtre du Sequencer
La fenêtre se lit de gauche à droite :
- la barre d'outils, en haut : lecture, cadence, ajout de pistes ;
- la liste des pistes, à gauche, avec le bouton *+ Track* ;
- la ligne de temps, à droite, graduée en images ;
- la tête de lecture, qui marque l'image courante ;
- les repères de la plage de lecture : vert au début, rouge à la fin.
Espace lance et arrête la lecture.

![Figure 6.6 : Le Sequencer de LS_Plateau_Presentation, annoté : la barre d'outils et sa cadence de 30 i/s, le bouton + Track, la liste des pistes, la ligne de temps, la tête de lecture, et les repères vert et rouge de la plage de lecture.](assets/images/placeholder_sequencer_interface_unreal.jpg)

### La cadence et la durée
Une nouvelle séquence dure 5 secondes, à 30 images par seconde : de l'image 0 à l'image 150. Votre séquence de présentation dure 6 secondes, soit 180 images : une durée courte, qui se calcule vite.

Pour fixer la fin, placez la tête de lecture sur l'image 180, puis appuyez sur `]` (*Set End Playback Range*). La touche `[` fixe de la même façon le début.

> [!NOTE]
> La cadence se change dans la barre d'outils du Sequencer. 30 images par seconde convient à une vidéo de présentation ; 25 images par seconde est d'usage pour une diffusion européenne. Gardez la valeur par défaut pour ce chapitre.

### Ajouter des acteurs et des caméras
Le bouton *+ Track* ajoute une piste à la séquence :
- *Actor To Sequencer* ajoute un acteur du niveau. La séquence pourra l'animer ;
- *Camera Cut Track* crée la piste *Camera Cuts*, qui dit quelle caméra filme à chaque instant.
Sur la piste *Camera Cuts*, chaque section est un plan : une caméra, de telle image à telle image.

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_sequencer_menu_track_unreal.jpg"
caption: "Figure 6.7 : Le menu + Track du Sequencer : Actor To Sequencer, et Camera Cut Track."
title: "Le menu + Track"
---
*Actor To Sequencer* propose les acteurs du niveau : tapez le début du nom pour filtrer la liste.

*Camera Cut Track* n'apparaît qu'une fois : une séquence n'a qu'une piste *Camera Cuts*.
```

### Voir le film
L'icône de caméra de la piste *Camera Cuts* active *Lock Viewport to Camera Cuts* : la vue 3D montre ce que filme la caméra du plan courant. Lancez la lecture avec Espace : vous voyez le film tel qu'il sera rendu.

![Figure 6.8 : La piste Camera Cuts de LS_Plateau_Presentation, avec deux sections : CAM_Tournette de l'image 0 à l'image 90, puis CAM_Travelling de 90 à 180. À gauche, l'icône Lock Viewport to Camera Cuts, active.](assets/images/placeholder_sequencer_camera_cuts_unreal.jpg)

### La séquence de l'après-midi
Votre séquence de présentation compte deux plans de 3 secondes :
- **Plan 1 · La tournette,** de l'image 0 à l'image 90 : `CAM_Tournette`, fixe. La ConceptCar tourne sur elle-même ;
- **Plan 2 · Le travelling,** de l'image 90 à l'image 180 : `CAM_Travelling`, à 80 cm du sol, glisse lentement le long du flanc gauche, vers l'avant, pendant que la voiture continue de tourner.
La tournette couvre toute la séquence : un demi-tour en 6 secondes. Au plan 1, la ConceptCar passe du trois quarts avant gauche au profil gauche, puis au trois quarts arrière gauche ; au plan 2, elle montre l'arrière, puis le trois quarts arrière droit et le profil droit. Cette section pose les deux caméras et monte les deux plans ; la section 3 les anime.

### Les caméras de la séquence
Vos images fixes ont leurs caméras, composées ce matin. `CAM_Heros` cadre la voiture de près, sur un tiers de l'image, avec une légère inclinaison : c'est une image composée pour rester fixe. Pendant le demi-tour, la voiture en sortirait. La séquence a donc ses propres caméras.

`CAM_Tournette` est fixe et garde la voiture entière pendant tout le mouvement. Elle suit les principes de composition du chapitre 5 :
- **la place :** sur la diagonale avant gauche du plateau, là où le mur laisse le plus de recul : à la place de `CAM_Heros`, à 11,5 m de la voiture ;
- **la hauteur :** 110 cm, plus haut que `CAM_Heros` : on voit tout le volume de la voiture, toit compris, pendant qu'elle tourne. La caméra reste presque de niveau : les verticales restent droites ;
- **la focale :** 50 mm. À 11,5 m, le cadre couvre environ 8,3 m de large. En tournant, la voiture balaie un cercle d'environ 5 m : elle occupe au plus 61 % de la largeur, et garde de l'air de chaque côté pendant tout le demi-tour. À 70 mm, elle en occuperait 86 % : trop juste ;
- **la place dans le cadre :** la voiture au centre, puisqu'elle tourne ; le sommet du mur près de la ligne des tiers du haut, le ciel au-dessus.
Elle naît d'une copie de `CAM_Heros` : elle en garde le capteur 16:9 et l'exposition de plein jour, avec sa compensation à 0. Vous changez ensuite sa hauteur, son orientation, sa focale et sa mise au point, avec les gestes du chapitre 5.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_cam_tournette_cadre_unreal.jpg"
caption: "Figure 6.9 : La vue pilotée de CAM_Tournette sur la grille des tiers : la ConceptCar au centre, de l'air de chaque côté, le sommet du mur près du tiers haut, le ciel au-dessus. En médaillon, le panneau Details avec Location, Rotation, Current Focal Length et Manual Focus Distance."
title: "Le cadre de la tournette"
---
La voiture occupe environ les deux tiers de la largeur : elle peut tourner sans toucher les bords.

Le sommet du mur dessine une ligne nette vers le tiers haut de l'image ; le ciel de jour la surmonte.
```

### Recette · La caméra de la tournette
- **1.** Dans l'Outliner, dupliquez `CAM_Heros` (`Ctrl + D`) et renommez la copie `CAM_Tournette`.
- **2.** Dans le panneau *Details* de `CAM_Tournette` : *Location* (`813` ; `-813` ; `110`) cm, *Rotation* (`0` ; `-2` ; `135`) degrés. Elle reste à la place de `CAM_Heros`, plus haut, tournée vers le centre de la voiture. La première valeur de la rotation, le *Roll*, passe à 0 : la copie perd l'inclinaison de `CAM_Heros`, qui ne convient pas à une tournette.
- **3.** *Current Focal Length* : `50` mm. *Focus Method* : *Manual* ; *Manual Focus Distance* : `1150` cm, la distance de la voiture.
- **4.** Pilotez `CAM_Tournette`, puis `G`. Sélectionnez la ConceptCar et tapez `20`, puis `70`, dans sa *Rotation* *Z* : ce sont les deux moments où sa diagonale s'étale le plus dans le cadre. Elle reste entière. Revenez à `0`, puis éjectez la caméra.
Contrôle : la ConceptCar au centre, de l'air de chaque côté, quelle que soit sa rotation ; elle est revenue à 0°. Corrigé : `CAM_Tournette_Corrige`, dans `L_Plateau_Presentation_Corrige`.

### Recette · La séquence et son premier plan
- **1.** *Cinematics > Add Level Sequence*. Nom : `LS_Plateau_Presentation`, dossier : `/Game/TRL01/Cinematics/`.
- **2.** Placez la tête de lecture sur l'image 180, puis `]`.
- **3.** *+ Track > Actor To Sequencer* : `CAM_Tournette`.
- **4.** *+ Track > Camera Cut Track*. Sur la piste *Camera Cuts*, ajoutez la caméra `CAM_Tournette`.
- **5.** Activez *Lock Viewport to Camera Cuts*, puis lisez la séquence avec Espace.
- **6.** *File > Save All*.
Contrôle : la plage de lecture va de 0 à 180 ; la vue montre le cadre de `CAM_Tournette` pendant la lecture. Corrigé : `LS_Plateau_Presentation_Corrige`, dans le niveau `L_Plateau_Presentation_Corrige`.

### Consignes · Le plan 2
À vous :
- dupliquez `CAM_Tournette` et renommez la copie `CAM_Travelling` ;
- tapez sa place de départ : *Location* (`-75` ; `-650` ; `80`) cm, *Rotation* (`0` ; `0` ; `83`) degrés, *Current Focal Length* `35` mm, *Manual Focus Distance* `650` cm. Elle longe le flanc gauche de la voiture, à 5,5 m de lui et à 80 cm du sol ;
- ajoutez `CAM_Travelling` à la séquence ;
- placez la tête de lecture sur l'image 90, puis ajoutez `CAM_Travelling` à la piste *Camera Cuts*.
Contrôle : la piste *Camera Cuts* montre `CAM_Tournette` de 0 à 90, puis `CAM_Travelling` de 90 à 180. Au plan 2, la caméra ne bouge pas encore : la section 3 la met en mouvement.

> [!WARNING]
> La vue ne suit pas les caméras pendant la lecture : *Lock Viewport to Camera Cuts* n'est pas actif. La piste *Camera Cuts* existe déjà après l'ajout de la caméra : le Sequencer l'a créée pour vous ; passez l'étape 4. La séquence s'est rangée hors de `Cinematics/` : déplacez-la dans le Content Browser, puis *Update Redirector References* (chapitre 1). La voiture sort du cadre quand vous la tournez à la main : une valeur est mal tapée ; relisez la place et la focale de la caméra. Les valeurs ont été tapées sur `CAM_Heros` au lieu de sa copie : annulez (`Ctrl + Z`), puis retapez-les sur `CAM_Tournette`. La ConceptCar est restée tournée : remettez sa *Rotation* *Z* à 0 avant la section 3.

```quiz
question: "Dans une Level Sequence, quelle piste dit quelle caméra filme à chaque instant ?"
options:
  - "La piste Transform de la caméra"
  - "La piste Camera Cuts"
  - "La plage de lecture"
  - "La piste de l'acteur de séquence"
correctIndices:
  - 1
explanation: "La piste Camera Cuts découpe la séquence en plans : chaque section donne la caméra qui filme, de telle image à telle image."
```

```quiz
question: "Pourquoi la séquence a-t-elle sa propre caméra fixe, CAM_Tournette, au lieu de CAM_Heros ?"
options:
  - "CAM_Heros ne peut pas entrer dans une Level Sequence"
  - "CAM_Heros est composée de près pour l'image fixe : pendant le demi-tour, la voiture sortirait du cadre"
  - "Une séquence demande toujours une caméra neuve"
  - "CAM_Heros n'a pas un capteur en 16:9"
correctIndices:
  - 1
explanation: "Une image fixe se compose pour un seul instant : la voiture sur un tiers, de près. Une tournette demande une caméra qui garde la voiture entière pendant tout le mouvement, avec de l'air de chaque côté."
```

> [!CAUTION]
> Défi et exercice complémentaire. ★★ Une deuxième séquence, `LS_Exterieur_Situation`, dans `L_Exterieur`, avec `CAM_Situation` sur sa piste *Camera Cuts*. Une séquence appartient à un niveau : celle du plateau ne voit pas les acteurs du parc.

## 3. Animer caméras et éléments

> [!NOTE]
> Cette section part de la rotation d'un acteur et de son pivot (chapitre 1), du pilotage d'une caméra (chapitre 5), et des deux plans et des deux caméras de votre séquence (section 2). Elle apporte la piste *Transform*, les clés et l'interpolation. Elle se termine par une mise en situation de 20 minutes sur la Yaris : animer une pièce de la hiérarchie, la roue.

### Une clé, une interpolation
Une clé fixe une valeur à une image : une position, une rotation. Entre deux clés, le Sequencer calcule les valeurs de chaque image : c'est l'interpolation.

Pour animer, vous posez donc deux clés, ou plus, et vous choisissez comment passer de l'une à l'autre.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_sequencer_piste_transform_unreal.jpg"
caption: "Figure 6.10 : La piste Transform de ConceptCar, dépliée : Location, Rotation et Scale, chacune avec ses trois canaux et leurs valeurs, et deux clés sur la ligne de temps."
title: "La piste Transform"
---
Un acteur ajouté à la séquence reçoit une piste *Transform*, avec trois groupes : *Location*, *Rotation* et *Scale*.

Chaque groupe se déplie en trois canaux, *X*, *Y* et *Z*. Chaque canal a sa valeur et ses clés.
```

### Poser une clé
Deux gestes posent des clés, à l'image de la tête de lecture :
- `S` (*Add Transform Key*) pose une clé sur tous les canaux de l'acteur sélectionné, avec leurs valeurs actuelles : position, rotation et échelle ;
- taper une valeur dans un canal de la piste pose une clé sur ce seul canal.
Les clés apparaissent comme des points sur la ligne de temps. Elles se déplacent à la souris.

> [!TIP]
> Avec la navigation en `Z` `Q` `S` `D`, la touche `S` fait reculer la vue seulement quand le bouton droit de la souris est enfoncé. Bouton relâché, `S` pose la clé.

### Auto, Linear, Constant
Par défaut, les clés sont en *Auto* : le mouvement démarre doucement, accélère, puis ralentit avant de s'arrêter. C'est l'allure d'un mouvement naturel, celui d'une caméra que l'on déplace.

Deux autres interpolations servent souvent :
- *Linear* : une vitesse constante, sans ralenti. C'est celle d'une rotation mécanique, comme une tournette ou une roue ;
- *Constant* : la valeur ne change qu'à la clé suivante, d'un coup.
Pour changer l'interpolation, sélectionnez les clés, puis faites un clic droit, ou appuyez sur `4` pour *Linear*.

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_sequencer_interpolation_cles_unreal.jpg"
caption: "Figure 6.11 : Le clic droit sur deux clés sélectionnées : la liste des interpolations, avec Linear en évidence."
title: "Changer l'interpolation"
---
Cadrez les clés à la souris pour les sélectionner, puis clic droit.

La touche `4` passe les clés sélectionnées en *Linear*.
```

![Figure 6.12 : Le Curve Editor du Sequencer montre la même rotation de 0 à 180°. À gauche, en Auto, la courbe dessine un S : la vitesse est faible au début et à la fin. À droite, en Linear, une droite : la vitesse est constante.](assets/images/placeholder_curve_editor_auto_linear_unreal.jpg)

### La tournette de la ConceptCar
La ConceptCar n'a qu'un maillage : elle tourne d'un bloc. Son pivot est au sol, au centre de la voiture à quelques centimètres près : c'est l'axe de la tournette. Vous animez donc l'acteur `ConceptCar` directement.

Sur le plateau, la voiture est posée sans rotation, l'avant vers les X positifs : son canal *Rotation* *Z* vaut 0. Le demi-tour va de 0 à 180°.

Autour de la voiture, le plateau laisse un cercle libre de 3 m : le coin de la ConceptCar passe à environ 2,5 m de l'axe, et le mur, un carré fermé aux coins arrondis, est à environ 10 m. Rien ne gêne la rotation.

### Recette · La tournette
- **1.** Sélectionnez `ConceptCar` dans l'Outliner. *+ Track > Actor To Sequencer* l'ajoute à la séquence.
- **2.** Dépliez la piste *Transform*, puis *Rotation* : le canal *Z* vaut `0`. Tête de lecture sur l'image 0, puis `S`.
- **3.** Tête de lecture sur l'image 180. Dans le canal *Z*, tapez `180` (degrés).
- **4.** Lisez : la voiture ralentit au début et à la fin du demi-tour.
- **5.** Sélectionnez les deux clés, puis `4` (*Linear*). Lisez de nouveau : la rotation est régulière.
Contrôle : la ConceptCar fait un demi-tour sur toute la séquence, à vitesse constante, sans se déplacer, et reste entière dans le cadre de `CAM_Tournette`. Corrigé : la piste de `ConceptCar` dans `LS_Plateau_Presentation_Corrige`.

> [!NOTE]
> Une tournette avec un acteur vide. Au chapitre 1, dans `L_MiseEnPlace`, vous avez construit un acteur vide `Tournette` au centre de la voiture, puis vous y avez attaché la ConceptCar et un podium. Ici, le pivot de la voiture suffit. Pour un objet dont le pivot est loin de son centre, le même montage règle le problème : on anime `Tournette`, et tout ce qui y est attaché tourne avec.

> [!IMPORTANT]
> Le Sequencer tourne un acteur autour de son origine. Un pivot déplacé seulement pour l'éditeur (*Pivot Offset*) n'est pas pris en compte. Et l'habillage du chapitre 3 tourne avec la voiture : les finitions triplanaires et l'usure, projetées dans le repère de l'objet, suivent la tournette sans glisser, et le décal de signature, rattaché à l'acteur `ConceptCar`, reste sur le flanc gauche.

### Animer une caméra
Une caméra s'anime comme un objet : une clé au début du mouvement, une clé à la fin. `CAM_Travelling` est déjà à sa place de départ : une clé à l'image 90 l'y fixe. À l'image 180, vous tapez sa nouvelle place dans sa piste : elle a glissé de 1,5 m vers l'avant de la voiture, parallèlement à son flanc de départ, en restant tournée vers elle.

Gardez l'interpolation *Auto* : le travelling démarre et s'arrête en douceur. Et gardez-le lent : 1,5 m en 3 secondes suffit, à 6,5 m de la voiture.

`CAM_Tournette`, elle, ne bouge pas : c'est la caméra fixe du plan 1.

### Recette · Le travelling
- **1.** Tête de lecture sur l'image 90. Sélectionnez `CAM_Travelling`, puis `S`.
- **2.** Tête de lecture sur l'image 180. Dans la piste *Transform* de `CAM_Travelling`, dépliez *Location* : dans le canal *X*, tapez `75` (cm). Dépliez *Rotation* : dans le canal *Z*, tapez `97` (degrés).
- **3.** Lisez le plan 2. Pilotez `CAM_Travelling` à l'image 135, puis 180 : la ConceptCar reste entière, le sommet du mur au-dessus d'elle. Éjectez la caméra.
Contrôle : au plan 2, la caméra glisse lentement, sans à-coup, et la ConceptCar reste entière dans le cadre pendant qu'elle tourne. Corrigé : `CAM_Travelling_Corrige`, dans `L_Plateau_Presentation_Corrige`.

> [!TIP]
> Pour composer le travelling, la disposition *Cinematic Viewport* de la vue 3D ajoute des *Composition Overlays*, dont la grille *Grid (3x3)* : la règle des tiers. Elle est en option.

![Figure 6.13 : Six images de la séquence du corrigé. En haut, le plan 1 : la tournette vue par CAM_Tournette, sur la diagonale avant gauche, aux images 0, 45 et 85 : le trois quarts avant gauche, le profil gauche, puis le trois quarts arrière gauche. En bas, le plan 2 : le travelling de CAM_Travelling, face au flanc gauche, aux images 95, 135 et 175 : l'arrière, le trois quarts arrière droit, puis le profil droit.](assets/images/placeholder_sequence_presentation_plans_unreal.jpg)

> [!WARNING]
> La voiture tourne autour d'un point extérieur : l'acteur animé n'est pas `ConceptCar`, ou son origine a été déplacée ; vérifiez dans le panneau *Details*. La valeur de 180 ne fait rien : elle a été saisie dans le panneau *Details* ; saisissez-la dans le canal de la piste. La voiture sort du cadre pendant la tournette : `CAM_Tournette` est mal placée ; relisez ses valeurs (section 2). Un acteur déplacé à la main reprend sa place à la lecture : la séquence commande les acteurs qu'elle contient ; posez une clé. C'est vrai aussi d'une caméra : si vous ajustez le cadre de `CAM_Travelling` en pilotage, reposez la clé par `S`. La caméra bouge dès l'image 0 : la clé de l'image 90 a été posée à l'image 0 ; déplacez-la à la souris. La caméra tourne le dos à la voiture à l'image 180 : la valeur de 97 a été tapée dans un autre canal ; relisez la piste.

```quiz
question: "Votre tournette ralentit au début et à la fin du demi-tour. Que changez-vous ?"
options:
  - "La cadence de la séquence"
  - "L'interpolation des clés, en Linear"
  - "La durée de la séquence"
  - "La vitesse de lecture du Sequencer"
correctIndices:
  - 1
explanation: "Les clés sont en Auto par défaut : le mouvement démarre et s'arrête en douceur. Pour une rotation mécanique, régulière, passez les clés en Linear (touche 4)."
```

```quiz
question: "La ConceptCar tourne autour d'un point situé hors d'elle. Pourquoi ?"
options:
  - "Les clés sont en Linear"
  - "La rotation a été posée sur le canal X au lieu du canal Z"
  - "L'acteur animé n'a pas son origine au centre de la voiture"
  - "La caméra est trop loin de la voiture"
correctIndices:
  - 2
explanation: "Le Sequencer tourne un acteur autour de son origine. Animez l'acteur ConceptCar, dont le pivot est au centre de la voiture, ou un acteur vide posé au centre, qui porte la voiture, comme Tournette au chapitre 1."
```

```quiz
question: "Pour un travelling qui démarre et s'arrête en douceur, quelle interpolation gardez-vous ?"
options:
  - "Auto, la valeur par défaut"
  - "Linear"
  - "Constant"
  - "Aucune : il faut une clé par image"
correctIndices:
  - 0
explanation: "Auto ralentit le mouvement près des clés : c'est l'allure d'un mouvement de caméra naturel. Linear garde la même vitesse du début à la fin, et Constant saute d'une valeur à l'autre."
```

> [!CAUTION]
> Défi et exercice complémentaire. ★★ Dans le *Curve Editor*, réglez les tangentes des clés de la tournette : un départ lent et un arrêt net.

### Mise en situation · Les roues de la Yaris

> [!NOTE]
> Mise en situation, 20 minutes : un travail de production, sur les données réelles de la Yaris, dans `L_Yaris`. Vous y refaites la tournette, et vous y ajoutez une seule chose : animer une pièce de la hiérarchie. Elle n'est prérequise pour rien : si vous la passez, la section 4 se suit sans manque. Le niveau `L_Yaris` met environ une minute à s'ouvrir : c'est un modèle de production.

Au chapitre 2, la Yaris a été importée avec sa hiérarchie. Sa racine, `TRL01_Yaris`, est au sol, au centre de l'empattement : c'est l'axe de sa tournette. Dans `L_Yaris`, elle a pris la place de la ConceptCar : à l'origine, sans rotation, l'avant vers les X positifs.

Chaque roue a son acteur pivot : `Roue_AVG`, `Roue_AVD`, `Roue_ARG` et `Roue_ARD`, pour avant gauche, avant droite, arrière gauche et arrière droite. Chaque pivot est au centre du moyeu, sans rotation propre, l'essieu selon *Y*. Le pneu, la jante et le frein y sont attachés : quand le pivot tourne, ils suivent. Les étriers, eux, restent fixes : ils sont dans `Garnitures`. Faire tourner les quatre `Roue_*` suffit.

Une roue tourne donc sur son canal *Y*. Rappel du chapitre 2 : pour une voiture qui avance, la rotation est négative, −360° par tour, et la même valeur fait tourner les quatre roues dans le même sens. Ici, les roues tournent pendant la tournette, comme sur un stand de salon : deux tours en 6 secondes, soit −720°.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_outliner_hierarchie_yaris_unreal.jpg"
caption: "Figure 6.14 : L'Outliner de L_Yaris, TRL01_Yaris dépliée : les quatre pivots de roues, Roue_AVG, Roue_AVD, Roue_ARG et Roue_ARD, avec leurs enfants, le pneu, la jante et le frein."
title: "La hiérarchie de la Yaris"
---
Dépliez `TRL01_Yaris` : les quatre `Roue_*` portent chacune leur pneu, leur jante et leur frein, en retrait.

Animez le pivot `Roue_AVG`, pas le pneu ni la jante : ils suivent leur parent.
```

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_yaris_pivot_roue_unreal.jpg"
caption: "Figure 6.15 : Roue_AVG sélectionnée : le gizmo de rotation est au centre du moyeu, l'axe Y le long de l'essieu."
title: "Le pivot d'une roue"
---
Sélectionnez `Roue_AVG` : le gizmo apparaît au centre du moyeu. C'est l'origine de l'acteur, placée au chapitre 2.

La roue tourne autour de son axe *Y*, celui de l'essieu.
```

### Recette · La séquence de la Yaris
- **1.** Dans `L_Plateau`, sélectionnez `CAM_Tournette`, puis `Ctrl + C`. Ouvrez `L_Yaris`, puis `Ctrl + V` : la caméra arrive à la même place, avec son exposition de plein jour : `L_Yaris` est éclairé comme le plateau. La Yaris est plus courte que la ConceptCar : le même cadre la garde entière.
- **2.** *Cinematics > Add Level Sequence* : `LS_Yaris_Presentation`, dans `/Game/TRL01/Cinematics/`. Tête de lecture sur l'image 180, puis `]`.
- **3.** Ajoutez `CAM_Tournette`, puis la piste *Camera Cuts* avec `CAM_Tournette` : un seul plan.
- **4.** Ajoutez `TRL01_Yaris`. Son canal *Rotation* *Z* vaut `0`. `S` à l'image 0, puis `180` à l'image 180, en *Linear* : le geste de la tournette.
- **5.** Ajoutez `Roue_AVG`. Canal *Rotation* *Y* : `0` à l'image 0, `-720` (degrés) à l'image 180, en *Linear*. Lisez la séquence.
Contrôle : la roue tourne à vitesse constante pendant que la voiture pivote, dans le sens d'une voiture qui avance. Si elle tourne à l'envers, changez le signe. Corrigé : `LS_Yaris_Presentation_Corrige`, dans l'archive protégée ci-dessous.

### Consignes · Les trois autres roues
À vous :
- ajoutez `Roue_AVD`, `Roue_ARG` et `Roue_ARD` à la séquence ;
- pour chacune, les mêmes clés : `0` à l'image 0, `-720` (degrés) à l'image 180, en *Linear* ;
- lisez la séquence en entier, puis *File > Save All* ; rouvrez `L_Plateau` pour la section 4.
Contrôle : les quatre roues tournent ensemble, dans le même sens, pendant toute la tournette.

> [!WARNING]
> Une roue tourne autour d'un mauvais axe : c'est le mauvais canal, *X* ou *Z* au lieu de *Y*. Une roue tourne à l'envers des autres : son signe est différent. Le pneu tourne sans la jante, ou sans le frein : l'acteur animé est un enfant, `Pneu_AVG`, `Jante_AVG` ou `Frein_AVG`, au lieu du pivot `Roue_AVG`. Les étriers restent fixes : c'est voulu.

```quiz
question: "La Yaris avance vers l'avant. Quel signe donnez-vous à la rotation de ses roues, sur le canal Y ?"
options:
  - "Positif : +360° par tour"
  - "Négatif : −360° par tour"
  - "Positif à l'avant, négatif à l'arrière"
  - "Peu importe : seul le nombre de tours compte"
correctIndices:
  - 1
explanation: "Une rotation positive sur Y fait tourner le haut de la roue vers l'arrière. Une roue qui avance tourne donc en négatif. Grâce à la préparation du chapitre 2, la même valeur convient aux quatre roues."
```

```resource
title: "Corrigé de la mise en situation"
description: "Le niveau L_Yaris_Presentation_Corrige, avec la séquence LS_Yaris_Presentation_Corrige (la tournette et les quatre roues à −720°) et la séquence du défi LS_Yaris_Roulage_Corrige. Archive protégée : le formateur vous donne le mot de passe en séance. Installez-la après le corrigé du chapitre, avec la recette d'installation du paquet de secours."
fileName: "TRL01_ch6_corrige_yaris.7z (taille à venir)"
downloadUrl: "https://drive.google.com/drive/folders/TRL01_YARIS_A_DEFINIR"
```

> [!CAUTION]
> Défis et exercices complémentaires. ★ La Yaris roule. Créez une séquence `LS_Yaris_Roulage`, de 90 images, sans tournette : `TRL01_Yaris` avance de 3 m en 3 secondes, en *Linear*. La voiture a son avant vers les X positifs : *Location* *X* de `0` à `300` cm. Les roues font 622 mm de diamètre : un tour couvre π × 0,622 m, soit 1,95 m. Pour 3 m, l'angle vaut −360 × 3 ÷ (π × 0,622), soit environ `-553` degrés, sur les quatre roues, en *Linear*. Pour voir les 3 m, filmez avec une copie de `CAM_Profil`, passée à 35 mm et avancée de 150 cm en *X* : elle cadre le milieu du trajet, et à 10 m, son cadre couvre environ 10 m de large. ★ Le travelling de la Yaris : un plan 2 dans `LS_Yaris_Presentation`, avec une copie de `CAM_Travelling` et ses deux clés, comme sur le plateau. ★★ Dans le *Curve Editor*, passez les clés de la voiture et des roues de `LS_Yaris_Roulage` en *Auto* : la voiture démarre et freine en douceur, et les roues restent synchronisées, car elles suivent la même courbe.

## 4. Movie Render Queue : images fixes et séquences HD

> [!NOTE]
> Cette section part de la Level Sequence et de votre séquence `LS_Plateau_Presentation` (sections 2 et 3), et des captures de validation (section 1). Elle apporte les séquences d'une image, la Movie Render Queue, son mode *Basic*, la résolution, le suréchantillonnage spatial et temporel, les sorties PNG, JPG et MP4, la file enregistrée et le *Path Tracer*. Le rendu de la file tourne pendant la pause.

### Du temps réel au rendu
La vue 3D calcule une image en quelques millisecondes : elle fait des compromis. La Movie Render Queue prend son temps. Pour chaque image, elle laisse d'abord Lumen se stabiliser, puis elle calcule plusieurs échantillons et les moyenne. Les arêtes se lissent, le bruit des reflets de la carrosserie disparaît, et la taille de l'image ne dépend plus de l'écran.

### Une image, une séquence
Le formateur calcule chacune de ses images fixes par une Level Sequence d'une seule image, avec une caméra sur la piste *Camera Cuts*. Toutes passent ensuite dans une même file de rendu, enregistrée. C'est un schéma de production :
- chaque image a son cadre, sa résolution et son format ;
- après une retouche du décor ou d'un matériau, la file se relance en un clic ;
- l'animation de la séquence de présentation n'y touche pas.
Vous reprenez ce schéma : `LS_Fixe_Heros` pour l'image héros, `LS_Fixe_Detail` pour l'image de détail. Une plage de lecture d'une image va de 0 à 1 : tête de lecture sur l'image 1, puis `]`.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_sequence_image_fixe_unreal.jpg"
caption: "Figure 6.16 : LS_Fixe_Heros dans le Sequencer : une plage de lecture de 0 à 1, et CAM_Heros seule sur la piste Camera Cuts."
title: "Une séquence d'une image"
---
Les repères vert et rouge se touchent presque : la séquence ne dure qu'une image.

La piste *Camera Cuts* ne compte qu'une section : la caméra de l'image fixe.
```

### Recette · La séquence de l'image héros
- **1.** Dans `L_Plateau`, *Cinematics > Add Level Sequence*. Nom : `LS_Fixe_Heros`, dossier : `/Game/TRL01/Cinematics/`.
- **2.** Placez la tête de lecture sur l'image 1, puis `]`.
- **3.** *+ Track > Actor To Sequencer* : `CAM_Heros`. Puis *+ Track > Camera Cut Track*, et ajoutez `CAM_Heros` sur la piste *Camera Cuts*.
- **4.** *File > Save All*.
Contrôle : la plage de lecture va de 0 à 1, et la vue montre le cadre de `CAM_Heros`. Corrigé : `LS_Fixe_Heros_Corrige`.

### La Movie Render Queue

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_menu_window_movie_render_queue_unreal.jpg"
caption: "Figure 6.17 : Le menu Window, rubrique Cinematics : Movie Render Queue."
title: "Ouvrir la Movie Render Queue"
---
*Window > Cinematics > Movie Render Queue* ouvre la file de rendu.

Chaque ligne de la file est un travail (*job*) : une séquence et ses réglages. *Add* ajoute un travail. La case de chaque travail le désactive : décoché, il ne se calcule pas.
```

### Trois modes par travail
Dans Unreal Engine 5.8, un nouveau travail s'ouvre en mode ***Basic*** : quelques réglages simples, qui suffisent pour la plupart des rendus. C'est le mode de ce chapitre.

Deux autres modes existent :
- *Movie Render Graph* : les réglages avancés, sous forme de graphe. La section 5 s'en sert pour les passes ;
- *Legacy Preset* : l'ancienne présentation de la file. Le réglage du formateur l'emploie encore, comme beaucoup de tutoriels en ligne ; vous n'en avez pas besoin.

![Figure 6.18 : La fenêtre Movie Render Queue avec deux travaux, LS_Fixe_Heros et LS_Plateau_Presentation. Le menu des modes du travail sélectionné est ouvert : Basic, Movie Render Graph et Legacy Preset.](assets/images/placeholder_mrq_fenetre_modes_unreal.jpg)

### Les réglages du mode Basic
Le mode *Basic* regroupe ses réglages en deux rubriques. Dans *Output* :
- *Output Directory* : le dossier de sortie, par défaut `{project_dir}/Saved/MovieRenders/` ;
- *File Name Format* : le nom des fichiers. `{frame_number}` y ajoute le numéro de l'image ;
- *Output Resolution* : un préréglage, *1080p (FHD)* (1920 × 1080), *2160p (4K UHD)* (3840 × 2160)…, ou *Custom* pour une taille libre ;
- les types de sortie, en boutons : *PNG*, *EXR*, *JPG*, *MP4* ;
- *Custom Start Frame* et *Custom End Frame* : une partie de la séquence seulement.
Dans *Rendering* : *Deferred Renderer*, le rendu habituel avec Lumen, et ses réglages *Spatial Sample Count* et *Anti Aliasing Method* ; *Path Traced Renderer*, que vous verrez après la pause ; *Temporal Sample Count* ; et *Num Warm Up Frames*, le nombre d'images calculées sans être enregistrées pour laisser Lumen se stabiliser (64 par défaut).

![Figure 6.19 : Les réglages du mode Basic du travail de l'image héros. Rubrique Output : le nom conceptcar_heros_MJ_v001, 2160p (4K UHD), PNG coché. Rubrique Rendering : Deferred Renderer, Spatial Sample Count 8, Anti Aliasing Method sur None, Temporal Sample Count 1.](assets/images/placeholder_mrq_basic_reglages_unreal.jpg)

### Le suréchantillonnage spatial et temporel
Un échantillon est un rendu de l'image. La Movie Render Queue en calcule plusieurs par image, puis les moyenne. Deux réglages en fixent le nombre :
- *Spatial Sample Count* : plusieurs rendus du même instant, légèrement décalés. Les arêtes et les reflets se lissent, le bruit baisse ;
- *Temporal Sample Count* : plusieurs instants, pris pendant que l'obturateur de la caméra est ouvert. En plus du lissage, ils donnent un flou de mouvement naturel à la voiture qui tourne.
Pour une séquence, Epic conseille de placer les échantillons dans le temporel : c'est plus efficace.

![Figure 6.20 : La jante avant gauche et le bord de l'aile de la ConceptCar en gros plan. À gauche, la capture de validation de la section 1 : des arêtes en escalier et des reflets bruités. À droite, le rendu à 8 échantillons spatiaux : des arêtes lisses et des reflets propres.](assets/images/placeholder_mrq_comparatif_echantillons_unreal.jpg)

![Figure 6.21 : Une jante de la ConceptCar pendant la tournette. À gauche, 1 échantillon temporel : les branches sont nettes, figées. À droite, 4 échantillons temporels : les branches prennent un léger flou de mouvement.](assets/images/placeholder_mrq_flou_temporel_unreal.jpg)

> [!IMPORTANT]
> La règle de cet après-midi, pour des rendus courts. Une image fixe : 8 échantillons spatiaux, *Anti Aliasing Method* sur *None* ; une seule image, quelques secondes de calcul. La séquence en séance : 1080p, 4 échantillons temporels, 1 spatial, *Anti Aliasing Method* laissé par défaut ; le calcul reste court. À partir de 8 échantillons au total, choisissez *None* : l'anticrénelage temporel du moteur n'apporte plus rien, et la file vous le signale par un avertissement.

> [!NOTE]
> Les versions longues ou HD. Une séquence de 10 à 20 secondes, en 4K, à 8 échantillons temporels ou plus et *Anti Aliasing Method* sur *None*, demande de quelques dizaines de minutes à plusieurs heures. Calculez-la en intersession, le soir, ou après la formation, avec les mêmes gestes : dupliquez le travail, puis changez la résolution et les échantillons. Pour partager votre résultat avec le groupe, déposez votre fichier par le lien Google Drive que le formateur vous communique.

### La résolution suit la caméra
Le rapport de la résolution de sortie doit être celui du capteur de la caméra. Sinon, l'image est recadrée ou prend des bandes noires.

`CAM_Heros`, `CAM_Profil`, `CAM_Tournette` et `CAM_Travelling` sont en 16:9 : 3840 × 2160 ou 1920 × 1080 leur conviennent. `CAM_Detail` est en 1:1 : elle demande un carré, par exemple 2160 × 2160.

### Recette · L'image héros en 4K
- **1.** *Window > Cinematics > Movie Render Queue*. *Add*, puis choisissez `LS_Fixe_Heros`.
- **2.** Le travail est en mode *Basic*. *Output Resolution* : *2160p (4K UHD)*, en 16:9 comme le capteur de `CAM_Heros`.
- **3.** *File Name Format* : `conceptcar_heros_<initiales>_v001`, avec vos initiales en majuscules. Type de sortie : *PNG* seul.
- **4.** *Spatial Sample Count* : `8`. Cochez *Anti Aliasing Method* et choisissez *None*. *Temporal Sample Count* reste à `1`.
Contrôle : le travail affiche 3840 × 2160, une seule image, aucun avertissement. Ne lancez pas encore le rendu. Corrigé : le premier travail de la file `MRQ_TRL01_Livrables_Corrige`.

### Recette · L'image de détail
- **1.** Dans le Content Browser, dupliquez `LS_Fixe_Heros` et nommez la copie `LS_Fixe_Detail`. Ouvrez-la.
- **2.** Ajoutez `CAM_Detail` à la séquence. Sur la piste *Camera Cuts*, supprimez la section de `CAM_Heros`, puis ajoutez `CAM_Detail`.
- **3.** Dans la file, *Add*, puis `LS_Fixe_Detail`. *Output Resolution* : *Custom*, `2160` × `2160` pixels.
- **4.** *File Name Format* : `conceptcar_detail_<initiales>_v001`. Type de sortie : *JPG* seul. *Spatial Sample Count* : `8`, *Anti Aliasing Method* sur *None*.
Contrôle : le deuxième travail affiche 2160 × 2160, une image, au cadre de `CAM_Detail`. Corrigé : `LS_Fixe_Detail_Corrige` et le deuxième travail de la file du corrigé.

### Recette · La séquence, puis le lancement
- **1.** Ajoutez un troisième travail : `LS_Plateau_Presentation`.
- **2.** *Output Resolution* : *1080p (FHD)*. Toute la plage de lecture.
- **3.** *File Name Format* : `conceptcar_presentation_<initiales>_v001.{frame_number}`. Types de sortie : *PNG* et *MP4*.
- **4.** *Temporal Sample Count* : `4`. *Spatial Sample Count* : `1`. *Anti Aliasing Method* : laissez la valeur par défaut.
- **5.** Dans le Sequencer de `LS_Plateau_Presentation`, étirez le début de la section `CAM_Tournette` de la piste *Camera Cuts* de quelques images avant l'image 0.
- **6.** Dans la fenêtre de la file, *Save Queue As* : `MRQ_TRL01_Livrables`, dans `/Game/TRL01/Cinematics/`.
- **7.** Sélectionnez `PPV_Global`. Vérifiez *Final Gather Quality* (rubrique *Lumen Global Illumination*) et *Quality* (rubrique *Lumen Reflections*) : ils ont retrouvé leur valeur de qualité, `2`. Au chapitre 4, vous les aviez baissés pour travailler ; sinon, vos livrables partiraient en basse qualité.
- **8.** *File > Save All*, puis *Render (Local)*. Les trois travaux partent l'un après l'autre.
Contrôle : la fenêtre de progression s'ouvre et affiche le temps restant, quelques minutes. Laissez-la ouverte : le rendu tourne pendant la pause. Corrigé : la file `MRQ_TRL01_Livrables_Corrige`.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_mrq_rendu_en_cours_unreal.jpg"
caption: "Figure 6.22 : La fenêtre de progression de Render (Local) : le travail en cours, l'image courante et le temps restant."
title: "Le rendu en cours"
---
*Render (Local)* rend la file dans l'éditeur, qui reste bloqué jusqu'à la fin.

*Render (Remote)* rend dans un processus séparé : l'éditeur reste libre, mais le poste est très chargé.
```

### La file enregistrée
*Save Queue As* a rangé votre file dans le Content Browser, comme un asset : `MRQ_TRL01_Livrables`. Dans cette formation, le préfixe `MRQ_` désigne une file de rendu enregistrée. Après une retouche, rouvrez-la depuis le même menu de la fenêtre, décochez les travaux à garder, puis relancez : vous recalculez vos livrables sans rien régler de nouveau.

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_mrq_file_enregistree_unreal.jpg"
caption: "Figure 6.23 : Le menu de la file ouvert sur Save Queue As, et la file MRQ_TRL01_Livrables dans le Content Browser, avec ses trois travaux."
title: "Une file qui se relance"
---
La file garde ses travaux, leurs séquences et leurs réglages.

C'est ce que fait la file du formateur, avec ses trois images fixes.
```

> [!TIP]
> Un réglage commun à tous vos nouveaux travaux : réglez un travail en mode *Basic*, puis *Save Basic Config As Default*. Les travaux suivants partent de ces réglages. C'est l'équivalent du réglage partagé du formateur. En option.

> [!WARNING]
> Avec plusieurs échantillons temporels, la file calcule un peu avant chaque image, donc un peu avant l'image 0 : la section de la première caméra doit commencer avant 0, sinon la première image sort noire ou montre la vue de l'éditeur. La file rend deux images pour `LS_Fixe_Heros` : la plage va jusqu'à 2 ; replacez la fin sur 1. `LS_Fixe_Detail` montre encore le cadre héros : la caméra du plan n'a pas été changée. Une image recadrée ou avec des bandes noires : la résolution n'a pas le rapport de la caméra. Un avertissement d'anticrénelage : appliquez la règle des échantillons. Un rendu trop long sur votre poste : passez la séquence en 1280 × 720 avec 2 échantillons temporels, et gardez la version 1080p pour l'intersession. Fermer la fenêtre de progression arrête le rendu.

### Après la pause : vérifier
Ouvrez le dossier `Saved/MovieRenders/` de votre projet :
- l'image `conceptcar_heros_<initiales>_v001.png` mesure 3840 × 2160 pixels. Zoomez sur une jante et sur le bord d'une aile, et comparez avec votre capture de la section 1 ;
- l'image `conceptcar_detail_<initiales>_v001.jpg` est carrée, sans bandes noires ;
- la suite de 180 PNG de la séquence est là, avec la vidéo MP4 ;
- lisez la vidéo : la tournette, puis le travelling.
Unreal Engine 5.8 encode le MP4 lui-même, en H.264, sans logiciel externe. La suite de PNG sert au montage ; la vidéo, à la revue.

### Le Path Tracer, la méthode du formateur
Le formateur calcule ses images fixes au *Path Tracer*. Vous l'avez vu au chapitre 1, en mode d'affichage *Path Tracing*, comme la référence intégrée au moteur : l'image se forme en quelques secondes, puis s'affine. Le *Path Tracer* suit le trajet de la lumière sans les raccourcis du temps réel : la lumière qui rebondit sous la voiture, les reflets dans les reflets, les ombres douces. C'est une image de référence. Son prix : un calcul bien plus long que Lumen.

Dans le mode *Basic*, une case suffit : *Path Traced Renderer*, à la place de *Deferred Renderer*. Deux réglages l'accompagnent :
- *Spatial Sample Count* : ici, le nombre d'échantillons par pixel. Peu d'échantillons laissent du bruit ;
- *Denoiser* : un débruitage, *Spatial* ou *Temporal*, actif seulement si sa case est cochée.

Le volume du plateau, `PPV_Global`, règle le *Path Tracing* pour la meilleure qualité : 1 024 échantillons par pixel. Dans la file, *Spatial Sample Count* les remplace. Pour une image de séance, 64 échantillons débruités suffisent, en quelques minutes au plus.

![Figure 6.24 : L'image héros de la ConceptCar, calculée avec Lumen à gauche, au Path Tracer à droite : la lumière sous la voiture, les reflets de la carrosserie et des vitres fumées.](assets/images/placeholder_conceptcar_lumen_path_tracer_unreal.jpg)

### Recette · L'image héros au Path Tracer (palier ★)
Le formateur la calcule en démonstration. Faites-la si vous avez fini : elle est réglée pour quelques minutes au plus.
- **1.** Dans la file, dupliquez le travail de `LS_Fixe_Heros`. *Output Resolution* : *1080p (FHD)*.
- **2.** Décochez *Deferred Renderer*, cochez *Path Traced Renderer*. *Spatial Sample Count* : `64`. Cochez *Denoiser* et choisissez *Spatial*.
- **3.** *File Name Format* : `conceptcar_heros_pt_<initiales>_v001`. Type de sortie : *PNG*.
- **4.** Décochez les autres travaux, puis *Render (Local)*. Notez le temps de calcul.
Contrôle : une image en 1920 × 1080, sans bruit visible. Comparez-la avec votre image héros calculée avec Lumen. Corrigé : l'image au *Path Tracer* de l'archive des images du corrigé.

> [!NOTE]
> L'image au *Path Tracer* en 4K, avec 512 échantillons ou plus, demande un calcul bien plus long : faites-la hors séance, avec le même travail, en changeant la résolution et les échantillons.

> [!TIP]
> *Quick Render*, le bouton de la barre d'outils principale, rend en un clic une image de la caméra sélectionnée, sans séquence : le mode *Selected Cameras (Still)*. Il sert pour un essai rapide. Vos livrables passent par la file.

```quiz
question: "Comme le formateur, vous calculez chaque image fixe par une Level Sequence. Combien d'images contient-elle ?"
options:
  - "Une seule, avec une caméra sur la piste Camera Cuts"
  - "180, comme la séquence de présentation"
  - "Autant que de caméras dans le niveau"
  - "Aucune : la file rend directement la caméra"
correctIndices:
  - 0
explanation: "Une séquence d'une image, de 0 à 1, porte une seule caméra. Chaque image fixe a ainsi son travail, avec sa résolution et son format, et toute la file se relance en un clic."
```

```quiz
question: "Pour une image fixe calculée avec Lumen, comment réglez-vous l'échantillonnage ?"
options:
  - "Spatial Sample Count à 8, Anti Aliasing Method sur None"
  - "Temporal Sample Count à 8, Anti Aliasing Method sur None"
  - "Les valeurs par défaut suffisent toujours"
  - "Screenshot Size Multiplier à 8"
correctIndices:
  - 0
explanation: "Rien ne bouge dans une image fixe : les échantillons spatiaux lissent les arêtes et le bruit. À partir de 8 échantillons, l'anticrénelage du moteur n'apporte plus rien : Anti Aliasing Method passe sur None. Une seule image se calcule en quelques secondes."
```

```quiz
question: "Quel réglage donne un flou de mouvement naturel à la voiture qui tourne ?"
options:
  - "Spatial Sample Count"
  - "Temporal Sample Count"
  - "Num Warm Up Frames"
  - "Output Resolution"
correctIndices:
  - 1
explanation: "Les échantillons temporels sont pris à plusieurs instants, pendant que l'obturateur est ouvert. Leur moyenne lisse l'image et donne un flou de mouvement naturel. En séance, 4 suffisent ; une version HD en prend 8 ou plus, hors séance."
```

```quiz
question: "Votre caméra a un capteur en 1:1. Quelle résolution de sortie choisissez-vous ?"
options:
  - "1920 × 1080"
  - "3840 × 2160"
  - "2160 × 2160"
  - "La résolution de l'écran"
correctIndices:
  - 2
explanation: "Le rapport de la résolution de sortie doit suivre celui du capteur. Une caméra en 1:1 demande un carré ; une résolution en 16:9 recadrerait l'image ou ajouterait des bandes noires."
```

> [!CAUTION]
> Défis et exercices complémentaires. ★ `LS_Fixe_Profil`, avec `CAM_Profil`, en 3840 × 2160 et en JPG : dupliquez `LS_Fixe_Heros`, changez la caméra, ajoutez un travail. ★ `LS_Fixe_Situation`, avec `CAM_Situation`, dans `L_Exterieur` : créez la séquence et ajoutez son travail niveau `L_Exterieur` ouvert. Hors séance : l'image héros au *Path Tracer* en 4K, et la version HD de la vidéo.

## 5. Passes de rendu, livraison, galerie et bilan

> [!NOTE]
> Cette section part du travail de l'image héros en mode *Basic*, de *Render (Local)* et de la file enregistrée (section 4). Elle apporte les passes de rendu, l'EXR multicouche et le graphe de rendu. Elle se termine par la livraison de vos visuels, la galerie et le bilan de la formation.

### Une passe de rendu
Une passe est une image de plus, calculée en même temps que l'image principale. Elle porte une information :
- la profondeur : la distance de chaque pixel à la caméra ;
- les identifiants d'objets : une couleur par objet, au format Cryptomatte, que les logiciels de compositing savent lire.
Les passes servent à la retouche et au compositing : détourer la voiture, changer le fond, ajouter un brouillard selon la profondeur, sans relancer le rendu.

La ConceptCar est un seul maillage, porté par un seul acteur : son identifiant la sépare du mur et du sol, pas ses pièces entre elles. C'est assez pour la détourer.

### L'EXR multicouche
L'EXR multicouche range l'image principale et ses passes dans un seul fichier, une couche par passe, en 16 bits flottants. Les valeurs ne sont pas écrêtées : la retouche garde toute la dynamique de l'image.

DJV ou Blender lisent toutes les couches. Un logiciel de retouche, comme Affinity, GIMP ou Photoshop, n'en lit pas toujours plus d'une.

### Du mode Basic au graphe
Le mode *Basic* ne fait pas de passes. *Save As Movie Render Graph Config...* convertit le travail en graphe : un asset que l'on ouvre, et où l'on ajoute des nœuds. Le travail passe alors en mode *Movie Render Graph*.

Dans cette formation, le préfixe `MRG_` désigne une configuration Movie Render Graph, comme `MRQ_` désigne une file enregistrée.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_mrq_save_as_graph_unreal.jpg"
caption: "Figure 6.25 : Le menu du travail en mode Basic : Save As Movie Render Graph Config..."
title: "Convertir le travail en graphe"
---
Cochez *EXR* avant la conversion : le graphe reçoit alors sa sortie en EXR multicouche.

Rangez le graphe dans `/Game/TRL01/Cinematics/`, sous le nom `MRG_TRL01_Passes`.
```

### Le graphe des passes
Le graphe se lit de gauche à droite, de l'entrée à la sortie. Trois nœuds comptent ici :
- *Deferred Renderer* : le rendu habituel, avec Lumen. Sa rubrique *Post Process Materials* contient *Additional Post Process Materials*, une liste de passes prêtes à cocher, dont la profondeur (`MovieRenderQueue_WorldDepth`) ;
- *Object IDs* : la passe d'identifiants d'objets, au format Cryptomatte. Elle vient du plugin *Movie Render Queue Additional Render Passes*, en bêta, actif dans le projet de base ;
- *.exr Sequence (Multilayer)* : la sortie, qui range toutes les couches dans un seul fichier.

![Figure 6.26 : Le graphe MRG_TRL01_Passes : l'entrée, les réglages globaux, le nœud Deferred Renderer, le nœud Object IDs ajouté, et la sortie .exr Sequence (Multilayer).](assets/images/placeholder_mrg_graphe_passes_unreal.jpg)

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_mrg_deferred_ppm_unreal.jpg"
caption: "Figure 6.27 : Le nœud Deferred Renderer sélectionné, panneau Details : rubrique Post Process Materials, Additional Post Process Materials dépliée, la profondeur cochée."
title: "La passe de profondeur"
---
Sélectionnez le nœud *Deferred Renderer*. Dans le panneau *Details*, cochez la case à gauche d'*Additional Post Process Materials* pour la modifier, puis dépliez-la.

Cochez *Enabled* sur l'entrée de la profondeur, `MovieRenderQueue_WorldDepth`.
```

### Recette · L'EXR et ses passes
- **1.** Dans la Movie Render Queue, dupliquez le travail de l'image héros calculée avec Lumen. *Output Resolution* : *1080p (FHD)*. Type de sortie : *EXR* au lieu de *PNG*. *File Name Format* : `conceptcar_passes_<initiales>_v001`.
- **2.** *Save As Movie Render Graph Config...* : `MRG_TRL01_Passes`, dans `/Game/TRL01/Cinematics/`.
- **3.** Ouvrez le graphe. Sur le nœud *Deferred Renderer*, cochez *Additional Post Process Materials*, puis *Enabled* sur l'entrée de la profondeur.
- **4.** Clic droit dans le graphe : ajoutez un nœud *Object IDs*, sur la même branche que *Deferred Renderer*.
- **5.** Enregistrez le graphe. Dans la file, décochez les autres travaux, puis *Render (Local)* : une seule image, en quelques secondes. Enfin, *Save Queue* : la file garde son quatrième travail.
Contrôle : un fichier EXR `conceptcar_passes_<initiales>_v001` est dans `Saved/MovieRenders/`, nettement plus lourd qu'un PNG. Corrigé : `MRG_TRL01_Passes_Corrige` et l'EXR de l'archive des images du corrigé.

### Lire les passes
Le formateur ouvre l'EXR du corrigé dans DJV ou dans Blender. Chaque couche s'affiche à son tour : l'image, la profondeur, les identifiants. Un clic sur la carrosserie, dans la couche Cryptomatte, isole le masque de la voiture : c'est lui qui servira à la détourer.

![Figure 6.28 : L'EXR du corrigé dans DJV : l'image principale, la couche de profondeur, la couche des identifiants d'objets, et le masque de la ConceptCar tiré du Cryptomatte.](assets/images/placeholder_exr_couches_passes_unreal.jpg)

> [!WARNING]
> Le nœud *Object IDs* n'apparaît pas : le plugin *Movie Render Queue Additional Render Passes* n'est pas actif. Il l'est dans le projet de base ; vérifiez-le dans *Edit > Plugins*, et s'il manque, activez-le avec la recette du chapitre 1, puis redémarrez l'éditeur. Un paquet de secours ne l'apporte pas : les plugins sont des réglages du projet, hors du dossier `TRL01`. Le rendu sort en PNG : le nœud de sortie *PNG* est resté dans le graphe ; remplacez-le par *.exr Sequence (Multilayer)*. Le graphe modifié n'a pas d'effet : il n'a pas été enregistré. La profondeur paraît toute blanche dans une visionneuse : elle est en centimètres, bien au-delà de 1 ; baissez l'exposition de la visionneuse.

```quiz
question: "Le mode Basic de la Movie Render Queue peut-il produire des passes de rendu ?"
options:
  - "Oui, avec le bouton EXR"
  - "Non : on convertit le travail en graphe, avec Save As Movie Render Graph Config..."
  - "Oui, avec Temporal Sample Count"
  - "Non : il faut High Resolution Screenshot"
correctIndices:
  - 1
explanation: "Le bouton EXR du mode Basic donne l'image principale en EXR, sans passes. Les passes s'ajoutent dans le graphe : le nœud Deferred Renderer pour la profondeur, le nœud Object IDs pour le Cryptomatte."
```

```quiz
question: "Quel format range l'image et toutes ses passes dans un seul fichier ?"
options:
  - "PNG"
  - "JPG"
  - "MP4"
  - "EXR multicouche"
correctIndices:
  - 3
explanation: "L'EXR multicouche range chaque passe dans une couche, en 16 bits flottants. PNG et JPG n'ont qu'une image ; MP4 est une vidéo."
```

### La situation
Revue de projet demain matin. Vous présentez la voiture au client : une image héros, une vidéo de présentation, un détail, et un fichier pour la retouche.

Le cadre se transpose hors de l'automobile : la présentation d'un siège de train, d'un module de cabine d'avion ou d'un petit appareil électroménager se prépare de la même façon.

### Les livrables
Quatre fichiers vont dans le dossier de la galerie que le formateur indique :
- **L'image héros :** 3840 × 2160 pixels, PNG : `conceptcar_heros_<initiales>_v001.png` ;
- **La vidéo de présentation :** 1920 × 1080 pixels, 30 images par seconde, 6 secondes, MP4 : `conceptcar_presentation_<initiales>_v001.mp4` ;
- **L'image de détail :** 2160 × 2160 pixels, JPG : `conceptcar_detail_<initiales>_v001.jpg` ;
- **L'image pour la retouche :** 1920 × 1080 pixels, EXR multicouche, avec la profondeur et les identifiants : `conceptcar_passes_<initiales>_v001.exr`.
La suite de PNG de la séquence, les captures de validation et la file `MRQ_TRL01_Livrables` restent dans votre projet.

Les noms suivent une convention : `<objet>_<vue>_<initiales>_v<version>.<extension>`, en minuscules, sans accent ni espace, les initiales en majuscules. Exemple : `conceptcar_heros_MJ_v001.png`.

### Recette · Livrer
- **1.** Ouvrez le dossier `Saved/MovieRenders/` de votre projet.
- **2.** Vérifiez chaque fichier : son nom, la taille de l'image, la lecture de la vidéo.
- **3.** Si l'éditeur a ajouté un numéro d'image au nom d'une image fixe, retirez-le en renommant le fichier.
- **4.** Copiez les quatre livrables dans le dossier de la galerie : sur le partage réseau, ou sur la clé USB qui circule.
Contrôle : vos quatre fichiers sont dans la galerie, bien nommés. Si vous êtes seul en formation, déposez-les dans le dossier de la galerie que le formateur vous indique, sur son poste ou sur la clé.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_galerie_dossier_livraison_unreal.jpg"
caption: "Figure 6.29 : Le dossier de la galerie, vu dans l'Explorateur de Windows : les quatre livrables conceptcar d'un apprenant, bien nommés."
title: "Une livraison propre"
---
Quatre fichiers, quatre noms qui disent l'objet, la vue, l'auteur et la version.

Un client, ou un collègue, les retrouve sans ouvrir le projet.
```

### Les livrables en plus
Si vous avez fini, ces paliers ajoutent un livrable chacun. Ils servent aussi d'exercices complémentaires, après la formation :
- **★ la vue de profil :** `LS_Fixe_Profil`, 3840 × 2160, JPG : `conceptcar_profil_<initiales>_v001.jpg` ;
- **★ la vue de situation :** `LS_Fixe_Situation`, dans `L_Exterieur`, 3840 × 2160, JPG : `conceptcar_situation_<initiales>_v001.jpg` ;
- **★ les autres vues du chapitre 5 :** `CAM_Dessus`, `CAM_Arriere`, `CAM_Heros_Cinema`, `CAM_Heros_Suivi` ou `CAM_Situation_Soleil`, si vous les avez posées, par le même schéma : une séquence d'une image, un travail. La résolution suit le capteur : 2160 × 2160 pour `CAM_Dessus`, en 1:1, et 3840 × 1608 pour `CAM_Heros_Cinema`, en 2,39:1 ;
- **★ l'image au Path Tracer :** `conceptcar_heros_pt_<initiales>_v001.png` (section 4), à montrer à côté de l'image Lumen ;
- **★★ l'image héros dans le cyclo :** la recette ci-dessous, `conceptcar_heros_studio_<initiales>_v001.png` ;
- **★★ la vidéo de la Yaris :** `LS_Yaris_Presentation` (mise en situation de la section 3), avec les réglages de séance : `yaris_presentation_<initiales>_v001.mp4`. Ajoutez son travail niveau `L_Yaris` ouvert. Le calcul est plus long que celui de la ConceptCar : lancez-le pendant la marge, ou hors séance.

### Recette · L'image héros dans le cyclo (palier ★★)
Le cyclo du chapitre 4, `L_Studio`, est votre studio à éclairage artificiel : un fond continu, des Rect Lights et des spots IES. Le fond est moins profond que le plateau : la place de `CAM_Heros` montrerait le bord du cyclo. La caméra du palier se pose donc sur le signet 1 du studio, la vue héros que vous y avez réglée au chapitre 4.
- **1.** Dans `L_Plateau`, sélectionnez `CAM_Heros`, puis `Ctrl + C`.
- **2.** Ouvrez `L_Studio`, puis `Ctrl + V`. Renommez la copie `CAM_Studio` : elle garde le capteur et la focale de `CAM_Heros`, 50 mm, et sa compensation à 0 ; on lui donne l'exposition du studio à l'étape 5.
- **3.** Appuyez sur `1` : la vue rejoint le signet héros du studio.
- **4.** Dans l'Outliner, clic droit sur `CAM_Studio`, puis *Move Object to Camera* : la caméra prend la place et l'orientation de la vue, sans inclinaison (*Roll* à 0).
- **5.** Réglez son exposition sur celle du studio. `CAM_Heros` est réglée pour le plein jour du plateau ; le cyclo est éclairé pour l'appareil d'usine du chapitre 4, un EV100 d'environ 9,9. Gardez l'ouverture ; à f/8, passez *Shutter Speed (1/s)* à `60` et *ISO* à `400`, comme au chapitre 5.
- **6.** Pilotez `CAM_Studio`, puis `G` : la ConceptCar entière, aucun bord du cyclo. Ajustez le cadre si besoin, puis éjectez la caméra.
- **7.** *Cinematics > Add Level Sequence* : `LS_Fixe_Studio`, dans `/Game/TRL01/Cinematics/`, d'une image, avec `CAM_Studio` sur sa piste *Camera Cuts*.
- **8.** Dans la file, niveau `L_Studio` ouvert : *Add*, `LS_Fixe_Studio`. 3840 × 2160, PNG, `conceptcar_heros_studio_<initiales>_v001`, 8 échantillons spatiaux, *None*. Décochez les autres travaux, puis *Render (Local)*.
Contrôle : l'image n'est ni brûlée ni sombre : la caméra a l'exposition du studio. Avec celle du plateau, quatre crans plus sombre, l'image serait presque noire.

> [!NOTE]
> L'étalonnage, la LUT et les effets d'optique du chapitre 5 sont dans le `PPV_Global` de `L_Plateau` : ils ne suivent pas la caméra. Le cyclo garde son propre volume. Comparez les deux images : la même caméra, deux éclairages, deux traitements.

```resource
title: "Les images du corrigé"
description: "Les visuels attendus : les trois captures de validation, l'image héros en 4K, la vidéo de présentation en MP4, l'image de détail en 2160 × 2160, l'image héros au Path Tracer, l'EXR multicouche avec ses passes, l'image héros dans le cyclo et la vidéo de la Yaris. Le fichier LISEZ-MOI donne le temps de calcul de chaque travail. Comparez-les avec les vôtres."
fileName: "TRL01_ch6_images_corrige.zip (taille à venir)"
downloadUrl: "https://github.com/M-Juguet/VIVFormation_Support_UnrealEngineImagery/releases/download/exercices/TRL01_ch6_images_corrige.zip"
```

```quiz
question: "Avant de livrer vos visuels, que vérifiez-vous ? Plusieurs réponses sont justes."
options:
  - "Le nom de chaque fichier, selon la convention"
  - "La taille et le rapport de chaque image"
  - "La lecture de la vidéo"
  - "Le multiplicateur de High Resolution Screenshot à 10"
  - "La présence des passes dans l'EXR"
correctIndices:
  - 0
  - 1
  - 2
  - 4
explanation: "Les noms, les tailles, la vidéo lisible et les passes présentes rendent la livraison exploitable. High Resolution Screenshot ne sert qu'à valider un angle, et un multiplicateur de 10 risque de faire planter le pilote graphique."
```

### Galerie des visuels
Le formateur projette d'abord les images héros, sans commentaire, puis les vidéos, à la suite.

Quelques volontaires commentent ensuite un choix : le cadrage du travelling, la vitesse de la tournette, un réglage de rendu. Le groupe pose une question au plus. Pour finir, chacun désigne le visuel d'un autre.

Si vous êtes seul, ou à deux, vos visuels sont projetés à côté de ceux du corrigé : vous commentez vos choix, et le formateur pose les questions qu'un groupe aurait posées. Le coup de cœur devient le visuel dont vous êtes le plus content, et pourquoi.

Si vous calculez une version longue ou HD en intersession, ou après la formation, déposez votre fichier par le lien Google Drive que le formateur vous communique : le groupe la verra ensuite.

### Bilan de la formation
**Les cinq journées.** Le formateur projette une vignette par journée ; pour chacune, le groupe nomme un geste clé :
- jour 1 : votre projet `TRL01_Imagerie` ouvert, équipé pour recevoir des données, rangé, avec le cyclo migré et la ConceptCar sur le plateau ;
- jour 2 : les gestes d'import, FBX, USD et pièces du NIST, et Nanite ; puis la Yaris importée, avec sa hiérarchie et ses pivots de roues ;
- jour 3 : la ConceptCar habillée de vos propres matériaux : un master et ses instances, des finitions triplanaires, une peinture multicouche, du verre ; puis votre bibliothèque appliquée à la Yaris ;
- jour 4 : trois éclairages : par image sur le plateau, artificiel dans le cyclo, naturel au bord d'un parc ;
- jour 5 : les quatre caméras du matin, puis un visuel de la galerie.

![Figure 6.30 : La planche du bilan : une vignette par journée, du projet de base ouvert sur le plateau, au jour 1, à l'image héros de la ConceptCar, au jour 5.](assets/images/placeholder_recapitulatif_semaine_unreal.jpg)

**Pour continuer :**
- cette application : les chapitres, les quiz, les défis et les exercices complémentaires ;
- le projet de base, à réutiliser comme plateau de rendu pour vos propres modèles ;
- les paquets de secours et les corrigés de chaque chapitre, pour revoir un geste ;
- la documentation d'Epic, en anglais, avec les mêmes libellés que l'interface ;
- Fab, pour les assets et les surfaces Megascans ; Poly Haven, pour des HDRI et des textures sous licence CC0 ;
- Affinity ou GIMP pour retoucher une image, DJV ou Blender pour lire un EXR.

**Questions.** Le temps qui reste sert à vos questions. Pour finir, chacun dit en une phrase ce qu'il appliquera dès la semaine prochaine ; seul, vous en parlez avec le formateur. Si vous n'avez pas terminé les quiz de l'application, faites-le avant de partir ou dans les jours qui viennent : ils récapitulent toute la formation.

### Pour ceux qui avancent vite
Les défis ★ et ★★ des sections servent aussi d'exercices complémentaires, en séance ou après la formation. La plupart apportent une notion nouvelle :
- **★ la vue de situation :** `CAM_Situation`, capturée puis rendue dans `L_Exterieur` (sections 1 et 4) ;
- **★★ une capture à fond transparent :** *Use custom depth as mask* dans *High Resolution Screenshot*, avec *Render CustomDepth Pass* sur la voiture (section 1) ;
- **★★ une séquence au bord du parc :** `LS_Exterieur_Situation`, dans `L_Exterieur`, avec `CAM_Situation` (section 2) ;
- **★★ des courbes sur mesure :** les tangentes du *Curve Editor* sur la tournette (section 3) ;
- **★ la Yaris qui roule :** 3 m en 3 secondes, les roues à −553° ; ★ son travelling ; ★★ voiture et roues sur la même courbe (mise en situation de la section 3) ;
- **★ la vue de profil et les autres vues du chapitre 5,** par le même schéma : une séquence d'une image, un travail (section 4) ;
- **★ le Path Tracer :** l'image héros en 1080p, puis, hors séance, en 4K (section 4) ;
- **★★ le cyclo :** l'image héros dans le studio à éclairage artificiel du chapitre 4 (section 5) ;
- **★★ le détourage :** le masque Cryptomatte de la voiture dans le compositeur de Blender, pour la poser sur un autre fond (section 5) ;
- **★★ d'autres passes :** les normales (`MovieRenderQueue_WorldNormal`) et l'occlusion ambiante (`MovieRenderQueue_AmbientOcclusion`), dans *Additional Post Process Materials* (section 5).
