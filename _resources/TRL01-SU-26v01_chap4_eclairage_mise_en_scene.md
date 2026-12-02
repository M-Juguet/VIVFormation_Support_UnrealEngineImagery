## 1. Le plateau : Lumen, l'exposition et l'éclairage par image

> [!NOTE]
> Ce chapitre part du projet de base et de la ConceptCar habillée au chapitre 3. Il réutilise sans les redire *Place Actors*, l'Outliner, le panneau *Details*, *Save Current Level As*, les signets de la vue, la vue de jeu, *Show Engine Content*, *Show Plugin Content* et le fond cyclo migré (chapitre 1), l'import (chapitre 2), `M_Master` et ses instances (chapitre 3). Il apporte la lumière, de trois façons. Les libellés correspondent à Unreal Engine 5.8, avec l'interface en anglais.

### Où l'on en est
Depuis le jour 1, la ConceptCar est posée sur le plateau du projet de base : un mur courbe, un sol, et une lumière qui vient d'une image. Au chapitre 3, vous l'avez habillée de vos propres matériaux. Aujourd'hui, vous l'éclairez de trois façons :
- **par une image,** sur le plateau : vous comprenez enfin la lumière que vous voyez depuis le jour 1 ;
- **par le soleil,** au bord d'un parc, en ville, dans un décor tiré de bibliothèques ;
- **par des lumières construites,** dans un studio photo : l'atelier principal de la journée.

Pour finir, 30 minutes de mise en situation sur la Yaris : ses feux et son écran s'allument. Demain, vous placerez les caméras.

À la fin de la journée, vous savez :
- expliquer ce que calcule Lumen, et régler sa qualité dans un *Post Process Volume* ;
- lire et appliquer la convention d'exposition de la formation ;
- éclairer une voiture par une image, avec un *HDRI Backdrop*, et changer d'HDRI ;
- éclairer un extérieur avec *Sun and Sky*, et monter un décor avec Megascans et PCG ;
- éclairer une voiture en studio avec de grandes *Rect Lights*, en unités physiques ;
- composer un fond de studio avec les halos de profils IES ;
- créer un émissif par le master de la formation.

![Figure 4.1 : Le but de la journée. La ConceptCar sur le plateau, éclairée par une image ; dans le studio, sur le fond cyclo, avec ses bandes de reflet et des halos sur le fond ; au bord d'un parc, en ville, sous un soleil bas de fin de journée.](assets/images/placeholder_ch4_visuels_cibles_unreal.jpg)

```resource
title: "Paquet de secours : le plateau et la ConceptCar habillée"
description: "L'état de fin du chapitre 3 pour le fil principal : le dossier TRL01 avec le plateau, M_Master et ses instances, les textures et les décals. Utilisez-le si votre travail du chapitre 3 manque ou s'est abîmé. La ConceptCar et le fond cyclo n'y sont pas : ils viennent de TRL01_PhotoStudio."
fileName: "TRL01_ch4_secours.zip (taille à venir)"
downloadUrl: "https://github.com/M-Juguet/VIVFormation_Support_UnrealEngineImagery/releases/download/exercices/TRL01_ch4_secours.zip"
```

```resource
title: "Paquet de secours : la Yaris habillée"
description: "L'état de fin du chapitre 3 pour la mise en situation : le dossier TRL01/Yaris et le niveau L_Yaris. À copier après le paquet du fil principal, dont il utilise les matériaux. Archive protégée : le formateur vous donne le mot de passe en séance. Ouvrez-la avec 7-Zip."
fileName: "TRL01_ch4_secours_yaris.7z (taille à venir)"
downloadUrl: "https://drive.google.com/drive/folders/TRL01_YARIS_A_DEFINIR"
```

### Recette · Installer les paquets de secours
Seulement si votre travail du chapitre 3 manque ou s'est abîmé.
- **1.** Fermez l'éditeur.
- **2.** Téléchargez `TRL01_ch4_secours.zip` dans `C:\TRL01\Exercices\ch4\`, extrayez-le, puis copiez son dossier `TRL01` dans le dossier `Content` de votre projet, en remplaçant les fichiers existants.
- **3.** Pour la mise en situation, téléchargez ensuite `TRL01_ch4_secours_yaris.7z`. Clic droit sur l'archive, *7-Zip* > *Extraire les fichiers...* (sous Windows 11, dans *Afficher d'autres options*), puis tapez le mot de passe donné par le formateur.
- **4.** Copiez son dossier `TRL01` dans `Content` de la même façon : toujours après le paquet principal.
- **5.** Rouvrez le projet.
Contrôle : `L_Plateau` s'ouvre avec la ConceptCar habillée, et `L_Yaris` avec la Yaris.

### Recette · Le plateau, de plus près
- **1.** Ouvrez `L_Plateau`.
- **2.** Dans l'Outliner, repérez `ConceptCar`, `Mur`, `Sol`, l'*HDRI Backdrop* et `PPV_Global`. Il n'y a aucune lumière artificielle : toute la lumière vient d'une image.
- **3.** Placez la vue de trois-quarts avant, la ConceptCar entière dans le cadre, puis posez le signet 1 (`Ctrl + 1`).
Contrôle : le signet 1 rappelle votre vue avec `1`.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_outliner_plateau_acteurs_unreal.jpg"
caption: "Figure 4.2 : L'Outliner de L_Plateau : ConceptCar, Mur, Sol, l'HDRI Backdrop et PPV_Global."
title: "Ce que contient le plateau"
---
Un décor, une voiture, une source de lumière et un volume de réglages : c'est tout.

Aujourd'hui, vous y lisez les réglages ; les essais d'HDRI se font dans une copie. Les chapitres 5 et 6 ont besoin du plateau tel quel.
```

### Lumen : la lumière calculée à chaque image
Au chapitre 1, vous avez découvert le nom de Lumen. Voici ce qu'il fait. Lumen calcule à chaque image deux choses :
- la **lumière renvoyée** par les surfaces, ou illumination globale (*Global Illumination*). Le sol éclaire le dessous de la voiture et ses passages de roue, le mur clair éclaire la carrosserie ;
- les **réflexions** : la peinture, le métal et les vitrages reflètent la scène.

Rien n'est précalculé : vous déplacez une lumière ou un objet, et tout se met à jour. Pour aller vite, Lumen travaille sur une version simplifiée de la scène, le cache de surface. Avec le ray tracing matériel, il peut aussi calculer l'éclairage exact au point touché : c'est plus juste sur les reflets, mais plus coûteux.

Le volume de réglages du plateau, `PPV_Global`, permet de couper Lumen pour voir ce qu'il apporte : rubrique *Global Illumination*, champ *Method*, *Lumen* ou *None*.

![Figure 4.3 : La ConceptCar sur le plateau, avec Global Illumination > Method sur None, puis sur Lumen. Avec Lumen, la lumière renvoyée par le sol éclaire le dessous de la voiture et ses passages de roue.](assets/images/placeholder_lumen_gi_on_off_unreal.jpg)

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_ppv_gi_reflections_method_unreal.jpg"
caption: "Figure 4.4 : Les rubriques Global Illumination et Reflections de PPV_Global, champ Method sur Lumen dans les deux."
title: "Les deux méthodes"
---
*Global Illumination > Method* et *Reflections > Method* sont sur *Lumen* dans votre projet.

*None* ne sert qu'à comparer : remettez *Lumen* ensuite.
```

Le menu du mode d'affichage (*Lit*) contient un sous-menu *Lumen* :
- *Overview* : une planche qui montre la scène telle que Lumen la représente ;
- *Surface Cache* : une pièce rose est une pièce que Lumen voit mal. Elle est souvent très fine, ou enfermée.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_view_mode_lumen_menu_unreal.jpg"
caption: "Figure 4.5 : Le menu du mode d'affichage, sous-menu Lumen : Overview, Lumen Scene, Surface Cache, Reflection View."
title: "Le sous-menu Lumen"
---
Le menu s'ouvre sur le mode actif, *Lit* en temps normal.

Revenez toujours en *Lit* pour travailler.
```

![Figure 4.6 : Le mode Overview sur le plateau : la vue normale au centre, entourée de vignettes qui montrent la scène vue par Lumen.](assets/images/placeholder_lumen_overview_unreal.jpg)

### Recette · Lumen, avec et sans
- **1.** Rappelez le signet 1.
- **2.** Dans `PPV_Global`, cochez *Global Illumination > Method*, puis choisissez *None*. Regardez sous la voiture.
- **3.** Remettez *Lumen*, puis rappelez le signet avec `1`.
- **4.** Ouvrez le mode *Lumen > Overview*, puis revenez en *Lit*.
Contrôle : vous savez montrer ce que Lumen ajoute, depuis le signet 1.

### Le Post Process Volume : PPV_Global
Un ***Post Process Volume*** porte les réglages de rendu d'une zone : l'exposition, Lumen, et demain l'étalonnage. Le plateau en contient un, `PPV_Global`, réglé à la création du projet. Les niveaux que vous créerez aujourd'hui depuis le plateau en hériteront. Vous n'en ajoutez jamais un second.

Deux règles :
- la case *Infinite Extent (Unbound)* l'étend à tout le niveau ;
- chaque réglage a une case à sa gauche : il ne s'applique que si elle est cochée.

Le volume porte aussi quelques réglages d'image : une exposition locale neutre, un bloom léger, un léger vignettage. Laissez-les tels quels : ils sont vus au chapitre 5.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_ppv_infinite_extent_unreal.jpg"
caption: "Figure 4.7 : Les Details de PPV_Global, rubrique Post Process Volume Settings : la case Infinite Extent (Unbound) est cochée."
title: "Infinite Extent (Unbound)"
---
Cochée, la case fait agir le volume partout, quelle que soit sa taille dans la vue.

Ne posez jamais un second volume *Unbound* dans le même niveau : vous ne sauriez plus lequel agit.
```

### L'exposition, fixée une fois pour toutes
L'exposition dit combien de lumière l'image retient, comme sur un appareil photo. Une exposition automatique s'adapterait d'elle-même, comme l'œil qui s'habitue : on ne pourrait plus juger une lumière. La formation fixe donc l'exposition, dans *Lens > Exposure* :
- *Metering Mode* sur *Manual* : l'exposition ne s'adapte plus toute seule ;
- *Apply Physical Camera Exposure* cochée : le volume expose comme un appareil photo réglé d'usine, 100 ISO, 1/60 s et f/4 ;
- *Exposure Compensation* : le seul réglage. Chaque cran (1 EV) double ou divise par deux la luminosité de l'image.

Sur le plateau, tout est déjà réglé : la compensation est vers −4 EV, celle d'un ciel de plein jour. Valeurs de départ pour la journée :
- environ −5 EV en plein soleil ;
- vers −4 EV sur le plateau, sous son ciel de jour ;
- −3 EV au soleil bas de fin de journée, celui de votre parc ;
- autour de 0 EV en studio ;
- vers +3 EV à l'heure bleue.

> [!NOTE]
> La compensation de −5 correspond à un réglage d'appareil photo en plein soleil ; vous le réglerez comme un photographe au chapitre 5.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_ppv_exposure_manual_unreal.jpg"
caption: "Figure 4.8 : La rubrique Lens > Exposure de PPV_Global : Metering Mode sur Manual, Apply Physical Camera Exposure cochée, Exposure Compensation à -4."
title: "La rubrique Exposure"
---
Une compensation négative assombrit l'image, une compensation positive l'éclaircit.

Si l'image saute d'une dizaine de crans d'un coup, *Apply Physical Camera Exposure* a été décochée.
```

La vue 3D a aussi son propre réglage : la case *Game Settings*, dans le menu du mode d'affichage (*Lit*), rubrique *Exposure*. Cochée, elle fait suivre le volume à la vue. Décochée, la vue utilise sa propre valeur (*EV100*), et le volume n'y change plus rien.

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_viewport_exposure_game_settings_unreal.jpg"
caption: "Figure 4.9 : Le menu du mode d'affichage de la vue 3D, rubrique Exposure : Game Settings est coché, et le curseur EV100 est grisé."
title: "Game Settings"
---
*Game Settings* cochée : la vue 3D montre l'exposition du volume, celle de votre vue de travail. Au chapitre 5, les caméras prendront leurs propres réglages d'appareil.

C'est le réglage d'usine. Vérifiez-le une fois.
```

![Figure 4.10 : Le plateau avec Exposure Compensation à -6, -4 puis -2. À -6, l'image s'assombrit ; à -2, le ciel et le mur brûlent ; -4 donne l'image de plein jour du plateau.](assets/images/placeholder_exposure_comparison_unreal.jpg)

### Recette · Lire l'exposition
- **1.** Dans l'Outliner, sélectionnez `PPV_Global`.
- **2.** Vérifiez que *Infinite Extent (Unbound)* est cochée.
- **3.** Rubrique *Lens > Exposure* : lisez *Metering Mode*, *Apply Physical Camera Exposure* et *Exposure Compensation*.
- **4.** Essayez −6 EV, puis −2 EV, puis revenez à la valeur d'origine, vers −4 EV.
- **5.** Menu du mode d'affichage de la vue, rubrique *Exposure* : vérifiez que *Game Settings* est cochée.
Contrôle : vous savez dire quel réglage change l'exposition, et vous avez rendu sa valeur d'origine.

### Les réglages de qualité
La rubrique *Global Illumination*, sous-rubrique *Lumen Global Illumination*, règle la qualité de la lumière renvoyée :
- *Lumen Scene Lighting Quality* et *Final Gather Quality* : la finesse et la stabilité de la lumière indirecte ;
- *Max Trace Distance* : jusqu'où Lumen cherche la lumière ;
- *Ray Lighting Mode* : *Surface Cache*, rapide, ou *Hit Lighting for Reflections*, qui calcule l'éclairage exact dans les reflets. Ce dernier sert le métal et la peinture.

La rubrique *Reflections*, sous-rubrique *Lumen Reflections*, règle la qualité des reflets : *Quality*, *Max Reflection Bounces* et *High Quality Translucency Reflections*, pour un verre translucide. La ConceptCar n'en a pas : ses vitrages fumés sont opaques. La Yaris, elle, a du vrai verre.

**Ce que le projet règle déjà pour l'automobile.** Le projet de base est né du modèle *Automotive Product Design & Manufacturing > Blank*, qu'Epic a préréglé pour l'automobile. Dans *Project Settings > Engine > Rendering* :
- *Ray Lighting Mode* est sur *Hit Lighting for Reflections* : l'éclairage exact dans les reflets, pour tout le projet ;
- *High Quality Translucency Reflections* est cochée : des reflets nets sur le premier plan des verres translucides ;
- les ombres et la translucidité passent par le ray tracing, et le Path Tracing est actif.

N'y touchez pas : ils servent tous vos niveaux. Dans `PPV_Global`, le projet ajoute la qualité des images fixes : *Lumen Scene Lighting Quality*, *Final Gather Quality* et *Lumen Reflections > Quality*. Le principe : 1 pendant le travail, plus haut pour juger une image.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_project_settings_lumen_automobile_unreal.jpg"
caption: "Figure 4.11 : Project Settings, Engine > Rendering, rubrique Lumen : Ray Lighting Mode sur Hit Lighting for Reflections, et High Quality Translucency Reflections cochée, réglés par le modèle Automotive Product Design & Manufacturing."
title: "Les réglages du projet"
---
Ces réglages valent pour tout le projet.

Un *Post Process Volume* peut les surcharger dans son niveau : *Ray Lighting Mode* existe aussi dans `PPV_Global`.
```

![Figure 4.12 : La sous-rubrique Lumen Global Illumination de PPV_Global : Ray Lighting Mode, Lumen Scene Lighting Quality, Lumen Scene Detail, Final Gather Quality et Max Trace Distance.](assets/images/placeholder_ppv_lumen_gi_settings_unreal.jpg)

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_ppv_lumen_reflections_unreal.jpg"
caption: "Figure 4.13 : La sous-rubrique Lumen Reflections : Quality, Max Reflection Bounces et High Quality Translucency Reflections."
title: "Lumen Reflections"
---
*Quality* à 2 affine les reflets de la peinture.

Gardez *Max Reflection Bounces* à sa valeur : chaque rebond en plus coûte cher.
```

![Figure 4.14 : Le métal et la peinture de la ConceptCar, avec Ray Lighting Mode sur Surface Cache, puis sur Hit Lighting for Reflections. Le second reflète la scène de façon nette et juste.](assets/images/placeholder_ray_lighting_mode_comparison_unreal.jpg)

### Lumen et le Path Tracing
Le *Path Tracing*, vu au chapitre 1, reste la référence : son image est la plus juste, mais elle prend des secondes, et Lumen en donne une image proche en temps réel.

![Figure 4.15 : La même vue du plateau, à gauche avec Lumen (temps réel), à droite en mode Path Tracing (temps de calcul et carte graphique à préciser au montage).](assets/images/placeholder_lumen_path_tracer_comparison_unreal.jpg)

### Recette · La qualité
- **1.** *Edit > Project Settings*, *Engine > Rendering*, rubrique *Lumen* : lisez *Ray Lighting Mode* et *High Quality Translucency Reflections*, sans y toucher.
- **2.** Dans `PPV_Global`, lisez *Lumen Scene Lighting Quality*, *Final Gather Quality* et *Lumen Reflections > Quality* : les valeurs du projet pour les images fixes.
- **3.** Passez-les à 1 : la vue gagne en fluidité, la lumière indirecte perd en finesse.
- **4.** *Ray Lighting Mode* : *Surface Cache*, puis *Hit Lighting for Reflections*. Comparez le métal depuis le signet 1, puis revenez aux valeurs d'origine.
Contrôle : vous savez dire quel réglage affine les reflets, et `PPV_Global` a retrouvé ses qualités d'origine : qualité rendue. Une qualité oubliée à 1 ferait calculer les images des chapitres 5 et 6 en basse qualité, sans que vous le voyiez.

### L'éclairage par image : HDRI Backdrop
Une **HDRI** est une photographie panoramique à 360°, qui enregistre la vraie intensité de la lumière, du ciel le plus clair à l'ombre la plus sombre. Elle donne d'un coup le fond, la lumière ambiante et les reflets d'un lieu. Sur une carrosserie, ces reflets font beaucoup pour le réalisme.

Le plateau est éclairé par un ***HDRI Backdrop*** : il projette l'HDRI sur un grand dôme, avec un sol qui reçoit les ombres. Ses réglages :
- *Cubemap* : l'HDRI. Sur le plateau, `ostrich_road_4k`, une HDRI de jour en 4K livrée avec le plugin *HDRIBackdrop*, sous licence CC0 (visible avec *Show Plugin Content*) ;
- *Intensity* : sa luminosité, en cd/m². C'est elle qui règle la lumière, comme la puissance d'une source, et non la compensation ;
- *Size* : la taille du dôme ;
- *Projection Center* : la hauteur de l'appareil qui a pris la photo ;
- *Lighting Distance Factor* : la zone du sol qui reçoit les ombres ;
- *Use Camera Projection* : une projection calée sur le point de vue.

Sur le plateau, l'acteur est tourné pour que le soleil de l'image sculpte la voiture : vous apprendrez ce geste plus bas.

**Une HDRI en luminance physique.** Avec l'exposition de la formation, une HDRI doit avoir une luminance réelle : plusieurs milliers de cd/m² pour un ciel de jour. Sur le plateau, l'*Intensity* d'`ostrich_road` donne cette luminance, et la compensation de `PPV_Global`, vers −4 EV, est celle d'un photographe en plein jour. Retenez-le : avec une exposition physique, une HDRI se règle en luminance physique, comme une vraie lumière.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_hdri_backdrop_details_unreal.jpg"
caption: "Figure 4.16 : Les Details de l'HDRI Backdrop du plateau : Cubemap sur ostrich_road_4k, Intensity, Size, Projection Center, Lighting Distance Factor et Use Camera Projection."
title: "Les réglages de HDRI Backdrop"
---
Cette *Intensity*, réglée à la création du projet, donne la lumière de plein jour du plateau : on ne la change que dans une copie.

La rotation de l'acteur, en Z, tourne l'image et son soleil autour de la voiture.
```

L'acteur contient aussi un composant ***Sky Light*** : la lumière du ciel, tirée de la même image. C'est elle qui éclaire la scène, adoucit les ombres et donne à la carrosserie ses reflets. Pour cette raison, on ne combine jamais un *HDRI Backdrop* avec un autre ciel : deux *Sky Lights* se disputeraient la scène.

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_hdri_backdrop_skylight_unreal.jpg"
caption: "Figure 4.17 : Le composant Sky Light de l'HDRI Backdrop, sélectionné dans les Details de l'acteur."
title: "La Sky Light de l'HDRI"
---
Cliquez sur le composant pour voir ses réglages.

Il éclaire avec l'image choisie dans *Cubemap* : changez l'image, la lumière change avec elle.
```

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_hdri_projection_center_unreal.jpg"
caption: "Figure 4.18 : Le repère de Projection Center dans la vue 3D, au-dessus du sol projeté."
title: "Le repère Projection Center"
---
*Projection Center* se règle par sa valeur, ou en déplaçant son repère dans la vue.

Sur le plateau, il est déjà réglé : regardez-le, sans le déplacer.
```

### Tourner l'HDRI pour sculpter la voiture
Une HDRI de jour a un soleil : la partie la plus lumineuse de l'image, qui donne les ombres franches et les reflets les plus vifs. En tournant l'acteur en Z, vous déplacez ce soleil autour de la voiture, comme un photographe tourne autour de son sujet :
- **de trois-quarts avant,** derrière l'épaule de l'appareil : la lumière court le long du flanc et allume l'arête du capot ;
- **en léger contre-jour,** face à l'appareil : la ligne de toit se découpe, et le flanc reste dans une ombre douce.

C'est le premier geste d'une image de qualité photographique : la lumière sculpte la carrosserie avant même que la caméra soit posée.

Sur le plateau, le soleil est réglé pour l'image héros. Il vient de l'avant, un peu sur la droite de la voiture, à environ 30° de son axe, et à 30 ou 35° au-dessus de l'horizon. La face avant, le capot et le toit sont au soleil ; le flanc gauche, celui que voient les caméras, reste dans une ombre douce, lue par les reflets du ciel. La rotation de l'acteur règle la direction du soleil ; sa hauteur, elle, est propre à chaque HDRI. Sous 20°, l'ombre du mur, haut de 3 m, atteindrait la voiture.

![Figure 4.19 : La ConceptCar sur le plateau, le soleil d'ostrich_road de trois-quarts avant, puis en léger contre-jour. La rotation de l'HDRI Backdrop en Z suffit.](assets/images/placeholder_hdri_rotation_soleil_unreal.jpg)

### Changer d'HDRI
Cinq HDRI en 4K sont livrées avec le plugin *HDRIBackdrop*, sous licence CC0 : `approaching_storm`, `autumn_hockey`, `circus_maximus_2`, `misty_pines` et `ostrich_road`, celle du plateau. Cochez *Show Plugin Content* dans les réglages du Content Browser pour les voir. Changez l'image dans *Cubemap* : la lumière, les ombres et les reflets changent d'un coup. Chaque image a sa propre luminosité : rééquilibrez-la par l'*Intensity*. Faites ces essais dans une copie du plateau : son HDRI, son intensité et sa rotation sont réglées, et un oubli le laisserait faux pour la suite de la semaine.

Une HDRI que vous importeriez vous-même, au format `.hdr` ou `.exr`, deviendrait une *Texture Cube*, avec le préfixe `HDR_` vu au chapitre 1.

![Figure 4.20 : Le dossier Textures du plugin HDRIBackdrop : les cinq HDRI livrées, avec leur vignette.](assets/images/placeholder_hdri_backdrop_textures_unreal.jpg)

![Figure 4.21 : La ConceptCar sur le plateau, sous trois HDRI : ostrich_road, celle du plateau, circus_maximus_2 et approaching_storm. Les reflets de la carrosserie montrent chaque lieu.](assets/images/placeholder_plateau_hdri_comparison_unreal.jpg)

### Recette · Tourner et changer l'HDRI, dans une copie
- **1.** Dans `L_Plateau`, *File > Save Current Level As* : `TRL01/Maps/L_Plateau_HDRI`.
- **2.** Sélectionnez l'*HDRI Backdrop*. Depuis le signet 1, tournez-le en Z jusqu'à ce que le soleil éclaire le flanc gauche de trois-quarts avant : l'ombre part vers l'arrière, la lumière court sur le flanc. Comparez avec le réglage du plateau, qui garde ce flanc dans l'ombre douce.
- **3.** Tournez-le encore, jusqu'à un léger contre-jour : la ligne de toit se découpe. Gardez la position que vous préférez.
- **4.** *Cubemap* : essayez deux des quatre autres HDRI. Rééquilibrez chacune par l'*Intensity*, sans toucher à la compensation.
- **5.** Enregistrez, puis rouvrez `L_Plateau`.
Contrôle : `L_Plateau` a gardé son HDRI, sa rotation et sa lumière ; `L_Plateau_HDRI` montre vos essais.

### Consignes · Juger la lumière du plateau
À vous :
- depuis le signet 1, avec les qualités d'origine de `PPV_Global`, regardez : d'où vient la lumière, que reflète la carrosserie ?
- vérifiez que le plateau est tel que vous l'avez trouvé, qualités de `PPV_Global` comprises, puis enregistrez.
Contrôle : `L_Plateau` a son HDRI de jour, sa rotation, son intensité et sa compensation d'origine, vers −4 EV. `PPV_Global` : qualité rendue.

> [!WARNING]
> Un réglage du volume qui ne fait rien : sa case n'est pas cochée. Le volume ne change rien à la vue : *Game Settings* est décochée. Une HDRI trop claire ou trop sombre : réglez son *Intensity*, pas la compensation. Les HDRI du plugin introuvables, celle du plateau comprise : *Show Plugin Content* n'est pas coché. Une vue qui rame : gardez la qualité de travail.

> [!CAUTION]
> **Défi.** Passez en mode *Lumen > Surface Cache*. Repérez une pièce rose, que Lumen voit mal, et cherchez pourquoi : une pièce très fine, ou un intérieur fermé. Ce défi sert aussi d'exercice complémentaire.

```quiz
question: "Que calcule Lumen à chaque image ? Plusieurs réponses sont justes."
options:
  - "La lumière renvoyée par les surfaces"
  - "Les réflexions"
  - "Des ombres précalculées, enregistrées dans des textures"
  - "La forme des pièces en Nanite"
correctIndices:
  - 0
  - 1
explanation: "Lumen calcule l'illumination globale (la lumière renvoyée) et les réflexions, en temps réel. Rien n'est précalculé : c'est ce qui permet de déplacer une lumière et de voir aussitôt le résultat."
```

```quiz
question: "Dans L_Plateau_HDRI, vous changez d'HDRI : l'image devient trop claire. Que réglez-vous ?"
options:
  - "Exposure Compensation"
  - "L'Intensity de l'HDRI Backdrop"
  - "Metering Mode sur Histogram"
  - "Projection Center"
correctIndices:
  - 1
explanation: "L'exposition est celle de l'appareil photo, et elle reste fixe pour juger la lumière. C'est la source qui se règle : l'Intensity de l'HDRI Backdrop, comme la puissance d'une lampe."
```

```quiz
question: "Le métal de la ConceptCar reflète une version floue et approximative de la scène. Quel réglage essayez-vous ?"
options:
  - "Exposure Compensation"
  - "Ray Lighting Mode sur Hit Lighting for Reflections, et Lumen Reflections > Quality"
  - "Global Illumination > Method sur None"
  - "Infinite Extent (Unbound)"
correctIndices:
  - 1
explanation: "Hit Lighting for Reflections calcule l'éclairage exact dans les reflets, grâce au ray tracing matériel. Quality affine les reflets. Les deux coûtent du calcul : réservez-les au jugement d'une image."
```

## 2. Le soleil : Sun & Sky au bord du parc

> [!NOTE]
> Cette section part du plateau, de `PPV_Global` et de son exposition (section 1), et de *Save Current Level As* (chapitre 1). Elle apporte l'éclairage naturel : un soleil, un ciel et une atmosphère, réunis dans *Sun and Sky*.

### Un niveau pour l'extérieur
Vous ne touchez pas au plateau : vous en tirez une copie. Elle garde `PPV_Global` et la ConceptCar. Vous supprimez le mur et l'*HDRI Backdrop*, puis vous posez un soleil. Le sol du plateau reste jusqu'à la section 3, où la chaussée le remplacera.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_file_menu_save_current_level_as_unreal.jpg"
caption: "Figure 4.22 : Le menu File, avec Save Current Level As. Le raccourci est indiqué à droite."
title: "Enregistrer une copie du niveau"
---
*Save Current Level As* enregistre le niveau ouvert sous un autre nom, puis vous place dans la copie.

Faites-le **avant** de supprimer quoi que ce soit : le plateau reste intact.
```

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_place_actors_lights_unreal.jpg"
caption: "Figure 4.23 : Le panneau Place Actors, catégorie Lights : Sun and Sky, HDRI Backdrop, Rect Light, Spot Light et les autres lumières."
title: "Place Actors, catégorie Lights"
---
*Sun and Sky* vient du plugin *Sun Position Calculator*, actif dans le projet de base.

Vous reviendrez à cette catégorie cet après-midi, pour les lumières du studio.
```

### Sun and Sky : un soleil, un ciel, une atmosphère
*Sun and Sky* est un Blueprint qui réunit plusieurs acteurs en un seul :
- une ***Directional Light*** : le soleil. Son intensité est en lux. Sa case *Atmosphere Sun Light* lui fait colorer le ciel ;
- une ***Sky Light*** : la lumière du ciel, qui éclaire les ombres d'une teinte bleutée. *Real Time Capture* la met à jour quand le ciel change ;
- une ***Sky Atmosphere*** : le ciel physique, bleu le jour, orangé au couchant, avec un voile qui s'épaissit au loin ;
- un nuage volumétrique, et une boussole visible dans l'éditeur seulement.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_sun_sky_components_unreal.jpg"
caption: "Figure 4.24 : Les composants de Sun and Sky, en haut de ses Details : DirectionalLight, SkyLight, SkyAtmosphere, VolumetricCloud et CompassMesh."
title: "Les composants de Sun and Sky"
---
Cliquez sur un composant pour voir ses propres réglages, plus bas dans les *Details*.

Ne supprimez aucun composant : *Sun and Sky* en a besoin pour calculer le ciel.
```

### Le lieu et le moment
*Sun and Sky* place le soleil comme dans la réalité, à partir du lieu et du moment. Dans ses *Details* :
- *Latitude*, *Longitude* et *Time Zone* : le lieu. Paris : 48,85°, 2,35° et +1 h ;
- *Month* et *Day* : la date ;
- *Solar Time* : l'heure, en heures décimales. 18,5 h vaut 18 h 30 ;
- les champs *DST*, pour l'heure d'été ;
- *North Offset* : il tourne le nord. C'est le geste pour placer le soleil par rapport à la voiture, sans la déplacer.

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_sun_sky_details_unreal.jpg"
caption: "Figure 4.25 : Les champs du lieu et du moment : Latitude, Longitude, Time Zone, Month, Day, Solar Time et North Offset."
title: "Le lieu et le moment"
---
*Solar Time* change l'heure, donc la hauteur du soleil et sa couleur.

*North Offset* tourne le soleil autour de la voiture, à heure égale.
```

![Figure 4.26 : La ConceptCar à 9 h 30, 13 h et 18 h 30, le 15 septembre à Paris. Le matin et le soir, le soleil rasant allonge les ombres et fait courir la lumière le long du flanc ; à midi, les ombres sont courtes et dures.](assets/images/placeholder_solar_time_comparison_unreal.jpg)

> [!TIP]
> La lumière rasante de la fin de journée modèle mieux les volumes que le soleil de midi : sur une carrosserie, elle souligne chaque courbe. Un soleil bas éclaire moins : la compensation passe à −3 EV.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_directional_light_atmosphere_unreal.jpg"
caption: "Figure 4.27 : Le composant DirectionalLight : Intensity en lux, Light Color, et la case Atmosphere Sun Light cochée."
title: "Le soleil : DirectionalLight"
---
*Intensity* est en lux, l'unité de la lumière reçue. Le soleil de midi en été fournit environ 100 000 lux.

Vous n'avez rien à y régler : *Sun and Sky* le calcule.
```

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_sky_light_real_time_capture_unreal.jpg"
caption: "Figure 4.28 : Le composant SkyLight de Sun and Sky : Real Time Capture est cochée."
title: "Le ciel : SkyLight"
---
Comme celle de l'*HDRI Backdrop*, cette *Sky Light* éclaire la scène avec le ciel.

Mais le ciel est calculé : *Real Time Capture* la met à jour à chaque changement d'heure.
```

### Recette · Le soleil du parc
- **1.** Ouvrez `L_Plateau`, puis *File > Save Current Level As* : `TRL01/Maps/L_Exterieur`.
- **2.** Supprimez `Mur` et l'*HDRI Backdrop*. Gardez `Sol`, `PPV_Global` et `ConceptCar`. La scène devient noire.
- **3.** *Place Actors > Lights* : glissez *Sun and Sky* à l'origine.
- **4.** Réglez *Latitude* 48,85°, *Longitude* 2,35°, *Time Zone* +1 h, l'heure d'été dans les champs *DST*, *Month* 9 et *Day* 15.
- **5.** *Solar Time* vers 18,5 h : le soleil descend vers 15° au-dessus de l'horizon. L'ombre de la voiture, haute de 148 cm, s'étire sur 5 à 6 m.
- **6.** Dans `PPV_Global`, réglez *Exposure Compensation* à −3 EV : elle arrive à −4, celle du plateau en plein jour, et le soleil bas éclaire moins.
Contrôle : la ConceptCar est éclairée par un soleil bas, et l'image n'est ni brûlée ni bouchée. Corrigé : `SunSky_Corrige`, dans `L_Exterieur_Corrige`.

### Recette · Les signets du parc
- **1.** Placez la vue de situation : du côté gauche de la voiture, où sera la chaussée, de trois-quarts avant, à environ 8,6 m et à 160 cm du sol, à hauteur de passant, par exemple vers (500 ; −700 ; 160) cm. Composez-la déjà : la voiture sur le tiers gauche du cadre ; tout à l'heure, la bordure du trottoir y fera une ligne de fuite vers le parc. Posez le signet 1.
- **2.** Avec *North Offset*, faites tourner le soleil jusqu'à éclairer le flanc gauche de trois-quarts avant, depuis le signet 1.
- **3.** Passez de l'autre côté de la voiture, face au soleil, à 60 cm du sol, par exemple vers (−450 ; 450 ; 60) cm : le soleil entre dans le cadre, au-dessus du toit, et la silhouette se découpe. Posez le signet 2.
Contrôle : depuis le signet 1, le soleil éclaire le flanc gauche ; depuis le signet 2, il apparaît dans le cadre.

> [!NOTE]
> Le signet 1 deviendra la caméra de situation du chapitre 5, qui en fera une image composée. Le signet 2, en contre-jour, servira à son défi.

### Le brouillard de hauteur
Un ***Exponential Height Fog*** (*Place Actors > Visual Effects*) ajoute un léger voile au loin. Il sépare les plans et donne de la profondeur au décor. Son réglage principal est *Fog Density*. Restez léger : le brouillard doit se deviner.

![Figure 4.29 : La rue vue de loin, sans brouillard puis avec un Exponential Height Fog léger. Le fond s'éclaircit et se détache du premier plan.](assets/images/placeholder_height_fog_comparison_unreal.jpg)

### Consignes · L'heure de la vue de situation
À vous :
- posez un *Exponential Height Fog*, et réglez une densité légère ;
- essayez trois heures : le matin, midi et la fin de journée, en adaptant la compensation ;
- revenez à 18,5 h et à −3 EV ;
- enregistrez.
Contrôle : vous savez dire quel champ change l'heure, et lequel tourne le soleil autour de la voiture. Corrigé : `L_Exterieur_Corrige`.

> [!WARNING]
> Une scène noire après la suppression de l'*HDRI Backdrop* : c'est normal tant que *Sun and Sky* n'est pas posé. Après le coucher du soleil, il fait nuit. Sans heure d'été, 18,5 h tombe une heure plus tard : vérifiez les champs *DST*. Faire tourner l'acteur ne change rien au soleil : c'est *North Offset* qui l'oriente. Un ciel en double : l'*HDRI Backdrop* n'a pas été supprimé.

```quiz
question: "Vous voulez la lumière rasante d'une fin de journée. Quel champ modifiez-vous ?"
options:
  - "North Offset"
  - "Solar Time"
  - "La rotation de l'acteur Sun and Sky"
  - "Exposure Compensation"
correctIndices:
  - 1
explanation: "Solar Time règle l'heure, donc la hauteur du soleil. North Offset le fait tourner autour de la voiture, à heure égale. L'exposition s'adapte ensuite : un soleil bas éclaire moins."
```

```quiz
question: "Le soleil éclaire la ConceptCar par l'arrière. Comment l'amenez-vous de trois-quarts avant, sans bouger la voiture ?"
options:
  - "Avec North Offset"
  - "En faisant tourner la voiture"
  - "En changeant Latitude"
  - "En baissant Exposure Compensation"
correctIndices:
  - 0
explanation: "North Offset tourne le nord, donc la course du soleil autour de la scène. La voiture reste en place, et ses signets restent valables."
```

## 3. Le décor du parc : Fab, Megascans et dispersion PCG

> [!NOTE]
> Cette section part de `L_Exterieur`, éclairé à la section 2, de l'import et de Nanite (chapitre 2), et des instances de matériau (chapitre 3). Elle apporte la bibliothèque Fab, ses assets Megascans, puis la dispersion procédurale avec PCG. Le décor vient entièrement de bibliothèques : vous ne modélisez rien.

### Fab et Megascans
**Fab** est la place de marché d'Epic : des matières, des objets 3D, des plantes, des décors, gratuits ou payants selon leur vendeur. **Megascans** y regroupe des numérisations du monde réel, d'une grande finesse : des sols, des roches, des plantes, des arbres, des objets urbains. Depuis le 5 novembre 2026, toute la bibliothèque Megascans est gratuite sur Fab. Ses assets portent le vendeur « Quixel Megascans ».

> [!IMPORTANT]
> **La licence.** La licence de Fab (*Fab Standard License*) permet l'usage commercial, y compris hors d'Unreal Engine. Elle interdit de redistribuer les assets tels quels : on ne les copie pas sur une clé, on ne les met pas dans un zip. Chacun les ajoute à **sa propre bibliothèque**, avec son compte Epic personnel. C'est pour cela que les corrigés de ce chapitre n'utilisent que des assets libres (CC0).

### Le thème : la ConceptCar au bord d'un parc
La ConceptCar est garée le long d'un trottoir, en ville. Derrière le trottoir commence un parc. Voici le plan de masse, la voiture à sa place du plateau : à l'origine, son avant vers +X, son flanc gauche vers −Y :
- **la chaussée**, du côté gauche de la voiture, vers −Y : un plan de 30 m le long de la voiture et 10 m en travers, couvert d'asphalte ;
- **le trottoir**, du côté droit, vers +Y : 3 m de large et 15 cm de haut, couvert de dalles. La voiture, large de 205 cm, est garée à 20 cm de sa bordure ;
- **la bordure**, entre les deux : un module de pierre ou de béton, répété ;
- **la pelouse** du parc, derrière le trottoir, à sa hauteur : 15 m de profondeur. Des arbres y seront dispersés par PCG ;
- **le mobilier urbain** : un banc au bord de la pelouse, quelques bornes, une poubelle.

Les plans et le trottoir viennent de *Place Actors > Shapes*. Tout le reste vient de Megascans.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_exterieur_plan_masse_unreal.jpg"
caption: "Figure 4.30 : Le plan de masse, vu de dessus : la chaussée à gauche de la voiture, le trottoir et sa bordure à droite, puis la pelouse du parc. La ConceptCar est garée à 20 cm de la bordure."
title: "Le plan de masse"
---
La vue de situation, votre signet 1, est côté chaussée : elle regarde la voiture avec le parc derrière elle.

Vous n'habillez que ce que voit cette vue : inutile de border 30 m de trottoir.
```

### La fenêtre Fab
Fab s'ouvre dans l'éditeur, sans navigateur : menu *Window*, section *Get Content*, entrée *Fab*. Ou le bouton *Fab* de la barre du Content Browser. La première fois, Fab vous demande de vous connecter à votre compte Epic.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_window_fab_menu_unreal.jpg"
caption: "Figure 4.31 : Le menu Window, section Get Content, avec l'entrée Fab. Le même accès existe par le bouton Fab du Content Browser."
title: "Ouvrir Fab"
---
La fenêtre Fab s'ouvre dans un onglet de l'éditeur.

Gardez-la ouverte à côté de la vue 3D : vous y reviendrez pour chaque asset.
```

On y cherche par mot-clé, en anglais :
- « asphalt » pour la chaussée ;
- « sidewalk » pour les dalles du trottoir ;
- « curb » pour la bordure ;
- « lawn grass » pour la pelouse ;
- « bench », « bollard », « trash can » pour le mobilier ;
- « norway maple » pour les arbres.

Les filtres limitent la recherche aux assets Megascans, et aux assets gratuits. Un asset s'ajoute d'abord à votre bibliothèque (*My Library*), puis s'importe dans le projet.

![Figure 4.32 : La fenêtre Fab : la recherche « curb », le filtre Megascans, et des tuiles de bordures de trottoir, avec leur bouton d'ajout.](assets/images/placeholder_fab_window_search_unreal.jpg)

### Récupérer une collection
Les arbres Megascans sont vendus en collections : *Norway Maple*, par exemple, réunit quinze érables, dont deux arbres isolés (*field trees*), faits pour pousser seuls dans un pré ou un parc. Une collection est un seul produit de Fab : elle s'ajoute entière au projet, ses quinze arbres compris. Dans *My Library*, le bouton + de sa tuile la télécharge et l'ajoute au projet ouvert. Lancez-la en premier : c'est l'import le plus long, et ses arbres serviront à la dispersion PCG.

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_fab_my_library_collection_unreal.jpg"
caption: "Figure 4.33 : La vue My Library de la fenêtre Fab : la tuile de la collection Norway Maple, avec son bouton + en bas à droite."
title: "Le bouton + de My Library"
---
Le bouton + ajoute le produit entier au projet ouvert.

Vous ne placerez que deux ou trois de ses arbres : les autres restent dans leur dossier, sans gêner.
```

### La qualité d'import
Les réglages de Fab (*Fab Settings*) proposent, rubrique *Megascans*, une qualité préférée : *Preferred Quality Tier*, en *low*, *medium* (par défaut), *high* ou *raw*. *Medium* suffit pour la journée : l'import est plus léger.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_fab_settings_quality_unreal.jpg"
caption: "Figure 4.34 : Fab Settings, rubrique Megascans : Preferred Quality Tier sur medium."
title: "Preferred Quality Tier"
---
Les objets 3D Megascans arrivent en Nanite, comme les données de production du chapitre 2.

Les plantes n'arrivent en Nanite qu'en qualité *raw*. En *medium*, elles restent légères.
```

### Où arrivent les assets
Fab range tout dans un dossier `Fab`, à la racine de `Content` : `Fab/Megascans/3D`, `Plants`, `Surfaces`, `Decals`. Leurs matériaux maîtres vont dans `Fab/Materials`. Laissez ce dossier tel quel : il est géré par le plugin, et c'est la règle de rangement de la formation.

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_fab_megascans_folders_unreal.jpg"
caption: "Figure 4.35 : Le Content Browser : le dossier Fab/Megascans et ses sous-dossiers 3D, Plants et Surfaces, à côté du dossier TRL01."
title: "Le dossier Fab"
---
Chaque asset a son propre dossier, avec son maillage, ses textures et son instance de matériau.

Ne déplacez pas ces dossiers dans `TRL01` : Fab ne les retrouverait plus pour une mise à jour.
```

### Recette · Le sol
- **1.** Dans Fab, commencez par la collection *Norway Maple* : ajoutez-la à votre bibliothèque, puis au projet, avec le bouton + de sa tuile dans *My Library*. Pendant qu'elle arrive, importez trois surfaces Megascans : un asphalte, des dalles de trottoir, une pelouse.
- **2.** Supprimez le `Sol` du plateau. *Place Actors > Shapes* : glissez un *Plane*. Nommez-le `Sol_Chaussee`, donnez-lui *Scale* 30 × 10, soit 3 000 cm le long de la voiture et 1 000 cm en travers, car le *Plane* mesure 100 × 100 cm. Placez-le en (0 ; −380 ; 0) cm.
- **3.** Glissez l'instance de matériau de l'asphalte, depuis `Fab/Megascans/Surfaces`, sur le plan.
- **4.** Le trottoir : un *Cube*, nommé `Sol_Trottoir`, *Scale* 30 × 3 × 0,15, soit 3 000 × 300 × 15 cm, en (0 ; 270 ; 7,5) cm. Glissez-y la surface de dalles.
- **5.** La pelouse : un *Plane*, nommé `Sol_Pelouse`, *Scale* 30 × 15, en (0 ; 1 170 ; 15) cm, à la hauteur du trottoir. Glissez-y la surface de pelouse.
- **6.** Ouvrez chaque instance et réglez *Tiling* : des dalles d'environ 40 cm, et un asphalte sans motif répété visible depuis le signet 1.
Contrôle : la ConceptCar est garée sur l'asphalte, à 20 cm du trottoir, et le parc commence derrière. Corrigé : le dossier `Decor` de `L_Exterieur_Corrige`, monté avec le décor de repli.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_megascans_surface_tiling_unreal.jpg"
caption: "Figure 4.36 : L'instance de matériau d'une surface Megascans, ouverte : le paramètre Tiling, et Offset X et Offset Y."
title: "Le paramètre Tiling"
---
*Tiling* répète la texture sur la surface : plus la valeur est grande, plus les dalles sont petites.

Comparez une dalle à une roue de la voiture : une dalle de trottoir mesure environ 40 cm.
```

### Recette · La bordure
- **1.** Dans Fab, cherchez « curb ». Importez un module de bordure Megascans, en granit ou en béton.
- **2.** Glissez-le contre l'arête du trottoir, côté chaussée. Posez-le au sol avec `End`, puis tournez-le pour qu'il suive le trottoir.
- **3.** Dupliquez-le le long du trottoir, en glissant avec `Alt` enfoncée, jusqu'à couvrir le champ du signet 1.
- **4.** Dans l'Outliner, rangez les acteurs du décor, sols compris, dans un dossier `Decor` (clic droit, *Create Folder*).
Contrôle : depuis le signet 1, une bordure continue sépare la chaussée du trottoir.

### Le mobilier
Un banc, quelques bornes, une poubelle : le mobilier urbain dit « ville » et « parc » en un coup d'œil. Il donne aussi l'échelle de la voiture. Placez-le sans cacher la ConceptCar depuis vos signets.

![Figure 4.37 : Le bord du parc monté depuis Fab : la chaussée, le trottoir et sa bordure, un banc au bord de la pelouse, des bornes, autour de la ConceptCar garée.](assets/images/placeholder_exterieur_decor_fab_unreal.jpg)

### Le repli, sans Fab
Si un import échoue, téléchargez le décor de repli ci-dessous dans `C:\TRL01\Exercices\ch4\`. Il contient des surfaces d'ambientCG et des modèles de Poly Haven, sous licence CC0 : libres de droits, redistribuables. Importez-les par glisser-déposer, comme au chapitre 2, dans `TRL01/Environment/Repli/`.

```resource
title: "Décor de repli, sous licence CC0"
description: "Trois surfaces (asphalte, dalles de trottoir, pelouse) d'ambientCG et quelques modèles de Poly Haven (mobilier urbain, roches, plantes basses), sous licence CC0. À utiliser si un import depuis Fab échoue. Le fichier LISEZ-MOI donne la source et l'auteur de chaque fichier."
fileName: "TRL01_ch4_decor_repli.zip (taille à venir)"
downloadUrl: "https://github.com/M-Juguet/VIVFormation_Support_UnrealEngineImagery/releases/download/exercices/TRL01_ch4_decor_repli.zip"
```

### Consignes · Le mobilier
À vous :
- importez un banc, une borne et une poubelle Megascans ;
- posez le banc au bord de la pelouse, deux ou trois bornes le long de la bordure, la poubelle près du banc ;
- rangez-les dans `Decor`, puis vérifiez la composition depuis les signets 1 et 2 ;
- enregistrez.
Contrôle : le dossier `Content/Fab/Megascans` existe, et votre décor est rangé dans `Decor`. Corrigé : `L_Exterieur_Corrige`.

> [!WARNING]
> Un import qui tarde : placez pendant ce temps les objets déjà importés. Un import qui échoue : passez au décor de repli. Des dalles géantes ou minuscules : *Tiling* n'est pas réglé. Une bordure qui flotte ou s'enfonce : `End` la pose sur ce qui est dessous ; remontez-la à la main si besoin. Des roues dans le trottoir, ou une chaussée en travers : la voiture n'est pas exactement placée ou tournée comme prévu ; calez le décor sur elle, et non l'inverse.

```quiz
question: "Un collègue absent vous demande une copie, sur une clé, des assets Megascans de votre décor. Que lui répondez-vous ?"
options:
  - "Je copie le dossier Fab de mon projet sur la clé"
  - "La licence Fab interdit de redistribuer les assets : il les ajoute gratuitement à sa propre bibliothèque Fab"
  - "Je lui envoie un zip par e-mail"
  - "Je migre les assets dans son projet avec Migrate"
correctIndices:
  - 1
explanation: "La Fab Standard License permet l'usage, même commercial, mais pas la redistribution des assets tels quels. Les assets Megascans sont gratuits : chacun les ajoute à sa propre bibliothèque, avec son compte Epic."
```

### PCG : peupler une zone par des règles
Placer vingt arbres un à un, en variant leur taille et leur orientation, prend une demi-heure. **PCG** (*Procedural Content Generation*) le fait en deux minutes. Vous définissez une zone et des règles, et le moteur peuple la zone. Les règles sont écrites dans un **graphe** :
- tirer des points sur les surfaces ;
- les écarter les uns des autres ;
- les faire tourner et varier en taille au hasard ;
- poser un maillage sur chaque point.

Vous changez une règle, et toute la zone se régénère. PCG est actif par défaut dans Unreal Engine 5.8.

Vous n'écrivez pas de graphe : vous partez d'un **modèle livré avec le moteur**, *Simple Forest*, et vous n'en changez que les maillages, la densité et la graine.

### Un graphe tiré d'un modèle
Dans le Content Browser, un clic droit, *PCG > PCG Graph*, ouvre le choix d'un modèle. *Simple Forest* peuple un sol d'une petite forêt d'exemple : des arbres, des jeunes pousses et des rochers livrés avec le plugin. Il lance des rayons vers le bas (nœud *World Ray Hit*) : il fonctionne sur un simple plan, comme votre pelouse.

![Figure 4.38 : La fenêtre de création d'un graphe PCG, avec ses modèles. Simple Forest est sélectionné.](assets/images/placeholder_pcg_graph_templates_unreal.jpg)

### Le PCG Volume
Le graphe agit dans un ***PCG Volume*** (*Place Actors*, recherche « PCG Volume »). Le volume délimite la zone : agrandissez-le pour couvrir la pelouse, et seulement elle. Dans ses *Details*, son composant PCG reçoit le graphe (*Graph*), une graine (*Seed*) et un bouton *Generate*.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_pcg_volume_details_unreal.jpg"
caption: "Figure 4.39 : Les Details d'un PCG Volume, composant PCG : Graph, Seed et le bouton Generate."
title: "Le composant PCG du volume"
---
Choisissez votre graphe dans *Graph*, puis *Generate*.

*Seed* change le tirage : une autre répartition, avec la même densité et les mêmes règles.
```

### Changer les maillages et la densité
Double-cliquez sur le graphe pour l'ouvrir. Deux nœuds vous suffisent :
- ***Static Mesh Spawner*** : les maillages posés, dans *Mesh Entries*. Chaque entrée a un maillage (*Static Mesh*) et un poids (*Weight*) : un arbre de poids 3 apparaît trois fois plus souvent qu'un arbre de poids 1 ;
- ***Surface Sampler*** : la densité, *Points Per Squared Meter*.

Les autres nœuds, *Transform Points* et *Self Pruning*, font varier la rotation et la taille, et évitent les chevauchements. Laissez-les tels quels.

Un parc n'est pas une forêt : ses arbres sont espacés de 8 à 10 m. Divisez donc nettement la densité du modèle, en regardant le résultat depuis le signet 1. Pour les arbres, prenez deux ou trois arbres isolés de *Norway Maple*. Si la collection manque, gardez les arbres d'exemple du modèle.

![Figure 4.40 : Le graphe tiré du modèle Simple Forest, ouvert : World Ray Hit, Surface Sampler, Transform Points, Self Pruning et Static Mesh Spawner. Le Static Mesh Spawner est sélectionné, et ses Mesh Entries apparaissent à droite.](assets/images/placeholder_pcg_simple_forest_graph_unreal.jpg)

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_pcg_surface_sampler_unreal.jpg"
caption: "Figure 4.41 : Le nœud Surface Sampler sélectionné : Points Per Squared Meter."
title: "La densité"
---
*Points Per Squared Meter* : le nombre de points tirés par mètre carré.

Pour un parc, partez de la valeur du modèle, puis divisez-la jusqu'à voir des arbres isolés.
```

### Recette · Les arbres du parc
- **1.** Dans `TRL01/Environment/`, clic droit, *PCG > PCG Graph*, modèle *Simple Forest*. Nommez le graphe `PCG_Parc`.
- **2.** Glissez un *PCG Volume* au-dessus de la pelouse. Agrandissez-le pour qu'il couvre la pelouse et touche le sol, sans déborder sur le trottoir.
- **3.** Dans ses *Details*, *Graph* : `PCG_Parc`, puis *Generate*. La forêt d'exemple apparaît, trop dense.
- **4.** Ouvrez `PCG_Parc`. Dans *Static Mesh Spawner*, remplacez les maillages des *Mesh Entries* par deux ou trois arbres isolés de *Norway Maple*. En repli, gardez les arbres d'exemple.
- **5.** Réglez *Points Per Squared Meter* pour des arbres espacés de 8 à 10 m. Enregistrez le graphe.
- **6.** Changez *Seed* jusqu'à une répartition qui encadre la ConceptCar depuis le signet 1, sans arbre devant elle.
Contrôle : la pelouse porte des arbres dispersés par PCG, et un changement de graine se voit aussitôt. Corrigé : `PCG_Parc_Corrige`, dans `L_Exterieur_Corrige`, avec les arbres d'exemple du plugin.

![Figure 4.42 : La pelouse et ses arbres, dispersés par PCG, à deux densités. À gauche, la densité du modèle : une forêt. À droite, la densité retenue : un parc.](assets/images/placeholder_pcg_scatter_result_unreal.jpg)

### Consignes · Un second volume
À vous :
- dupliquez `PCG_Parc` en `PCG_Massifs` ;
- remplacez ses maillages par des touffes d'herbe ou des plantes basses Megascans ;
- posez un second volume, étroit, le long du trottoir, puis réglez une densité plus forte ;
- enregistrez.
Contrôle : deux volumes PCG peuplent le parc. Corrigé : `L_Exterieur_Corrige`.

![Figure 4.43 : La vue de situation du corrigé : la ConceptCar garée le long du trottoir, la bordure, un banc et des bornes, les arbres du parc dispersés par PCG, sous un soleil bas de fin de journée qui fait courir la lumière sur le flanc.](assets/images/placeholder_atelier_exterieur_corrige_unreal.jpg)

> [!TIP]
> **Le repli : le mode Foliage.** Si PCG résiste, le mode *Foliage* (*Modes > Foliage*, `Maj + 3`) peint les mêmes maillages au pinceau. Glissez un maillage dans sa liste, réglez la densité, puis peignez sur la pelouse.

> [!WARNING]
> Des arbres sur le trottoir ou sur la voiture : le volume déborde. Réduisez-le à la pelouse. Rien n'apparaît : le volume ne touche pas le sol, ou *Generate* n'a pas été lancé. Une vue qui rame : divisez la densité par deux. Des arbres d'exemple restent visibles : une entrée de *Mesh Entries* n'a pas été remplacée ; si le graphe a plusieurs *Static Mesh Spawner*, chacun a sa liste.

> [!CAUTION]
> **Défis.** Le mode d'édition PCG (*Modes > PCG*), outil *Area Tool*, dessine une zone fermée et la peuple sans ouvrir de graphe. Il est expérimental en 5.8. Autre défi : posez sur la chaussée des décals Megascans (flaques, fissures, marquage au sol), avec le geste des décals du chapitre 3. Ces défis servent aussi d'exercices complémentaires.

```quiz
question: "Vous voulez la même densité d'arbres, mais une autre répartition. Que changez-vous ?"
options:
  - "Points Per Squared Meter"
  - "La taille du PCG Volume"
  - "La graine (Seed)"
  - "Le poids (Weight) des maillages"
correctIndices:
  - 2
explanation: "La graine change le tirage au hasard, sans changer les règles : même densité, même mélange d'arbres, autre répartition."
```

```quiz
question: "Un arbre pousse sur le toit de la ConceptCar. Que faites-vous ?"
options:
  - "Je le supprime à la main"
  - "Je réduis le PCG Volume à la pelouse, pour qu'il ne recouvre plus la voiture"
  - "Je baisse Exposure Compensation"
  - "Je déplace le graphe dans un autre dossier"
correctIndices:
  - 1
explanation: "Le graphe lance des rayons vers le bas dans tout le volume : tout ce qui est dessous reçoit des points, y compris la voiture. Un volume limité à la pelouse règle le problème. Un arbre supprimé à la main reviendrait à la prochaine génération."
```

## 4. Le studio : le cyclo et les Rect Lights

> [!NOTE]
> Cette section part du plateau et de `PPV_Global` (section 1), de la *Directional Light* et de la température d'une lumière (section 2), du fond cyclo migré au chapitre 1 et de la peinture de la ConceptCar (chapitre 3). Elle apporte l'éclairage artificiel : la *Rect Light*, la lumière douce et les longues bandes de reflet. C'est l'atelier principal de la journée.

### Un studio à éclairage artificiel
Le plateau est éclairé par une image : il n'a aucune lumière artificielle. Pour apprendre à construire une lumière, vous passez dans un studio photo : le fond cyclo du modèle *Photo Studio*, migré au chapitre 1. Un studio n'a ni ciel ni soleil. On part du noir, puis on ajoute les lumières une à une : chacune se voit, et l'on sait ce qu'elle apporte. Lumen ajoute la lumière renvoyée par le fond blanc, qui débouche déjà les ombres.

Le fond cyclo mesure environ 21,9 × 17,9 m au sol et 6,1 m de haut. La ConceptCar, longue de 4,39 m, y tient largement, avec le recul que demandent les caméras. Gardez-le à l'échelle 1.

> [!NOTE]
> **Pas de Sky Light dans le studio.** Une *Sky Light*, même faible, éclairerait tout de façon uniforme : elle noierait les bandes de reflet et les halos que vous allez poser. Le fond blanc renvoie déjà assez de lumière.

### Recette · Le studio
Le studio naît, lui aussi, d'une copie du plateau.
- **1.** Ouvrez `L_Plateau`, puis *File > Save Current Level As* : `TRL01/Maps/L_Studio`.
- **2.** Dans l'Outliner, supprimez `Mur`, `Sol` et l'*HDRI Backdrop*. Gardez `PPV_Global` et `ConceptCar`. La vue devient noire.
- **3.** Glissez `SM_HalfDome` depuis `TRL01/Environment/HalfDome`. Placez-le sous la voiture, à l'origine, échelle 1, puis donnez-lui `MI_HalfDomeFloor_White`.
- **4.** Laissez-le sans rotation, comme la voiture : son fond courbe est parallèle à elle, et son côté ouvert regarde son flanc gauche, vers −Y, d'où regarderont les caméras.
- **5.** Gardez libre un cercle de 3 m de rayon autour de la voiture : aucune lumière, aucun accessoire, aucun bord du cyclo. La voiture tournera sur elle-même au chapitre 6.
- **6.** Dans `PPV_Global`, réglez *Exposure Compensation* à 0 EV, la valeur du studio : elle arrive à −4, celle du plateau en plein jour.
Contrôle : `L_Studio` est noir, la ConceptCar est au centre du cyclo, et rien ne se trouve à moins de 3 m d'elle.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_studio_cyclo_noir_unreal.jpg"
caption: "Figure 4.44 : L_Studio au départ : la ConceptCar au centre du fond cyclo, sans aucune lumière. La vue est presque noire."
title: "Le studio, avant la lumière"
---
Le fond cyclo est courbe : le sol rejoint le mur sans arête, et l'horizon disparaît.

Son matériau blanc renvoie beaucoup de lumière. Le matériau sombre, migré avec lui, sert au défi du studio sombre.
```

### Recette · Si le fond cyclo manque
Le fond cyclo a été migré au chapitre 1. S'il manque dans `TRL01/Environment/HalfDome`, refaites la migration, ou demandez au formateur de la faire depuis son poste pendant une pause.
- **1.** *File > Open Project* : `TRL01_PhotoStudio`.
- **2.** Dans `Studios/Models/HalfDome`, sélectionnez `SM_HalfDome` et `MI_HalfDomeFloor_Dark`. Clic droit, *Asset Actions > Migrate*. Destination : le dossier `Content` de `TRL01_Imagerie`.
- **3.** *File > Open Project* : `TRL01_Imagerie`. Glissez le dossier `Studios/Models/HalfDome` sur `TRL01/Environment`, puis *Move Here*.
- **4.** Ouvrez `Studios/Models/Textures/Metal` : le matériau blanc du cyclo y a laissé ses deux textures. Glissez-les sur `TRL01/Environment/HalfDome`, puis *Move Here*. Gardez leurs noms : le contenu d'Epic ne se renomme pas.
- **5.** Clic droit sur le dossier `Studios`, *Update Redirector References*. Le dossier est vide : supprimez-le.
Contrôle : `TRL01/Environment/HalfDome` contient `SM_HalfDome`, `MI_HalfDomeFloor_White`, `MI_HalfDomeFloor_Dark` et ses deux textures. C'est la recette du chapitre 1, qui détaille chaque geste.

### La Rect Light
La ***Rect Light*** (*Place Actors > Lights*) est une source rectangulaire, comme une boîte à lumière (*softbox*) de studio photo. Ses réglages principaux :
- *Intensity* et *Intensity Units* : l'unité par défaut est le candela. Passez en *Lumens*, plus parlant : une ampoule domestique fait environ 800 lm, une grande boîte de studio automobile des dizaines de milliers ;
- *Use Temperature*, puis *Temperature*, en kelvins : 5 600 K pour la lumière du jour, 3 200 K pour une lumière chaude ;
- *Source Width* et *Source Height* : la taille de la source, 64 cm par défaut ;
- *Barn Door Angle* et *Barn Door Length* : des volets, qui limitent l'éclairage autour de la source ;
- *Attenuation Radius* : au-delà, la lumière n'éclaire plus. Il doit englober la voiture et le fond : prenez 2 000 cm.

En lumens, une source agrandie éclaire autant, mais son reflet devient moins lumineux : la même lumière se répartit sur une plus grande surface.

![Figure 4.45 : Les Details d'une Rect Light : Intensity et Intensity Units sur Lumens, Use Temperature cochée et Temperature, Source Width, Source Height, Barn Door Angle, Barn Door Length et Attenuation Radius.](assets/images/placeholder_rect_light_details_unreal.jpg)

### Grande ou petite source
C'est le réglage le plus important du studio. Plus la source est grande par rapport à l'objet, et proche de lui, plus l'ombre et le reflet sont doux. Une petite source lointaine donne une ombre dure et un reflet ponctuel. Sur une carrosserie, qui reflète tout comme un miroir courbe, la grande source dessine une large plage de lumière : c'est elle qui fait lire les volumes.

![Figure 4.46 : La même Rect Light, au-dessus de la ConceptCar, avec une source de 50 cm puis de 500 cm. Avec la grande source, l'ombre sous la voiture est douce, et le reflet sur le capot devient une large plage de lumière.](assets/images/placeholder_rect_light_size_comparison_unreal.jpg)

### Viser en pilotant
Orienter une lumière à la main est long. Faites un clic droit sur la lumière, puis *Pilot '…'* : la vue 3D regarde depuis la lumière. Naviguez pour viser, clic droit maintenu, avec `Z` `Q` `S` `D` : la lumière suit. *Stop piloting '…'* rend la vue.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_pilot_actor_menu_unreal.jpg"
caption: "Figure 4.47 : Le menu contextuel d'une Rect Light sélectionnée, avec l'entrée Pilot 'RL_Plafond'."
title: "Pilot"
---
En pilotage, le centre de la vue est la direction de la lumière.

Visez le centre de la voiture, vers 75 cm de haut, puis arrêtez le pilotage.
```

### Les volets
Les volets (*Barn Door*) fonctionnent comme ceux d'un projecteur de cinéma. À 88°, leur valeur par défaut, ils sont grands ouverts. En les refermant (*Barn Door Angle*), on évite d'éclairer le fond ou le sol autour de la voiture. *Barn Door Length* règle leur longueur.

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_rect_light_barn_doors_unreal.jpg"
caption: "Figure 4.48 : Une Rect Light avec ses volets à 88°, puis à 30° : la tache de lumière sur le fond se resserre."
title: "Barn Door Angle"
---
Les volets se voient dans la vue 3D, autour de la source.

Ils servent surtout aux bandes de reflet, pour que leur lumière ne déborde pas sur le fond.
```

### Le studio automobile
Une carrosserie se lit par ses reflets plus que par ses ombres. Le studio automobile aligne donc de grandes sources autour de la voiture :
- **une grande source au-dessus**, plus large et plus longue que la voiture : elle éclaire tout, et dessine un grand reflet doux sur le toit, le capot et le haut des flancs ;
- **deux bandes latérales**, longues et fines, inclinées vers la voiture : chacune trace une longue ligne de lumière sur le flanc qui lui fait face, le long de la ligne de caisse ;
- en défi, **un contre-jour** derrière la voiture, qui détache sa silhouette du fond.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_studio_lights_top_view_unreal.jpg"
caption: "Figure 4.49 : Vue de dessus du studio du corrigé : RL_Plafond au-dessus de la ConceptCar, RL_Bande_Gauche et RL_Bande_Droite de part et d'autre, à 4 m de ses flancs, hors du cercle libre de 3 m."
title: "Trois lumières, vues de dessus"
---
La grande source couvre toute la voiture. Les bandes la longent, de chaque côté.

Chaque bande se reflète sur le flanc qui lui fait face : la bande gauche pour la vue héros, la bande droite pour les vues de l'autre côté.
```

### Recette · La grande source
- **1.** *Place Actors > Lights* : une *Rect Light*. Nommez-la `RL_Plafond`.
- **2.** *Intensity Units* : *Lumens*, puis *Intensity* : 100 000 lm. *Source Width* : 500 cm, *Source Height* : 250 cm. *Use Temperature* cochée, *Temperature* : 5 600 K. *Attenuation Radius* : 2 000 cm.
- **3.** Placez-la au-dessus du centre de la voiture, à 450 cm du sol. Tournez-la vers le bas, *Rotation* Y à −90°, puis Z à −90° : sa longueur suit alors celle de la voiture, dont l'avant regarde +X. Le rectangle se voit dans la vue.
- **4.** Placez une vue de trois-quarts avant et posez-y le signet 1 (`Ctrl + 1`). Essayez deux tailles et deux hauteurs, puis gardez le reflet le plus flatteur sur le capot et le toit.
Contrôle : `RL_Plafond` éclaire toute la voiture, et un grand reflet doux couvre le capot et le toit. Corrigé : `RL_Plafond_Corrige`, dans `L_Studio_Corrige`.

![Figure 4.50 : Le studio, pas à pas : RL_Plafond seule ; avec RL_Bande_Gauche, dont la ligne de lumière court sur le flanc ; avec les deux bandes.](assets/images/placeholder_studio_lighting_steps_unreal.jpg)

### La bande de reflet
Une *Rect Light* longue et fine, posée à côté de la voiture, trace une ligne de lumière sur la peinture. Réglée à la bonne hauteur, elle suit la ligne de caisse, le pli qui court le long des portières : la ligne dessine la forme. C'est le geste de base de la photographie automobile. On le retrouve sur le fuselage d'une maquette d'avion, la caisse d'une rame de train ou la coque d'un électroménager brillant.

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_strip_light_reflection_unreal.jpg"
caption: "Figure 4.51 : La ligne de reflet de RL_Bande_Gauche le long de la ligne de caisse de la ConceptCar, vue depuis le signet 1."
title: "La ligne de reflet"
---
La ligne de reflet dépend du point de vue : réglez la bande depuis votre signet de trois-quarts avant.

Montez la bande, et la ligne descend sur la portière ; baissez-la, et la ligne monte.
```

### Ranger les lumières
Dans l'Outliner, un clic droit, *Create Folder*, crée un dossier : `Eclairage_Studio`. Glissez-y vos lumières. L'œil de l'Outliner masque une lumière dans l'éditeur : pratique pour juger le rôle de chacune.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_outliner_lighting_folder_unreal.jpg"
caption: "Figure 4.52 : L'Outliner : le dossier Eclairage_Studio et ses trois Rect Lights, chacune avec son œil."
title: "Le dossier Eclairage_Studio"
---
L'œil masque une lumière dans l'éditeur seulement.

Pour l'éteindre aussi au rendu, décochez *Visible* dans ses *Details*. Le chapitre 6 s'en souviendra.
```

### Recette · Les bandes
- **1.** Une *Rect Light* nommée `RL_Bande_Gauche` : 40 000 lm, *Source Width* 600 cm, *Source Height* 60 cm, 6 500 K, *Barn Door Angle* 45°, *Attenuation Radius* 2 000 cm.
- **2.** Placez-la à 4 m du flanc gauche, en (0 ; −400 ; 220) cm. *Rotation* : Y à −30°, Z à 90°. Elle regarde la voiture, inclinée de 30° vers le bas, sa longueur parallèle à la voiture.
- **3.** Depuis le signet 1, montez-la ou descendez-la jusqu'à une ligne de reflet nette le long de la ligne de caisse.
- **4.** Dupliquez-la (`Ctrl + D`) en `RL_Bande_Droite`, en (0 ; 400 ; 220) cm, *Rotation* Z à −90°, pour le flanc droit.
- **5.** Rangez les trois lumières dans `Eclairage_Studio`. Fermez leur œil à tour de rôle, puis rallumez-les.
Contrôle : une ligne de lumière nette court le long du flanc gauche, depuis le signet 1. Corrigé : le dossier `Eclairage_Studio_Corrige`, dans `L_Studio_Corrige`.

### Consignes · Équilibrer
À vous :
- équilibrez les intensités ; ajustez la compensation si tout est trop clair ou trop sombre ;
- vérifiez le signet 1 sur la vue héros, par exemple vers (550 ; −600 ; 120) cm : le chapitre 6 y posera sa caméra de studio. Composez-la : la voiture de trois-quarts avant gauche, sur un tiers du cadre, avec de l'espace devant elle ; la caméra basse, vers 120 cm ; la courbe du fond comme ligne directrice ;
- enregistrez.
Contrôle : la vue héros a son éclairage. Corrigé : `L_Studio_Corrige`.

> [!WARNING]
> Une lumière qui n'éclaire rien : elle vise ailleurs, ou son *Attenuation Radius* est trop court. Tout est blanc ou tout est noir : une intensité dix fois trop forte ou trop faible. Méfiez-vous aussi d'un changement d'unité, qui convertit la valeur. *Temperature* grisée : *Use Temperature* n'est pas cochée. Pas de ligne de reflet : la bande est trop haute, trop basse ou tournée vers l'arrière. Un studio grisâtre, sans contraste : l'*HDRI Backdrop* du plateau est resté, avec sa *Sky Light*.

```quiz
question: "Pour adoucir l'ombre et le reflet d'une Rect Light, que modifiez-vous ?"
options:
  - "Son intensité"
  - "Sa taille (Source Width et Source Height), ou sa distance à la voiture"
  - "Sa température"
  - "Exposure Compensation"
correctIndices:
  - 1
explanation: "Plus la source est grande par rapport à l'objet, et proche de lui, plus l'ombre et le reflet sont doux. L'intensité ne change que la quantité de lumière."
```

```quiz
question: "Dans un studio automobile, quel est le rôle d'une bande latérale ?"
options:
  - "Déboucher les ombres sous la voiture"
  - "Éclairer le fond du studio"
  - "Tracer une longue ligne de reflet sur le flanc, qui dessine la ligne de caisse"
  - "Détacher la silhouette du fond"
correctIndices:
  - 2
explanation: "La bande se reflète sur le flanc qui lui fait face. Réglée à la bonne hauteur, sa ligne suit la ligne de caisse et dessine la forme. Le contre-jour, lui, détache la silhouette."
```

```quiz
question: "Votre Rect Light vise bien la ConceptCar, mais celle-ci reste sombre. Que vérifiez-vous ? Plusieurs réponses sont justes."
options:
  - "Attenuation Radius"
  - "Intensity et Intensity Units"
  - "Barn Door Length"
  - "Le nom de la lumière"
correctIndices:
  - 0
  - 1
explanation: "Un Attenuation Radius trop court arrête la lumière avant la voiture. Une intensité trop faible, ou convertie par un changement d'unité, l'assombrit. La longueur des volets ou le nom n'y sont pour rien."
```

## 5. Les profils IES : des halos sur le fond courbe

> [!NOTE]
> Cette section part des réglages d'une lumière (section 4), de l'import par glisser-déposer (chapitre 2) et de *Show Engine Content* (chapitre 1). Elle apporte les profils photométriques IES, posés sur des projecteurs. Sur le fond courbe du studio, vous voyez tout de suite ce que change un profil : c'est le cœur de l'exercice du studio.

### Un profil IES : la signature d'un luminaire
Un vrai projecteur n'éclaire jamais en cône parfait : son réflecteur et sa lentille dessinent des halos, des cercles, des découpes. Les fabricants mesurent cette répartition et la publient dans un petit fichier texte normalisé, le **profil IES** (format IES LM-63).

Posé sur une lumière, le profil lui donne les motifs d'un vrai luminaire. Dans un studio automobile, des projecteurs dessinent des halos sur le fond, derrière la voiture : un rythme, une profondeur, une voiture qui se détache. C'est l'ambiance d'un salon. Ailleurs, les mêmes profils font la liseuse d'une cabine d'avion ou le plafonnier d'une voiture de train.

### Importer des profils
Un fichier `.ies` s'importe par glisser-déposer, comme une texture. Il devient une ***Texture Light Profile***, dont la vignette montre le motif. Rangez les profils dans `TRL01/Lighting/IES/`.

Le fichier ci-dessous contient six profils de la bibliothèque de Pixar RenderMan, placés dans le domaine public. Les bibliothèques en ligne de profils de fabricants n'ont pas toujours de licence claire : on ne les redistribue pas.

```resource
title: "Profils IES"
description: "Six profils photométriques IES, pour des halos d'ambiance, un projecteur étroit pour des phares, un projecteur large, un lavage de mur et un profil complexe. Ils viennent de la bibliothèque de Pixar RenderMan, dans le domaine public. Le fichier LISEZ-MOI donne le nom d'origine de chaque profil."
fileName: "TRL01_ch4_ies.zip (taille à venir)"
downloadUrl: "https://github.com/M-Juguet/VIVFormation_Support_UnrealEngineImagery/releases/download/exercices/TRL01_ch4_ies.zip"
```

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_ies_import_asset_unreal.jpg"
caption: "Figure 4.53 : Le dossier TRL01/Lighting/IES après l'import : six Texture Light Profiles, chacune avec la vignette de son motif."
title: "Les profils importés"
---
La vignette montre le motif du profil, vu de face : un halo net, une tache diffuse, des anneaux.

Le nom suit le modèle `TRL01_ch4_ies_<usage>` : on sait à quoi sert chaque profil.
```

### Les profils du moteur
Six profils sont aussi livrés avec le moteur, dans `Engine/EngineLightProfiles`, visibles avec *Show Engine Content* : `180Degree_IES`, `90Degree_IES`, `Complex_IES`, `Narrow1000_IES`, `NarrowComplex_IES` et `Narrow10000`. Ils se posent de la même façon, sans rien télécharger.

```side-by-side
layout: "textRight"
imagePath: "assets/images/placeholder_engine_light_profiles_unreal.jpg"
caption: "Figure 4.54 : Le dossier EngineLightProfiles du moteur, avec Show Engine Content coché : les six profils livrés."
title: "Les profils du moteur"
---
Ces profils appartiennent à l'installation : utilisez-les, sans les modifier.

`Narrow1000_IES` et `NarrowComplex_IES` donnent des faisceaux serrés, `180Degree_IES` un éclairage large.
```

### Poser un profil sur un projecteur
Le ***Spot Light*** (*Place Actors > Lights*) est un projecteur : un cône de lumière, réglé par *Inner Cone Angle* et *Outer Cone Angle*. Dans ses *Details*, la rubrique *Light Profiles* reçoit le profil :
- *IES Texture* : le profil ;
- *Use IES Intensity* : cochée, l'intensité vient du fichier, mesurée sur le vrai luminaire, et *Intensity* ne compte plus. Décochée, le profil ne donne que la forme du faisceau, et *Intensity* règle sa force ;
- *IES Intensity Scale* : il ajuste l'intensité du fichier.

Dans ce chapitre, laissez *Use IES Intensity* décochée, et réglez *Intensity* en candelas : vous gardez des unités physiques, comme pour les autres lumières du studio. Un *Point Light* ou une *Rect Light* accepte aussi un profil.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_spot_light_ies_details_unreal.jpg"
caption: "Figure 4.55 : La rubrique Light Profiles d'un Spot Light : IES Texture avec un profil choisi, Use IES Intensity et IES Intensity Scale."
title: "La rubrique Light Profiles"
---
Glissez le profil depuis le Content Browser dans *IES Texture*, ou choisissez-le dans la liste.

Le profil dessine le faisceau ; *Intensity*, en candelas, en règle la force.
```

![Figure 4.56 : Le fond du studio éclairé par un Spot Light, sans profil puis avec un profil IES. Sans profil, une tache ronde et régulière ; avec profil, un halo dessiné, avec un cœur net et des anneaux.](assets/images/placeholder_ies_comparison_unreal.jpg)

### Recette · Deux halos sur le fond
- **1.** Téléchargez `TRL01_ch4_ies.zip` dans `C:\TRL01\Exercices\ch4\` et décompressez-le, puis glissez les profils dans `TRL01/Lighting/IES/`.
- **2.** *Place Actors > Lights* : un *Spot Light*, nommé `SL_Fond_G`. Placez-le à environ 150 cm du fond, à 300 cm de haut, à gauche de la voiture vue du signet 1, par exemple vers (400 ; 800 ; 300) cm, tourné vers le bas du fond. Il reste ainsi loin du cercle libre de la voiture.
- **3.** *IES Texture* : un profil d'ambiance. Laissez *Use IES Intensity* décochée, et réglez *Intensity* vers 10 000 cd.
- **4.** Dupliquez-le (`Ctrl + D`) en `SL_Fond_D`, à droite de la voiture.
- **5.** Essayez trois profils, puis gardez celui qui met le mieux en valeur la silhouette. Rangez les deux spots dans `Eclairage_Studio`.
Contrôle : deux halos IES sont visibles sur le fond, de part et d'autre de la voiture, depuis le signet 1. Corrigé : `SL_Fond_G_Corrige` et `SL_Fond_D_Corrige`, dans `L_Studio_Corrige`.

![Figure 4.57 : Trois profils IES sur le fond courbe du studio : un halo serré, une tache large et un motif complexe en anneaux.](assets/images/placeholder_ies_profiles_patterns_unreal.jpg)

### Composer le fond
Deux halos encadrent la voiture. Quatre donnent un rythme : deux près de la voiture, deux plus loin, avec un second profil. Les halos restent sur le fond : ils ne touchent ni la voiture ni ses reflets, réglés par les *Rect Lights*. La voiture reste l'élément le plus lumineux de l'image.

![Figure 4.58 : Le studio vu du signet 1 : la ConceptCar devant un rythme de quatre halos IES sur le fond courbe, sa carrosserie dessinée par la grande source et les bandes.](assets/images/placeholder_studio_ies_composition_unreal.jpg)

### Consignes · Un fond rythmé
À vous :
- ajoutez deux spots, `SL_Fond_G2` et `SL_Fond_D2`, plus loin de l'axe, par exemple vers (±800 ; 700 ; 300) cm, avec un second profil ;
- équilibrez les halos face aux *Rect Lights* : ils mettent en valeur la ConceptCar, sans lui voler la vedette ;
- enregistrez.
Contrôle : la ConceptCar reste l'élément le plus lumineux de l'image. Corrigé : `L_Studio_Corrige`.

> [!WARNING]
> Le profil ne change rien : la lumière est trop loin du fond, ou *Outer Cone Angle* coupe le motif. Un halo invisible, *Use IES Intensity* cochée : l'intensité du fichier est faible face aux *Rect Lights* ; décochez la case et réglez *Intensity*. Un halo qui éclaire la voiture : le spot est trop près d'elle ; rapprochez-le du fond. Les profils du moteur n'apparaissent pas : *Show Engine Content* n'est pas coché.

> [!CAUTION]
> **Défis.** Posez un profil IES sur une *Rect Light*. Ou colorez les halos (*Light Color*), pour l'ambiance d'un salon. Ces défis servent aussi d'exercices complémentaires.

```quiz
question: "Qu'apporte un profil IES à un Spot Light ?"
options:
  - "Une couleur de lumière mesurée"
  - "La répartition réelle de la lumière d'un luminaire mesuré : halos, anneaux, découpes"
  - "Des ombres plus douces"
  - "Une exposition automatique"
correctIndices:
  - 1
explanation: "Le profil IES décrit comment un vrai luminaire répartit sa lumière. Le Spot Light perd son cône parfait et dessine les motifs du projecteur réel."
```

```quiz
question: "Use IES Intensity est cochée. Vous changez Intensity : rien ne bouge. Pourquoi ?"
options:
  - "Le profil est mal importé"
  - "L'intensité vient du fichier IES : on l'ajuste avec IES Intensity Scale, ou l'on décoche la case pour régler Intensity"
  - "Le Spot Light est trop loin"
  - "Il faut changer Exposure Compensation"
correctIndices:
  - 1
explanation: "Avec Use IES Intensity, la lumière prend l'intensité mesurée dans le fichier, et Intensity n'est plus utilisée. Décochée, le profil ne donne plus que la forme, et Intensity règle la force, en candelas."
```

```quiz
question: "Pourquoi viser le fond courbe, et non la voiture, avec les spots IES du studio ?"
options:
  - "Un spot IES ne peut pas éclairer une voiture"
  - "Les halos donnent de la profondeur au fond et détachent la voiture, sans brouiller les reflets réglés par les Rect Lights"
  - "Le fond est obligatoire pour qu'un profil IES fonctionne"
  - "Les spots coûtent moins cher sur un fond"
correctIndices:
  - 1
explanation: "La carrosserie se lit par les reflets des grandes sources. Les halos travaillent le fond : ils rythment l'image et font ressortir la silhouette, sans toucher à ce qui dessine la voiture."
```

## 6. Un émissif de studio, puis votre studio

> [!NOTE]
> Cette section part de `M_Master`, de ses groupes de paramètres et de ses instances (chapitre 3), et du studio des sections 4 et 5. Elle apporte l'émission d'un matériau, avec un bandeau lumineux, puis 25 minutes d'atelier pour finir votre studio.

### Une surface qui produit sa lumière
Un **matériau émissif** produit sa propre lumière : il reste lumineux dans le noir, comme un écran, une diode ou un néon. On le règle par l'entrée ***Emissive Color*** du nœud de sortie du matériau, restée vide jusqu'ici. Sa valeur est une couleur multipliée par une intensité : plus elle est forte, plus la surface brille.

L'intensité s'exprime en cd/m², l'unité de la luminosité d'un écran. Quelques repères : un écran de voiture fait de 500 à 1 000 cd/m², une diode de feu de jour des dizaines de milliers. Dans le studio, à la compensation 0, une surface de 3 000 cd/m² paraît nettement lumineuse.

Le léger halo qui entoure une surface très lumineuse s'appelle le *bloom* : il se règle au chapitre 5.

### L'émission dans le master
Vous ne créez pas de nouveau matériau : vous rouvrez `M_Master`, le master du chapitre 3. Son entrée *Emissive Color* est encore vide. Vous lui ajoutez un septième groupe de paramètres, « 7 Emission », comme vous avez construit les six premiers :
- `Couleur_Emission` : un paramètre de vecteur, la teinte de la lumière, blanc par défaut ;
- `Intensite_Emission` : un paramètre scalaire, la force de l'émission, 0 par défaut.

Leur produit se branche sur *Emissive Color*. Vous modifiez le parent : toutes ses instances en héritent. Avec une intensité nulle par défaut, aucune ne change d'aspect.

![Figure 4.59 : M_Master dans le Material Editor : le groupe 7 Emission, avec Couleur_Emission et Intensite_Emission multipliés, branchés sur Emissive Color.](assets/images/placeholder_master_branche_emissive_unreal.jpg)

> [!NOTE]
> **Substrate.** Votre projet a Substrate actif, mais `M_Master` garde le nœud de sortie classique : la conversion se fait sans rien montrer. L'émission passe par *Emissive Color*, une entrée disponible avec le vernis (*Clear Coat*) de `M_Master`.

### Recette · L'émission dans M_Master
- **1.** Ouvrez `M_Master`, dans `TRL01/Materials/Master/`.
- **2.** `V` + clic : un *Vector Parameter*, nommé `Couleur_Emission`. *Group* : `7 Emission`, *Default Value* : blanc.
- **3.** `S` + clic : un *Scalar Parameter*, nommé `Intensite_Emission`. *Group* : `7 Emission`, *Default Value* : 0.
- **4.** Multipliez-les (*Multiply*), puis branchez le résultat sur *Emissive Color*. *Apply*, *Save*.
Contrôle : la ConceptCar n'a pas changé d'aspect, et toute instance de `M_Master` montre le groupe « 7 Emission ». Corrigé : `M_Master`, dans le paquet de fin de chapitre.

### Un bandeau lumineux
Un émissif de studio n'a pas besoin d'une pièce compliquée. Un *Cube* de *Place Actors*, aplati en une barre de 600 × 10 × 5 cm et posé au sol au pied du fond courbe, derrière la voiture, devient un bandeau lumineux : le néon d'un salon automobile. Il dessine une ligne de lumière sur le sol, et un reflet fin dans le bas de caisse.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_mi_emissif_parameters_unreal.jpg"
caption: "Figure 4.60 : L'instance MI_Emissif_Bandeau ouverte : Teinte en noir, groupe 7 Emission avec Couleur_Emission en blanc froid et Intensite_Emission à 3 000."
title: "L'instance MI_Emissif_Bandeau"
---
Changez *Intensite_Emission* : le bandeau s'éclaire aussitôt, sans recompiler.

Une instance qui ne montre pas le groupe « 7 Emission » n'a pas `M_Master` pour parent.
```

### Recette · Le bandeau
- **1.** Clic droit sur `M_Master`, *Create Material Instance*. Nommez-la `MI_Emissif_Bandeau`, puis rangez-la dans `TRL01/Materials/Instances/`.
- **2.** Ouvrez-la : `Teinte` noire, `Rugosite` vers 0,3. Dans le groupe « 7 Emission », cochez *Couleur_Emission* : un blanc froid. Cochez *Intensite_Emission* : 3 000.
- **3.** *Place Actors > Shapes* : un *Cube*, nommé `Bandeau_Lumineux`, *Scale* 6 × 0,1 × 0,05 : sa longueur suit celle de la voiture. Posez-le au sol au pied du fond courbe, derrière la voiture vue du signet 1, par exemple vers (0 ; 700 ; 2,5) cm.
- **4.** Glissez `MI_Emissif_Bandeau` sur le bandeau, puis rangez-le dans `Eclairage_Studio`.
- **5.** Fermez l'œil des *Rect Lights* : le bandeau brille seul dans le noir. Rouvrez-le, puis réglez l'intensité jusqu'à une ligne nette, sans écraser les halos.
Contrôle : le bandeau brille au pied du fond, à plus de 3 m de la voiture. Corrigé : `Bandeau_Lumineux_Corrige`, dans `L_Studio_Corrige`.

![Figure 4.61 : Le bandeau lumineux au pied du fond courbe, derrière la ConceptCar, et son reflet fin dans le bas de caisse.](assets/images/placeholder_studio_bandeau_emissif_unreal.jpg)

### L'émission et Lumen
Lumen compte une surface émissive dans la lumière renvoyée : le bandeau éclaire un peu le sol autour de lui. Mais ce n'est pas une vraie lumière. Elle ne projette pas d'ombre nette, et une petite surface très intense produit du bruit, un scintillement. La règle : **l'émission pour l'aspect, une vraie lumière pour éclairer.**

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_emissive_light_source_unreal.jpg"
caption: "Figure 4.62 : Les Details de Bandeau_Lumineux, rubrique Lighting dépliée en avancé : la case Emissive Light Source."
title: "Emissive Light Source"
---
En option, cochez *Emissive Light Source* sur un acteur émissif : Lumen traite alors mieux la lumière qu'il renvoie.

La case est dans la rubrique *Lighting* de l'acteur, parmi les réglages avancés.
```

### L'atelier : votre studio
Revue de design demain. La ConceptCar sera présentée en studio, pour le catalogue, et en ville, au bord d'un parc, pour la communication. Vous avez 25 minutes pour finir votre studio : une lumière qui dessine la carrosserie, un fond qui vit.

Le cadre se transpose à chaque secteur : un siège ferroviaire, un drone ou un siège d'avion, une enceinte ou une lampe, en studio puis dans leur lieu d'usage.

### Consignes · Votre studio, par paliers
- **Socle.** `L_Studio` avec le cyclo à l'échelle 1, `PPV_Global` à 0 EV, et dans `Eclairage_Studio` : `RL_Plafond`, les deux bandes, au moins deux halos IES et le bandeau. Rien à moins de 3 m de la voiture. Signet 1 sur la vue héros composée ; signet 2 sur un détail de la face avant, serré, avec une ligne de reflet en diagonale. Le tout enregistré.
- **★** Un contre-jour, `RL_Contre` : une bande verticale derrière la voiture, à plus de 3 m d'elle, qui détache la silhouette du fond. Ou un fond à quatre halos, avec deux profils.
- **★★** Le studio sombre : une copie `L_Studio_Sombre`, le fond cyclo en `MI_HalfDomeFloor_Dark`, migré avec lui, et une lumière qui ne vient que des bandes, d'un contre-jour, des halos et du bandeau.
Les paliers servent aussi d'exercices complémentaires, après la formation. Corrigé : `L_Studio_Corrige`.

![Figure 4.63 : La vue héros du corrigé, en studio : la ConceptCar de trois-quarts avant sur le fond cyclo, un grand reflet doux sur le capot, une ligne de lumière le long du flanc, des halos IES sur le fond et le bandeau lumineux à son pied.](assets/images/placeholder_atelier_studio_corrige_unreal.jpg)

> [!WARNING]
> Une instance qui ne propose pas le groupe « 7 Emission » : elle n'a pas `M_Master` pour parent, ou `M_Master` n'a pas été enregistré. Un bandeau qui ne brille pas : *Intensite_Emission* est à 0. Du scintillement autour du bandeau : l'intensité est trop forte ; baissez-la. Un bandeau ou une lumière à moins de 3 m de la voiture : éloignez-les.

```quiz
question: "Pourquoi ajouter un groupe « 7 Emission » à M_Master plutôt que créer un nouveau matériau émissif ?"
options:
  - "Un nouveau matériau ne peut pas émettre de lumière"
  - "Un seul graphe à maintenir : toutes les instances en héritent, et avec une intensité nulle par défaut, aucune ne change d'aspect"
  - "Lumen n'accepte que des instances"
  - "Les groupes de paramètres accélèrent le calcul"
correctIndices:
  - 1
explanation: "C'est la logique du chapitre 3 : le master porte la recette, et toutes ses instances en héritent. Les instances émissives règlent ensuite la couleur et l'intensité, sans recompiler."
```

```quiz
question: "Le bandeau émissif brille, mais il n'éclaire presque pas la voiture. Pourquoi ?"
options:
  - "Son matériau est cassé"
  - "L'émission donne l'aspect d'une source, mais éclaire peu et sans ombre nette : pour éclairer, on pose une vraie lumière"
  - "Lumen ne calcule pas les émissifs"
  - "Il faut monter Exposure Compensation"
correctIndices:
  - 1
explanation: "Lumen compte l'émission dans la lumière renvoyée, mais faiblement, sans ombre nette, et avec du bruit si la surface est petite et très intense. L'émission sert l'aspect ; les Rect Lights et les spots éclairent."
```

## 7. Mise en situation : les émissifs de la Yaris

> [!NOTE]
> Une mise en situation de 30 minutes, sur des données de production : la Yaris, importée au chapitre 2 et habillée au chapitre 3, dans `L_Yaris`. Elle reprend le groupe « 7 Emission » de la section 6. Si vous la sautez, rien ne vous manquera pour la suite de la semaine. La section finit par la trace de la journée.

### Ce qui s'allume sur la Yaris
La ConceptCar n'a ni phares ni feux. La Yaris, elle, a de vraies optiques. Au chapitre 3, trois emplacements de matériau ont reçu `MI_Neutre_Provisoire`, une instance grise de `M_Master`. Vous les remplacez maintenant :
- **les feux de jour :** l'emplacement `Emissif_Feux_Jour` de l'acteur `Phares`. Il reçoit `MI_Emissif_Feux_Jour`, un blanc froid, à 10 000 cd/m² ;
- **les feux arrière :** l'emplacement `Emissif_Feux_Arriere` de l'acteur `Feux_Arriere`. Il reçoit `MI_Emissif_Feux_Arriere`, un rouge, à 2 000 cd/m² ;
- **l'écran :** l'emplacement `Emissif_Ecran` de l'acteur `Interieur`. Il reçoit `MI_Emissif_Ecran`, un blanc bleuté, à 500 cd/m², une couleur unie.

Les trois instances sont des enfants de `M_Master`, rangés dans `TRL01/Materials/Instances/`. Les glaces des phares et des feux, `Glaces_Phares` et `Glaces_Feux_Arriere`, restent en verre : l'émission les traverse. Le reste de `L_Yaris` ne change pas : le chapitre 5 y copiera ses caméras, et le chapitre 6 y montera la tournette de la Yaris.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_yaris_materials_slots_emissifs_unreal.jpg"
caption: "Figure 4.64 : La rubrique Materials de l'acteur Phares de la Yaris : l'emplacement Emissif_Feux_Jour, avec son nom, reçoit MI_Emissif_Feux_Jour."
title: "Les emplacements nommés"
---
Chaque emplacement porte le nom fixé au chapitre 2 : vous trouvez le bon sans chercher, parmi les nombreux emplacements de la voiture.

Affectez l'instance comme au chapitre 3.
```

### Recette · Allumer la Yaris
- **1.** Ouvrez `L_Yaris`.
- **2.** Clic droit sur `M_Master`, *Create Material Instance* : `MI_Emissif_Feux_Jour`, rangée dans `TRL01/Materials/Instances/`. `Teinte` noire, `Rugosite` vers 0,3, *Couleur_Emission* blanc froid, *Intensite_Emission* 10 000.
- **3.** Faites de même pour `MI_Emissif_Feux_Arriere` (rouge, 2 000) et `MI_Emissif_Ecran` (blanc bleuté, 500).
- **4.** Sélectionnez `Phares`. Rubrique *Materials* : l'emplacement `Emissif_Feux_Jour` reçoit `MI_Emissif_Feux_Jour`, à la place de `MI_Neutre_Provisoire`. Faites de même pour `Emissif_Feux_Arriere` de `Feux_Arriere`, et `Emissif_Ecran` d'`Interieur`.
- **5.** Enregistrez `L_Yaris`.
Contrôle : les feux de jour, les feux arrière et l'écran brillent derrière leurs glaces. Corrigé : les trois instances, dans le paquet public de fin de chapitre ; `L_Yaris`, dans le paquet protégé.

![Figure 4.65 : La Yaris sur le plateau, ses émissifs allumés : les feux de jour blancs, les feux arrière rouges, et l'écran à travers le pare-brise.](assets/images/placeholder_yaris_emissifs_unreal.jpg)

### Défi · Les faisceaux des phares, à l'heure bleue
L'émission donne l'aspect d'un feu allumé, mais elle n'éclaire pas la route : pour cela, il faut une vraie lumière dans chaque phare. Faites-le dans une copie, pour laisser `L_Yaris` intact.
- **1.** Dans `L_Yaris`, *File > Save Current Level As* : `L_Yaris_Soir`.
- **2.** L'heure bleue : baissez fortement l'*Intensity* de l'*HDRI Backdrop*, puis réglez la compensation de `PPV_Global` vers +3 EV.
- **3.** Un *Spot Light*, `SL_Phare_G` : profil `phare_etroit`, *Use IES Intensity* décochée, *Intensity* vers 20 000 cd, *Outer Cone Angle* 30°. Dans l'Outliner, glissez-le sur l'acteur `Phares` : il lui est attaché, et suivra la voiture quand elle tournera ou roulera, au chapitre 6.
- **4.** Sa *Location* se lit maintenant dans le repère de la voiture, quelle que soit son orientation sur le plateau. Réglez-la vers (190 ; −60 ; 70) cm, dans le phare gauche, et sa *Rotation* Y à −3° : le faisceau s'incline vers le sol.
- **5.** Dupliquez-le en `SL_Phare_D`, de l'autre côté, vers (190 ; 60 ; 70) cm.
Contrôle : les deux faisceaux dessinent leur tache sur le sol du plateau, et ils suivent la voiture quand vous la faites tourner, puis annulez (`Ctrl + Z`). Corrigé : `L_Yaris_Soir_Corrige`, dans le paquet protégé.

![Figure 4.66 : Défi, L_Yaris_Soir : à l'heure bleue, les feux de jour brillent, et les faisceaux IES des phares dessinent leur tache sur le sol du plateau.](assets/images/placeholder_yaris_phares_ies_unreal.jpg)

> [!WARNING]
> `L_Yaris` absent : le travail des chapitres 2 et 3 manque. Le paquet de secours Yaris le rétablit, copié après le paquet principal ; sinon, passez cette mise en situation, sans manque pour la suite. Un émissif qui ne brille pas : l'instance est sur le mauvais emplacement, ou son intensité est à 0. Un spot qui reste en place quand la voiture tourne : il n'est pas attaché. L'heure bleue réglée dans `L_Yaris` par erreur : rendez-lui l'éclairage du plateau, et refaites le défi dans la copie.

```quiz
question: "À l'heure bleue, les feux de jour de la Yaris brillent, mais le sol devant elle reste sombre. Que faites-vous ?"
options:
  - "Je multiplie l'intensité de l'émission par cent"
  - "J'ajoute un Spot Light dans chaque phare, avec un profil IES, attaché à l'acteur Phares"
  - "Je baisse Exposure Compensation"
  - "Je supprime l'HDRI Backdrop"
correctIndices:
  - 1
explanation: "L'émission donne l'aspect d'un feu allumé, mais éclaire peu et sans ombre nette. Une vraie lumière éclaire le sol ; attachée aux phares, elle suit la voiture."
```

### Recette · Garder une image de chaque scène
Cinq minutes, pas plus. Pour `L_Studio`, puis pour `L_Exterieur` :
- **1.** Ouvrez le niveau. Dans `PPV_Global`, vérifiez que les qualités de Lumen ont leurs valeurs d'origine, celles des images fixes : `PPV_Global`, qualité rendue. Puis rappelez le signet 1 avec `1`.
- **2.** Passez en vue de jeu avec `G` : les icônes de l'éditeur disparaissent.
- **3.** Ouvrez le menu de la caméra de la vue (*Perspective*), puis *High Resolution Screenshot...*. Ne changez aucun réglage, puis *Capture*.
- **4.** *Open Screenshot Folder* : l'image est dans `Saved/Screenshots/WindowsEditor/`, dans le dossier de votre projet.
Contrôle : deux images, la vue héros du studio et la vue de situation, sans icône de l'éditeur ; dans chaque niveau, `PPV_Global` : qualité rendue. Les réglages de cette fenêtre, et la vraie sortie des images, sont le sujet du chapitre 6.

```side-by-side
layout: "textLeft"
imagePath: "assets/images/placeholder_high_resolution_screenshot_unreal.jpg"
caption: "Figure 4.67 : La fenêtre High Resolution Screenshot, avec ses réglages par défaut, et le bouton Capture."
title: "High Resolution Screenshot"
---
La capture reprend la vue 3D telle quelle : passez d'abord en vue de jeu.

Laissez tous les réglages par défaut : le chapitre 6 les explique.
```

```resource
title: "Les niveaux corrigés du chapitre"
description: "Le dossier TRL01 à la fin du jour 4, sans la Yaris : L_Plateau, L_Studio et L_Exterieur, leurs copies corrigées, M_Master avec son groupe d'émission, les instances émissives, les profils IES et le décor de repli. Le décor y est monté avec des assets libres (CC0) et les arbres d'exemple du plugin PCG. La ConceptCar et le fond cyclo n'y sont pas : ils viennent de TRL01_PhotoStudio. Ce paquet sert aussi de secours au chapitre 5."
fileName: "TRL01_ch5_secours.zip (taille à venir)"
downloadUrl: "https://github.com/M-Juguet/VIVFormation_Support_UnrealEngineImagery/releases/download/exercices/TRL01_ch5_secours.zip"
```

```resource
title: "La Yaris à la fin du chapitre"
description: "Le dossier TRL01/Yaris et les niveaux L_Yaris, ses émissifs allumés, et L_Yaris_Soir_Corrige, le défi des phares. À copier après le paquet précédent, dont il utilise les matériaux. Archive protégée : le formateur vous donne le mot de passe en séance. Ouvrez-la avec 7-Zip."
fileName: "TRL01_ch5_secours_yaris.7z (taille à venir)"
downloadUrl: "https://drive.google.com/drive/folders/TRL01_YARIS_A_DEFINIR"
```

> [!WARNING]
> Une image avec les icônes des lumières : la vue de jeu n'était pas active ; appuyez sur `G`, puis refaites la capture. Une vue qui rame : baissez la qualité de `PPV_Global` pour travailler, puis rendez ses valeurs d'origine avant la trace et avant de fermer. Sinon, les images des chapitres 5 et 6 seraient calculées en basse qualité, sans que vous le voyiez. Perdu en cours de route ? Ouvrez le niveau corrigé de la section, enregistrez-le sous le nom de votre niveau de travail (*Save Current Level As*), puis reprenez de là.

```quiz
question: "Avant de fermer, que vérifiez-vous pour que le chapitre 5 parte de vos niveaux ? Plusieurs réponses sont justes."
options:
  - "Les niveaux sont enregistrés (Save All)"
  - "Chaque niveau a son Post Process Volume, avec une exposition fixe"
  - "Les signets des vues voulues sont posés"
  - "Une caméra cinéma est placée pour chaque vue"
correctIndices:
  - 0
  - 1
  - 2
explanation: "Le chapitre 5 posera les caméras cinéma sur le plateau, et celles de situation sur vos signets 1 et 2 du parc ; le chapitre 6 posera sa caméra de studio sur votre signet héros du studio. Les caméras prendront les réglages physiques de leur niveau. Les caméras ne font pas partie de ce chapitre."
```

### Tour des écrans et clôture
À tour de rôle, chacun ouvre ses deux images, ou affiche ses deux vues en vue de jeu, avec la qualité à 2. Une phrase par personne : un choix de lumière, et pourquoi. Seul en formation, vous présentez vos deux images au formateur, qui ouvre le corrigé à côté pour comparer.

Pour finir, enregistrez tout (*File > Save All*). Demain matin, le chapitre 5 pose les caméras cinéma sur le plateau et au bord du parc, règle l'exposition physique et étalonne l'image.

### Pour ceux qui avancent vite
Les défis suivants apportent une notion nouvelle. Ils servent aussi d'exercices complémentaires :
- **ce que Lumen voit mal :** le mode *Lumen > Surface Cache* (section 1) ;
- **une zone peuplée sans graphe :** le mode d'édition PCG, outil *Area Tool*, expérimental (section 3) ;
- **des flaques et des fissures :** les décals Megascans sur la chaussée (section 3) ;
- **le contre-jour et le studio sombre :** `RL_Contre`, puis le fond cyclo en matériau sombre (section 6) ;
- **un profil IES sur une Rect Light,** ou des halos colorés (section 5) ;
- **les faisceaux des phares de la Yaris,** à l'heure bleue (section 7).
