## 1. Cine Camera : objectifs, capteurs, profondeur de champ

> [!NOTE]
> Ce chapitre part du plateau du projet de base, `L_Plateau`, avec la ConceptCar habillée au chapitre 3 et le ciel réglé au chapitre 4. Il réutilise sans les redire la navigation en `Z` `Q` `S` `D`, l'Outliner, le panneau *Details*, les signets, la copie avec `Ctrl + D` et le copier-coller (chapitre 1), l'import d'une texture (chapitre 3), le `PPV_Global` et sa convention d'exposition (chapitre 4). Il apporte les caméras de cinéma, la composition, l'exposition physique et le traitement de l'image. Les libellés correspondent à Unreal Engine 5.8, avec l'interface en anglais.

### Où l'on en est
La ConceptCar a reçu ses matériaux au jour 3 : peinture rouge cerise, vitres fumées, aluminium brossé, et la signature « ÉDITION CONCEPT · TRL01 » sur son flanc gauche. Au jour 4, vous avez éclairé le plateau par son ciel, le cyclo par des lumières de studio, et un décor au bord d'un parc. Côté production, la Yaris a été importée, habillée et ses émissifs posés.

Ce matin, vous concevez les images de la semaine, comme un photographe automobile : placer la caméra, composer, exposer, traiter l'image. Pas des vues d'avant, de trois quarts ou de côté : des images qui ont une intention. Cet après-midi, vous les calculerez.

Au chapitre 4, une phrase vous a été promise : la compensation d'exposition correspond à un réglage d'appareil photo, et vous le régleriez comme un photographe au chapitre 5. C'est ce matin.

À midi, vous savez :
- placer une *Cine Camera Actor*, la piloter et la nommer ;
- choisir une focale et un capteur, en sachant que c'est le recul qui fait la perspective ;
- régler la mise au point et la profondeur de champ ;
- composer une image : les tiers, les lignes, l'espace, l'horizon, la hauteur de la caméra, la lumière ;
- exposer une image comme un photographe en plein jour ;
- étalonner une image, régler la courbe de ton et appliquer une LUT ;
- doser le bloom, le vignettage, l'aberration chromatique et les lens flares ;
- reporter vos caméras sur des données de production, la Yaris.

![Figure 5.1 : Le but de la matinée, les quatre images du corrigé. En haut, l'image héros, la ConceptCar rouge cerise en trois quarts avant, vue de bas, sa signature lisible sur le flanc gauche, les deux pans du mur qui filent vers elle ; et le détail carré, la roue avant nette, la ligne de flanc qui file dans le flou. En bas, le profil pur, beaucoup d'air devant la voiture ; et la situation au bord d'un parc, en ville.](assets/images/placeholder_ch5_quatre_vues_cible_unreal.jpg)

```resource
title: "Paquet de secours du chapitre 5"
description: "L'état de fin du chapitre 4 pour le fil principal : les niveaux L_Plateau, avec ses signets, et L_Exterieur, éclairés, avec le PPV_Global de chaque niveau, sans la Yaris. À n'utiliser que si votre travail du chapitre 4 n'est pas exploitable. Décompressez l'archive, puis copiez son dossier TRL01 dans le dossier Content de votre projet, Unreal Engine fermé."
fileName: "TRL01_ch5_secours.zip (taille à venir)"
downloadUrl: "https://github.com/M-Juguet/VIVFormation_Support_UnrealEngineImagery/releases/download/exercices/TRL01_ch5_secours.zip"
```

### Recette · Ouvrir le plateau et vérifier l'exposition
Le chapitre 4 a présenté la convention d'exposition de la semaine. Vérifiez-la avant de commencer.
- **1.** Ouvrez `L_Plateau`, dans `/Game/TRL01/Maps/`.
- **2.** Sélectionnez `PPV_Global` dans l'Outliner. Dans *Details*, rubrique *Lens > Exposure* : *Metering Mode* est sur *Manual*, et *Apply Physical Camera Exposure* est coché.
- **3.** Notez sur un post-it la valeur d'*Exposure Compensation*, autour de −4 : c'est la référence de votre niveau.
- **4.** Dans le menu des modes d'affichage de la vue 3D, rubrique *Exposure*, vérifiez que *Game Settings* est coché.
Contrôle : `L_Plateau` est ouvert, et le post-it porte la compensation du niveau.

### La Cine Camera Actor
Une *Cine Camera Actor* imite une caméra de cinéma : un capteur, un objectif, une bague de mise au point et un diaphragme. Elle prend le relais des signets du chapitre 1 : un signet garde un point de vue, une caméra garde en plus tout le réglage de l'image.

Le plus simple est de la créer depuis la vue elle-même : elle naît exactement à l'endroit d'où vous regardez.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_viewport_create_camera_menu_unreal.jpg"
caption: "Figure 5.2 : Le menu de caméra de la vue 3D, ouvert depuis son libellé Perspective : dans la rubrique Create, le sous-menu Create Camera propose Cine Camera Actor."
title: "Créer une caméra depuis la vue"
---
Placez-vous d'abord à peu près au bon endroit : un signet du chapitre 1 vous y mène.

Puis, dans la barre de la vue 3D, ouvrez le menu qui porte le nom de la vue (*Perspective*) : rubrique *Create*, *Create Camera*, *Cine Camera Actor*.

Le panneau *Place Actors* la propose aussi, dans la rubrique *Cinematic*.
```

### Piloter une caméra
Vous avez piloté une lumière au chapitre 4 : clic droit dans l'Outliner, puis *Pilot*. Le geste est le même pour une caméra : la vue 3D regarde à travers elle, et chaque mouvement de navigation, en `Z` `Q` `S` `D` et à la souris, la déplace.

Trois choses sont nouvelles :
- `Ctrl + Maj + P` (*Pilot Selected Actor*) pilote la caméra sélectionnée. La rubrique *Cameras* du menu de caméra de la vue liste aussi les caméras du niveau ;
- le bouton d'éjection, en haut à gauche de la vue pilotée, rend la vue libre. Le menu contextuel propose aussi *Stop piloting 'CAM_Heros'*, et le menu de caméra de la vue, *Stop Piloting Actor* ;
- les bandes sombres qui montrent le format de la caméra (figure 5.4).

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_outliner_pilot_camera_unreal.jpg"
caption: "Figure 5.3 : Clic droit sur CAM_Heros dans l'Outliner de L_Plateau : la commande Pilot 'CAM_Heros'."
title: "La commande Pilot"
---
La commande reprend le nom de la caméra : *Pilot 'CAM_Heros'*.

Nommez donc chaque caméra dès sa création, avec `F2` : vous saurez toujours laquelle vous pilotez.
```

![Figure 5.4 : La vue 3D pendant le pilotage de CAM_Heros, sur le plateau. En haut à gauche, le libellé du pilote et le bouton d'éjection. Les bandes sombres, en haut et en bas, montrent le format de la caméra.](assets/images/placeholder_viewport_piloting_camera_unreal.jpg)

### Recette · Créer CAM_Heros
- **1.** Dans `L_Plateau`, rappelez le signet héros, posé au chapitre 1.
- **2.** Menu de la vue (*Perspective*), *Create Camera*, *Cine Camera Actor*.
- **3.** `F2` : nommez la caméra `CAM_Heros`.
- **4.** Clic droit sur `CAM_Heros` dans l'Outliner, *Pilot 'CAM_Heros'*. Naviguez en `Z` `Q` `S` `D` : la caméra suit.
- **5.** Éjectez-vous et comparez avec la vue libre, puis pilotez de nouveau avec `Ctrl + Maj + P`.
Contrôle : `CAM_Heros` est dans l'Outliner, et vous savez la piloter puis vous éjecter.

> [!IMPORTANT]
> **Deux surprises à la première pose, toutes deux normales.**
> - **L'image pilotée est un peu plus claire que la vue libre.** La caméra impose son ouverture d'usine, f/2,8, alors que la vue libre expose comme à f/4 : un cran d'écart. Ne touchez pas au volume : la section 3 règle l'exposition dans la caméra.
> - **La mise au point d'usine est à 100 000 cm, soit 1 km.** Dès que vous allongerez la focale, la voiture deviendra floue. Vous réglerez la netteté un peu plus loin.

### Le panneau de la Cine Camera
Sélectionnez `CAM_Heros`. Dans *Details*, la rubrique *Current Camera Settings* rassemble l'essentiel : *Filmback*, le capteur ; *Lens Settings*, l'objectif ; *Focus Settings*, la mise au point ; *Current Focal Length*, la focale ; *Current Aperture*, l'ouverture ; *Exposure Method*, le lien avec l'exposition.

![Figure 5.5 : Le panneau Details de CAM_Heros, rubrique Current Camera Settings : Filmback et son préréglage, Lens Settings, Focus Settings, Current Focal Length, Current Aperture, Current Focus Distance et Exposure Method.](assets/images/placeholder_cine_camera_current_settings_unreal.jpg)

### La focale, et le recul
La focale (*Current Focal Length*) règle l'angle de vue : une courte focale (24 mm) voit large, une longue focale (70 à 100 mm) voit serré. Mais ce n'est pas elle qui fait la perspective : **c'est le recul.**
- Pour garder la voiture à la même taille, une courte focale oblige à s'approcher : la calandre, toute proche, enfle, et l'arrière fuit.
- Une longue focale permet de reculer : les distances entre l'avant et l'arrière deviennent faibles devant la distance à la caméra, et les proportions reviennent celles du dessin.
- Du même endroit, 50 et 70 mm donnent exactement la même perspective : l'image à 70 mm est un recadrage de celle à 50 mm.

Sur le plateau, le plus grand recul se trouve sur les diagonales, vers les coins arrondis du mur : environ 11,5 m. C'est là que vous poserez l'image héros.

Une caméra neuve prend la focale qui correspond au champ de la vue, souvent 10 à 20 mm : réglez-la aussitôt. Pour 50 mm, tapez `50`.

![Figure 5.6 : En haut, la ConceptCar à la même taille, à 24 mm de près, puis à 70 mm de loin : la calandre enfle à 24 mm, les proportions reviennent à 70 mm. En bas, du même endroit, à 50 puis à 70 mm : la perspective est identique, seul le cadre se resserre.](assets/images/placeholder_focal_length_comparison_unreal.jpg)

### Le capteur : Filmback
Le capteur (*Filmback*) fixe le format de l'image et le champ de vision. Un capteur de 36 × 20,25 mm donne une image en 16:9 ; un capteur carré, une image en 1:1. À focale égale, un petit capteur cadre plus serré.

Le préréglage d'usine est *16:9 Digital Film* (23,76 × 13,365 mm). Pour les vues en 16:9, choisissez *16:9 DSLR* (36 × 20,25 mm) : sa largeur est celle d'un capteur photo plein format, et les focales y ont le sens qu'elles ont en photographie.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_filmback_presets_menu_unreal.jpg"
caption: "Figure 5.7 : La liste des préréglages de Filmback, ouverte : 16:9 Film, 16:9 Digital Film, 16:9 DSLR, Super 35mm, Full Frame DSLR et les autres formats."
title: "Les préréglages de capteur"
---
Dépliez *Filmback* : la liste des préréglages est en haut. Choisissez *16:9 DSLR*.

*Sensor Aspect Ratio* affiche le rapport obtenu : 1,78 pour du 16:9.
```

![Figure 5.8 : La même ConceptCar, du même endroit, avec la même focale de 50 mm. À gauche, le capteur 16:9 DSLR ; à droite, le capteur Super 16mm : le champ se resserre.](assets/images/placeholder_sensor_size_comparison_unreal.jpg)

> [!NOTE]
> L'objectif d'usine, *Universal Zoom* (rubrique *Lens Settings*), va de 4 à 1000 mm et de f/1,2 à f/22. Gardez-le : il accepte toutes les focales et toutes les ouvertures du chapitre.

### Recette · Focale, capteur et recul
- **1.** Sélectionnez `CAM_Heros`. *Filmback* : *16:9 DSLR*.
- **2.** *Current Focal Length* : 50 mm (tapez `50`).
- **3.** Pilotez `CAM_Heros` et reculez le long de la diagonale avant gauche du plateau, jusqu'à environ 11,5 m de la voiture, sans sortir du mur. Elle est floue : c'est la mise au point à 1 km.
- **4.** Sans bouger, essayez 70 mm, puis revenez à 50 mm : seul le cadre change.
Contrôle : `CAM_Heros` est à 50 mm, sur la diagonale, et vous savez dire ce qui fait la perspective.

### La mise au point
La rubrique *Focus Settings* règle la netteté :
- *Focus Method* : *Manual*, la valeur d'usine, fait le point à la distance de *Manual Focus Distance*. *Tracking* suit un acteur, *Disable* coupe la profondeur de champ ;
- *Manual Focus Distance*, en centimètres. **Une caméra neuve fait le point à 100 000 cm, soit 1 km** ;
- la pipette, à droite de *Manual Focus Distance* : cliquez-la, puis cliquez sur l'objet dans la vue ;
- *Draw Debug Focus Plane* affiche le plan de netteté en violet.

Sur une voiture entière, faites le point au premier tiers de sa profondeur, par exemple sur la roue avant : la zone nette s'étend un peu plus loin derrière le point que devant.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_focus_settings_panel_unreal.jpg"
caption: "Figure 5.9 : La rubrique Focus Settings : Focus Method sur Manual, Manual Focus Distance et sa pipette, puis Draw Debug Focus Plane coché."
title: "La rubrique Focus Settings"
---
Vous pouvez aussi taper la distance avec son unité : `980cm`.

La pipette est plus sûre : elle mesure la distance exacte de la caméra à l'objet cliqué.
```

![Figure 5.10 : Draw Debug Focus Plane coché : le plan violet traverse le centre de la roue avant gauche de la ConceptCar, là où l'image est nette.](assets/images/placeholder_debug_focus_plane_unreal.jpg)

### L'ouverture et la profondeur de champ
L'ouverture (*Current Aperture*) se règle en f-stop : 2,8 d'usine. Plus le nombre est petit, plus la zone nette est courte :
- à f/2,8, à 6,5 m d'une roue avec 100 mm, environ 50 cm sont nets : la roue ; le reste se fond dans le flou ;
- à f/8, la zone nette s'étend : toute la voiture peut être nette.

L'ouverture change aussi la luminosité de l'image. La section 3 l'explique.

![Figure 5.11 : CAM_Detail à f/2,8 puis à f/8, sans autre changement. À f/8, la netteté gagne le flanc, mais l'image s'assombrit : la section 3 en donne la raison.](assets/images/placeholder_aperture_dof_comparison_unreal.jpg)

### Un capteur carré pour le détail
Pour une image carrée, donnez au capteur deux côtés égaux : *Sensor Width* `24mm` et *Sensor Height* `24mm`. Aucun préréglage ne le propose.

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_cam_detail_square_frame_unreal.jpg"
caption: "Figure 5.12 : La vue pilotée de CAM_Detail : le cadre est carré, des bandes sombres l'encadrent à gauche et à droite."
title: "Un cadre carré"
---
Pilotée, la caméra montre son format par des bandes sombres : c'est l'effet de *Constrain Aspect Ratio* (rubrique *Camera Options*), coché d'usine.

Cet après-midi, l'image carrée sera calculée en 1080 × 1080 pixels.
```

### Recette · La netteté de CAM_Heros, et CAM_Detail
- **1.** `CAM_Heros` : avec la pipette, faites le point sur la roue avant gauche. *Current Aperture* : `8`. Toute la voiture est nette ; l'image est plus sombre.
- **2.** Rappelez le signet détail. *Create Camera*, *Cine Camera Actor*, nommez-la `CAM_Detail`.
- **3.** *Filmback* : *Sensor Width* `24mm`, *Sensor Height* `24mm`. *Current Focal Length* : `100`. *Current Aperture* : `2.8`.
- **4.** Avec la pipette, faites le point sur le centre de la jante avant gauche.
Contrôle : `CAM_Heros` est nette à f/8 ; `CAM_Detail` est carrée, à 100 mm et f/2,8. Vous composerez son image à la section 2.

> [!WARNING]
> Une caméra qui saute à chaque mouvement de souris : vous la pilotez encore. Une focale de 10 à 20 mm après la création : tapez la focale. Tout est flou : *Manual Focus Distance* est restée à 100 000 cm, ou la pipette a cliqué le sol ou le mur. Le dos du mur dans le cadre : la caméra est sortie du carré ; ramenez-la à l'intérieur.

> [!CAUTION]
> **Défi ★ · La mise au point qui suit.** Copiez `CAM_Heros` avec `Ctrl + D`, nommez la copie `CAM_Heros_Suivi`. Passez *Focus Method* sur *Tracking*, puis, dans *Tracking Focus Settings*, choisissez `ConceptCar` dans *Actor to Track*. La ConceptCar n'a pas d'acteur pour ses roues : visez la roue avant gauche par *Relative Offset*, environ X `155cm`, Y `-87cm`, Z `38cm`, à ajuster avec *Draw Debug Focus Plane*. Pilotez la copie autour de la voiture : la netteté reste sur la roue. Le chapitre 6 en tirera une image fixe, en palier. Gardez `CAM_Heros_Suivi` ; ne touchez pas à `CAM_Heros`.

```quiz
question: "Vous prenez deux images de la ConceptCar du même endroit, l'une à 50 mm, l'autre à 70 mm. Laquelle tasse le plus la perspective ?"
options:
  - "Celle à 70 mm"
  - "Celle à 50 mm"
  - "Aucune : du même endroit, la perspective est la même ; l'image à 70 mm est un recadrage"
  - "Cela dépend du capteur"
correctIndices:
  - 2
explanation: "C'est le recul qui fait la perspective. La longue focale sert à garder la voiture grande dans le cadre quand on recule ; du même endroit, elle ne fait que recadrer."
```

```quiz
question: "Votre Cine Camera toute neuve montre la ConceptCar entièrement floue. Pourquoi ?"
options:
  - "L'ouverture est trop petite"
  - "La mise au point d'usine est à 100 000 cm, soit 1 km"
  - "Le capteur est trop petit"
  - "Game Settings est décoché dans la vue"
correctIndices:
  - 1
explanation: "Une caméra neuve fait le point à 1 km. Prenez la distance avec la pipette de Manual Focus Distance, et vérifiez-la avec Draw Debug Focus Plane."
```

```quiz
question: "Qu'est-ce qui rend carré le cadre de CAM_Detail ?"
options:
  - "La focale de 100 mm"
  - "Un capteur aux côtés égaux : Sensor Width égal à Sensor Height"
  - "Le préréglage d'objectif Universal Zoom"
  - "La pipette de mise au point"
correctIndices:
  - 1
explanation: "Le format de l'image est celui du capteur. Avec 24 × 24 mm, la caméra cadre un carré ; la focale ne change que l'angle de vue."
```

## 2. Composer une image

> [!NOTE]
> Cette section part de la caméra et de ses réglages (section 1), des signets (chapitre 1) et du ciel du plateau (chapitre 4). Elle apporte la composition : les repères de l'éditeur, les tiers, les lignes, l'espace, l'horizon, la hauteur de la caméra et la lumière. Vous y composez les trois images du plateau.

### Une image, une intention
Une vue d'avant, de trois quarts ou de côté montre une voiture. Une image de photographe dit quelque chose d'elle. Avant de régler, sachez ce que l'image doit dire :
- **la présence,** pour l'image héros : la voiture qui domine ;
- **le dessin,** pour le détail : une pièce et la ligne qui en part ;
- **la ligne,** pour le profil : la silhouette pure, comme un plan ;
- **l'usage,** pour la situation : la voiture dans un lieu.

Les règles qui suivent servent ces intentions. Elles ne s'appliquent pas toutes à chaque image.

![Figure 5.13 : Le plateau vu de dessus. Le mur forme un carré fermé à coins arrondis ; la ConceptCar est au centre, l'avant vers la droite du schéma. Les flèches montrent l'axe de chaque caméra : l'image héros depuis la diagonale avant gauche, le détail le long du flanc, le profil face au flanc gauche, la vue de dessus à la verticale, la vue arrière depuis la diagonale arrière gauche. Le soleil vient de l'avant, un peu à droite.](assets/images/placeholder_ch5_plan_plateau_cameras_schema_unreal.jpg)

### Les repères de composition de l'éditeur
La vue 3D ordinaire n'affiche pas de grille. Pour composer, passez la vue en vue cinématique :
- dans le menu de caméra de la vue, rubrique *Viewport Type*, choisissez *Cinematic Viewport* ;
- la vue prend le format de la caméra pilotée, avec un bouton de repères dans sa barre ;
- pour revenir, même rubrique, *Default Viewport*.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_viewport_type_cinematic_menu_unreal.jpg"
caption: "Figure 5.14 : Le menu de caméra de la vue, rubrique Viewport Type : Default Viewport et Cinematic Viewport."
title: "La vue cinématique"
---
La vue cinématique est celle du Sequencer, que vous retrouverez cet après-midi.

Ce matin, elle sert à composer : pilotez la caméra, puis passez dans cette vue.
```

Les repères se choisissent dans un menu de la vue cinématique :
- les *Composition Overlays* : *Grid (3x3)*, la grille des tiers ; *Grid (2x2)*, les axes ; *Crosshair*, le centre ; *Rabatment*, les deux carrés du rabattement ;
- les cadres (*Frames*) : *Action Safe* (95 %), *Title Safe* (90 %), *Custom Safe* (85 %), et *Letterbox Mask*, un masque au format cinéma ;
- une teinte (*Tint*), pour lire les repères sur un fond clair.

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_cinematic_composition_overlays_unreal.jpg"
caption: "Figure 5.15 : Le menu des repères de la vue cinématique : Composition Overlays (Grid (3x3), Grid (2x2), Crosshair, Rabatment), les cadres Action Safe, Title Safe, Custom Safe et Letterbox Mask, et la teinte."
title: "Les repères"
---
Choisissez *Grid (3x3)* : c'est la grille des tiers, le repère de toute la matinée.

Les cadres de sécurité servent aux images qui seront recadrées ou habillées de texte.
```

### Les règles d'une image automobile
- **Les tiers.** Placez le sujet, ou son point fort, sur une ligne ou une intersection des tiers, plutôt qu'au centre. Quand la voiture remplit le cadre, la règle porte sur son point fort, la face avant ou une roue, et sur les lignes horizontales : le sommet du mur, l'horizon.
- **Les lignes directrices.** Les lignes du décor et de la carrosserie conduisent le regard. Sur le plateau : le sommet du mur, ses deux pans qui filent vers un coin, la ligne d'épaule et le bas de caisse de la voiture.
- **L'espace.** Laissez de l'air devant la voiture, du côté où elle « regarde ». Une voiture qui touche le bord par l'avant paraît bloquée.
- **L'horizon et la hauteur de la caméra.** La hauteur donne le caractère de l'image :
  - basse, de 40 à 60 cm : la voiture domine, elle a de la présence ;
  - à hauteur de caisse, environ 72 cm, la mi-hauteur de la voiture : un profil pur, sans toit ni dessous de caisse ;
  - haute : une vue graphique, la voiture dessinée sur le sol.

  Par défaut, gardez la caméra horizontale : les verticales restent droites.
- **L'inclinaison.** La caméra peut tourner sur son axe de vue : c'est le Roll, *Rotation X* dans *Details*. Une inclinaison de quelques degrés dynamise l'image ; à 1 ou 2°, elle passe pour une erreur de niveau ; au-delà d'une dizaine de degrés, la voiture semble glisser et l'image tourne à l'effet de style.
- **La focale et le recul.** Le recul flatte les proportions ; la focale cadre. Sur le plateau, le plus grand recul est sur les diagonales.
- **La profondeur de champ.** La zone nette dit où regarder.
- **La lumière.** Le soleil du ciel sculpte la carrosserie. Sur le plateau, il vient de l'avant de la voiture, un peu sur sa droite, à 30 à 35° de hauteur : la face avant et le capot au soleil, le flanc gauche dans une ombre douce lue par les reflets du ciel, un filet de lumière sur la ligne d'épaule.

### L'image héros : la présence
`CAM_Heros` se pose sur la diagonale avant gauche du plateau, le plus grand recul : environ 11,5 m. La caméra est basse, à 55 cm : la voiture domine. À 50 mm, elle occupe environ la moitié de la largeur du cadre.
- Posez-la sur le tiers droit : son avant, tourné vers la gauche, s'ouvre sur un bon tiers d'espace libre.
- Derrière elle, les deux pans du mur filent vers le coin opposé du carré. Ce coin se cale sur le tiers droit, au-dessus du toit : ce sont vos lignes directrices.
- Inclinez la caméra de 4°, *Rotation X* à `-4` : le pan droit du mur devient horizontal derrière l'arrière de la voiture, et le pan gauche monte vers son avant. La voiture semble prendre son élan vers l'espace libre.
- Le ciel occupe le haut de l'image, plus large à droite.

![Figure 5.16 : CAM_Heros composée, avec la grille des tiers de la vue cinématique. La ConceptCar, vue de bas, est posée sur le tiers droit ; son avant s'ouvre sur l'air, à gauche. L'image est inclinée de 4° : le pan droit du mur est horizontal, le pan gauche monte vers l'avant de la voiture ; le coin du mur se cale sur le tiers droit, au-dessus du toit ; le ciel occupe le haut du cadre.](assets/images/placeholder_cam_heros_grid_thirds_unreal.jpg)

> [!NOTE]
> Pourquoi pas 85 mm ? Sur ce plateau, la voiture déborderait du cadre : il faudrait 14 à 15 m de recul, et le mur n'en offre que 11,5. La longue focale demande la place de son recul. À 70 mm, depuis la même place, la voiture remplit le cadre : le défi de cette section compare les deux images.

![Figure 5.17 : La même ConceptCar vue de trois hauteurs. À 55 cm, elle domine : la présence. À 72 cm, à hauteur de caisse, elle se lit comme un plan : la ligne. À 4 m, elle se dessine sur le sol : le graphisme.](assets/images/placeholder_camera_height_comparison_unreal.jpg)

### Le détail : le dessin
`CAM_Detail` raconte le dessin par une pièce et la ligne qui en part : la roue avant gauche, nette, et le flanc qui file vers l'arrière, dans le flou. La caméra se place devant et à gauche de la roue, à environ 45 cm du sol, et regarde vers l'arrière en rasant le flanc. La roue se pose sur un tiers bas, la ligne de flanc traverse le cadre en diagonale, et la faible profondeur de champ, à f/2,8, guide le regard.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_cam_detail_flank_line_unreal.jpg"
caption: "Figure 5.18 : CAM_Detail composée : la roue avant gauche nette, sur un tiers bas ; la ligne de flanc en diagonale, qui file vers l'arrière dans le flou."
title: "Une pièce et sa ligne"
---
À 6,5 m de la roue, à 100 mm et f/2,8, environ 50 cm sont nets.

La roue est lue d'abord ; le flou dit que la ligne continue.
```

### Recette · Composer CAM_Heros et CAM_Detail
- **1.** Pilotez `CAM_Heros`. Menu de caméra de la vue, *Viewport Type*, *Cinematic Viewport*. Dans le menu des repères, *Grid (3x3)*.
- **2.** Descendez la caméra à environ 55 cm, sur la diagonale avant gauche, à environ 11,5 m de la voiture. Pour une position exacte, tapez dans *Details* : *Location* `813cm`, `-813cm`, `55cm` ; *Rotation* `-4`, `1`, `128.5`.
- **3.** Composez : la voiture sur le tiers droit, de l'air devant elle, le coin du mur au-dessus du toit. Vérifiez l'inclinaison : le pan droit du mur horizontal, le pan gauche qui monte vers l'avant. Reprenez la mise au point sur la roue avant gauche. Si vous avez fait le défi de la section 1, tapez les mêmes *Location* et *Rotation* à `CAM_Heros_Suivi`.
- **4.** Pilotez `CAM_Detail`. Placez-la devant et à gauche de la roue avant gauche, à environ 45 cm du sol, en rasant le flanc. Position exacte : *Location* `718cm`, `-425cm`, `45cm` ; *Rotation* `0`, `-0.4`, `150`.
- **5.** Composez : la roue sur un tiers bas, la ligne de flanc en diagonale. Reprenez la mise au point sur le centre de la jante.
Contrôle : comparez avec les figures 5.16 et 5.18, et dites l'intention de chaque image. Corrigé : `CAM_Heros` et `CAM_Detail` du niveau `L_Plateau_Cameras_Corrige`.

### Le profil : la ligne
Un profil pur se prend à hauteur de caisse, caméra horizontale : on ne voit ni le toit ni le dessous de caisse, et la voiture se lit comme un plan. Sur le plateau, le mur limite le recul à environ 8,5 m du flanc. À cette distance, 40 mm cadre la voiture avec beaucoup d'air ; une focale plus longue la couperait, sans rien changer à la perspective, qui est celle du recul.

Pour laisser de l'air devant la voiture, décalez la caméra vers l'avant de la voiture, sans la tourner : la voiture glisse vers la droite du cadre. Le sommet du mur, au fond, trace une ligne horizontale près du tiers supérieur.

### Consignes · CAM_Profil, par copie de CAM_Heros
À vous, seul :
- éjectez-vous ; sélectionnez `CAM_Heros`, `Ctrl + D`, puis `F2` : `CAM_Profil` ;
- dans *Details*, *Transform* : *Location* X `100cm`, Y `-950cm`, Z `72cm` ; *Rotation* X `0`, Y `0`, Z `90`. *Rotation X* à `0` annule l'inclinaison héritée de `CAM_Heros` : un profil pur reste horizontal ;
- *Current Focal Length* : `40` ;
- pilotez-la, en vue cinématique avec la grille : la voiture à droite, un tiers d'air devant elle, le sommet du mur au-dessus. Ne la tournez pas ;
- refaites la mise au point avec la pipette, sur la portière avant gauche : environ 850 cm.
Contrôle : `CAM_Profil` montre un profil pur, la signature lisible sur la portière. Corrigé : `CAM_Profil` du niveau `L_Plateau_Cameras_Corrige`.

![Figure 5.19 : CAM_Profil : le profil pur de la ConceptCar à 40 mm, à hauteur de caisse ; la voiture à droite, un tiers d'air devant elle ; le sommet du mur près du tiers supérieur ; la signature ÉDITION CONCEPT · TRL01 sur la portière.](assets/images/placeholder_cam_profil_view_unreal.jpg)

> [!WARNING]
> Pas de bouton de repères : la vue n'est pas en *Cinematic Viewport*, ou aucune caméra n'est pilotée. Une voiture au centre du cadre : laissez l'air devant elle. Une image héros prise à hauteur d'œil : la voiture paraît petite et plate ; descendez. Un profil qui fuit : la caméra n'est pas horizontale, ou elle a été tournée au lieu d'être décalée. Une image qui penche sans raison : *Rotation X* n'est pas à 0, ou l'inclinaison est trop faible pour paraître voulue. Le dos du mur dans le cadre : la caméra est sortie du carré.

> [!CAUTION]
> **Défi ★ · La même place, deux images.** Copiez `CAM_Heros`, passez la copie à 70 mm sans la déplacer, et recadrez-la en la tournant vers la voiture, *Rotation Z* vers `132.6` : la voiture remplit le cadre. Comparez avec `CAM_Heros` : la perspective est identique, seule la composition change. Laquelle préférez-vous, et pourquoi ?

```quiz
question: "Votre ConceptCar regarde vers la gauche du cadre. Où laissez-vous le plus d'air ?"
options:
  - "À gauche, devant elle"
  - "À droite, derrière elle"
  - "Au-dessus d'elle"
  - "Nulle part : la voiture au centre"
correctIndices:
  - 0
explanation: "L'air devant la voiture lui donne de l'élan. Une voiture qui touche le bord du cadre par l'avant paraît bloquée."
```

```quiz
question: "Pour un profil pur, sans voir ni le toit ni le dessous de caisse, à quelle hauteur placez-vous la caméra ?"
options:
  - "Au ras du sol"
  - "À hauteur de caisse, environ la mi-hauteur de la voiture"
  - "À hauteur d'œil"
  - "Au-dessus du toit"
correctIndices:
  - 1
explanation: "À mi-hauteur de la voiture, caméra horizontale, on ne voit ni le dessus ni le dessous : la silhouette se lit comme un plan."
```

```quiz
question: "Vous copiez CAM_Heros pour créer CAM_Profil. Que réglez-vous de nouveau ? Plusieurs réponses sont justes."
options:
  - "Sa position et son orientation"
  - "Sa focale"
  - "Sa mise au point"
  - "Son nom"
  - "Son capteur, qui ne se copie pas"
correctIndices:
  - 0
  - 1
  - 2
  - 3
explanation: "La copie emporte tous les réglages, capteur et inclinaison compris. La position, l'orientation (Rotation X remise à 0), la focale et la mise au point changent avec le point de vue, et le nom doit dire ce que montre la caméra."
```

## 3. Exposition : ISO, vitesse, ouverture

> [!NOTE]
> Cette section part du `PPV_Global` et de sa convention d'exposition (chapitre 4), des cases d'override (chapitre 4) et de *Current Aperture* (section 1). Elle apporte le cran, les trois réglages de l'exposition, le plein jour en EV, la compensation propre à la caméra, et l'exposition locale du plateau.

### Trois réglages, une même unité : le cran
Un appareil photo dose la lumière avec trois réglages. Chacun double ou divise par deux la lumière à chaque cran :
- **l'ouverture** (f/2,8, f/4, f/5,6, f/8…) : fermer d'un cran divise la lumière par deux. Elle règle aussi la profondeur de champ ;
- **la vitesse** (1/250, 1/500, 1/1000 s…) : un temps deux fois plus court divise la lumière par deux. Dans Unreal Engine, elle ne règle que la luminosité ;
- **l'ISO** (100, 200, 400…) : doubler l'ISO double la luminosité. Unreal Engine ne simule pas le bruit d'un capteur.

![Figure 5.20 : Le triangle de l'exposition. L'ouverture, la vitesse et l'ISO dosent la même lumière, cran par cran. En plein jour, à EV 14 et ISO 100 : f/2,8 à 1/2000 s, f/4 à 1/1000 s, f/5,6 à 1/500 s, f/8 à 1/250 s, f/11 à 1/125 s.](assets/images/placeholder_exposure_triangle_unreal.jpg)

### Le plateau est en plein jour
Le ciel du plateau donne une lumière de jour. Le `PPV_Global` est réglé en *Manual*, *Apply Physical Camera Exposure* coché, avec une *Exposure Compensation* d'environ −4.

La vue de travail imite un appareil d'usine : f/4, 1/60 s, ISO 100. Seul, il exposerait comme pour une pièce éclairée, EV 9,9. La compensation de −4 le corrige : l'exposition effective est d'environ **EV 14, celle d'un jour lumineux.**

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_ppv_exposure_manual_unreal.jpg"
caption: "Figure 5.21 : Le PPV_Global, rubrique Lens > Exposure : Metering Mode sur Manual, Exposure Compensation autour de −4, et Apply Physical Camera Exposure coché."
title: "L'exposition du volume"
---
Ces réglages servent la vue de travail. Ils ne bougent plus.

*Apply Physical Camera Exposure* doit rester coché : c'est lui qui fait compter l'ouverture, la vitesse et l'ISO.
```

### L'exposition locale du plateau
Sous *Exposure*, la rubrique *Lens > Local Exposure* a été réglée par la recette du projet de base, neutre et sans effet « HDR ». Vous la gardez telle quelle. L'exposition locale sépare l'image en deux couches, la base et le détail, et réduit le contraste de la base : les ombres se débouchent, les hautes lumières se tiennent.
- *Highlight Contrast* et *Shadow Contrast* : sous 1, l'effet est actif ; Epic conseille 0,6 à 1 ;
- *Detail Strength* : le détail local ; Epic conseille de le laisser à 1 ;
- *Blurred Luminance Blend* : la façon de calculer la base ; Epic conseille 0,4 à 0,6 ;
- *Middle Grey Bias*, en options avancées : le gris moyen, en crans ; 0 est neutre.

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_ppv_local_exposure_unreal.jpg"
caption: "Figure 5.22 : Le PPV_Global, rubrique Lens > Local Exposure : les réglages neutres de la recette, et Middle Grey Bias à 0 dans les options avancées."
title: "Une exposition locale neutre"
---
Décochez puis recochez *Shadow Contrast* : les ombres se creusent, puis se débouchent.

Le projet d'origine du formateur avait un *Middle Grey Bias* à 10 : il compensait une exposition non physique. Le plateau remasterisé n'en a plus besoin.
```

### Votre caméra est un vrai appareil
Un photographe, en plein jour, ne compense pas : il règle son appareil sur la lumière. Vos caméras font de même.
- La caméra impose son ouverture : *Exposure Method* est sur *Enabled* d'usine. À f/8, elle voit deux crans plus sombre que la vue.
- Dans sa propre rubrique *Post Process*, elle prend sa compensation et ses réglages. Ce que règle la caméra passe avant le volume.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_cine_camera_exposure_method_unreal.jpg"
caption: "Figure 5.23 : Current Camera Settings : Exposure Method sur Enabled, et Current Aperture à 8."
title: "Exposure Method"
---
Laissez *Exposure Method* sur *Enabled*.

L'ouverture de la caméra compte alors pour la netteté et pour la lumière, comme sur un vrai objectif.
```

Dans la rubrique *Post Process* de la caméra :
- *Lens > Exposure > Exposure Compensation* : cochez-la, à `0`. La caméra ne reprend plus la correction de la vue de travail ;
- *Lens > Camera* : cochez *Shutter Speed (1/s)* et *ISO*.

En plein jour, à EV 14 : **f/8, 1/250 s, ISO 100.** C'est un cran sous la règle des photographes au soleil franc, f/16 à 1/125 s.

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_camera_post_process_lens_camera_unreal.jpg"
caption: "Figure 5.24 : La rubrique Post Process de CAM_Heros : Lens > Exposure, Exposure Compensation coché à 0 ; Lens > Camera, Shutter Speed (1/s) coché à 250 et ISO coché à 100."
title: "Le réglage d'un vrai appareil"
---
Cochez chaque case : sans elle, le réglage ne s'applique pas.

La vitesse s'écrit comme un dénominateur : `250` veut dire 1/250 s.
```

### Les réglages équivalents
À EV 14 et ISO 100, plusieurs couples donnent la même lumière : f/2,8 à 1/2000 s, f/5,6 à 1/500 s, f/8 à 1/250 s. Choisissez d'abord l'ouverture pour la netteté, puis la vitesse rend la lumière. Seule la profondeur de champ change.

Une exposition juste n'est pas toujours la même. Une image un demi-cran plus claire est un choix ; en contre-jour, on ouvre d'un cran pour déboucher la face à l'ombre.

![Figure 5.25 : CAM_Detail réglée trois fois, avec la même luminosité : f/2,8 à 1/2000 s, f/5,6 à 1/500 s, f/8 à 1/250 s, toutes à ISO 100. Seule la zone nette change, de plus en plus longue sur le flanc.](assets/images/placeholder_exposure_equivalence_unreal.jpg)

### Recette · Exposer les trois caméras du plateau
- **1.** Pilotez `CAM_Heros` : à f/8, l'image est sombre.
- **2.** Rubrique *Post Process*, *Lens > Exposure* : cochez *Exposure Compensation*, tapez `0`. L'image devient très claire : c'est normal.
- **3.** *Lens > Camera* : cochez *Shutter Speed (1/s)*, `250` ; cochez *ISO*, `100`. La luminosité revient.
- **4.** Faites de même pour `CAM_Profil`, et pour `CAM_Heros_Suivi` si vous l'avez : compensation `0`, 1/250 s, ISO 100.
- **5.** `CAM_Detail`, à f/2,8 : compensation `0`, *Shutter Speed (1/s)* `2000`, *ISO* `100`.
- **6.** Sur `CAM_Detail`, essayez f/5,6 à 1/500 s, puis f/8 à 1/250 s : même lumière, zone nette plus longue. Revenez à f/2,8 à 1/2000 s.
Contrôle : pilotées, les trois caméras ont la luminosité de la vue de travail. Corrigé : la rubrique *Post Process* des caméras de `L_Plateau_Cameras_Corrige`.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_viewport_exposure_game_settings_unreal.jpg"
caption: "Figure 5.26 : Le menu des modes d'affichage de la vue 3D, rubrique Exposure : Game Settings coché, et le curseur EV100."
title: "Quand rien ne change"
---
Si aucun réglage ne change la luminosité, vérifiez *Game Settings*.

Décoché, il fige la vue sur la valeur du curseur *EV100* : la vue ignore alors le volume et la caméra.
```

### Consignes · L'exposition voulue
À vous :
- pour chaque caméra, décidez d'une image un peu plus claire ou un peu plus dense ;
- réglez-la par la vitesse, d'un tiers ou d'un demi-cran : 1/200 s ou 1/320 s autour de 1/250 s ;
- notez les réglages sur votre post-it.
Contrôle : vous savez dire pourquoi vos caméras ont une compensation à 0, et pourquoi `CAM_Detail` a une vitesse si rapide.

> [!WARNING]
> Une image quatre crans trop sombre : la caméra a les réglages du plein jour mais garde la compensation −4 du volume ; cochez *Exposure Compensation* à 0 dans la caméra. Une image quatre crans trop claire : la compensation est à 0, mais la vitesse est restée à 1/60 s. L'ISO ne change rien : sa case n'est pas cochée. Les valeurs de ce texte supposent un plateau à EV 14 : sur votre poste, seule la méthode compte.

> [!CAUTION]
> **Défi ★★ · La vue comme posemètre.** Dans la vue libre, décochez *Game Settings* (rubrique *Exposure*) et réglez le curseur *EV100* jusqu'à une image juste. Lisez la valeur : c'est l'EV de la scène. Recochez *Game Settings*, puis réglez une caméra sur cet EV, à l'ouverture de votre choix.

```quiz
question: "Le plateau est en plein jour, à EV 14. Votre caméra est à f/8 et ISO 100. Quelle vitesse, et quelle compensation dans la caméra ?"
options:
  - "1/250 s, compensation 0"
  - "1/60 s, compensation −4"
  - "1/250 s, compensation −4"
  - "1/2000 s, compensation 0"
correctIndices:
  - 0
explanation: "La caméra s'expose comme un vrai appareil : sans compensation, f/8 à 1/250 s et ISO 100 donnent EV 14. Avec la compensation de −4 du volume en plus, l'image serait quatre crans trop sombre."
```

```quiz
question: "Dans Unreal Engine, monter l'ISO de 100 à 1600 ajoute-t-il du bruit à l'image ?"
options:
  - "Oui, comme sur un vrai capteur"
  - "Non : le moteur ne simule pas le bruit du capteur"
  - "Oui, mais seulement dans les ombres"
  - "Seulement si Film Grain est activé"
correctIndices:
  - 1
explanation: "L'ISO ne change que la luminosité. Le grain est un effet à part, la rubrique Film Grain du post-process, éteinte d'usine."
```

## 4. Étalonnage dans le Post Process Volume

> [!NOTE]
> Cette section part du `PPV_Global` et de ses cases d'override (chapitre 4), de la température des lumières (chapitre 4) et des caméras exposées (section 3). Elle apporte la balance des blancs, la rubrique *Global* et la correction par plages.

### Étalonner : corriger, puis orienter
Étalonner, c'est retoucher les couleurs de l'image finale : d'abord corriger, puis orienter. L'étalonnage se fait dans la rubrique *Color Grading* du `PPV_Global`, pour toutes les caméras du niveau. La recette n'y a rien posé : vous partez des valeurs d'usine. Pour comparer, décochez puis recochez la case d'override d'un réglage.

### La balance des blancs
La rubrique *Color Grading > Temperature* :
- *Temperature Type* sur *White Balance*, la valeur d'usine : *Temp* joue le rôle de la balance des blancs d'un appareil photo. Sous le ciel de jour du plateau, 6500 K rend le mur clair neutre. Plus bas, l'image refroidit ; plus haut, elle se réchauffe ;
- *Color Temperature* fait l'opération inverse ;
- *Tint* corrige l'axe vert-magenta.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_ppv_color_grading_temperature_unreal.jpg"
caption: "Figure 5.27 : Le PPV_Global, rubrique Color Grading > Temperature : Temperature Type sur White Balance, Temp et Tint cochés."
title: "La rubrique Temperature"
---
Cochez les trois réglages pour les modifier.

Réglez *Temp* jusqu'à ce que le mur clair paraisse neutre.
```

![Figure 5.28 : CAM_Heros avec Temp à 5500, à 6500 puis à 7500 K. À 5500, l'image bleuit ; à 6500, le mur est neutre ; à 7500, elle se réchauffe.](assets/images/placeholder_white_balance_comparison_unreal.jpg)

### Contraste, saturation et plages
La rubrique *Color Grading > Global* : *Saturation*, *Contrast*, *Gamma*, *Gain*, *Offset*. Chaque réglage a une roue, qui teinte, et une valeur, qui dose ; 1 est neutre, 0 pour *Offset*. Commencez par la valeur.

![Figure 5.29 : La rubrique Color Grading > Global dépliée : les roues de Saturation, Contrast, Gamma, Gain et Offset.](assets/images/placeholder_ppv_color_grading_global_wheels_unreal.jpg)

Les rubriques *Shadows*, *Midtones* et *Highlights* ont les mêmes réglages, limités à une plage, entre les seuils *ShadowsMax*, *HighlightsMin* et *HighlightsMax*. Un réglage classique pour un produit : des ombres un peu plus froides, des hautes lumières un peu plus chaudes. La carrosserie se détache du mur. On l'emploie aussi pour un siège de train ou un panneau de cabine d'avion.

![Figure 5.30 : Les rubriques Shadows, avec ShadowsMax, et Highlights, avec HighlightsMin et HighlightsMax ; les roues Gain légèrement teintées.](assets/images/placeholder_ppv_color_grading_ranges_unreal.jpg)

### Recette · Étalonner le plateau
- **1.** Pilotez `CAM_Heros` et sélectionnez `PPV_Global`.
- **2.** *Temperature* : *White Balance*, *Temp* où le mur paraît neutre, autour de 6500.
- **3.** *Global > Contrast* : `1.1` ; *Global > Saturation* : `1.05`.
- **4.** *Shadows > Gain* : la roue très légèrement vers le bleu ; *Highlights > Gain* : très légèrement vers l'orange.
- **5.** Décochez puis recochez chaque réglage pour comparer ; vérifiez sur `CAM_Detail` et `CAM_Profil`.
Contrôle : le mur est neutre, la voiture se détache un peu mieux. Corrigé : le `PPV_Global` de `L_Plateau_Cameras_Corrige`.

![Figure 5.31 : CAM_Heros avant et après l'étalonnage.](assets/images/placeholder_grading_before_after_unreal.jpg)

### Consignes · Votre intention
Une image de catalogue reste fidèle au rouge cerise ; une image d'ambiance peut s'en écarter. Choisissez une intention, finissez l'étalonnage dans ce sens, puis dites-la à votre voisin. Si vous êtes seul, écrivez-la en une phrase sur votre post-it.
Contrôle : vous savez dire ce que vous avez corrigé et ce que vous avez orienté.

> [!TIP]
> Le panneau *Color Grading*, ouvert depuis le menu *Window*, présente les mêmes réglages en grandes roues, pour tous les volumes et toutes les caméras du niveau.

![Figure 5.32 : Le panneau Color Grading : la liste des volumes et des caméras, et les grandes roues.](assets/images/placeholder_color_grading_panel_unreal.jpg)

> [!WARNING]
> Une roue poussée trop loin teinte toute l'image : ramenez-la au centre. Un réglage sans effet : sa case n'est pas cochée. Avec *Color Temperature*, *Temp* agit à l'envers. Un rouge cerise qui vire à l'orangé ou au rose : la saturation ou une roue va trop loin.

> [!CAUTION]
> **Défi ★ · Un étalonnage propre à une caméra.** Dans la rubrique *Post Process* de `CAM_Detail`, cochez *Color Grading > Global > Saturation* et tapez `1.15`. Seule la vue de détail change.

```quiz
question: "La lumière de votre scène est à 4500 K, et le mur clair paraît orangé. Avec Temperature Type sur White Balance, quelle valeur de Temp le rend neutre ?"
options:
  - "4500"
  - "6500, la valeur d'usine"
  - "2700"
  - "10000"
correctIndices:
  - 0
explanation: "En White Balance, Temp joue le rôle de la balance des blancs de l'appareil : réglé sur la température de la lumière, il la rend neutre."
```

```quiz
question: "Vous voulez des ombres un peu plus froides sans toucher aux hautes lumières. Où agissez-vous ?"
options:
  - "Color Grading > Global > Saturation"
  - "Color Grading > Temperature > Temp"
  - "Color Grading > Shadows, Gain ou Offset, la roue vers le bleu"
  - "Color Grading > Highlights"
correctIndices:
  - 2
explanation: "La rubrique Shadows ne touche que les ombres, jusqu'au seuil ShadowsMax. Global et Temperature agissent sur toute l'image."
```

## 5. Courbe de ton et LUT

> [!NOTE]
> Cette section part de l'étalonnage (section 4), de l'import d'une texture et du Texture Editor (chapitre 3). Elle apporte la courbe de ton et la LUT.

### La courbe de ton
Le moteur calcule la lumière sans limite haute : un reflet du soleil sur la carrosserie peut être des milliers de fois plus lumineux qu'un pneu. La courbe de ton fait passer cette lumière aux couleurs de l'écran. Sa forme en S écrase doucement les hautes lumières (l'épaule, *Shoulder*) et les ombres profondes (le pied, *Toe*) ; la pente (*Slope*) donne le contraste des tons moyens.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_tone_curve_diagram_unreal.jpg"
caption: "Figure 5.33 : La courbe de ton : le pied (Toe), la pente (Slope), l'épaule (Shoulder)."
title: "Une courbe en S"
---
Sans courbe, tout ce qui dépasse le blanc de l'écran serait coupé net.

La courbe garde du détail dans les hautes lumières et dans les ombres.
```

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_ppv_film_tonemapper_unreal.jpg"
caption: "Figure 5.34 : Le PPV_Global, rubrique Film : Method sur Filmic, puis Slope, Toe, Shoulder, Black clip et White clip."
title: "La rubrique Film"
---
*Method* choisit la courbe : *Filmic*, réglable, ou *Standard ACES*, sur laquelle les réglages *Film* ne s'appliquent pas.

Laissez *Black clip* et *White clip* tels quels.
```

![Figure 5.35 : CAM_Heros avec Filmic, à gauche, et avec Standard ACES, à droite : les reflets du soleil et le rouge de la peinture ne réagissent pas de la même façon.](assets/images/placeholder_filmic_aces_comparison_unreal.jpg)

*Tone Curve Amount*, dans *Color Grading > Misc*, atténue la courbe ; à 0, avec *Expand Gamut* à 0, elle disparaît et l'image brûle. Essayez-le une fois, puis remettez-le à 1. Ce réglage est à côté de la LUT, figure 5.38.

### La LUT
Une LUT (*Look-Up Table*) remplace chaque couleur de l'image par celle qu'indique une table : dans Unreal Engine, une image de 256 × 16 pixels, un cube de 16 × 16 × 16 couleurs déplié en 16 carrés. La LUT neutre ne change rien ; une LUT retouchée applique un « look » d'un seul geste. Elle s'applique en fin de chaîne, après la courbe de ton ; Epic la conseille pour un look rapide.

![Figure 5.36 : Les quatre LUT fournies, agrandies : la neutre, la chaude, la froide et le noir et blanc.](assets/images/placeholder_lut_strips_unreal.jpg)

```resource
title: "Les LUT du chapitre 5"
description: "Quatre LUT au format d'Unreal Engine, des images PNG de 256 × 16 pixels : une neutre, qui ne change rien et sert de contrôle, une chaude pour un catalogue chaleureux, une froide pour une ambiance d'aube, et un noir et blanc. Décompressez l'archive dans le dossier d'exercices de la semaine, hors du projet, puis importez les quatre images."
fileName: "TRL01_ch5_luts.zip (taille à venir)"
downloadUrl: "https://github.com/M-Juguet/VIVFormation_Support_UnrealEngineImagery/releases/download/exercices/TRL01_ch5_luts.zip"
```

Une LUT ne se traite pas comme une texture de matériau : pas de compression, pas de mipmaps, pas de conversion sRGB. Un seul réglage s'en charge : dans le Texture Editor, *Texture Group* sur *ColorLookupTable*.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_texture_group_color_lookup_unreal.jpg"
caption: "Figure 5.37 : Le Texture Editor de T_LUT_Chaud, rubrique Level Of Detail : Texture Group sur ColorLookupTable."
title: "Le groupe ColorLookupTable"
---
Double-cliquez sur la LUT importée, puis *Texture Group* : *ColorLookupTable*, et *Save*.
```

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_ppv_color_grading_misc_lut_unreal.jpg"
caption: "Figure 5.38 : Le PPV_Global, rubrique Color Grading > Misc : Tone Curve Amount, Color Grading LUT Intensity à 0,5 et Color Grading LUT sur T_LUT_Chaud."
title: "La rubrique Misc"
---
*Color Grading LUT* : la texture. *Color Grading LUT Intensity* : son dosage, de 0 à 1.
```

### Recette · Courbe et LUT
- **1.** Pilotez `CAM_Heros`. Rubrique *Film* : *Method* sur *Standard ACES*, puis revenez sur *Filmic*. Essayez *Toe* et *Shoulder* par petits pas.
- **2.** Ouvrez le dossier `/Game/TRL01/Textures/LUT/`. Décompressez `TRL01_ch5_luts.zip` dans `C:\TRL01\Exercices\ch5\`, puis importez les quatre PNG d'un seul geste.
- **3.** Renommez-les `T_LUT_Neutre`, `T_LUT_Chaud`, `T_LUT_Froid` et `T_LUT_NB`, et réglez leur *Texture Group* sur *ColorLookupTable*.
- **4.** Dans `PPV_Global`, *Color Grading LUT* : `T_LUT_Neutre`, intensité `1`. Rien ne change : c'est le contrôle. Puis `T_LUT_Chaud`, intensité `0.5`.
Contrôle : `T_LUT_Neutre` ne change rien, `T_LUT_Chaud` réchauffe l'image. Corrigé : le `PPV_Global` de `L_Plateau_Cameras_Corrige`.

![Figure 5.39 : CAM_Heros sans LUT, avec T_LUT_Chaud à 0,5, puis avec T_LUT_NB à 1.](assets/images/placeholder_lut_comparison_unreal.jpg)

> [!TIP]
> Unreal Engine livre quatre LUT toutes prêtes, `LUT_Afternoon`, `LUT_Daytime`, `LUT_Morning` et `LUT_Night`, dans `/Engine/MapTemplates/lut/`, visibles si le Content Browser montre le contenu du moteur.

> [!WARNING]
> Une LUT en bandes ou en couleurs fausses : son *Texture Group* n'est pas sur *ColorLookupTable*. `T_LUT_Neutre` change l'image : même cause. *Slope*, *Toe* et *Shoulder* sans effet : *Method* est restée sur *Standard ACES*.

> [!CAUTION]
> **Défi ★★ · Votre propre LUT, dans Affinity.** Le principe : placer la LUT neutre dans une capture de votre image, régler l'ensemble, puis ne garder que la LUT.
> - **1.** Décochez *Color Grading LUT*. Pilotez `CAM_Heros`, puis le geste de trace du chapitre 4 : *Game View*, puis *High Resolution Screenshot*, réglages par défaut. L'image part dans `Saved/Screenshots/WindowsEditor/`.
> - **2.** Dans Affinity, studio *Pixel* : *File > Open*, la capture ; *File > Place…*, `TRL01_ch5_lut_neutre.png`, un clic, *Original Size* ; dans le panneau *Transform*, ancre en haut à gauche, X `0`, Y `0`.
> - **3.** *Layer > New Adjustment Layer* : *White Balance*, *Curves*, *HSL*, *Levels*… en haut du panneau *Layers*. Réglages globaux seulement : ni masque, ni pinceau, ni flou, ni vignettage.
> - **4.** *Document > Flatten*, puis *Document > Resize Canvas* à 256 × 16 px, ancre en haut à gauche.
> - **5.** *File > Export*, PNG, taille inchangée, document en RGB/8 sRGB : `TRL01_ch5_lut_perso.png`.
> - **6.** Importez-la, nommez-la `T_LUT_Perso`, réglez son *Texture Group*, appliquez-la.

> [!NOTE]
> **La même LUT dans GIMP.** *File > Open as Layers…*, la LUT neutre ; *Edit Layer Attributes…*, *Offset X* et *Offset Y* à 0 ; *Image > Flatten Image* avant de régler, car un réglage de GIMP n'agit que sur un calque ; le menu *Colors* (*Curves…*, *Color Balance*, *Hue-Saturation*, *Color Temperature*) ; *Rectangle Select*, *Position* 0, 0, *Size* 256 × 16, *Image > Crop to Selection* ; *File > Export As…*, PNG 8 bits par canal. Dans Photoshop, la méthode d'Epic : glissez les calques de réglage sur la LUT neutre ouverte à part.

```quiz
question: "Vous importez une LUT, vous l'appliquez, et l'image se couvre de bandes de couleur. Que vérifiez-vous d'abord ?"
options:
  - "Le Texture Group de la texture : il doit être sur ColorLookupTable"
  - "La balance des blancs du volume"
  - "La courbe de ton : Filmic ou Standard ACES"
  - "La taille du capteur de la caméra"
correctIndices:
  - 0
explanation: "Une LUT doit rester sans compression ni mipmaps, et sans conversion sRGB. Le groupe ColorLookupTable règle les trois d'un coup."
```

```quiz
question: "Où agit la LUT dans la chaîne de traitement d'Unreal Engine ?"
options:
  - "Avant l'exposition, sur la lumière calculée"
  - "Dans les matériaux de la ConceptCar"
  - "En fin de chaîne, après la courbe de ton, sur l'image affichée"
  - "Sur l'éclairage du ciel"
correctIndices:
  - 2
explanation: "La LUT s'applique en dernier, sur l'image prête pour l'écran : elle sert à un look d'ensemble, l'étalonnage du volume au travail fin."
```

## 6. Effets d'optique

> [!NOTE]
> Cette section part du ciel du plateau et de son soleil (chapitre 4), du `PPV_Global` (chapitre 4), et de `CAM_Heros` étalonnée (sections 4 et 5). Elle apporte le bloom, le vignettage, l'aberration chromatique et les lens flares.

### Des imperfections, à petite dose
Un vrai objectif n'est pas parfait : la lumière bave autour des points brillants, les coins s'assombrissent, les contours se frangent. Ces défauts rendent une image crédible, à condition de les doser. Ils se règlent dans la rubrique *Lens* du `PPV_Global`. La recette y a posé un bloom léger et un vignettage discret, de 0,4 au plus. Le volume d'origine du formateur portait un style plus marqué : des taches de poussière sur l'objectif, des lens flares, un vignettage de 0,8. Ce sont des choix, pas des règles.

### Le bloom
Le bloom est le halo qui entoure les zones très lumineuses : sur le plateau, les reflets du soleil sur la peinture rouge, l'aluminium brossé et les vitres fumées. *Intensity* le dose. *Preferred Method* choisit entre *Standard*, rapide, et *Convolution*, plus réaliste, plus coûteuse, destinée par Epic aux cinématiques.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_ppv_bloom_panel_unreal.jpg"
caption: "Figure 5.40 : Le PPV_Global, rubrique Lens > Bloom : Preferred Method, Intensity, et les sous-rubriques Gaussian et Convolution."
title: "La rubrique Bloom"
---
Réglez d'abord *Intensity*, en regardant les reflets du soleil.

Changez de méthode ensuite seulement.
```

![Figure 5.41 : Les reflets du soleil sur la ConceptCar, avec un bloom à 0, léger, puis fort : à 0, ils paraissent peints ; léger, ils rayonnent ; fort, le halo voile la carrosserie.](assets/images/placeholder_bloom_comparison_unreal.jpg)

### Le vignettage, l'aberration chromatique et les lens flares
- **Le vignettage** (*Lens > Image Effects > Vignette Intensity*) assombrit les coins et ramène le regard au centre. Entre 0,1 et 0,4, il reste discret ; pour une image de catalogue, descendez vers 0.
- **L'aberration chromatique** (*Lens > Chromatic Aberration > Intensity*) frange de couleur les contours vers les bords. *Start Offset* fixe où elle commence. Sur une image client, 0 ou une valeur très discrète.
- **Les lens flares** (*Lens > Lens Flares*) sont les reflets en chapelet face à une source très lumineuse. Elles sont coupées pour tout le projet : cocher *Intensity* dans un volume les rallume. Seuls les pixels plus lumineux que *Threshold* (8 d'usine) en produisent : le soleil et ses reflets.

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_ppv_image_effects_vignette_unreal.jpg"
caption: "Figure 5.42 : Le PPV_Global, rubrique Lens > Image Effects : Vignette Intensity, puis les options avancées, avec Vignette Type."
title: "Le vignettage"
---
*Vignette Type*, en options avancées : *Cosine Fourth Law (Default)*, le vignettage d'un vrai objectif, *Texture* ou *Oval*.
```

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_ppv_chromatic_aberration_unreal.jpg"
caption: "Figure 5.43 : Le PPV_Global, rubrique Lens > Chromatic Aberration : Intensity et Start Offset."
title: "L'aberration chromatique"
---
Jugez-la dans les coins de l'image, en plein cadre, pas sur la voiture au centre.
```

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_ppv_lens_flares_unreal.jpg"
caption: "Figure 5.44 : Le PPV_Global, rubrique Lens > Lens Flares : Intensity, Tint, BokehSize et Threshold."
title: "Les lens flares"
---
Sur le plateau, elles naissent du soleil et de ses reflets.

Face au soleil de `L_Exterieur`, elles deviennent naturelles.
```

![Figure 5.45 : Chaque effet seul : le vignettage, l'aberration chromatique (coin agrandi) et les lens flares.](assets/images/placeholder_optical_effects_comparison_unreal.jpg)

### Recette · Les effets du plateau
- **1.** Pilotez `CAM_Heros`, sélectionnez `PPV_Global`.
- **2.** *Bloom > Intensity* : essayez `0`, une valeur légère, puis `2`. Gardez un halo qui fait rayonner les reflets sans voiler l'image.
- **3.** *Vignette Intensity* : une valeur entre `0` et `0.4`.
- **4.** *Chromatic Aberration > Intensity* : essayez `2` pour voir, puis `0` ou une valeur discrète.
- **5.** *Lens Flares* : cochez *Intensity*, jugez, puis gardez-les discrètes ou éteignez-les.
- **6.** Enregistrez le niveau (`Ctrl + S`).
Contrôle : vous savez annoncer vos réglages et dire pourquoi. Corrigé : le `PPV_Global` de `L_Plateau_Cameras_Corrige`.

> [!WARNING]
> Les lens flares ne s'allument pas : la case *Intensity* n'est pas cochée, ou rien ne dépasse *Threshold* dans le cadre. Un bloom qui voile toute l'image : *Intensity* trop forte. Une vue qui ralentit en *Convolution* : travaillez en *Standard*, et gardez *Convolution* pour le calcul.

> [!CAUTION]
> **Défi ★ · La saleté de l'objectif.** Comme dans le volume d'origine du formateur : dans *Lens > Dirt Mask*, choisissez `T_ScreenDirt02_w` dans *Dirt Mask Texture*, et dosez *Dirt Mask Intensity* de 2 à 4. Les taches n'apparaissent que dans le halo du bloom.

```quiz
question: "Vous cochez Lens Flares > Intensity dans le volume du plateau, mais rien n'apparaît dans votre cadre. Pourquoi ?"
options:
  - "Les lens flares ne fonctionnent qu'à f/2,8"
  - "Aucun pixel du cadre ne dépasse le seuil Threshold"
  - "Le bloom est en Convolution"
  - "Le vignettage les masque"
correctIndices:
  - 1
explanation: "Seuls les pixels plus lumineux que Threshold produisent des lens flares : il faut le soleil, ou un reflet très fort, dans le cadre."
```

```quiz
question: "Pour une image de catalogue destinée à un client, quelle aberration chromatique conseillez-vous ?"
options:
  - "Une valeur forte, pour un rendu cinéma"
  - "0, ou une valeur très discrète"
  - "La même valeur que le vignettage"
  - "Celle du volume, sans la regarder"
correctIndices:
  - 1
explanation: "L'aberration chromatique frange les contours : sur un produit, elle donne une impression de défaut. On la réserve, discrète, aux images d'ambiance."
```

## 7. Atelier : quatre images prêtes à calculer

> [!NOTE]
> L'atelier n'apporte aucune notion nouvelle. Il fait refaire seul, dans `L_Exterieur`, toute la chaîne du matin : créer une caméra, la composer, l'exposer, étalonner le volume et choisir ses effets. Comptez environ 15 minutes.

### La situation
Le service marketing veut quatre visuels de la ConceptCar pour la page produit : une image héros, un détail du dessin, un profil et une mise en situation au bord d'un parc. Des images de photographe, pas des vues techniques. Ce matin, vous avez composé les trois images du plateau ; l'atelier compose la quatrième.

Le cadre se transpose à d'autres secteurs : l'image héros, le détail et le profil d'une rame de tramway, d'un siège de cabine d'avion ou d'un petit électroménager se composent de la même façon.

### Les livrables
- **`CAM_Heros`**, dans `L_Plateau`, en 16:9 : la présence, en trois quarts avant, vue de bas ;
- **`CAM_Detail`**, dans `L_Plateau`, en 1:1 : la roue et la ligne de flanc ;
- **`CAM_Profil`**, dans `L_Plateau`, en 16:9 : la ligne, un profil pur ;
- **`CAM_Situation`**, dans `L_Exterieur`, en 16:9 : la voiture dans son lieu.
Chaque niveau a son `PPV_Global` étalonné.

### Consignes · L'image de situation, par paliers
- **Changer de niveau.** Enregistrez `L_Plateau`, puis ouvrez `L_Exterieur`.
- **La caméra.** Rappelez le signet 1 du chapitre 4 : côté chaussée, à hauteur de passant (1,6 m), à 8 ou 9 m de la voiture, tourné vers le parc. Créez une Cine Camera, nommez-la `CAM_Situation`, *16:9 DSLR*, 35 mm.
- **La composition.** Cherchez les lignes du lieu : la bordure du trottoir qui conduit vers la voiture, la file d'arbres. La voiture sur un tiers, de l'air devant elle.
- **La netteté.** La pipette sur la roue avant gauche ; *Current Aperture* : `5.6`.
- **L'exposition.** Le soleil bas de `L_Exterieur` donne environ EV 13 : dans la caméra, compensation `0`, *Shutter Speed (1/s)* `250`, *ISO* `100`.
- **L'étalonnage.** Dans le `PPV_Global` de `L_Exterieur` : *White Balance* ; *Temp* à 6500 garde la chaleur du soleil bas, vers 5000 il la neutralise ; un peu de contraste ; une LUT ou aucune ; des effets cohérents.
- **Socle.** `CAM_Situation` créée, composée, nette et exposée ; le volume étalonné ; *File > Save All*.
- **★** `CAM_Dessus`, la vue graphique : dans `L_Plateau`, depuis le signet dessus, à environ 22 m au-dessus de la voiture, tournée vers le sol, en 1:1 (24 × 24 mm) à 24 mm, compensation 0, f/8, 1/250 s, ISO 100. La voiture, au centre, s'inscrit dans le carré du mur, et son ombre dit d'où vient le soleil.
- **★** `CAM_Arriere`, le contre-jour : sur la diagonale arrière gauche du plateau, à 70 mm, caméra basse ; le soleil derrière la voiture dessine ses contours ; ouvrez d'un cran (1/125 s).
- **★** `CAM_Situation_Soleil`, au parc, depuis le signet 2, face au soleil bas. Ou `CAM_Heros_Cinema`, une copie de `CAM_Heros` recadrée en 2,39:1 dans *Crop Settings*, comme les images d'origine du formateur. Elle garde la focale et l'inclinaison ; relevez-la d'un degré, *Rotation Y* à `2`, pour garder du ciel au-dessus du pan gauche du mur.
- **★★** Les défis des sections.
Contrôle : par deux, pilotez la `CAM_Situation` de votre voisin et vérifiez son nom, son format, sa netteté, son exposition et l'intention de sa composition. Si vous êtes seul, faites la même vérification sur la vôtre, puis comparez-la à la figure 5.46. Corrigé : `CAM_Situation` et le `PPV_Global` du niveau `L_Exterieur_Cameras_Corrige`.

![Figure 5.46 : CAM_Situation du corrigé : la ConceptCar sur le tiers droit, la bordure du trottoir qui conduit vers elle, la file d'arbres du parc derrière, à 35 mm et f/5,6.](assets/images/placeholder_cam_situation_corrige_unreal.jpg)

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_outliner_cameras_unreal.jpg"
caption: "Figure 5.47 : L'Outliner de L_Plateau en fin de matinée : CAM_Heros, CAM_Detail, CAM_Profil et PPV_Global, à côté de ConceptCar, Mur et Sol."
title: "Des caméras bien nommées"
---
Cet après-midi, le chapitre 6 retrouvera vos caméras par leur nom.

Un nom propre, sans `.1`, et une caméra par image.
```

```resource
title: "Corrigé du chapitre 5"
description: "Le paquet de fin de matinée pour le fil principal, qui sert aussi de secours au chapitre 6 : tout le dossier TRL01 sans la Yaris, avec L_Plateau et ses trois caméras, L_Studio, L_Exterieur et CAM_Situation, L_Echantillons, les niveaux corrigés L_Plateau_Cameras_Corrige et L_Exterieur_Cameras_Corrige avec les caméras des paliers et des défis, les matériaux, les textures et les quatre LUT. Copiez son dossier TRL01 dans le dossier Content de votre projet, Unreal Engine fermé."
fileName: "TRL01_ch6_secours.zip (taille à venir)"
downloadUrl: "https://github.com/M-Juguet/VIVFormation_Support_UnrealEngineImagery/releases/download/exercices/TRL01_ch6_secours.zip"
```

> [!WARNING]
> L'étalonnage du plateau n'est pas dans `L_Exterieur` : chaque niveau a son propre `PPV_Global`. Une vue très claire ou très sombre : la compensation de la caméra n'est pas à 0, ou la vitesse ne convient pas à ce soleil bas. Le soleil dans le cadre brûle le ciel : fermez d'un cran ou accélérez la vitesse.

### Et cet après-midi
Vos quatre images sont prêtes. Le chapitre 6 les calculera, et posera ses propres caméras pour la séquence de présentation, `CAM_Tournette` et `CAM_Travelling`, sur les mêmes principes de composition. L'exposition, l'étalonnage, la LUT et les effets réglés ce matin passeront tels quels dans les images calculées.

```quiz
question: "Avant de passer au calcul, que vérifiez-vous sur chaque caméra ? Plusieurs réponses sont justes."
options:
  - "Son nom, sans .1"
  - "Son format, donné par son capteur"
  - "Sa mise au point"
  - "Son exposition : compensation, ouverture, vitesse et ISO"
  - "L'intention de sa composition"
  - "La même focale sur les quatre caméras"
correctIndices:
  - 0
  - 1
  - 2
  - 3
  - 4
explanation: "Le nom, le format, la netteté, l'exposition et une intention lisible font une image prête à calculer. La focale se choisit image par image : 50 mm pour l'image héros, 100 mm pour le détail, 40 mm pour le profil, 35 mm pour la situation."
```

## 8. Mise en situation : les caméras sur la Yaris

> [!NOTE]
> Mise en situation de 12 minutes : vous posez vos images sur une vraie voiture de production, la Yaris, dans `L_Yaris` (chapitre 2). C'est un travail de production, sans notion nouvelle, et rien de l'après-midi n'en dépend : si vous n'avez pas `L_Yaris`, observez votre voisin ou la démonstration du formateur.

### Ce qui se transpose, ce qui se reprend
La Yaris prend la place de la ConceptCar : même centre au sol, même sens de marche, sans rotation. Un copier-coller reporte donc vos cadrages, car les caméras gardent leur place dans le monde, leur focale et leur exposition.

Trois choses se reprennent :
- **la mise au point,** puisque les surfaces ne sont pas à la même distance : sur la roue avant gauche, `Roue_AVG`, pour `CAM_Heros` ; sur la portière pour `CAM_Profil` ;
- **le cadrage :** la Yaris mesure 3,94 m, la ConceptCar 4,39 m. Elle paraît plus petite : avancez la caméra de 50 cm à 1 m, ou gardez l'air, selon votre intention ;
- **le détail :** la Yaris a des phares ; `CAM_Detail` cadre le phare avant gauche.

`L_Yaris` est né de `L_Plateau` au chapitre 2, avant l'étalonnage du matin : remplacez son `PPV_Global` par celui du plateau.

```resource
title: "Paquet de secours de la mise en situation"
description: "Archive protégée : le formateur vous donne le mot de passe en séance. Ouvrez-la avec 7-Zip. Elle contient la Yaris et les niveaux L_Yaris à la fin du chapitre 4. À copier après le paquet de secours du fil principal, et seulement si votre L_Yaris n'est pas exploitable."
fileName: "TRL01_ch5_secours_yaris.7z (taille à venir)"
downloadUrl: "https://drive.google.com/drive/folders/TRL01_YARIS_A_DEFINIR"
```

### Recette · Repartir du paquet de secours de la Yaris, si besoin
- **1.** Fermez Unreal Engine.
- **2.** Enregistrez `TRL01_ch5_secours_yaris.7z` dans `C:\TRL01\Exercices\ch5\`.
- **3.** Clic droit sur l'archive, *7-Zip*, puis *Extraire les fichiers...*, et le mot de passe donné en séance. Sous Windows 11, si 7-Zip n'apparaît pas, passez d'abord par *Afficher d'autres options*.
- **4.** Copiez le dossier `TRL01` extrait dans `C:\TRL01\Projets\TRL01_Imagerie\Content\`, après le paquet principal, en remplaçant les fichiers.
- **5.** Relancez Unreal Engine.
Contrôle : `L_Yaris` est dans `/Game/TRL01/Maps/`.

### Recette · Vos images sur la Yaris
- **1.** Enregistrez `L_Exterieur`, ouvrez `L_Plateau`. Sélectionnez `CAM_Heros`, `CAM_Detail`, `CAM_Profil` et `PPV_Global`, puis `Ctrl + C`.
- **2.** Ouvrez `L_Yaris` : l'ouverture prend un moment, la Yaris compte environ 10 millions de triangles. Supprimez son `PPV_Global`, puis `Ctrl + V`.
- **3.** `CAM_Heros` : la pipette sur la roue avant gauche ; recomposez si besoin.
- **4.** `CAM_Profil` : la pipette sur la portière avant gauche ; recomposez.
- **5.** `CAM_Detail` : recadrez le phare avant gauche, la pipette sur le bord du boîtier, f/2,8.
- **6.** *File > Save All*.
Contrôle : `L_Yaris` contient les trois caméras et un seul `PPV_Global`, et les trois images montrent la Yaris nette. Corrigé : `L_Yaris_Cameras_Corrige`.

![Figure 5.48 : Les trois images du plateau reportées sur la Yaris : l'image héros, le profil, et le détail recadré sur le phare avant gauche, le feu de jour allumé, la carrosserie floue autour.](assets/images/placeholder_yaris_cameras_mise_en_situation_unreal.jpg)

```resource
title: "Corrigé de la mise en situation"
description: "Archive protégée : le formateur vous donne le mot de passe en séance. Ouvrez-la avec 7-Zip. Elle contient la Yaris, L_Yaris avec les caméras du plateau reportées, et le niveau corrigé L_Yaris_Cameras_Corrige. Elle sert aussi de secours au chapitre 6. À copier après le corrigé du fil principal, Unreal Engine fermé."
fileName: "TRL01_ch6_secours_yaris.7z (taille à venir)"
downloadUrl: "https://drive.google.com/drive/folders/TRL01_YARIS_A_DEFINIR"
```

> [!WARNING]
> La pipette donne une distance trop longue sur le phare : elle ne voit pas la glace transparente et prend le réflecteur, derrière. Visez le bord du boîtier. Deux volumes dans `L_Yaris` : supprimez l'ancien. Avant le déjeuner, enregistrez tout (*File > Save All*).

> [!CAUTION]
> **Défi ★ · La mise au point qui suit, sans décalage.** Dans `L_Yaris`, copiez `CAM_Heros`, nommez la copie `CAM_Heros_Suivi`, *Focus Method* sur *Tracking*, *Actor to Track* sur `Roue_AVG`. Son pivot est déjà au centre de la roue : aucun *Relative Offset* n'est nécessaire.

```quiz
question: "Vous collez CAM_Heros de L_Plateau dans L_Yaris. Que reprenez-vous ?"
options:
  - "La mise au point et le cadrage, pour une voiture plus courte"
  - "L'exposition : compensation, ouverture, vitesse et ISO"
  - "La focale"
  - "La position, perdue au collage"
correctIndices:
  - 0
explanation: "La caméra collée garde sa place, sa focale et son exposition. La Yaris est plus courte et ses surfaces ne sont pas aux mêmes distances : on reprend la mise au point et, si besoin, le cadrage."
```
