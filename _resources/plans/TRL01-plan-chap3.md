# Chapitre 3 · Surfaçage PBR et création de matériaux : plan

TRL01 · Initiation à Unreal Engine pour l'imagerie · Unreal Engine 5.8, interface en anglais
Jour 3, journée complète · En présentiel, de 1 à 8 apprenants · Plan v3.1 du 3 décembre 2026, projet de base remasterisé

## En bref

- **Objectif du chapitre :** habiller la ConceptCar du plateau avec ses propres matériaux, puis appliquer la même bibliothèque à la Yaris, en mise en situation.
  - Un master material paramétrique, `M_Master`, décliné en une Material Instance par emplacement de la ConceptCar : `CarPaint`, `Plastic_Black_FullGloss` (les vitrages), `Plastic_Black_Matte` (les plastiques noirs mats), `Metal`, `TireRubber`. Les instances se posent sur l'acteur `ConceptCar` (Details > *Materials*). Les assets d'Epic ne sont jamais modifiés ; ses matériaux d'origine servent de référence de comparaison.
  - Des finitions en projection triplanaire, sans dépliage : un caoutchouc grainé sur `TireRubber`, un plastique grainé sur `Plastic_Black_Matte`, un aluminium brossé sur `Metal`.
  - Un décal (la signature du flanc) et de l'usure : le bas de caisse sali, la poussière de frein sur les jantes.
  - Les matériaux complexes : la peinture multicouche, vitrine du chapitre ; le métal brossé, de près ; le verre, fumé sur la ConceptCar, clair et teinté sur un témoin.
  - Un aperçu de Substrate, en 20 minutes (validé), sur la ConceptCar.
  - **En mise en situation, 1 h 30 :** la bibliothèque appliquée à la Yaris complète, une instance par emplacement du contrat (décision 14), dont la jante d'origine usinée ; les plaques numérotées par décal ; le pneu en projection UV, en 30 minutes au plus.
- **À la fin de la journée, l'apprenant sait :**
  - lire un matériau PBR par ses canaux (*Base Color*, *Metallic*, *Roughness*, *Normal*) et choisir des valeurs plausibles ;
  - construire un master material dans le Material Editor, en exposer les réglages en paramètres et le décliner en Material Instances ;
  - poser un matériau sur un emplacement d'un acteur, sans toucher à l'asset ;
  - importer des textures PBR et les régler (*sRGB*, *Compression Settings*) ;
  - poser une texture en projection triplanaire, dans le repère de la pièce, et dire ce que fait une fonction triplanaire ;
  - poser un décal et doser un masque d'usure ;
  - régler un vernis (*Clear Coat*) et un verre translucide, et dire pourquoi la ConceptCar garde une vitre opaque ;
  - situer Substrate : ce qu'il change, et où il se branche ;
  - en mise en situation : habiller un modèle de production complet, et utiliser les UV préparés en amont pour la seule pièce qui en a besoin.
- **Format :** 6 h 30 de contenu, deux pauses de 15 minutes, déjeuner non compté. La journée va de 0:00 à 7:00, soit de 9 h 00 à 17 h 00 ; le déjeuner tombe à 3:30.
- **Principe :** une démonstration de 10 minutes au plus, un geste guidé, puis une pratique autonome sur la ConceptCar. Jamais plus de 15 minutes sans toucher la souris.
- **Le fil conducteur de la journée :** un seul master material, `M_Master`, qui grandit section après section. On le crée avec trois constantes, puis on lui ajoute les paramètres, les textures triplanaires, l'usure et le vernis. Chaque ajout se propage d'un coup à toutes les instances déjà posées. La ConceptCar en profite à vue d'œil : peinture unie le matin, salie en bas de caisse après le déjeuner, vernie et métallisée l'après-midi.
- **La projection triplanaire d'abord.** Elle habille toute la ConceptCar, dont on ne connaît pas la qualité des UV : on ne compte pas sur eux. Les fonctions de projection sont fournies (décision 8, validée) ; une lecture guidée de 10 minutes montre leurs zones utiles, sans recâblage. La projection UV n'arrive qu'en mise en situation, sur le pneu de la Yaris, en 30 minutes, sans théorie du dépliage.
- **Substrate :** le projet de base l'active (décision 5). En 5.8, un nouveau matériau garde le nœud de sortie classique, et la conversion en Substrate se fait à la compilation, sans rien montrer (voir « Points techniques vérifiés »). Tout le chapitre travaille avec les entrées classiques ; Substrate n'apparaît qu'en fin d'après-midi.
- **Les deux fils (décision 2) :**
  - **le fil principal,** sections 1 à 5 : la ConceptCar, dans `L_Plateau`. Elle repart habillée ; la bibliothèque est dans `/Game/TRL01/Materials/` ;
  - **la mise en situation,** section 6, de 5:25 à 6:55 : la Yaris, dans `L_Yaris`. Elle est minutée, annoncée comme un travail de production, et jamais un prérequis du fil principal (règle 11). Ses trois emplacements émissifs gardent `MI_Neutre_Provisoire` jusqu'au chapitre 4.
- **Pour juger les matériaux (décision 17) :** `L_Plateau` tel que livré par le projet de base remasterisé, sous son ciel de jour (l'*HDRI Backdrop* avec `ostrich_road_4k`, à valider) et en exposition de plein jour (`PPV_Global`, compensation vers −4), présentés sans cours d'éclairage. On juge en tournant autour de la voiture ; on ne touche pas à la lumière.
- **`L_Plateau` reste propre.** Les objets d'essai du jour (la grille PBR, le cube d'essai, le témoin de verre) sont supprimés avant la fin de leur séquence. Le niveau garde la ConceptCar habillée et son décal, rien d'autre : les chapitres 4 à 6 s'en servent tel quel.
- **Pas de Fab au chapitre 3 (décision 18) :** les textures viennent de notre paquet, en CC0. Une phrase annonce Fab pour le chapitre 4.

## La progression

### Ce que le chapitre reprend des chapitres précédents

| Déjà vu | Où | Ce que le chapitre 3 en fait |
|---|---|---|
| L'interface : vue 3D, Outliner et sa recherche, Details, Content Browser, *Place Actors* | Chapitre 1 | Le Material Editor s'ouvre depuis le Content Browser ; les matériaux se posent par Details |
| `L_Plateau` et la ConceptCar, à sa place sur le plateau | Projet de base, chapitre 1 | Le lieu de toute la journée ; l'acteur à habiller |
| La navigation en `Z` `Q` `S` `D`, réaffectée en AZERTY | Chapitre 1 | Le tour de la voiture à chaque point de contrôle |
| L'arborescence `TRL01/`, la nomenclature (`M_`, `MI_`, `MF_`, `T_`, `BP_`) | Chapitre 1 | Appliquées à chaque asset créé : `Materials/Master/`, `Instances/`, `Functions/`, `Textures/`, `Decals/` |
| Le contenu d'Epic garde ses noms, on n'y touche pas | Chapitre 1 (décision 25) | Les matériaux d'Epic restent des références ; les nôtres se posent sur l'acteur, jamais dans l'asset |
| Renommer, déplacer, *Update Redirector References*, *Save All* | Chapitre 1 | Ranger les instances ; *Save All* à chaque point de contrôle |
| Les formes de *Place Actors* (cube, sphère) | Chapitre 1 | Le cube d'essai de la projection triplanaire, le témoin de verre |
| La manipulation, l'aimantation, la hiérarchie par glisser-déposer dans l'Outliner | Chapitres 1 et 2 | Orienter un décal et le rattacher à la ConceptCar |
| Les pièces transparentes de la Yaris, à part et sans Nanite | Chapitre 2 | En mise en situation : où vont les verres translucides |
| La pièce CTC-02 du NIST, dans `TRL01/Echantillons/` | Chapitre 2 | La démonstration des UV inutilisables d'une pièce CAO |
| `L_Yaris`, la Yaris en acteurs nommés, ses emplacements aux noms imposés, ses roues | Chapitre 2 (décision 14) | La mise en situation : l'objet à habiller, emplacement par emplacement |
| Les UV de `SM_Pneu`, préparés par le script Blender | Chapitre 2 | Le pneu en projection UV |

### Une notion nouvelle à la fois

Chaque ligne passe de la démonstration à la pratique guidée, puis à la pratique autonome, avant la suivante.

| Séquence | La notion nouvelle | Elle s'appuie sur |
|---|---|---|
| Ouverture | Aucune : les outils du jour | Copier un paquet, ouvrir un niveau |
| Les canaux PBR | *Base Color*, *Metallic*, *Roughness*, *Normal* : ce qu'ils décrivent et leurs valeurs | Les matériaux d'Epic de la ConceptCar, la grille PBR |
| Un premier matériau | Le Material Editor : le nœud de sortie, le nœud constant, *Apply* ; poser un matériau sur un emplacement de l'acteur | Le Content Browser, la nomenclature, Details |
| Des paramètres | Le paramètre : nom, groupe, valeur par défaut | Les constantes du matériau |
| Les Material Instances | L'instance, le parent ; la flèche de retour au matériau d'origine | Les paramètres, Details |
| Importer des textures PBR | La texture : *sRGB*, *Compression Settings*, normales DirectX | L'import par glisser-déposer (chapitre 2) |
| La projection triplanaire | *WorldAlignedTexture* : trois projections fondues, une taille en centimètres | La texture, le nœud |
| Lecture guidée | Ce que fait une fonction triplanaire, zone par zone | La projection triplanaire |
| Le master triplanaire | La projection dans le repère de la pièce ; la texture comme paramètre du master | La fonction fournie, les paramètres |
| Les finitions de la ConceptCar | Aucune : pratique ; la teinte qui multiplie une texture | Les instances, les textures |
| Le décal | Le domaine *Deferred Decal* et le *Decal Actor* | Le matériau, la manipulation, la hiérarchie |
| Les masques d'usure | Le masque et le mélange *Lerp* | Le master, la projection triplanaire |
| La peinture multicouche | Le *Shading Model* *Clear Coat* | Le master, les instances |
| Le métal brossé | L'anisotropie, en option | Les finitions triplanaires |
| Le verre | Le *Blend Mode* *Translucent* et son *Lighting Mode* | Le master, les paramètres |
| Aperçu de Substrate | *Front Material*, *Substrate Slab*, *Substrate Vertical Layer* | Le vernis de la section 4 |
| Mise en situation : la bibliothèque | Aucune : réinvestissement sur un modèle complet | Sections 1 à 4 |
| Mise en situation : plaques et jante | Aucune : un décal et une projection centrée sur l'origine de la pièce | Le décal, la projection locale |
| Mise en situation : le pneu en UV | Les UV d'une pièce et le *Texture Sample* ; la texture ORM | La texture, le nœud |

## Minutage

| Horaire | Durée | Séquence | Section | Modalité |
|---|---|---|---|---|
| 0:00 | 15 min | Ouverture : où l'on en est, les deux fils du jour, les outils | | Collectif 5 min + sur poste 10 min |
| 0:15 | 15 min | Les canaux PBR | 1 | Démo 8 min + guidée 7 min |
| 0:30 | 20 min | Un premier matériau : le Material Editor | 1 | Démo 8 min + guidée 12 min |
| 0:50 | 15 min | Des paramètres | 1 | Démo 5 min + guidée 10 min |
| 1:05 | 25 min | Les Material Instances, sur les cinq emplacements | 1 | Démo 7 min + guidée 6 min + autonomie 11 min + quiz 1 min |
| 1:30 | 15 min | Pause | | |
| 1:45 | 15 min | Importer des textures PBR | 2 | Démo 6 min + guidée 9 min |
| 2:00 | 15 min | La projection triplanaire : *WorldAlignedTexture* | 2 | Démo 6 min + guidée 9 min |
| 2:15 | 10 min | Lecture guidée des fonctions triplanaires | 2 | Démo 5 min + lecture guidée 5 min |
| 2:25 | 20 min | Le master triplanaire | 2 | Démo 5 min + guidée 15 min |
| 2:45 | 15 min | Les finitions triplanaires de la ConceptCar | 2 | Démo 3 min + autonomie 11 min + quiz 1 min |
| 3:00 | 30 min | Les décals : la signature de la ConceptCar | 3 | Démo 9 min + guidée 15 min + autonomie 6 min |
| 3:30 | | Déjeuner, non compté (de 12 h 30 à 13 h 30) | | |
| 3:30 | 25 min | Les masques d'usure | 3 | Démo 8 min + guidée 12 min + autonomie 4 min + quiz 1 min |
| 3:55 | 20 min | La peinture multicouche : *Clear Coat* | 4 | Démo 7 min + guidée 9 min + autonomie 4 min |
| 4:15 | 10 min | Le métal brossé, de près | 4 | Démo 4 min + guidée 6 min |
| 4:25 | 25 min | Le verre : verre clair et teinté, vitre fumée | 4 | Démo 10 min + guidée 14 min + quiz 1 min |
| 4:50 | 15 min | Pause | | |
| 5:05 | 20 min | Aperçu de Substrate, sur la ConceptCar | 5 | Démo 10 min + guidée 8 min + quiz 2 min |
| 5:25 | 40 min | Mise en situation · La bibliothèque sur la Yaris | 6 | Lancement 2 min + démo 5 min + autonomie 33 min |
| 6:05 | 15 min | Mise en situation · Les plaques et la jante usinée | 6 | Démo 5 min + guidée 10 min |
| 6:20 | 30 min | Mise en situation · Le pneu en UV | 6 | Démo 8 min + guidée 17 min + autonomie 4 min + quiz 1 min |
| 6:50 | 5 min | Mise en situation · La revue | 6 | Collectif |
| 6:55 | 5 min | Tour des postes, bilan et passerelle | | Collectif |
| 7:00 | | Fin | | |

**Répartition :**
- Contenu : 390 minutes.
  - Ouverture et bilan : 20 min.
  - Section 1 : 75 min.
  - Section 2 : 75 min, dont 10 de lecture guidée.
  - Section 3 : 55 min, de part et d'autre du déjeuner.
  - Section 4 : 55 min.
  - Section 5 : 20 min.
  - Section 6, la mise en situation : **90 minutes, de 5:25 à 6:55**, dont 30 pour le pneu en UV.
- Pauses : 2 × 15 minutes. Total : 420 minutes, de 0:00 à 7:00.
- Pratique autonome : environ 69 minutes. Section 1 : 11 min ; section 2 : 11 min ; section 3 : 10 min ; section 4 : 4 min ; section 6 : 37 min.
- Ce que la version 3 a libéré : le studio d'observation et son installation (15 min), la grille dans un niveau à part, les finitions triplanaires de la Yaris dans le fil principal. Ce temps va à la mise en situation.

## Avant la journée

### Les postes des apprenants

- [ ] Le projet `TRL01_Imagerie` est dans l'état de fin du chapitre 2 : `L_Plateau` s'ouvre, avec la ConceptCar à sa place, dans ses matériaux d'Epic ; `L_Yaris` contient la Yaris rangée dans `/Game/TRL01/Yaris/`.
- [ ] Les paquets de secours sont prêts à télécharger, sans être téléchargés : `TRL01_ch3_secours.zip` (public, le fil principal) et `TRL01_ch3_secours_yaris.7z` (protégé, la Yaris), tous deux produits avec le chapitre 2.
- [ ] Le dossier `C:\TRL01\Exercices\ch3\` existe (consigne de préparation). Les deux archives du jour, `TRL01_ch3_outils.zip` et `TRL01_ch3_textures.zip` (fiches A et B), s'y téléchargent en séance, à l'ouverture : rien n'est téléchargé avant le jour 1.
- [ ] Sur des postes de l'organisme, le formateur fait cette préparation lui-même ; sinon, la consigne `_resources/TRL01-preparation-poste.md` (chapitre 1) la décrit.

### Votre poste de démonstration

- Le projet du formateur dans l'état de fin du chapitre 2, et une copie du projet avec les paquets de fin du chapitre 3 (`TRL01_ch4_secours.zip`, puis `TRL01_ch4_secours_yaris.7z`). Ses niveaux `L_Habillage_Corrige` et `L_Yaris_Habillage_Corrige` montrent le but du jour à l'ouverture et servent de corrigés à chaque point de contrôle.
- Dans un navigateur : la page de licence de Poly Haven et la page d'un lot de textures, pour la démo de 1:45. Pas de téléchargement en séance.
- `L_Echantillons` (chapitre 2) contient la pièce CTC-02 : elle sert à la démonstration de 2:00.

### Le matériel de la salle

- Les post-it vert et rose des points de contrôle.
- Le paperboard des raccourcis du Material Editor :
  - les chiffres `1` et `3` de la rangée du haut, sans Maj, maintenus + clic : *Constant* et *Constant3Vector*. En AZERTY, ce sont les touches `&` et `"` ;
  - `S`, `V`, `T`, `L`, `M`, `O` maintenus + clic : *Scalar Parameter*, *Vector Parameter*, *Texture Sample*, *Lerp*, *Multiply*, *OneMinus* ;
  - clic droit dans le graphe : la recherche de nœuds ; `Alt + clic` sur un lien : le couper.
- Le minuteur.

## Ouverture · 0:00 (15 min)

**Où l'on en est (5 min, collectif) :**
- Le parcours de la semaine : le plateau et la ConceptCar portent toutes les notions ; la Yaris sert au travail sur de véritables données, en mise en situation.
- Projetez `L_Habillage_Corrige` : la ConceptCar en rouge cerise vernie, ses jantes en aluminium brossé, ses pneus grainés, sa signature sur le flanc, un peu de poussière en bas de caisse. Faites le tour de la voiture : les reflets du ciel glissent sur la peinture. « Ce soir, votre ConceptCar ressemble à celle-ci. » Puis, dix secondes, `L_Yaris_Habillage_Corrige` : « En fin de journée, la même bibliothèque habille la Yaris complète, en 1 h 30. »
- Le principe de la journée : un seul master material, qui grandit de section en section, et une instance par emplacement de matériau. Les matériaux d'Epic restent en place dans le projet, intacts : ce sont nos références de comparaison.
- Une phrase sur Substrate : « Le projet utilise Substrate, le nouveau moteur de matériaux d'Unreal Engine. Vous travaillerez avec les réglages classiques ; nous verrons en fin d'après-midi ce que Substrate change. »
- **En solo :** le même tour, face à l'écran du formateur ou à la figure 3.1.

**Les outils du jour (10 min, sur poste) :**
1. Télécharger les deux archives du jour, depuis l'application, dans `C:\TRL01\Exercices\ch3\`. Puis, éditeur fermé, décompresser `TRL01_ch3_outils.zip` et copier son dossier `TRL01` dans `Content/` du projet, en fusionnant avec le dossier existant. Le paquet n'ajoute que des fichiers nouveaux (fiche A). Décompresser `TRL01_ch3_textures.zip` dans `C:\TRL01\Exercices\ch3\textures\`.
2. Ouvrir `TRL01_Imagerie`, puis `L_Plateau`.
3. Sélectionner `ConceptCar`, et regarder dans Details la rubrique *Materials* : cinq éléments, `CarPaint`, `Plastic_Black_FullGloss`, `Plastic_Black_Matte`, `Metal`, `TireRubber`, avec les matériaux d'Epic.
4. Dans la vue 3D, menu du mode d'affichage (*Lit*) > *Exposure* : vérifier que *Game Settings* est coché. C'est une simple vérification, sans explication ; le chapitre 4 l'explique.

**Point de contrôle :** un post-it vert sur chaque écran. `L_Plateau` est ouvert, la ConceptCar est à sa place, et `Materials/Functions/` apparaît dans le Content Browser.

**Points d'observation :**
- Le projet était ouvert pendant la copie : fermez-le, recopiez, rouvrez. Un dossier `TRL01 (2)` : la copie n'a pas fusionné ; supprimez la copie et refaites-la.
- La ConceptCar manque : le dossier `ConceptCar` n'a pas été copié avant le jour 1. Éditeur fermé, copiez `TRL01_PhotoStudio\Content\ConceptCar\` dans `TRL01_Imagerie\Content\` (consigne de préparation), puis rouvrez.
- Un apprenant dont le projet est abîmé télécharge `TRL01_ch3_secours.zip`, copie son dossier `TRL01` dans `Content/`, éditeur fermé, puis les outils du jour (recette « Repartir du paquet de secours » du texte).
- Un apprenant sans Yaris n'en a pas besoin avant 5:25. Il prépare `TRL01_ch3_secours_yaris.7z` à la pause de 4:50 (section 6).

## Section 1 · Canaux PBR, master material et Material Instances

Ancre `ch3_sec1_title` · 75 minutes, de 0:15 à 1:30 · Niveau `L_Plateau`

**Prérequis déjà vus :** le Content Browser, les dossiers et la nomenclature (chapitre 1) ; Details, l'Outliner (chapitre 1) ; la ConceptCar, sur le plateau (chapitre 1).

**Ce que la section apporte :**
- les canaux PBR : ce qu'ils décrivent, leurs valeurs ;
- le Material Editor, le nœud de sortie et ses entrées classiques ;
- le nœud constant, puis le paramètre ;
- l'instance, et la pose d'un matériau sur un emplacement de l'acteur ;
- la règle du jour : les matériaux d'Epic ne se modifient pas, ils se comparent.

L'entrée *Front Material* du nœud de sortie est montrée une fois et laissée de côté jusqu'à la section 5.

### Notions prévues dans l'application

| Sous-titre prévu | Contenu | Figures |
|---|---|---|
| Où l'on en est | Le plateau et la ConceptCar ; ce que l'on construit ; la mise en situation de fin de journée ; les prérequis (encart NOTE) | 3.1 |
| La ConceptCar et ses cinq emplacements | `CarPaint`, `Plastic_Black_FullGloss` (les vitrages), `Plastic_Black_Matte` (les plastiques noirs mats), `Metal`, `TireRubber` ; les matériaux d'Epic (`MI_CarPaint` ; `M_Glass` sur les vitrages ; `M_TireRubber` sur les plastiques mats et les pneus ; `M_Metal`), intacts, servent de référence | 3.2 |
| Une instance d'Epic | `MI_CarPaint`, instance de `M_CarPaint` : *PaintColor*, *FlakeIntensity*, *FlakeTiling*. Epic travaille comme vous allez le faire ; on lit, on ne modifie pas | 3.3 |
| Le PBR en une phrase | Le matériau décrit la surface, la lumière fait le reste : un même matériau reste juste sous toutes les lumières | |
| Les canaux | *Base Color* (l'albédo, jamais noir ni blanc purs), *Metallic* (0 ou 1), *Roughness* (du miroir au mat), *Normal* (le relief fin), *Specular* (laissé à 0,5), *Ambient Occlusion* | 3.4 |
| Des valeurs de départ | Tableau indicatif (ci-dessous) | |
| Option : voir un canal | *View Mode > Buffer Visualization* dans la vue 3D (à vérifier avec Substrate) | 3.5 |
| Créer un matériau | Content Browser, clic droit > *Material* ; `M_Master` dans `Materials/Master/` | 3.6 |
| Le Material Editor | Le graphe, le nœud de sortie, la vue d'aperçu, Details, la *Palette* ; *Apply* et *Save* ; la compilation des shaders | 3.7, 3.8 |
| Le nœud de sortie | Les entrées classiques actives selon le *Shading Model* ; *Front Material* sert à Substrate (section 5) | 3.8 |
| Ajouter un nœud et le relier | Une touche maintenue + clic (les chiffres de la rangée du haut, sans Maj, en AZERTY) ; glisser d'une sortie vers une entrée ; `Alt + clic` pour couper un lien | 3.9 |
| Compiler : Apply | Chaque *Apply* recompile le matériau : quelques secondes à quelques minutes | 3.10 |
| Des paramètres | Clic droit > *Convert to Parameter* ; nom, *Group*, *Slider Min* et *Slider Max* ; les raccourcis `S` et `V` | 3.11, 3.12 |
| Les Material Instances | Clic droit > *Create Material Instance* ; cases à cocher ; modifications immédiates, sans recompilation ; dupliquer une instance pour en faire une autre | 3.13, 3.14 |
| Poser un matériau sur un emplacement | Details de l'acteur `ConceptCar`, rubrique *Materials* : un élément par emplacement, avec son nom. La flèche de retour remet le matériau d'Epic, pour comparer. Jamais dans le Static Mesh Editor de la ConceptCar : ce serait modifier l'asset d'Epic | 3.15 |
| Ailleurs (encart NOTE) | Une livrée ferroviaire déclinée en teintes ; une gamme de coloris d'électroménager ; les revêtements d'une cabine d'avion : un master, des dizaines d'instances | |

**Valeurs de départ (indicatives).** Unreal Engine travaille en valeurs linéaires. Les teintes sombres paraissent donc très basses dans le sélecteur de couleur.

| Matériau | *Base Color* (linéaire) | *Metallic* | *Roughness* |
|---|---|---|---|
| Chrome | 0,9 | 1 | 0,02 à 0,05 |
| Aluminium brossé ou usiné | 0,8 à 0,9 | 1 | 0,3 à 0,4 |
| Fonte d'un disque de frein | 0,3 à 0,4 | 1 | 0,5 |
| Plastique noir grainé | 0,03 à 0,05 | 0 | 0,5 à 0,7 |
| Caoutchouc | 0,02 à 0,04 | 0 | 0,8 à 0,95 |
| Verre fumé, vu comme une surface opaque | 0,02 | 0 | 0,02 |
| Peinture (sous le vernis) | la teinte | 0 (unie) ou 0,5 à 0,7 (métallisée, section 4) | 0,4 |
| Matériau neutre provisoire (Yaris) | 0,05 | 0 | 0,5 |

### 0:15 · Les canaux PBR (15 min)

**Nouveau :** les canaux PBR. **Déjà vu :** la ConceptCar, Details, *Place Actors*.

**Vous montrez (8 min) :**
- Sélectionnez `ConceptCar` : Details, rubrique *Materials*, les cinq emplacements et les matériaux d'Epic. « On ne les modifie jamais ; on s'en sert pour comparer. »
- Double-clic sur `M_Metal` (`ConceptCar/Car/Assets/`) : trois constantes sur *Base Color*, *Metallic* et *Roughness*. « C'est déjà un matériau PBR, et le plus simple qui soit. » Fermez sans rien toucher. Puis `MI_CarPaint` : une instance de `M_CarPaint`, avec sa couleur et ses paillettes. « Ce soir, vous aurez fait la même chose. »
- Depuis `Materials/Demo/`, glissez `BP_Grille_PBR` à côté du flanc gauche de la voiture, vers (0 ; −400 ; 0) cm (fiche A). La rangée arrière en *Metallic* 1, la rangée avant en *Metallic* 0. De gauche à droite, *Roughness* 0 ; 0,1 ; 0,25 ; 0,5 ; 0,75 ; 1. Tournez autour : les reflets du ciel se resserrent à gauche et s'étalent à droite.
- *Base Color* : la couleur de la surface sous une lumière blanche, l'albédo. Pas de noir pur (0) ni de blanc pur (1). *Metallic* : 0 ou 1, presque jamais entre les deux ; la couleur d'un métal est celle de ses reflets. *Normal* : le relief fin, sans géométrie ; on y revient avec les textures. *Specular* : on le laisse à 0,5.

**Ils font, guidé (7 min) :**
1. Ouvrir `M_Metal`, lire ses trois constantes, fermer sans enregistrer.
2. Glisser `BP_Grille_PBR` à côté du flanc gauche de la ConceptCar (*Location* 0 ; −400 ; 0), tourner autour, repérer la sphère la plus proche du métal de la voiture, puis de son pneu.
3. Option : *View Mode > Buffer Visualization > Roughness*, puis revenir en *Lit*.
4. Supprimer la grille (`Suppr`) : `L_Plateau` doit rester propre.

**Point de contrôle :** chacun sait dire, pour le métal et pour le pneu de la ConceptCar, s'il s'agit d'un métal et si la surface est polie ou mate. La grille n'est plus dans l'Outliner.

**Points d'observation :**
- Un apprenant a modifié un matériau d'Epic : fermez sans enregistrer. S'il l'a enregistré, la copie depuis `TRL01_PhotoStudio` rétablit le dossier `ConceptCar` (éditeur fermé).
- *Buffer Visualization* ne montre rien d'utile avec Substrate : restez en *Lit*. Point à vérifier sur le poste de démonstration avant la journée.

### 0:30 · Un premier matériau : le Material Editor (20 min)

**Nouveau :** le Material Editor, le nœud de sortie, le nœud constant ; poser un matériau sur un emplacement. **Déjà vu :** le Content Browser, la nomenclature, Details.

**Vous montrez (8 min) :**
- Dans `Materials/Master/`, clic droit > *Material*. Nommez-le `M_Master` : c'est lui qui va grandir toute la journée. Double-clic pour l'ouvrir.
- Le tour du Material Editor : la barre d'outils (*Save*, *Apply*), la vue d'aperçu, Details (*Material Domain* *Surface*, *Blend Mode* *Opaque*, *Shading Model* *Default Lit*), le graphe, la *Palette*.
- Le nœud de sortie : *Base Color*, *Metallic*, *Specular*, *Roughness*, *Anisotropy*, *Emissive Color*, *Normal*… Certaines entrées sont grisées : elles dépendent du *Shading Model* et du *Blend Mode*. Montrez *Front Material* : « Elle sert à Substrate. Nous la laissons vide jusqu'à cet après-midi. »
- `3` (la touche `"` en AZERTY) + clic : un *Constant3Vector*, relié à *Base Color*, teinte au choix. `1` (`&`) + clic, deux fois : deux *Constant*, sur *Metallic* (0) et *Roughness* (0,4). L'aperçu suit. *Apply*, *Save*.
- Sélectionnez `ConceptCar` : Details, rubrique *Materials*, l'élément `CarPaint`. Choisissez `M_Master` : la carrosserie prend la teinte. Montrez la flèche de retour à droite de l'élément : elle remet `MI_CarPaint`. « Votre matériau est posé sur l'acteur, pas dans l'asset d'Epic. Ne passez jamais par le Static Mesh Editor de la ConceptCar. »

**Ils font, guidé (12 min) :**
1. Créer `M_Master` dans `Materials/Master/` et l'ouvrir.
2. Relier un *Constant3Vector* à *Base Color* (une teinte de carrosserie), une *Constant* à *Metallic* (0), une autre à *Roughness* (0,4).
3. *Apply*, *Save*.
4. Poser `M_Master` sur l'élément `CarPaint` de `ConceptCar` ; essayer la flèche de retour, puis remettre `M_Master`.

**Point de contrôle :** la carrosserie prend une peinture unie. `M_Master` est enregistré dans `Materials/Master/`.

**Points d'observation :**
- Le lien ne se fait pas : on relie une sortie à une entrée. Une couleur va dans *Base Color*, un nombre dans *Metallic*.
- Rien ne change dans la vue : *Apply* oublié.
- La touche `1` ne crée rien en AZERTY : c'est la touche `&` de la rangée du haut, sans Maj (à vérifier sur un poste AZERTY).
- La première compilation est longue : c'est normal, et cela motive la séquence des instances.
- Un nœud perdu dans le graphe : la touche `Origine` recadre sur tous les nœuds (à vérifier).

### 0:50 · Des paramètres (15 min)

**Nouveau :** le paramètre. **Déjà vu :** les constantes de `M_Master`.

**Vous montrez (5 min) :**
- Clic droit sur le *Constant3Vector* > *Convert to Parameter*. Nommez-le `Teinte`. Dans Details : *Group* `1 Couleur`, *Default Value*.
- Les deux *Constant* : `Metallique` et `Rugosite`, *Group* `2 Surface`, *Slider Min* 0 et *Slider Max* 1.
- Le raccourci : `S` + clic crée un *Scalar Parameter*, `V` + clic un *Vector Parameter*.
- Des noms sans accent : ils servent aussi dans les scripts et les échanges de fichiers. Le chiffre en tête du groupe fixe l'ordre d'affichage. *Apply*, *Save*.

**Ils font, guidé (10 min) :** convertir les trois constantes en paramètres, les ranger en groupes, borner les curseurs, *Apply*, *Save*.

**Point de contrôle :** la carrosserie n'a pas changé, mais les trois nœuds portent un nom. C'est voulu : le paramètre sert aux instances.

**Points d'observation :**
- Deux paramètres du même nom partagent la même valeur : ici, c'est une faute de frappe.
- Un groupe mal orthographié crée un second groupe : corrigez le nom.

### 1:05 · Les Material Instances, sur les cinq emplacements (25 min)

**Nouveau :** l'instance, le parent ; comparer avec le matériau d'origine. **Déjà vu :** les paramètres, Details.

**Vous montrez (7 min) :**
- Clic droit sur `M_Master` > *Create Material Instance*. Renommez `MI_Peinture`, rangez-la dans `Materials/Instances/`.
- Double-clic : l'éditeur d'instance. Les groupes, les cases à cocher : cocher une case surcharge la valeur du parent. *Teinte* rouge cerise (0,45 ; 0,02 ; 0,03), *Metallique* 0, *Rugosite* 0,4. Le changement est immédiat, sans compilation.
- Le parent, en tête de Details : une instance hérite de tout ce que le parent ne surcharge pas.
- Posez `MI_Peinture` sur `CarPaint`. Comparez avec la flèche de retour : `MI_CarPaint`, la peinture d'origine d'Epic, puis de nouveau la nôtre.
- Une instance de plus, vite : clic droit sur une instance > *Duplicate*, puis on change les valeurs.

**Ils font, guidé (6 min) :** créer `MI_Peinture`, rouge cerise (le coloris A validé), et la poser sur `CarPaint`, à la place de `M_Master`.

**Ils font, en autonomie (11 min),** d'après le cahier CMF de la ConceptCar :
- `MI_Alu_Brosse` sur `Metal` : *Teinte* 0,85, *Metallique* 1, *Rugosite* 0,35. Un aluminium encore lisse ; ses stries arrivent à la section 2 ;
- `MI_Caoutchouc` sur `TireRubber` : *Teinte* 0,03, *Metallique* 0, *Rugosite* 0,9 ;
- `MI_Plastique_Noir` sur `Plastic_Black_Matte` : *Teinte* 0,03, *Metallique* 0, *Rugosite* 0,6. Son grain arrive à la section 2 ;
- `MI_Verre_Fume` sur `Plastic_Black_FullGloss`, les vitrages : *Teinte* 0,02, *Metallique* 0, *Rugosite* 0,02. Un verre fumé vu comme une surface opaque et brillante, comme celui d'Epic. « La section 4 dira pourquoi il reste opaque. »
- Pour chaque emplacement, comparer avec le matériau d'Epic par la flèche de retour, puis remettre l'instance.

**Quiz (1 min) :** pourquoi une instance ne demande pas de compilation.

**Point de contrôle :** cinq instances dans `Materials/Instances/` ; les cinq emplacements de `ConceptCar` portent nos instances ; aucun ne garde `M_Master` lui-même ni un matériau d'Epic. *Save All*.

**Points d'observation :**
- Une modification ne se voit pas : la case du paramètre n'est pas cochée.
- L'instance a été créée dans `Master/` : rangez-la, puis *Update Redirector References* sur le dossier.
- Le mauvais emplacement a reçu l'instance : vérifiez le nom de l'élément, dans Details.
- *Save All* propose d'enregistrer un asset de `ConceptCar/` : un matériau d'Epic a été modifié. Décochez-le et ne l'enregistrez pas.
- Le glisser-déposer d'une instance sur la voiture pose le matériau sur la zone visée (à vérifier) : pratique, mais Details est plus sûr.

### Quiz de la section 1

1. « Le métal de la ConceptCar ressemble à du plastique gris. Quel réglage corriger ? » *Metallic* à 1 ; leurres : *Roughness* à 0, une *Base Color* plus claire, *Specular* à 1.
2. « Pourquoi une Material Instance se modifie-t-elle instantanément ? » Elle change seulement les valeurs des paramètres : le shader du parent est déjà compilé ; leurres : elle utilise un moteur plus simple, elle n'est pas enregistrée, elle désactive Lumen.
3. « Que faut-il faire pour qu'un réglage du matériau soit modifiable dans ses instances ? » Le convertir en paramètre ; leurres : le grouper, le mettre à 0, cliquer sur *Apply*.

### Défi fil rouge de la section 1 (encart CAUTION)

Réglez chaque instance en tournant autour de la voiture, jusqu'à ce qu'elle soit au moins aussi crédible que le matériau d'Epic qu'elle remplace (flèche de retour pour comparer). ★ : `MI_Chrome` (0,9 ; *Metallique* 1 ; *Rugosite* 0,03), essayée sur `Metal` puis retirée : elle servira à la Yaris. ★★ : ouvrez `M_CarPaint` d'Epic, en lecture seule, et retrouvez la texture de paillettes et le réglage de sa répétition ; fermez sans enregistrer.

## Section 2 · Finitions en projection triplanaire

Ancre `ch3_sec2_title` · 75 minutes, de 1:45 à 3:00 · Niveau `L_Plateau`

**Prérequis déjà vus :** `M_Master` et ses paramètres, les instances (section 1) ; l'import par glisser-déposer (chapitre 2) ; les formes de *Place Actors*, déplacer et tourner (chapitre 1) ; la pièce CTC-02 du NIST (chapitre 2).

**Ce que la section apporte :**
- la texture et ses réglages : *sRGB*, *Compression Settings*, la normale DirectX ;
- la projection triplanaire avec *WorldAlignedTexture*, puis dans le repère de la pièce, avec les fonctions fournies ;
- une lecture guidée de ce que fait une fonction triplanaire ;
- le paramètre de texture (*Texture Object Parameter*) ;
- la teinte qui multiplie une texture.

### Notions prévues dans l'application

| Sous-titre prévu | Contenu | Figures |
|---|---|---|
| Pourquoi pas de dépliage | On ne connaît pas la qualité des UV de la ConceptCar, et ceux d'une pièce CAO sont inutilisables : on ne compte pas sur eux. Une finition uniforme se projette en 3D, sans dépliage | |
| Un lot de textures PBR | Les cartes d'un même échantillon : couleur, rugosité, normales, parfois ORM ; la taille réelle de l'échantillon | |
| Où trouver des lots | Poly Haven et ambientCG, en CC0 ; les normales en version DirectX (`nor_dx`). Fab arrive au chapitre 4, pour le décor (une phrase) | 3.16 |
| Importer des textures | Glisser les fichiers dans `Textures/` ; la fenêtre d'import ; la nomenclature `T_` + nom + suffixe | 3.17 |
| Les réglages d'une texture | *sRGB* coché pour une couleur, décoché pour une donnée ; *Compression Settings* : *Default*, *Normalmap (BC5)*, *Masks (no sRGB)* ; *Texture Group* cité et laissé tel quel (le chapitre 5 s'en sert pour ses LUT) | 3.18 |
| Les UV d'une pièce CAO | Un damier en *Texture Sample* sur la pièce CTC-02 : il se déforme et se découpe | 3.19 |
| La projection triplanaire | *WorldAlignedTexture* : trois projections fondues ; *TextureSize* en centimètres ; *ProjectionTransitionContrast* | 3.20, 3.21 |
| Le piège : une texture qui glisse | En espace monde, la texture reste dans la scène quand la pièce bouge : la tournette du chapitre 6 | 3.22 |
| Lecture guidée : ce que fait la fonction | `MF_Triplanaire_Local`, fournie, ouverte et lue en quatre zones commentées : la position dans le repère de la pièce ; la taille en centimètres et les trois projections ; le mélange selon la normale ; la sortie. On ne touche à rien | 3.23 |
| Le master triplanaire | *Texture Object Parameter* (`Texture_Couleur`, `Texture_Rugosite`, `Texture_Normale`), `Taille`, *Multiply* ; des valeurs par défaut neutres | 3.24 |
| Une finition = une instance | Les textures se choisissent dans l'instance ; la taille se règle en centimètres ; la teinte multiplie la couleur de la texture, la rugosité multiplie la texture de rugosité | 3.25, 3.26 |
| Ailleurs (encart NOTE) | Un plancher de voiture de train en caoutchouc strié, un capot de turboréacteur en composite, une coque d'enceinte grainée, un boîtier d'appareil photo en aluminium brossé : des pièces issues de la CAO, sans dépliage | |

**La chaîne construite pas à pas :**
- La couleur : `Texture_Couleur` → `MF_Triplanaire_Local` (avec `Taille`) → *Multiply* par `Teinte` → *Base Color*.
- La rugosité : `Texture_Rugosite` → `MF_Triplanaire_Local`, sortie `R` → *Multiply* par `Rugosite` → *Roughness*.
- Le relief : `Texture_Normale` → `MF_Triplanaire_Local_Normale` → *Normal*.

Les textures par défaut sont neutres : blanc pour la couleur et la rugosité (`/Engine/EngineResources/WhiteSquareTexture`), normale plate pour le relief (`/Engine/EngineMaterials/FlatNormal`). Les instances de la section 1 ne changent donc pas d'aspect.

### 1:45 · Importer des textures PBR (15 min)

**Nouveau :** la texture et ses réglages. **Déjà vu :** l'import par glisser-déposer (chapitre 2).

**Vous montrez (6 min) :**
- Dans le navigateur, la page de licence de Poly Haven : CC0, sans attribution. La page d'un lot : la taille réelle de l'échantillon, les cartes *Diffuse*, *Rough*, *Normal (DX)* et *Normal (GL)*. « Unreal Engine lit les normales DirectX : prenez `nor_dx`. » ambientCG se cite. « Fab, la boutique d'Epic, servira demain pour le décor. » Pas de téléchargement : le lot du jour est dans `TRL01_ch3_textures.zip`.
- Glisser le dossier `triplanaires\` dans `Textures/` du Content Browser. La fenêtre d'import d'Interchange : *Import*.
- Double-clic sur `T_Brosse_R` : *sRGB* coché pour une couleur, décoché pour une donnée ; *Compression Settings* : *Masks (no sRGB)* pour une rugosité ou un masque, *Normalmap (BC5)* pour des normales. *Texture Group*, plus bas : on le laisse tel quel.

**Ils font, guidé (9 min) :**
1. Importer le dossier `triplanaires\` dans `Textures/`.
2. Ouvrir chaque texture `_R` et `_Mask` : *sRGB* décoché, *Masks (no sRGB)*.
3. Vérifier chaque texture `_N` : *Normalmap (BC5)*.
4. *Save All*.

**Point de contrôle :** aucune texture de donnée n'a *sRGB* coché ; les normales sont en *Normalmap (BC5)*.

**Points d'observation :**
- La fenêtre d'import s'ouvre pour chaque fichier : *Import All* (à vérifier dans 5.8).
- Une rugosité laissée en *sRGB* paraît trop mate. Une normale en *Default* donne un relief faux.

### 2:00 · La projection triplanaire : WorldAlignedTexture (15 min)

**Nouveau :** la projection triplanaire. **Déjà vu :** la texture, le nœud, les formes de *Place Actors*.

**Vous montrez (6 min) :**
- Un matériau d'essai, `M_Essai_Triplanaire`, dans `Materials/` : un *Texture Sample* avec `T_Damier_BC` vers *Base Color*. Glissez la pièce CTC-02 de `Echantillons/` à côté de la voiture et posez-lui ce matériau : le damier se déforme, se découpe d'une face à l'autre. Les UV générés par l'import CAO ne sont pas faits pour une texture ; et ceux de la ConceptCar, on n'en connaît pas la qualité. Supprimez la pièce du niveau.
- Dans le même matériau, remplacez le *Texture Sample* par *WorldAlignedTexture* (clic droit, recherche) : *Texture Object* (`T_Damier_BC`) sur *TextureObject*, une *Constant* de 50 sur *TextureSize* (50 cm), *XYZ Texture* sur *Base Color*. Posé sur un cube d'essai : chaque face reçoit la projection de l'axe qui lui fait face ; *ProjectionTransitionContrast* règle le fondu.
- Tournez le cube de 30°, déplacez-le : le damier ne suit pas. La texture est fixée dans la scène.

**Ils font, guidé (9 min) :**
1. Placer un cube de *Place Actors* devant la ConceptCar, côté gauche (*Location* 500 ; −300 ; 50), hors du passage autour d'elle.
2. Créer `M_Essai_Triplanaire` avec *WorldAlignedTexture* et le poser sur le cube ; essayer 25 cm et 100 cm.
3. Tourner, puis déplacer le cube : observer le damier qui glisse.

**Point de contrôle :** chacun a vu le damier rester immobile pendant que le cube tourne.

**Points d'observation :**
- *Texture Sample* au lieu de *Texture Object* : la fonction attend l'objet texture.
- Le cube mesure 100 cm : une taille de 50 donne deux cases par face.
- « Et vendredi, quand la ConceptCar tournera ? » C'est la question des deux séquences suivantes.

### 2:15 · Lecture guidée des fonctions triplanaires (10 min)

**Nouveau :** ce que fait une fonction triplanaire. **Déjà vu :** *WorldAlignedTexture*, le cube d'essai.

Décision 8 (validée) : les fonctions sont fournies, et l'apprenant en lit les zones utiles, sans les recâbler.

**Vous montrez (5 min) :** dans `Materials/Functions/`, ouvrez `MF_Triplanaire_Local`. Le graphe est rangé en quatre zones commentées, de gauche à droite (fiche A) :
1. **La position dans le repère de la pièce** (*Local Position*) : la texture est accrochée à la pièce, pas à la scène. C'est la différence avec le cube d'essai.
2. **La taille en centimètres et les trois projections :** la position divisée par `Taille` donne trois jeux de coordonnées, vues de face, de côté et de dessus. La texture est lue trois fois.
3. **Le mélange selon la normale :** chaque lecture pèse selon l'orientation de la surface. Une face tournée vers le haut prend la projection du dessus ; une surface en biais mélange deux ou trois lectures. `Contraste` règle la largeur du fondu.
4. **La sortie :** `Couleur`, et `R` pour une rugosité ou un masque.

Puis remplacez *WorldAlignedTexture* par `MF_Triplanaire_Local` dans `M_Essai_Triplanaire` : en tournant le cube, le damier tourne avec lui. `MF_Triplanaire_Local_Normale` est sa jumelle pour les cartes de normales.

**Ils font, lecture guidée (5 min) :** ouvrir `MF_Triplanaire_Local`, retrouver les quatre zones et le paramètre `Taille`, puis fermer sans rien modifier. Remplacer *WorldAlignedTexture* sur le cube d'essai et le tourner.

**Point de contrôle :** le damier suit le cube. Chacun sait dire où se règle la taille et où se fait le mélange.

**Points d'observation :**
- Un apprenant modifie la fonction : fermez sans enregistrer. Si c'est fait, recopiez le paquet des outils, éditeur fermé.
- Pas de théorie : l'objectif est de savoir ce que l'on règle, pas de refaire le câblage.

### 2:25 · Le master triplanaire (20 min)

**Nouveau :** le paramètre de texture ; la projection dans le master. **Déjà vu :** `MF_Triplanaire_Local`, les paramètres, `M_Master`.

**Vous montrez (5 min) :** dans `M_Master`, ajoutez :
- un *Texture Object Parameter* `Texture_Couleur` (groupe `1 Couleur`, défaut `WhiteSquareTexture`) et un *Scalar Parameter* `Taille` (groupe `3 Projection`, 20) ;
- `MF_Triplanaire_Local`, glissée depuis le Content Browser, et un *Multiply* (`M` + clic) avec `Teinte`, vers *Base Color*.

*Apply* : toutes les instances recompilent, et aucune ne change d'aspect, car blanc × teinte = teinte.

**Ils font, guidé (15 min),** d'après « Recette · Le master triplanaire » :
1. La chaîne de la couleur.
2. La chaîne de la rugosité : `Texture_Rugosite` (`WhiteSquareTexture`), une seconde `MF_Triplanaire_Local` avec la même `Taille`, sa sortie `R`, *Multiply* par `Rugosite`, vers *Roughness*.
3. La chaîne du relief : `Texture_Normale` (`FlatNormal`), `MF_Triplanaire_Local_Normale` avec la même `Taille`, vers *Normal*.
4. *Apply*, *Save*.

**Point de contrôle :** la ConceptCar n'a pas changé d'aspect ; `M_Master` montre trois chaînes et un seul paramètre `Taille`. Corrigé : `M_Master_Secours` (fiche A).

**Points d'observation :**
- Un apprenant bloqué : ses instances passent sur `M_Master_Secours` (Details de l'instance > *Parent*). C'est le master complet de la journée.
- *Texture Sample Parameter 2D* au lieu de *Texture Object Parameter* : la fonction attend un objet texture.
- Deux paramètres `Taille` : reliez le même nœud aux trois fonctions.

### 2:45 · Les finitions triplanaires de la ConceptCar (15 min)

**Nouveau :** aucune notion ; pratique. La teinte multiplie la couleur de la texture. **Déjà vu :** les instances, les textures, `Taille`.

**Vous montrez (3 min) : l'aluminium brossé.** `MI_Alu_Brosse` : `Texture_Rugosite` = `T_Brosse_R`, `Texture_Normale` = `T_Brosse_N`, `Taille` 20. Les stries suivent l'horizontale de l'image : vues de côté et de dessus, elles courent dans la longueur de la voiture. Approchez-vous d'une jante : un brossé fin, qui tourne avec la voiture.

**Ils font, en autonomie (11 min),** d'après le cahier CMF :
- `MI_Alu_Brosse`, comme la démonstration ;
- `MI_Caoutchouc` : `Texture_Couleur` = `T_Caoutchouc_BC`, `Texture_Rugosite` = `T_Caoutchouc_R`, `Texture_Normale` = `T_Caoutchouc_N`, `Taille` 10 ; `Teinte` passe à 1 (blanc) : la texture donne la couleur, la teinte la multiplie. `Rugosite` passe à 1 pour garder la rugosité de la texture ;
- `MI_Plastique_Noir` : `Texture_Rugosite` = `T_Grain_R`, `Texture_Normale` = `T_Grain_N`, `Taille` 2 ; il garde `Teinte` 0,03, car le grain n'a pas de texture de couleur ;
- tour de la voiture, puis supprimer le cube d'essai ; `M_Essai_Triplanaire` reste dans `Materials/`.

**Quiz (1 min) :** la texture qui glisse pendant la tournette.

**Point de contrôle :** tour de la voiture : le pneu et les plastiques noirs mats montrent un grain fin, sans raccord visible ; les jantes, un brossé régulier. Le cube d'essai n'est plus dans l'Outliner. *Save All*.

**Points d'observation :**
- Un pneu presque noir et sans grain : `Teinte` est restée à 0,03 et multiplie la couleur de la texture. Passez-la à 1.
- Un motif géant ou minuscule : `Taille` est en centimètres.
- Une pièce sombre et brillante : sa texture de rugosité n'est pas choisie, ou `Rugosite` est trop basse.
- Des stries qui changent de sens sur une face très inclinée : la projection de côté passe le relais à une autre. C'est normal sur les bords.

### Quiz de la section 2

1. « Vendredi, la ConceptCar tournera sur sa tournette. Pourquoi ses textures glisseraient-elles avec une projection sur les axes de la scène ? » La projection est fixée dans la scène, pas sur la pièce ; leurres : la voiture n'a pas d'UV, la texture est trop petite, Nanite déplace les sommets.
2. « Quelle texture doit avoir sRGB décoché ? » La rugosité du caoutchouc ; leurres : la couleur du caoutchouc, le damier d'essai, aucune.
3. « Quelle carte de normales choisir sur Poly Haven pour Unreal Engine ? » *Normal (DX)* ; leurres : *Normal (GL)*, *Displacement*, aucune différence.

### Défi fil rouge de la section 2 (encart CAUTION)

Réglez `Taille` du brossé pour que les stries se devinent à un mètre et se lisent de près. ★ : comparez le pneu et les plastiques noirs grainés avec le `M_TireRubber` d'Epic, par la flèche de retour, et dites ce que le grain apporte. ★★ : ajoutez à `M_Master` un réglage `Rotation_Motif` (fonction *CustomRotator*, à vérifier) ; ou relisez `MF_Triplanaire_Local_Normale` zone par zone et dites ce qui change pour des normales.

## Section 3 · Décals et masques d'usure

Ancre `ch3_sec3_title` · 55 minutes, de 3:00 à 3:30, puis de 3:30 à 3:55 après le déjeuner · Niveau `L_Plateau`

**Prérequis déjà vus :** le Material Editor, les paramètres et les instances (section 1) ; la projection triplanaire et `M_Master` (section 2) ; *Place Actors*, la manipulation, la hiérarchie (chapitres 1 et 2).

**Ce que la section apporte :** le domaine *Deferred Decal* ; le *Decal Actor*, sa taille, son orientation, son rattachement ; le masque et le nœud *Lerp* ; le dégradé de hauteur fourni ; un groupe `4 Usure` dans `M_Master`.

### Notions prévues dans l'application

| Sous-titre prévu | Contenu | Figures |
|---|---|---|
| Le décal : une image projetée | Un marquage, un numéro, une signature, projetés sur la surface sans toucher au matériau ni aux UV | |
| Un matériau de décal | *Material Domain* = *Deferred Decal*, *Blend Mode* = *Translucent* ; l'alpha sur *Opacity* | 3.27, 3.28 |
| Le Decal Actor | *Place Actors* > *Decal Actor* ; sa boîte, sa flèche, *Decal Size* en centimètres | 3.29, 3.30 |
| Le décal suit sa pièce | Le rattacher à `ConceptCar` dans l'Outliner : il suivra la tournette du chapitre 6 | 3.31 |
| Option : *Receives Decals* | Une pièce qui ne doit pas recevoir de décal : case décochée dans Details (*Rendering*, options avancées) | |
| Le masque | Une image en niveaux de gris qui dit où mélanger deux finitions | 3.32 |
| Le nœud Lerp | *A*, *B* et *Alpha* : *A* là où le masque est noir, *B* là où il est blanc | 3.32 |
| L'usure dans le master | Le groupe `4 Usure` : `Usure` (0 par défaut), `Texture_Usure`, `Taille_Usure`, `Teinte_Usure`, `Rugosite_Usure`, et le dégradé de hauteur `MF_Degrade_Hauteur` (`Hauteur_Usure`, `Fondu_Usure`) | 3.33 |
| Doser l'usure | La salissure en bas de caisse ; la poussière de frein, limitée en hauteur aux jantes ; la poussière sur les pneus | 3.34 |
| Ailleurs (encart NOTE) | La livrée et les numéros d'un train, les immatriculations et marquages réglementaires d'un avion, la sérigraphie d'un appareil électroménager ; la patine d'un marchepied | |

### 3:00 · Les décals : la signature de la ConceptCar (30 min)

**Nouveau :** le domaine *Deferred Decal* et le *Decal Actor*. **Déjà vu :** le matériau, la manipulation, la hiérarchie.

**Vous montrez (9 min) :**
- Importer `decals\` dans `Decals/` : `T_Decal_Marquage` (la signature fictive « ÉDITION CONCEPT · TRL01 ») et `T_Decal_Plaque` (un numéro fictif, « TRL-01-UE », qui servira aux plaques de la Yaris), avec canal alpha. Aucun logo de marque réelle.
- Créer `M_Decal` dans `Materials/Master/`. Details : *Material Domain* = *Deferred Decal*, *Blend Mode* = *Translucent*. Un *Texture Sample* converti en paramètre, `Texture_Decal` : RGB vers *Base Color*, A vers *Opacity*. Un *Scalar Parameter* `Rugosite` (0,3). *Apply*, *Save*.
- `MI_Decal_Marquage`, dans `Decals/`. *Place Actors*, recherche « Decal » : un *Decal Actor* contre le flanc gauche de la ConceptCar (côté −Y), derrière la roue avant, vers X = 60 cm et Z = 55 cm. *Decal Material* : `MI_Decal_Marquage`. La flèche vers la carrosserie ; *Decal Size* : la profondeur, puis la largeur et la hauteur (ordre à vérifier) ; environ 60 × 8 cm.
- Dans l'Outliner, glisser le décal sur `ConceptCar` : il devient son enfant et suivra la voiture.

**Ils font, guidé (15 min),** d'après « Recette · La signature du flanc » : les mêmes gestes, jusqu'à la signature posée et rattachée.

**Ils font, en autonomie (6 min) :** la même signature sur le flanc droit (côté +Y). Un second *Decal Actor* (`Ctrl + D`), tourné de 180° autour de Z, contre le flanc droit, pour que le texte se lise de ce côté ; rattaché à `ConceptCar`.

**Point de contrôle :** la signature se lit sur les deux flancs, nette, sans déborder sur la vitre ni sur la roue ; les deux décals sont enfants de `ConceptCar`. *Save All*.

**Points d'observation :**
- Le décal ne s'affiche pas : la flèche pointe dans le vide, ou la boîte ne touche pas la surface.
- Le marquage déborde sur la roue : la boîte est trop profonde ; réduisez la profondeur, pas la largeur.
- Le texte est à l'envers sur le flanc droit : tournez le décal de 180° autour de Z.
- Un fond noir ou blanc autour du texte : l'alpha ne va pas dans *Opacity*.
- **En solo ou en petit groupe,** chacun choisit la hauteur et la place de sa signature ; à plusieurs, comparez les placements.

### 3:30 · Les masques d'usure (25 min)

**Nouveau :** le masque et le nœud *Lerp*. **Déjà vu :** `M_Master`, `MF_Triplanaire_Local`, les instances.

**Vous montrez (8 min) :**
- Le principe sur une image : `T_Salissure_Mask`, en niveaux de gris. Noir = propre, blanc = sale.
- Dans `M_Master`, le groupe `4 Usure` :
  - `Texture_Usure` (défaut `T_Salissure_Mask`) et `Taille_Usure` (30), passés par `MF_Triplanaire_Local`, sortie `R` ;
  - `MF_Degrade_Hauteur`, fournie : elle vaut 1 sous `Hauteur_Usure`, 0 au-dessus, avec un fondu de `Fondu_Usure`. Les deux réglages sont en centimètres, en hauteur dans le repère de la pièce, depuis son origine, au sol pour la ConceptCar. Par défaut, `Hauteur_Usure` vaut 10 000 : pas de limite ;
  - un *Multiply* des deux, puis par `Usure` (0 par défaut) : c'est le masque.
- `L` + clic : un *Lerp* pour la couleur (*A* = la couleur actuelle, *B* = `Teinte_Usure`, *Alpha* = le masque), un second pour la rugosité (*B* = `Rugosite_Usure`, 0,9).
- *Apply* : rien ne change, car `Usure` vaut 0. Dans `MI_Peinture` : `Usure` 0,7, `Hauteur_Usure` 30, `Fondu_Usure` 20. Le bas de caisse se salit, le haut reste propre.

**Ils font, guidé (12 min),** d'après « Recette · L'usure dans le master » : les mêmes gestes, jusqu'au bas de caisse sali.

**Ils font, en autonomie (4 min) :**
- la poussière de frein sur `MI_Alu_Brosse` : `Usure` 0,4, `Teinte_Usure` brun sombre (0,12 ; 0,09 ; 0,07), `Rugosite_Usure` 0,8, `Hauteur_Usure` 70, `Fondu_Usure` 20 : seules les pièces basses, les jantes, se patinent ;
- une poussière claire sur `MI_Caoutchouc` : `Usure` 0,3, `Teinte_Usure` gris beige (0,25 ; 0,22 ; 0,18).

**Quiz (1 min) :** le rôle de l'entrée *Alpha* du *Lerp*.

**Point de contrôle :** le bas de caisse est sali sur une trentaine de centimètres, les jantes portent une poussière brune, le haut de la voiture est propre. *Save All*.

**Points d'observation :**
- Tout devient beige : *A* et *B* sont échangés dans un *Lerp*.
- Toute la carrosserie se salit : `Hauteur_Usure` n'est pas cochée dans l'instance.
- La salissure suit-elle la voiture sur sa tournette, ou sur un podium ? Oui : le dégradé se mesure dans le repère de la pièce, depuis son origine, au sol, comme la projection (décision 8).
- Un apprenant bloqué : parent de ses instances sur `M_Master_Secours`.

### Quiz de la section 3

1. « Quel réglage fait d'un matériau un décal ? » *Material Domain* sur *Deferred Decal* ; leurres : *Blend Mode* sur *Masked*, *Shading Model* sur *Unlit*, cocher *Two Sided*.
2. « Vendredi, la ConceptCar tournera sur sa tournette. Comment faire suivre la signature du flanc ? » Rattacher le décal à `ConceptCar` dans l'Outliner ; leurres : agrandir le décal, cocher *Receives Decals*, copier le décal sur chaque image.
3. « Dans un Lerp, que donne l'entrée Alpha à 1 ? » La valeur de *B* ; leurres : la valeur de *A*, la moyenne des deux, du noir.

### Défi fil rouge de la section 3 (encart CAUTION)

Signez les deux flancs, salissez le bas de caisse, poudrez les jantes. ★ : de la poussière seulement sur les faces tournées vers le haut, en multipliant le masque par la composante B de *VertexNormalWS*. ★★ : une bande de livrée sur le capot, par un décal dont `Texture_Decal` reste blanche, et des projections de boue derrière les roues, par un second décal de salissure.

## Section 4 · Matériaux complexes : peinture multicouche, métal brossé, verre

Ancre `ch3_sec4_title` · 55 minutes, de 3:55 à 4:50 · Niveau `L_Plateau`

**Prérequis déjà vus :** `M_Master`, ses instances et son usure (sections 1 à 3) ; `MF_Triplanaire_Local_Normale` (section 2).

**Ce que la section apporte :** le *Shading Model* *Clear Coat* et ses deux entrées ; l'anisotropie, en option ; le *Blend Mode* *Translucent*, son *Lighting Mode* et sa réfraction ; un second master, `M_Verre` ; pourquoi la ConceptCar garde une vitre opaque.

### Notions prévues dans l'application

| Sous-titre prévu | Contenu | Figures |
|---|---|---|
| Une peinture multicouche | Une base colorée, souvent métallisée, sous un vernis transparent | |
| Le Shading Model Clear Coat | Details de `M_Master` : *Shading Model* = *Clear Coat* ; les entrées *Clear Coat* et *Clear Coat Roughness* | 3.35 |
| Le vernis pour toutes les instances | `Vernis` (0 par défaut) et `Rugosite_Vernis` (0,03), groupe `5 Vernis`. Le vernis disparaît sous la salissure : `Vernis` × (1 − masque d'usure) | |
| La peinture métallisée | *Metallic* entre 0,5 et 0,7 sous le vernis : une exception assumée, qui imite les paillettes. Comparaison avec `MI_CarPaint` d'Epic, lui aussi en *Clear Coat* | 3.36 |
| Le métal brossé, de près | Les stries de rugosité et de relief étirent le reflet ; option : `Anisotropie`, qui étire le reflet lui-même, selon les tangentes de la pièce (inconnues sur la ConceptCar : à essayer) | 3.37 |
| Le verre : Translucent | `M_Verre` : *Blend Mode* = *Translucent*, *Lighting Mode* = *Surface ForwardShading* ; `Opacite` | 3.38 |
| La réfraction | *Refraction Method* = *Index Of Refraction From F0* : l'indice se déduit de *Specular* (0,5, soit 1,5) | 3.38, 3.39 |
| Verre clair, verre teinté | Jugés sur un témoin de verre posé devant la voiture | 3.40 |
| La vitre de la ConceptCar | Un vitrage transparent laisse voir ce qu'il y a derrière : il demande un habitacle, modélisé et habillé. Epic a fait la vitre de la ConceptCar opaque, un noir brillant (`M_Glass`) ; `MI_Verre_Fume` fait le même choix. Le verre transparent sert sur la Yaris, qui a un habitacle | 3.41 |
| Ailleurs (encart NOTE) | La livrée vernie d'un train, une nacelle de réacteur en composite, le boîtier brossé d'un appareil photo, le hublot d'une cabine, la glace d'un luminaire de design | |

### 3:55 · La peinture multicouche : Clear Coat (20 min)

**Nouveau :** le *Shading Model* *Clear Coat*. **Déjà vu :** `M_Master`, les instances, le masque d'usure.

**Vous montrez (7 min) :**
- Dans `M_Master`, Details : *Shading Model* = *Clear Coat*. Deux entrées se réveillent : *Clear Coat* et *Clear Coat Roughness*.
- `Vernis` (0 par défaut) et `Rugosite_Vernis` (0,03), groupe `5 Vernis`. Le vernis ne doit pas briller sur la boue : `O` + clic, un *OneMinus* du masque d'usure, multiplié par `Vernis`, vers *Clear Coat*. *Apply* : toutes les instances recompilent et restent identiques.
- `MI_Peinture` : `Metallique` 0,6, `Rugosite` 0,4, `Vernis` 1, `Rugosite_Vernis` 0,02. Tournez autour de la voiture : le reflet net du ciel court sur le capot et le toit, par-dessus un reflet pailleté. Le bas de caisse sali reste mat.
- Flèche de retour sur `CarPaint` : `MI_CarPaint`, la peinture d'origine d'Epic, elle aussi en *Clear Coat*, avec de vraies paillettes en texture. Puis de nouveau `MI_Peinture`.

**Ils font, guidé (9 min) :**
1. Passer `M_Master` en *Clear Coat* et ajouter `Vernis`, `Rugosite_Vernis` et le *OneMinus* du masque. *Apply*, *Save*.
2. Régler `MI_Peinture` ; comparer `Vernis` 0 et 1 ; garder 1.

**Ils font, en autonomie (4 min) :** comparer avec `MI_CarPaint` par la flèche de retour ; affiner `Rugosite` et `Metallique`. ★ : le coloris B, `MI_Peinture_B`, par duplication de `MI_Peinture` (gris platine métallisé, 0,35 ; 0,36 ; 0,38, `Metallique` 0,7), posé sur `CarPaint` pour comparer, puis retiré : `MI_Peinture` reste la peinture de la semaine.

**Point de contrôle :** la carrosserie montre deux reflets superposés ; le bas de caisse sali n'a pas de vernis ; les autres instances n'ont pas changé ; `CarPaint` porte `MI_Peinture`.

**Points d'observation :**
- Les entrées *Clear Coat* restent grisées : le *Shading Model* n'a pas été appliqué.
- `Metallique` 0,6 : la section 1 disait « 0 ou 1 ». Sous le vernis, la valeur intermédiaire imite les paillettes : exception réservée à la peinture métallisée.
- Le coloris B est resté sur la voiture : remettez `MI_Peinture` avant d'enregistrer.

### 4:15 · Le métal brossé, de près (10 min)

**Nouveau :** l'anisotropie, en option. **Déjà vu :** `MI_Alu_Brosse`, la projection triplanaire.

**Vous montrez (4 min) :**
- De près, sur une jante : les stries de `T_Brosse_R` font varier la rugosité, celles de `T_Brosse_N` le relief ; ensemble, elles étirent déjà le reflet en travers des stries. C'est ce qui fait « brossé ».
- Option : un paramètre `Anisotropie` (groupe `6 Anisotropie`, 0 par défaut, de −1 à 1) vers *Anisotropy* ; 0,5 dans `MI_Alu_Brosse`. L'anisotropie suit les tangentes de la pièce, qui viennent de ses UV : sur la ConceptCar, on ne les connaît pas. On essaie, on regarde, et l'on revient à 0 si le reflet part de travers.

**Ils font, guidé (6 min) :** affiner `MI_Alu_Brosse` (`Rugosite` entre 0,3 et 0,45, `Taille`) ; option : ajouter `Anisotropie` et l'essayer.

**Point de contrôle :** de près, le reflet des jantes s'étire en travers des stries ; `Anisotropie`, si elle a été ajoutée, est réglée ou revenue à 0.

**Points d'observation :**
- Le reflet anisotrope part de travers ou change de sens d'une face à l'autre : les tangentes ne suivent pas les stries ; gardez `Anisotropie` à 0, les stries suffisent.
- L'ajout de `Anisotropie` recompile toutes les instances : quelques dizaines de secondes.

### 4:25 · Le verre : verre clair et teinté, vitre fumée (25 min)

**Nouveau :** le *Blend Mode* *Translucent* et son *Lighting Mode*. **Déjà vu :** les paramètres, `MF_Triplanaire_Local_Normale`, `MI_Verre_Fume` (section 1).

**Vous montrez (10 min) :**
- Créer `M_Verre` dans `Materials/Master/`. Details :
  - *Blend Mode* = *Translucent* : *Metallic*, *Roughness* et *Specular* se grisent ;
  - *Lighting Mode* = *Surface ForwardShading* : ils se réveillent, et le verre prend des reflets nets ;
  - *Refraction Method* = *Index Of Refraction From F0*.
- Les paramètres : `Teinte` → *Base Color*, `Opacite` (0,2) → *Opacity*, `Rugosite` (0,02) → *Roughness*, et `Texture_Normale` → `MF_Triplanaire_Local_Normale` (`Taille`) → *Normal*.
- `MI_Verre_Clair` et `MI_Verre_Teinte`. Le témoin : un cube de *Place Actors* aplati en vitre, *Scale* 1 ; 0,01 ; 0,6 (100 × 1 × 60 cm), posé au sol à 1,5 m du flanc gauche, parallèle à lui (*Location* 0 ; −250 ; 30), nommé `Temoin_Verre`. Clair, puis teinté : on voit la voiture à travers, avec le reflet du ciel par-dessus.
- « Et sur la ConceptCar ? » Un vitrage transparent laisse voir ce qu'il y a derrière : il demande un habitacle. Epic a fait la vitre de la ConceptCar opaque, un noir brillant (`M_Glass`), sans doute parce qu'aucun habitacle n'est prévu pour être vu derrière (à vérifier à l'écran avant la journée). `MI_Verre_Fume` fait le même choix ; comparez-le à `M_Glass` par la flèche de retour. Le verre transparent servira sur la Yaris, qui a un habitacle.
- Option, seulement si la vérification d'avant la journée montre un intérieur vide : posez un instant `MI_Verre_Teinte` sur `Plastic_Black_FullGloss`, montrez ce que l'on voit derrière, puis remettez `MI_Verre_Fume`.

**Ils font, guidé (14 min),** d'après « Recette · Le master du verre » et « Recette · Le témoin de verre » : `M_Verre`, `MI_Verre_Clair` (`Teinte` 1, `Opacite` 0,1, `Rugosite` 0), `MI_Verre_Teinte` (`Teinte` 0,1, `Opacite` 0,6), le témoin, l'essai des deux instances, puis supprimer le témoin ; enfin, comparer `MI_Verre_Fume` et le `M_Glass` d'Epic sur les vitres de la ConceptCar.

**Quiz (1 min) :** le *Lighting Mode* d'un verre.

**Point de contrôle :** les deux verres se sont vus sur le témoin ; le témoin n'est plus dans l'Outliner ; `Plastic_Black_FullGloss` porte `MI_Verre_Fume`. *Save All*.

**Points d'observation :**
- Un verre terne : *Lighting Mode* resté sur *Volumetric NonDirectional*, la valeur par défaut (vérifié dans le code).
- Un apprenant a posé un verre translucide sur les vitres de la ConceptCar : remettez `MI_Verre_Fume`.
- Le rendu de la réfraction dépend des réglages de translucidité du projet et de `PPV_Global` : à vérifier sur le plateau.
- Le témoin flotte ou s'enfonce : le cube a son pivot au centre ; sa *Location* Z vaut 30 cm pour une vitre de 60 cm posée au sol.

### Quiz de la section 4

1. « Quel Shading Model ajoute un vernis transparent par-dessus la teinte ? » *Clear Coat* ; leurres : *Default Lit*, *Subsurface*, *Unlit*.
2. « Après le passage du master en Clear Coat, pourquoi le pneu de la ConceptCar n'a-t-il pas changé ? » Son instance garde `Vernis` à 0, la valeur par défaut ; leurres : il n'a pas de texture de couleur, il faut recréer l'instance, un caoutchouc ne peut pas être verni.
3. « Votre verre est terne, sans reflet. Quel réglage corriger ? » *Lighting Mode* sur *Surface ForwardShading* ; leurres : *Opacity* à 1, *Metallic* à 1, *Two Sided*.

### Défi fil rouge de la section 4 (encart CAUTION)

Vernissez la carrosserie, réglez le brossé, jugez les deux verres sur le témoin. ★ : le coloris B, `MI_Peinture_B`, comparé puis retiré ; une version dépolie du verre (`Rugosite` 0,3) sur le témoin. ★★ : le « coloris C, carbone nu » : `MI_Carbone` (`T_Carbone_BC`, `_R`, `_N`, `Taille` 2, `Teinte` 1, `Vernis` 1, `Rugosite_Vernis` 0,02), posé à l'essai sur `CarPaint`, puis retiré ; regardez où les trois projections se raccordent sur une caisse courbe. Ou des paillettes sous le vernis, avec `T_Paillettes_N` et le nœud *ClearCoatBottomNormal* (à vérifier).

## Section 5 · Aperçu de Substrate

Ancre `ch3_sec5_title` · 20 minutes, de 5:05 à 5:25 · Niveau `L_Plateau`

**Prérequis déjà vus :** le nœud de sortie et *Front Material* (section 1) ; le vernis (section 4).

**Ce que la section apporte :** ce qu'est Substrate et ce qu'il fait déjà dans le projet ; *Front Material* ; *Substrate Slab* et *Substrate Vertical Layer*, vus à travers la fonction du moteur `SMF_Coated` ; *Convert To Substrate*, montré seulement. Aucun matériau de la bibliothèque ne passe en Substrate. Durée validée : 20 minutes.

### Notions prévues dans l'application

| Sous-titre prévu | Contenu | Figures |
|---|---|---|
| Substrate en deux phrases | Le nouveau cadre de matériaux d'Unreal Engine : une surface se décrit en couches physiques (*slabs*), empilées ou mélangées. Fonction en *Beta* d'après la documentation d'Epic | |
| Ce qu'il fait déjà dans votre projet | Le projet de base, né du modèle *MFG Blank*, active Substrate ; vos matériaux classiques, et ceux d'Epic, sont traduits à la compilation, sans changer leur graphe | |
| Front Material et le Substrate Slab | L'entrée qui reçoit un graphe Substrate ; dès qu'elle est branchée, les entrées classiques disparaissent | 3.42 |
| Empiler : Substrate Vertical Layer | *Top*, *Bottom*, *Top Thickness* ; la fonction du moteur `SMF_Coated` (*Substrate Coated Layer*), une peinture vernie toute faite | 3.43 |
| Convert To Substrate | Clic droit sur le nœud de sortie ; la conversion ne se défait que par `Ctrl + Z` : jamais sur un master en service | 3.44 |
| Comparer, sur la ConceptCar | `M_Essai_Substrate` posé un moment sur `CarPaint`, à la place de `MI_Peinture`, puis retiré | 3.45 |
| Pour la suite | Les matériaux de la semaine restent classiques ; Substrate sert quand le *Clear Coat* ne suffit plus : poussière sur vernis, film fin, deux vernis | |

### 5:05 · Aperçu de Substrate, sur la ConceptCar (20 min)

**Nouveau :** *Front Material*, *Substrate Slab*, *Substrate Vertical Layer*. **Déjà vu :** le vernis, le nœud de sortie.

**Vous montrez (10 min) :**
- Substrate en deux phrases. Ce qu'il fait déjà : la peinture vernie de la ConceptCar, la vôtre comme celle d'Epic, est rendue par Substrate, sans que son graphe le montre.
- `M_Essai_Substrate`, dans `Materials/` : un *Substrate Slab* relié à *Front Material* : les entrées classiques disparaissent. Supprimez le *Slab*.
- La fonction du moteur `SMF_Coated` (*Substrate Coated Layer*) reliée à *Front Material* : *Base Color* = le rouge cerise, *Metallic* 0,6, *Roughness* 0,4, *Coat Roughness* 0,02. Double-clic : deux *Substrate Slab* empilés par un *Substrate Vertical Layer*, et un *Substrate Transmittance-To-MeanFreePath* qui rend le vernis transparent.
- Posez `M_Essai_Substrate` sur `CarPaint` : comparez avec `MI_Peinture`, puis remettez `MI_Peinture`.
- Sur une copie de `M_Master` : clic droit sur le nœud de sortie, *Convert To Substrate*, puis `Ctrl + Z`. Supprimez la copie.

**Ils font, guidé (8 min),** d'après « Recette · Une peinture en couches Substrate » : `M_Essai_Substrate`, *Slab* puis `SMF_Coated`, lecture de l'intérieur, pose sur `CarPaint`, comparaison, retour à `MI_Peinture`.

**Quiz (2 min) :** ce que devient un matériau classique avec Substrate actif ; l'entrée qui reçoit un graphe Substrate.

**Point de contrôle :** chacun a vu disparaître les entrées classiques, et la peinture en couches sur la voiture ; `CarPaint` porte de nouveau `MI_Peinture`.

**Points d'observation :**
- Un apprenant modifie l'intérieur de `SMF_Coated` : c'est une fonction du moteur ; fermez sans enregistrer.
- `M_Essai_Substrate` est resté sur la voiture : remettez `MI_Peinture`. Les matériaux `M_Essai_` restent dans `Materials/`.

### Quiz de la section 5

1. « Dans ce projet, Substrate est actif. Que devient un matériau construit avec Base Color, Metallic et Roughness ? » Il est traduit en Substrate à la compilation, sans changer de graphe ; leurres : il ne s'affiche plus, il faut le convertir à la main, il passe en *Unlit*.
2. « Où se branche un nœud Substrate Slab ? » Sur *Front Material* ; leurres : *Base Color*, *Emissive Color*, *Normal*.

### Défi fil rouge de la section 5 (encart CAUTION)

★★ : un voile de poussière sur la peinture en couches, par un *Substrate Horizontal Blend* entre `SMF_Coated` et un *Substrate Slab* mat, piloté par `T_Salissure_Mask`. Comparez avec l'usure de `M_Master`.

## Section 6 · Mise en situation : la Yaris habillée

Ancre `ch3_sec6_title` · 90 minutes, de 5:25 à 6:55 · Niveau `L_Yaris`

C'est l'atelier du chapitre, et une mise en situation (règle 11) : un travail de production, annoncé comme tel, avec sa durée. Il réinvestit la bibliothèque des sections 1 à 4 sur un modèle complet de constructeur. Il ajoute un seul geste propre aux données réelles : le pneu en projection UV, en 30 minutes au plus. Rien de ce qui s'y fait n'est un prérequis du fil principal.

**Prérequis déjà vus :** toute la bibliothèque (sections 1 à 4) ; `L_Yaris`, la Yaris en acteurs nommés et ses emplacements aux noms imposés, ses roues, `SM_Pneu` et ses UV (chapitre 2, décision 14).

**Ce que la section apporte :** l'application d'une bibliothèque à une vingtaine d'emplacements ; une projection centrée sur l'origine de la pièce (la jante usinée) ; les UV d'une pièce, le *Texture Sample* et la texture ORM.

**Un apprenant sans Yaris** (travail du chapitre 2 manquant) : à la pause de 4:50, éditeur fermé, il extrait `TRL01_ch3_secours_yaris.7z` avec 7-Zip (mot de passe donné en séance) et copie son dossier `TRL01` dans `Content/`. Son fil principal est à jour : le paquet protégé seul suffit. Il ne recopie jamais `TRL01_ch3_secours.zip` en cours de journée : ce paquet remplacerait son `L_Plateau` habillé par celui de la fin du chapitre 2.

### Notions prévues dans l'application

| Sous-titre prévu | Contenu | Figures |
|---|---|---|
| Une mise en situation | Un travail de production sur de véritables données, minuté : 1 h 30. Rien n'y est un prérequis de la suite | |
| Une bibliothèque, un modèle complet | Une instance par emplacement du contrat : une vingtaine d'emplacements, répartis sur une dizaine d'acteurs. On réutilise les instances de la ConceptCar ; on duplique pour les nouvelles | 3.46, 3.47 |
| Une instance partagée | `MI_Peinture` habille la ConceptCar et la Yaris : la changer change les deux. C'est l'intérêt d'une bibliothèque, et sa limite | |
| Les verres de la Yaris | Des pièces à part, sans Nanite (chapitre 2) : un emplacement translucide ferait sortir toute la pièce de Nanite. Les verres translucides de la bibliothèque s'y posent | |
| Les plaques | L'emplacement *Plaque* n'a pas d'UV : `MI_Plaque` (blanc) donne le fond, et un décal porte un numéro fictif | 3.48 |
| La jante usinée | `T_Usinage` dessine des cercles centrés sur le coin de l'image ; l'origine de `SM_Jante` est au centre de la roue (décision 14) : la projection de côté y place ce coin, et les cercles tournent autour de l'axe | 3.49 |
| Le pneu : quand et pourquoi l'UV | Un marquage qui doit suivre le flanc, à un endroit précis : la marque inventée « TRL Touring », la dimension, la mention « OUTSIDE » (cette face se monte vers l'extérieur, quel que soit le côté). Les UV sont préparés dans Blender ; dans Unreal Engine, on s'en sert | |
| Voir les UV d'une pièce | Static Mesh Editor de `SM_Pneu`, bouton *UV*, canal 0. C'est un asset de la formation, pas d'Epic : on peut y poser le matériau | 3.50 |
| Le *Texture Sample* et la texture ORM | Il lit les UV du canal 0 par défaut ; R = *Ambient Occlusion*, G = *Roughness*, B = *Metallic* ; *sRGB* décoché | 3.51 |
| UV ou triplanaire | Le pneu porte un marquage placé ; le joint, une matière uniforme | 3.52 |
| Option : répéter la texture | *TexCoord* (`U` + clic), *UTiling* et *VTiling* | |

### 5:25 · La bibliothèque sur la Yaris (40 min)

**Nouveau :** aucune notion ; réinvestissement sur un modèle complet. **Déjà vu :** les instances, la duplication, Details, la recherche de l'Outliner.

**Lancement (2 min) :** « Mise en situation, 1 h 30 : vous habillez un modèle de production complet, celui d'un constructeur, avec votre bibliothèque. C'est le travail réel. Rien de ce que vous ferez ici n'est nécessaire pour la suite de la semaine. »

**Vous montrez (5 min) :**
- Ouvrez `L_Yaris`. Sélectionnez `Garnitures` : Details, rubrique *Materials*, une dizaine d'éléments, chacun avec le nom de son emplacement (*Plastique_Noir*, *Chrome*, *Joint_Caoutchouc*, *Plaque*, *Logo*, *Etrier*…). Les noms viennent du contrat du chapitre 2.
- `MI_Peinture` sur *Peinture* de `Carrosserie` : la Yaris prend le rouge cerise, vernie, et même la salissure du bas de caisse. Une instance partagée : la changer change aussi la ConceptCar.
- Une nouvelle instance, vite : `MI_Caoutchouc` > *Duplicate* > `MI_Joint_Caoutchouc`, posée sur les *Joint_Caoutchouc*.
- La recherche de l'Outliner (« Jante », « Frein ») sélectionne les quatre roues d'un coup.
- Les verres : `Vitrages`, `Glaces_Phares` et `Glaces_Feux_Arriere` sont des pièces à part, sans Nanite (chapitre 2). Nanite n'accepte que des matériaux opaques ou masqués : un seul emplacement translucide ferait sortir toute la pièce de Nanite, au profit d'un maillage de repli simplifié. Vos verres translucides s'y posent sans risque ; ceux de l'habitacle restent opaques.

**Ils font, en autonomie (33 min),** d'après le cahier CMF de la Yaris, dans cet ordre :
1. **Le socle :** *Peinture* (`Carrosserie`, et `Garnitures` s'il l'a), *Plastique_Noir*, *Chrome*, *Joint_Caoutchouc*, *Verre_Clair* et *Verre_Teinte* (`Vitrages`), *Interieur*, et `MI_Neutre_Provisoire` sur les trois émissifs : *Emissif_Feux_Jour* (`Phares`), *Emissif_Feux_Arriere* (`Feux_Arriere`), *Emissif_Ecran* (`Interieur`). Une phrase : « demain, vous ajouterez un groupe *Emission* à ce master, et toutes ses instances en hériteront » (décision 23).
2. **Puis :** *Reflecteur*, *Glace_Optique* (`Glaces_Phares`), *Feu_Rouge* (`Glaces_Feux_Arriere`), *Logo*, *Etrier*, *Disque_Frein*.

**Point de contrôle (à 6:05) :** le socle est habillé ; aucun emplacement du socle ne garde un matériau d'import. *Save All*.

**Points d'observation :**
- Le mauvais emplacement a reçu l'instance : vérifiez le nom de l'élément.
- Un verre translucide posé sur une pièce Nanite (`Carrosserie`, `Garnitures`, `Interieur`…) : la pièce entière sort de Nanite. Les verres de la Yaris sont sur `Vitrages`, `Glaces_Phares` et `Glaces_Feux_Arriere`, hors Nanite ; ceux de l'habitacle sont opaques, sur *Interieur* (décision 14).
- Un vitrage invisible d'un côté : c'est une simple surface ; cochez *Two Sided* dans `M_Verre` (à recaler sur le FBX reçu).
- Les emblèmes : un chrome ordinaire, `MI_Logo`, sur les emblèmes en géométrie, gardés tels quels (décision 14). On ne crée aucun logo.
- Un apprenant en retard s'en tient au socle ; le reste est dans `L_Yaris_Habillage_Corrige`.

### 6:05 · Les plaques et la jante usinée (15 min)

**Nouveau :** une projection centrée sur l'origine de la pièce. **Déjà vu :** le décal, la projection locale.

**Vous montrez (5 min) :**
- Les plaques : `MI_Plaque` (blanc 0,85, `Rugosite` 0,3) sur *Plaque* ; `MI_Decal_Plaque` avec `T_Decal_Plaque` ; un décal d'environ 52 × 11 cm sur chaque plaque, rattaché à `Garnitures`.
- La jante usinée : `MI_Jante`, `Texture_Rugosite` = `T_Usinage_R`, `Texture_Normale` = `T_Usinage_N`, `Taille` 100, `Teinte` 0,85, `Metallique` 1, `Rugosite` 0,7. Les stries de `T_Usinage` sont des cercles centrés sur le coin de l'image. L'origine de `SM_Jante` est au centre de la roue (décision 14) : avec une taille de 100 cm, la projection de côté place le coin de l'image sur cette origine, et les cercles tournent autour de l'axe. Sur la ConceptCar, un seul maillage, une seule origine : impossible de centrer des cercles sur quatre roues.

**Ils font, guidé (10 min) :** les plaques numérotées ; `MI_Jante` sur l'élément *Jante* des quatre `Jante_…` (recherche « Jante ») ; `MI_Disque_Frein` (`T_Usinage_R`, `Taille` 60) sur *Disque_Frein* s'il manque.

**Point de contrôle :** les deux plaques portent leur numéro, droit et lisible ; sur chaque jante, les cercles d'usinage sont centrés sur l'axe de la roue.

**Points d'observation :**
- Les cercles sont décentrés : l'origine de la jante n'est pas au centre de la roue, contrairement au contrat. Signalez-le ; repli : laissez les textures vides, pour un aluminium lisse.
- La jante d'origine est une jante peinte sur vos images de référence : gardez `MI_Jante` sans textures, `Teinte` 0,6 (à recaler sur le modèle reçu).
- Le numéro déborde sur le bouclier : la boîte du décal est trop profonde.

### 6:20 · Le pneu en UV (30 min)

**Nouveau :** les UV d'une pièce, le *Texture Sample*, la texture ORM. **Déjà vu :** l'import de textures, le Material Editor.

La séquence tient en 30 minutes, sans théorie du dépliage et sans allonger. Le message : les UV se préparent dans le logiciel de modélisation ; Unreal Engine s'en sert. Le pneu est la seule pièce de la Yaris dont les UV sont garantis (décision 14).

**Vous montrez (8 min) :**
- Double-clic sur `SM_Pneu` (`Yaris/Polygonal/`) : le Static Mesh Editor. Le bouton *UV*, canal 0 : la bande de roulement et les deux flancs, dépliés dans Blender. « On ne déplie rien ici. On vérifie que les UV existent. »
- Pourquoi des UV ici : le marquage du flanc (la marque inventée « TRL Touring », la dimension, la mention « OUTSIDE ») doit suivre le flanc, à un endroit précis. « OUTSIDE » : cette face se monte vers l'extérieur, quel que soit le côté ; elle reste donc juste sur les quatre roues, alors qu'une flèche de rotation serait à l'envers à droite. Une projection triplanaire ne sait pas faire cela.
- Importer `pneu_uv\` dans `Textures/` : `T_Pneu_BC`, `T_Pneu_N`, `T_Pneu_ORM`, produites par le script du chapitre 2. `T_Pneu_ORM` : R = *Ambient Occlusion*, G = *Roughness*, B = *Metallic* (noir partout). *sRGB* décoché.
- Créer `M_Pneu_UV` dans `Materials/Master/`. Glisser les trois textures dans le graphe : trois *Texture Sample*, qui lisent les UV du canal 0 sans réglage. `T_Pneu_BC` vers *Base Color*, `T_Pneu_N` vers *Normal*, R, G et B de `T_Pneu_ORM` vers *Ambient Occlusion*, *Roughness* et *Metallic*.
- *Apply*, *Save*. Les quatre pneus partagent `SM_Pneu`, un asset de la formation : on pose le matériau une fois dans son Static Mesh Editor, rubrique *Material Slots*, emplacement *Pneu*, et les quatre roues le reçoivent. « Sur la ConceptCar, jamais : son maillage est un asset d'Epic. »

**Ils font, guidé (17 min),** d'après « Recette · Le pneu en UV » : les mêmes gestes.

**Ils font, en autonomie (4 min) :** comparer le pneu en UV et le joint en projection triplanaire ; lire le marquage des deux côtés de la voiture ; enregistrer.

**Quiz (1 min) :** dans une texture ORM, le canal de la rugosité.

**Point de contrôle :** le marquage se lit sur chaque flanc extérieur, droit et à l'endroit, des deux côtés de la voiture.

**Points d'observation :**
- Le marquage est en miroir à droite : le pneu droit a une échelle négative. Le contrat (décision 10) l'interdit ; signalez-le et prenez le paquet de secours de la Yaris.
- Le bouton *UV* ne montre rien : le pneu a été importé sans UV ; prenez le paquet de secours de la Yaris.
- Le pneu est trop brillant : la sortie G de l'ORM ne va pas dans *Roughness*, ou *sRGB* est coché.
- `M_Pneu_UV` n'a pas de paramètre et se pose sans instance : la pièce est unique. Le défi ★ en fait une instance `MI_Pneu`.

### 6:50 · La revue (5 min)

Chacun fait le tour de sa Yaris devant son voisin : aucun emplacement du socle ne garde un matériau d'import ; les trois émissifs portent `MI_Neutre_Provisoire`. *Save All*. **En solo :** l'apprenant compare son écran à la figure 3.47, et le formateur commente.

### Quiz de la section 6

1. « Dans une texture ORM, quel canal porte la rugosité ? » G ; leurres : R, B, A.
2. « Quand préférer la projection UV à la projection triplanaire ? » Pour un marquage qui doit suivre la forme, sur une pièce aux UV préparés en amont ; leurres : toujours, pour un caoutchouc uni, pour une pièce CAO.
3. « Pourquoi les cercles d'usinage de la jante de la Yaris tournent-ils autour de l'axe de la roue ? » La projection se fait dans le repère de la pièce, dont l'origine est au centre de la roue ; leurres : la jante a des UV, un décal les centre, `Taille` vaut 100.
4. « Pourquoi les vitrages de la Yaris sont-ils des pièces à part, sans Nanite ? » Nanite n'accepte que des matériaux opaques ou masqués : un emplacement translucide ferait sortir toute la pièce de Nanite ; leurres : le verre n'a pas d'UV, Substrate refuse le verre, Lumen ne voit pas les verres.

### Défi fil rouge de la section 6 (encart CAUTION)

Habillez chaque emplacement du contrat. ★ : transformez les trois textures de `M_Pneu_UV` en paramètres, puis créez l'instance `MI_Pneu` et posez-la à la place du matériau ; la poussière de frein sur `MI_Jante` (`Usure` 0,3, brun sombre). ★★ : une version dépolie du feu rouge (`Rugosite` 0,3), pour comparer ; ou un vitrage physiquement teinté, avec le *Shading Model* *Thin Translucent* et le nœud *Thin Translucent Material*.

**Variante sans la Yaris** (archive protégée indisponible) : les paliers de la ConceptCar, dans `L_Plateau` : le coloris B, le carbone nu, la bande de livrée en décal, les paillettes sous le vernis. Chacun est posé à l'essai, comparé, puis retiré ; `MI_Peinture` reste sur `CarPaint`.

## Tour des postes, bilan et passerelle · 6:55 (5 min)

- **Tour des postes (2 min) :** les écrans sur la ConceptCar, puis sur la Yaris. **En solo :** le formateur commente l'écran de l'apprenant, en le comparant aux corrigés.
- **Une question orale (1 min) :** « Pourquoi la vitre de la ConceptCar reste-t-elle un verre fumé opaque ? »
- **Passerelle (2 min) :** « Demain, la ConceptCar habillée reçoit trois éclairages : sur le plateau, dans un studio photo, au bord d'un parc. Vos matériaux y seront jugés sous d'autres lumières : c'est là que le PBR montre son intérêt. Les feux et l'écran de la Yaris s'allumeront. » Vérifiez que chacun a fait *Save All*, et que `L_Plateau` ne contient ni grille, ni cube, ni témoin.
- **Pour aller plus loin :** les quiz du chapitre 3 dans l'application et les défis, qui servent aussi d'exercices complémentaires.

## Les deux fils du chapitre

### La ConceptCar au début du chapitre

L'état de fin du chapitre 2, d'après le découpage (« L'état des deux fils », décisions 24 et 25) :
- `L_Plateau` tel que livré par le projet de base remasterisé (v3.1) : le mur du formateur, un carré fermé à coins arrondis d'environ 21 × 21 m et 3 m de haut ; un sol d'au moins 40 × 40 m ; l'*HDRI Backdrop* avec un ciel de jour, `ostrich_road_4k` (à valider) ; `PPV_Global` à la convention de la décision 9, en exposition de plein jour (compensation vers −4, EV100 effectif vers 14, à relever) ; la ConceptCar à l'origine, sans rotation, l'avant vers +X, le flanc gauche vers −Y ;
- l'acteur `ConceptCar` : `SM_AutomotiveTP_Car` (`/Game/ConceptCar/Car/`), un seul maillage, sans Nanite, d'environ 439 × 205 × 148 cm et 125 000 triangles, sans roues séparées, ni hiérarchie, ni phares ;
- ses cinq emplacements avec les matériaux d'Epic : `CarPaint` (`MI_CarPaint`, instance de `M_CarPaint`, une peinture en *Clear Coat*), `Plastic_Black_FullGloss`, les vitrages (`M_Glass`, opaque, noir brillant), `Plastic_Black_Matte`, les plastiques noirs mats (`M_TireRubber`), `Metal` (`M_Metal`, un métal sombre en trois constantes), `TireRubber` (`M_TireRubber`) ;
- un canal d'UV, de qualité inconnue : on ne compte pas dessus. Son pivot est au sol, centré en largeur, à environ 12 cm du milieu en longueur (décision 10, à confirmer par la recette).

### Le cahier CMF de la ConceptCar

Une instance par emplacement, dans `Materials/Instances/`. Valeurs indicatives : l'apprenant compose sa propre gamme. Les tailles et les hauteurs sont en centimètres.

| Emplacement ou acteur | Instance | Parent | Réglages indicatifs | Séquence |
|---|---|---|---|---|
| `CarPaint` | `MI_Peinture` | `M_Master` | `Teinte` rouge cerise (0,45 ; 0,02 ; 0,03) ; `Metallique` 0 puis 0,6 ; `Rugosite` 0,4 ; `Usure` 0,7, `Hauteur_Usure` 30, `Fondu_Usure` 20 ; `Vernis` 1, `Rugosite_Vernis` 0,02 | 1:05 ; 3:30 ; 3:55 |
| `Plastic_Black_FullGloss` (les vitrages) | `MI_Verre_Fume` | `M_Master` | `Teinte` 0,02 ; `Metallique` 0 ; `Rugosite` 0,02. Opaque, comme le `M_Glass` d'Epic | 1:05 ; 4:25 |
| `Plastic_Black_Matte` (les plastiques noirs mats) | `MI_Plastique_Noir` | `M_Master` | `T_Grain_R`, `T_Grain_N` ; `Taille` 2 ; `Teinte` 0,03 ; `Rugosite` 0,6 | 1:05 ; 2:45 |
| `Metal` | `MI_Alu_Brosse` | `M_Master` | `T_Brosse_R`, `T_Brosse_N` ; `Taille` 20 ; `Teinte` 0,85 ; `Metallique` 1 ; `Rugosite` 0,35 ; `Usure` 0,4, `Teinte_Usure` (0,12 ; 0,09 ; 0,07), `Rugosite_Usure` 0,8, `Hauteur_Usure` 70, `Fondu_Usure` 20 ; option `Anisotropie` 0,5 | 1:05 ; 2:45 ; 3:30 ; 4:15 |
| `TireRubber` | `MI_Caoutchouc` | `M_Master` | `T_Caoutchouc_BC`, `_R`, `_N` ; `Taille` 10 ; `Teinte` 1 ; `Rugosite` 1 ; `Usure` 0,3, `Teinte_Usure` (0,25 ; 0,22 ; 0,18) | 1:05 ; 2:45 ; 3:30 |
| Flancs gauche et droit (décals rattachés à `ConceptCar`) | `MI_Decal_Marquage` | `M_Decal` | `T_Decal_Marquage`, environ 60 × 8 cm, derrière la roue avant | 3:00 |
| `CarPaint`, à l'essai (★) | `MI_Peinture_B` | `M_Master` | Duplication de `MI_Peinture` : gris platine (0,35 ; 0,36 ; 0,38), `Metallique` 0,7. Comparé, puis retiré | 3:55 |
| `CarPaint`, à l'essai (★★) | `MI_Carbone` | `M_Master` | `T_Carbone_BC`, `_R`, `_N` ; `Taille` 2 ; `Teinte` 1 ; `Vernis` 1 ; `Rugosite_Vernis` 0,02. Le « coloris C, carbone nu ». Comparé, puis retiré | défi 4 |
| `CarPaint`, à l'essai | `M_Essai_Substrate` | (matériau) | `SMF_Coated` sur *Front Material* : rouge cerise, *Metallic* 0,6, *Roughness* 0,4, *Coat Roughness* 0,02. Comparé, puis retiré | 5:05 |
| Témoin de verre, supprimé ensuite | `MI_Verre_Clair`, `MI_Verre_Teinte` | `M_Verre` | Clair : `Teinte` 1, `Opacite` 0,1, `Rugosite` 0. Teinté : `Teinte` 0,1, `Opacite` 0,6, `Rugosite` 0,02 | 4:25 |
| `ConceptCar` | `MI_Chrome` (défi ★ de la section 1) | `M_Master` | `Teinte` 0,9 ; `Metallique` 1 ; `Rugosite` 0,03. Essayée, puis gardée pour la Yaris | défi 1 |

### La Yaris au début de la mise en situation

L'état de fin du chapitre 2, d'après le découpage (décisions 10 et 14) :
- la Yaris importée et rangée dans `/Game/TRL01/Yaris/`, posée dans `L_Yaris`, né de `L_Plateau` : elle prend la place de la ConceptCar sur le même plateau ;
- la racine `TRL01_Yaris`, au sol, au centre de l'empattement ; X vers l'avant, Y vers la droite, Z vers le haut, échelle 1 ;
- les acteurs `Carrosserie`, `Garnitures` (dont les deux étriers avant, les deux plaques vierges de 520 × 110 mm et les emblèmes), `Vitrages`, `Phares`, `Glaces_Phares`, `Feux_Arriere`, `Glaces_Feux_Arriere`, `Interieur`, chacun avec un seul maillage `SM_…` ; les roues `Roue_AVG`, `Roue_AVD`, `Roue_ARG`, `Roue_ARD`, chacune avec `Pneu_…`, `Jante_…` (la jante d'origine, visible) et `Frein_…` (disque à l'avant, tambour à l'arrière) ;
- Nanite actif sauf sur `Vitrages`, `Glaces_Phares` et `Glaces_Feux_Arriere` ; aucun emplacement transparent dans une pièce Nanite ;
- les pièces qui tournent (`SM_Pneu`, `SM_Jante`, `SM_Frein_Avant`, `SM_Frein_Arriere`) ont leur origine au centre de la roue, axe selon Y, face extérieure vers −Y ;
- les emplacements de matériaux aux noms imposés, avec les matériaux provisoires de l'import ;
- `SM_Pneu` avec ses UV garantis ; aucune autre pièce ne sert d'UV.

### Le cahier CMF de la Yaris

Une instance par emplacement de la décision 14, dans `Materials/Instances/`. Ce ne sont pas des données du constructeur : elles restent dans `TRL01/Materials/` (découpage, « Le projet des apprenants »).

| Emplacement | Instance | Parent | Réglages indicatifs | Séquence |
|---|---|---|---|---|
| *Peinture* (`Carrosserie`, et `Garnitures` s'il l'a) | `MI_Peinture` | `M_Master` | Partagée avec la ConceptCar : rouge cerise vernie, bas de caisse sali | 5:25 |
| *Plastique_Noir* | `MI_Plastique_Noir` | `M_Master` | Celle de la ConceptCar : `T_Grain_R`, `T_Grain_N` ; `Taille` 2 ; `Teinte` 0,03 ; `Rugosite` 0,6 | 5:25 |
| *Chrome* (`Garnitures`, `Phares`) | `MI_Chrome` | `M_Master` | `Teinte` 0,9 ; `Metallique` 1 ; `Rugosite` 0,03 | 5:25 |
| *Joint_Caoutchouc* | `MI_Joint_Caoutchouc` | `M_Master` | Duplication de `MI_Caoutchouc` ; `Usure` 0 | 5:25 |
| *Verre_Clair* (`Vitrages`) | `MI_Verre_Clair` | `M_Verre` | Celle du témoin | 5:25 |
| *Verre_Teinte* (`Vitrages`) | `MI_Verre_Teinte` | `M_Verre` | Celle du témoin | 5:25 |
| *Interieur* | `MI_Interieur` | `M_Master` | `T_Grain_R`, `T_Grain_N` ; `Taille` 3 ; `Teinte` 0,05 ; `Rugosite` 0,7 | 5:25 |
| *Emissif_Feux_Jour* (`Phares`), *Emissif_Feux_Arriere* (`Feux_Arriere`), *Emissif_Ecran* (`Interieur`) | `MI_Neutre_Provisoire` | `M_Master` | `Teinte` 0,05 ; `Metallique` 0 ; `Rugosite` 0,5. Remplacée au chapitre 4 | 5:25 |
| *Reflecteur* (`Phares`, `Feux_Arriere`) | `MI_Reflecteur` | `M_Master` | Duplication de `MI_Chrome` : `Teinte` 0,85 ; `Rugosite` 0,1 | 5:25 |
| *Glace_Optique* (`Glaces_Phares`) | `MI_Glace_Optique` | `M_Verre` | `Teinte` 1 ; `Opacite` 0,1 ; `T_Prismes_N` ; `Taille` 1 | 5:25 |
| *Feu_Rouge* (`Glaces_Feux_Arriere`) | `MI_Feu_Rouge` | `M_Verre` | `Teinte` (0,6 ; 0,02 ; 0,02) ; `Opacite` 0,5 ; `Rugosite` 0,05. Non émissif | 5:25 |
| *Logo* (`Garnitures`) | `MI_Logo` | `M_Master` | `Teinte` 0,9 ; `Metallique` 1 ; `Rugosite` 0,05. Un chrome ordinaire sur les emblèmes en géométrie, gardés tels quels | 5:25 |
| *Etrier* (`Garnitures`) | `MI_Etrier` | `M_Master` | `Teinte` rouge vif (0,5 ; 0,01 ; 0,01) ; `Rugosite` 0,35 ; `Vernis` 1 | 5:25 |
| *Disque_Frein* (`SM_Frein_Avant`, `SM_Frein_Arriere`) | `MI_Disque_Frein` | `M_Master` | `T_Usinage_R` ; `Taille` 60 ; `Teinte` 0,35 ; `Metallique` 1 ; `Rugosite` 0,7 | 5:25 ; 6:05 |
| *Plaque* (`Garnitures`, deux plaques vierges) | `MI_Plaque` | `M_Master` | `Teinte` 0,85 ; `Rugosite` 0,3 ; numéro par décal | 6:05 |
| Plaques avant et arrière (décals rattachés à `Garnitures`) | `MI_Decal_Plaque` | `M_Decal` | `T_Decal_Plaque`, environ 52 × 11 cm | 6:05 |
| *Jante* (`SM_Jante`, la jante d'origine) | `MI_Jante` | `M_Master` | `T_Usinage_R`, `T_Usinage_N` ; `Taille` 100 ; `Teinte` 0,85 ; `Metallique` 1 ; `Rugosite` 0,7 ; ★ `Usure` 0,3, `Teinte_Usure` (0,12 ; 0,09 ; 0,07) | 6:05 |
| *Pneu* | `M_Pneu_UV` (défi ★ : `MI_Pneu`) | (matériau) | `T_Pneu_BC`, `T_Pneu_N`, `T_Pneu_ORM`, en UV | 6:20 |

Dix-neuf emplacements, dix-sept instances ou matériaux : les trois émissifs partagent `MI_Neutre_Provisoire`. `MI_Peinture` et `MI_Plastique_Noir` sont partagées avec la ConceptCar ; `MI_Verre_Clair` et `MI_Verre_Teinte` viennent du témoin.

### Ce que l'apprenant a en main en fin de chapitre

Le projet `TRL01_Imagerie`, point de départ du chapitre 4 :
- **le fil principal :** `L_Plateau`, avec la ConceptCar habillée (coloris A) et ses deux décals rattachés. Ni grille, ni cube, ni témoin : le niveau est propre, et les niveaux du chapitre 4 en naîtront par *Save Current Level As* ;
- dans `/Game/TRL01/Materials/` : `Master/` (`M_Master`, `M_Verre`, `M_Decal`, `M_Pneu_UV`, plus les masters de secours fournis), `Instances/` (les instances de la ConceptCar et de la Yaris), `Functions/` (les trois fonctions fournies), `Demo/` (la grille fournie), et les `M_Essai_` ;
- les textures dans `Textures/`, les décals et leurs textures dans `Decals/` ;
- des textures en projection locale et des décals rattachés : la ConceptCar est prête pour sa tournette ;
- **la mise en situation :** `L_Yaris`, avec la Yaris habillée ; les trois emplacements émissifs en `MI_Neutre_Provisoire`.

Les paquets de fin de chapitre, `TRL01_ch4_secours.zip` (public) et `TRL01_ch4_secours_yaris.7z` (protégé), contiennent cet état et les corrigés `L_Habillage_Corrige` et `L_Yaris_Habillage_Corrige`.

## Fichiers d'exercice

Ce plan spécifie les fichiers ; il n'en produit aucun. La production viendra ensuite, par scripts rejouables (Blender pour les textures, éditeur d'Unreal Engine pour les assets `.uasset`). L'usage du MCP Unreal Engine est à discuter avec le formateur.

**Deux séries de paquets, une par fil (décision 6).**
- **Publics,** dans la release `exercices` : `TRL01_ch3_outils.zip`, `TRL01_ch3_textures.zip`, `TRL01_ch3_secours.zip` (produit avec le chapitre 2) et `TRL01_ch4_secours.zip`.
- **Protégés,** parce qu'ils contiennent la Yaris : `TRL01_ch3_secours_yaris.7z` (produit avec le chapitre 2) et `TRL01_ch4_secours_yaris.7z`. Ce sont des archives 7z chiffrées en AES-256, noms de fichiers chiffrés, avec le mot de passe de la semaine, donné par le formateur en séance et écrit nulle part. Elles sont hébergées sur le dossier Google Drive de la formation ; les textes portent le lien provisoire `https://drive.google.com/drive/folders/TRL01_YARIS_A_DEFINIR`. Leur description le dit : « Archive protégée : le formateur vous donne le mot de passe en séance. » Un paquet protégé se copie après le paquet public du même chapitre, dont il utilise les matériaux ; si le fil principal de l'apprenant est à jour, il se copie seul.

### Où trouver le corrigé, exercice par exercice

Le chapitre est cumulatif : `M_Master` grandit toute la journée. Les outils du jour fournissent donc `M_Master_Secours`, le master complet ; on y rattache ses instances par Details > *Parent*, sans rien perdre.

| Exercice ou atelier | Moment du minutage | Fichier de travail | Où se trouve le corrigé |
|---|---|---|---|
| Installer les outils | 0:00 à 0:15 | Projet de l'apprenant ; `TRL01_ch3_outils.zip` ; secours : `TRL01_ch3_secours.zip` | Sans objet |
| Canaux PBR | 0:15 | `BP_Grille_PBR` (fiche A) ; matériaux d'Epic | Sans objet |
| Premier matériau, paramètres | 0:30 à 1:05 | `M_Master` de l'apprenant | `M_Master_Secours` ; `L_Habillage_Corrige` |
| Instances, cinq emplacements | 1:05 à 1:30 | `L_Plateau` | `L_Habillage_Corrige` : instances suffixées `_Corrige` |
| Import des textures | 1:45 à 2:00 | `TRL01_ch3_textures.zip`, dossier `triplanaires\` (fiche B) | Les réglages attendus sont dans la fiche B |
| Projection triplanaire, lecture guidée | 2:00 à 2:25 | Cube de *Place Actors*, `M_Essai_Triplanaire` ; CTC-02 (démonstration) | `L_Habillage_Corrige` : le cube d'essai et `M_Essai_Triplanaire_Corrige` |
| Master triplanaire | 2:25 à 2:45 | `M_Master` | `M_Master_Secours` |
| Finitions de la ConceptCar | 2:45 à 3:00 | `L_Plateau` | `L_Habillage_Corrige` |
| Décals | 3:00 à 3:30 | Dossier `decals\` (fiche B) | `L_Habillage_Corrige` : décals rattachés |
| Usure | 3:30 à 3:55 | `M_Master` | `M_Master_Secours` ; `L_Habillage_Corrige` |
| Vernis, métal brossé | 3:55 à 4:25 | `M_Master` | `M_Master_Secours` ; `L_Habillage_Corrige` |
| Verre | 4:25 à 4:50 | `M_Verre`, témoin de verre | `M_Verre_Secours` ; `L_Habillage_Corrige` : le témoin, en verre clair et en verre teinté |
| Aperçu de Substrate | 5:05 à 5:25 | `M_Essai_Substrate` | `L_Habillage_Corrige` : une sphère en `M_Substrate_Peinture_Corrige` |
| Mise en situation : bibliothèque, plaques, jante | 5:25 à 6:20 | `L_Yaris` ; secours : `TRL01_ch3_secours_yaris.7z` | `L_Yaris_Habillage_Corrige` |
| Mise en situation : pneu en UV | 6:20 à 6:50 | Dossier `pneu_uv\` (fiche B) ; `SM_Pneu` du chapitre 2 | `L_Yaris_Habillage_Corrige` : `M_Pneu_UV_Corrige` |
| Fin du chapitre | 7:00 | Projet de l'apprenant | `TRL01_ch4_secours.zip` (fiche C) et `TRL01_ch4_secours_yaris.7z` (fiche D) |

### Les fiches de construction

| Fiche | Fichier | Moment du minutage |
|---|---|---|
| A | `TRL01_ch3_outils.zip` (public) : fonctions fournies, masters de secours, grille PBR | Ouverture ; démo de 0:15 ; secours toute la journée |
| B | `TRL01_ch3_textures.zip` (public) : textures à importer, en trois dossiers | 1:45, 3:00, 6:05, 6:20 |
| C | `TRL01_ch4_secours.zip` (public) : fil principal à la fin du chapitre 3 et corrigé `L_Habillage_Corrige` | Fin du chapitre ; secours du chapitre 4 |
| D | `TRL01_ch4_secours_yaris.7z` (protégé) : Yaris habillée et corrigé `L_Yaris_Habillage_Corrige` | Fin du chapitre ; secours du chapitre 4 |
| — | `TRL01_ch3_secours.zip` (public) et `TRL01_ch3_secours_yaris.7z` (protégé) : l'état de fin du chapitre 2 | Ouverture et pause de 4:50. Produits avec le chapitre 2 |

**Dans l'application :** six modules ressource. En section 1 : `TRL01_ch3_outils.zip` et `TRL01_ch3_secours.zip` ; en section 2 : `TRL01_ch3_textures.zip` ; en section 6 : `TRL01_ch3_secours_yaris.7z` ; en fin de chapitre : `TRL01_ch4_secours.zip` et `TRL01_ch4_secours_yaris.7z`.

### Règles communes

- Unreal Engine 5.8, projet de base `TRL01_Imagerie`, Substrate actif.
- Unités : centimètres. Les tailles de projection et les hauteurs d'usure sont en centimètres.
- Les paquets d'assets (fiches A, C et D) contiennent un dossier `TRL01/` à copier dans `Content/`, éditeur fermé. La fiche A ne contient que des assets nouveaux.
- **Aucun contenu d'Epic ni de Fab dans nos archives :** ni la ConceptCar, ni le cyclo. Nos niveaux y font référence ; la consigne de préparation les rétablit.
- Les assets propres au corrigé portent le suffixe `_Corrige`.
- Les textures sont livrées en images à importer, nommées comme leur asset. Les normales sont au format DirectX.
- Chaque archive contient un `LISEZ-MOI.txt` : l'emplacement de copie, le contenu, les licences, le corrigé, et l'ordre de copie pour les paquets protégés.

### Fiche A · `TRL01_ch3_outils.zip`

**Rôle :** les outils du jour, copiés à l'ouverture. Public, dans la release `exercices`. La version 3 en retire le studio d'observation (`BP_Observation`, `HDR_White_Home_Studio`, `Lighting/Observation/`, `L_Observation`) : le plateau en tient lieu (décision 17).

**Contenu, à copier dans `Content/` :**

| Chemin | Asset | Contenu |
|---|---|---|
| `TRL01/Materials/Functions/` | `MF_Triplanaire_Local` | Entrées : `Texture` (*Texture Object*, défaut `WhiteSquareTexture`), `Taille` (cm, 20), `Contraste` (1). Sorties : `Couleur` (RGB) et `R`. Construite à découvert, pour la lecture guidée, en quatre zones commentées en français, de gauche à droite : 1. *Local Position* (la position dans le repère de la pièce) ; 2. la position divisée par `Taille`, trois paires de coordonnées (YZ, XZ, XY) et trois lectures de la texture ; 3. le mélange : la normale du sommet passée en espace local (*Transform*, de *World* à *Local*, ou *Pre-Skinned Local Normal*), sa valeur absolue élevée à la puissance `Contraste`, normalisée, puis les trois lectures pondérées ; 4. les sorties. Même calcul que *WorldAlignedTexture*. Inchangée en v3 |
| `TRL01/Materials/Functions/` | `MF_Triplanaire_Local_Normale` | Même structure. Chaque lecture de la carte de normales est réorientée selon l'axe de sa projection avant le mélange, puis le résultat passe de l'espace local à l'espace tangent (*Transform*). Sortie : `Normale`, à brancher sur *Normal* (*Tangent Space Normal*, réglage par défaut). Inchangée en v3 |
| `TRL01/Materials/Functions/` | `MF_Degrade_Hauteur` | Entrées : `Hauteur` (cm), `Fondu` (cm). Sortie : `Masque` = saturation de (`Hauteur` − Z de *Local Position*) ÷ `Fondu`. Vaut 1 sous la hauteur, 0 au-dessus. En espace objet, comme les fonctions triplanaires (décision 8) : la hauteur se mesure depuis l'origine de la pièce, au sol pour la ConceptCar et pour la `Carrosserie` de la Yaris. La salissure suit ainsi la voiture, sur sa tournette comme sur un podium. Pour une pièce dont l'origine n'est pas au sol (les roues de la Yaris, centrées sur l'axe), on laisse `Hauteur_Usure` à 10 000 |
| `TRL01/Materials/Master/` | `M_Master_Secours` | Le master complet de fin de journée (tableau ci-dessous) |
| `TRL01/Materials/Master/` | `M_Verre_Secours`, `M_Decal_Secours` | Les masters du verre et des décals, complets |
| `TRL01/Materials/Demo/` | `BP_Grille_PBR` | Un Blueprint d'acteur, sans logique : douze sphères de Ø 20 cm, en deux rangées de six, espacées de 30 cm, à 60 cm du sol, la racine au sol. Rangée arrière : *Metallic* 1 ; rangée avant : *Metallic* 0. De gauche à droite : *Roughness* 0 ; 0,1 ; 0,25 ; 0,5 ; 0,75 ; 1. *Base Color* 0,8. Encombrement : environ 180 × 60 cm. Il se glisse à côté du flanc gauche de la ConceptCar (vers 0 ; −400 ; 0 cm), rangées parallèles à X, puis se supprime |
| `TRL01/Materials/Demo/` | `M_Demo_Grille`, `MI_Demo_Grille_01` à `_12` | Le matériau des sphères (*Base Color*, *Metallic*, *Roughness* en paramètres) et ses douze instances |

`Materials/Demo/` est un sous-dossier propre au chapitre 3, qui s'ajoute à `Master/`, `Instances/` et `Functions/` (découpage, « L'arborescence »).

**Le master de la journée** (référence pour `M_Master_Secours` et le corrigé) :

| Groupe | Paramètre | Type | Défaut | Branché sur |
|---|---|---|---|---|
| `1 Couleur` | `Teinte` | *Vector Parameter* | 0,5 ; 0,5 ; 0,5 | *Multiply* avec la couleur projetée |
| `1 Couleur` | `Texture_Couleur` | *Texture Object Parameter* | `WhiteSquareTexture` | `MF_Triplanaire_Local` |
| `2 Surface` | `Metallique` | *Scalar Parameter* (0 à 1) | 0 | *Metallic* |
| `2 Surface` | `Rugosite` | *Scalar Parameter* (0 à 1) | 0,5 | *Multiply* avec la sortie `R` de la rugosité projetée |
| `2 Surface` | `Texture_Rugosite` | *Texture Object Parameter* | `WhiteSquareTexture` | `MF_Triplanaire_Local` |
| `2 Surface` | `Texture_Normale` | *Texture Object Parameter* | `FlatNormal` | `MF_Triplanaire_Local_Normale` → *Normal* |
| `3 Projection` | `Taille` | *Scalar Parameter* (cm) | 20 | Les trois projections |
| `4 Usure` | `Usure` | *Scalar Parameter* (0 à 1) | 0 | Le masque, puis *Alpha* des deux *Lerp* |
| `4 Usure` | `Texture_Usure` | *Texture Object Parameter* | `WhiteSquareTexture` dans le secours ; `T_Salissure_Mask` chez l'apprenant | `MF_Triplanaire_Local` |
| `4 Usure` | `Taille_Usure` | *Scalar Parameter* (cm) | 30 | La projection du masque |
| `4 Usure` | `Hauteur_Usure`, `Fondu_Usure` | *Scalar Parameter* (cm) | 10 000 ; 30 | `MF_Degrade_Hauteur` |
| `4 Usure` | `Teinte_Usure` | *Vector Parameter* | 0,35 ; 0,30 ; 0,25 | *B* du *Lerp* de la couleur → *Base Color* |
| `4 Usure` | `Rugosite_Usure` | *Scalar Parameter* | 0,9 | *B* du *Lerp* de la rugosité → *Roughness* |
| `5 Vernis` | `Vernis` | *Scalar Parameter* (0 à 1) | 0 | × (1 − masque) → *Clear Coat* |
| `5 Vernis` | `Rugosite_Vernis` | *Scalar Parameter* (0 à 1) | 0,03 | *Clear Coat Roughness* |
| `6 Anisotropie` | `Anisotropie` | *Scalar Parameter* (−1 à 1) | 0 | *Anisotropy* (option) |

*Shading Model* : *Clear Coat*. *Blend Mode* : *Opaque*. *Material Domain* : *Surface*. L'entrée *Emissive Color* reste vide au chapitre 3. Au chapitre 4, on rouvre `M_Master` et l'on y ajoute le groupe `7 Emission`, après `6 Anisotropie` : `Couleur_Emission` et `Intensite_Emission`, à 0 par défaut (décision 23).

`M_Verre_Secours` : *Translucent*, *Surface ForwardShading*, *Index Of Refraction From F0* ; `Teinte`, `Opacite` (0,2), `Rugosite` (0,02), `Texture_Normale` (`FlatNormal`), `Taille` (1). `M_Decal_Secours` : *Deferred Decal*, *Translucent*, `Texture_Decal` (RGB → *Base Color*, A → *Opacity*), `Rugosite` (0,3).

**Comment le produire :** dans un projet UE 5.8 issu du projet de base, par un script Python d'éditeur rejouable (`tool/exercices_ch3/`) : fonctions, masters, Blueprint et matériaux de démonstration. Rien ne vient d'Epic.

**Contrôles :**
- La copie dans un projet de fin du chapitre 2 n'écrase rien.
- Les deux fonctions : un cube qui tourne garde sa texture, en couleur comme en relief ; le résultat égale celui de *WorldAlignedTexture* à l'arrêt.
- `M_Master_Secours` : une instance rattachée garde ses valeurs.
- `MF_Degrade_Hauteur` : la ConceptCar montée de 10 cm garde sa salissure à la même hauteur sur la caisse.
- `BP_Grille_PBR` à côté de la ConceptCar, sur `L_Plateau` tel que livré : les douze sphères lisibles sous le ciel de jour du plateau, en exposition de plein jour, sans réglage d'éclairage.

### Fiche B · `TRL01_ch3_textures.zip`

**Rôle :** les images à importer, en trois dossiers. Public. La version 3 y ajoute seulement `T_Brosse_R` et `T_Brosse_N`, pour l'aluminium brossé de la ConceptCar.

| Dossier | Fichier | Contenu | Définition | Source et licence | Réglage attendu |
|---|---|---|---|---|---|
| `triplanaires\` | `T_Damier_BC.png` | Damier de 10 × 10 cases numérotées | 1024 px | Maison | *sRGB*, *Default* |
| `triplanaires\` | `T_Brosse_R.png`, `T_Brosse_N.png` | Aluminium brossé : stries fines et irrégulières, rectilignes, parallèles à l'horizontale de l'image (axe U), raccordées en répétition ; échantillon de 20 cm. Rugosité entre 0,6 et 1 environ : la rugosité finale vaut la texture multipliée par `Rugosite` | 2048 px | Maison, par script | R *Masks* ; N *Normalmap* |
| `triplanaires\` | `T_Grain_R.png`, `T_Grain_N.png` | Grain de plastique injecté | 1024 px | Maison | R *Masks* ; N *Normalmap* |
| `triplanaires\` | `T_Caoutchouc_BC.jpg`, `T_Caoutchouc_R.png`, `T_Caoutchouc_N.png` | Caoutchouc fin (échantillon d'environ 10 cm) | 1024 px | Lot CC0 de Poly Haven ou d'ambientCG, choisi à la production ; normale DirectX | BC *sRGB* ; R *Masks* ; N *Normalmap* |
| `triplanaires\` | `T_Usinage_R.png`, `T_Usinage_N.png` | Stries d'usinage concentriques, centrées sur le coin de l'image et raccordées en répétition ; pas d'environ 2 mm pour une tuile de 100 cm | 2048 px | Maison, par script | R *Masks* ; N *Normalmap* |
| `triplanaires\` | `T_Carbone_BC.png`, `T_Carbone_R.png`, `T_Carbone_N.png` | Armure sergé 2/2, 4 × 4 mèches par tuile (défi ★★) | 1024 px | Maison | BC *sRGB* ; R *Masks* ; N *Normalmap* |
| `triplanaires\` | `T_Salissure_Mask.png` | Masque de salissure, en niveaux de gris, contrasté | 1024 px | Lot CC0 ou maison | *Masks (no sRGB)* |
| `triplanaires\` | `T_Prismes_N.png` | Prismes d'optique (coussins hexagonaux de 5 mm), pour la glace des phares de la Yaris | 512 px | Maison | *Normalmap* |
| `triplanaires\` | `T_Paillettes_N.png` | Paillettes de peinture métallisée (défi ★★) | 512 px | Maison | *Normalmap* |
| `pneu_uv\` | `T_Pneu_BC.png`, `T_Pneu_N.png`, `T_Pneu_ORM.png` | Le marquage du flanc (marque inventée « TRL Touring », dimension, mention « OUTSIDE », comme un pneu asymétrique non directionnel) et la bande de roulement, sur les UV de `SM_Pneu`. ORM : R occlusion, G rugosité, B métal (noir). Textures maison, pas des données du constructeur | 2048 px | Produites par le script Blender du chapitre 2 (décision 14), reprises ici | BC *sRGB* ; N *Normalmap* ; ORM *Masks* |
| `decals\` | `T_Decal_Marquage.png` | Signature fictive « ÉDITION CONCEPT · TRL01 », blanc sur fond transparent | 2048 × 256 px | Maison ; aucune marque réelle | *sRGB*, alpha gardé |
| `decals\` | `T_Decal_Plaque.png` | Numéro fictif « TRL-01-UE » en noir, format impossible pour une vraie plaque, sans bande ni symbole de pays, sur fond transparent | 1040 × 220 px | Maison | idem |

**Comment le produire :** un script Blender rejouable (`tool/exercices_ch3/textures.py`) pour les textures maison ; les textures du pneu viennent du script du chapitre 2. Les lots CC0 se téléchargent une fois, avec l'accord du formateur. Le `LISEZ-MOI.txt` donne la licence de chaque lot.

### Fiche C · `TRL01_ch4_secours.zip`

**Rôle :** le fil principal à la fin du chapitre 3 (secours du chapitre 4) et son corrigé. Public, dans la release `exercices`.

**Contenu :** le dossier `TRL01/` de fin du chapitre 3, **sans `TRL01/Yaris/` ni les niveaux `L_Yaris…`** :
- `Maps/` : `L_Plateau` habillé (la ConceptCar en coloris A, ses deux décals rattachés, ni grille, ni cube, ni témoin), `L_Echantillons` (chapitre 2), `L_Habillage_Corrige` ;
- `Materials/` : les masters, les instances de la ConceptCar et celles de la Yaris (des instances de la formation, pas des données du constructeur), les fonctions, la grille, les `M_Essai_` ;
- `Textures/` (dont `T_Pneu_*`), `Decals/`, `Environment/Plateau/` (projet de base), `Echantillons/` (chapitre 2) ;
- ni la ConceptCar, ni le cyclo : contenus d'Epic, rétablis par la consigne de préparation.

**`L_Habillage_Corrige`** : une copie de `L_Plateau` avec la ConceptCar habillée par les instances `_Corrige`, plus, à l'écart de la voiture, le cube d'essai en `M_Essai_Triplanaire_Corrige`, le témoin de verre et une sphère en `M_Substrate_Peinture_Corrige`. Les paliers (`MI_Peinture_B`, `MI_Carbone`) sont dans `Materials/Instances/`.

**Contrôles :** ouverture dans un projet de fin du chapitre 2 ; aucun emplacement de la ConceptCar avec un matériau d'Epic dans `L_Plateau` ; tournette de la ConceptCar sans texture qui glisse, décals qui suivent.

### Fiche D · `TRL01_ch4_secours_yaris.7z`

**Rôle :** la mise en situation à la fin du chapitre 3 (secours du chapitre 4) et son corrigé. Protégée : archive 7z chiffrée, sur le dossier Google Drive de la formation, mot de passe donné en séance.

**Contenu :** seulement `TRL01/Yaris/` et les niveaux `L_Yaris…` :
- `TRL01/Yaris/` de fin du chapitre 3 : `SM_Pneu` porte désormais `M_Pneu_UV` sur son emplacement *Pneu* ;
- `L_Yaris` habillé : une instance par emplacement, les plaques numérotées, `MI_Neutre_Provisoire` sur les trois émissifs ;
- `L_Yaris_Habillage_Corrige` : la même voiture, avec les instances `_Corrige` et `MI_Pneu`.

Il se copie **après** `TRL01_ch4_secours.zip`, dont il utilise les matériaux et les textures. Si le fil principal de l'apprenant est à jour, il se copie seul.

**Contrôles :** ouverture après la fiche C dans un projet neuf ; aucun emplacement avec un matériau d'import ; roues animées sans texture qui glisse ; aucun numéro de pièce ni code de matériau du constructeur dans les noms des assets créés par le chapitre 3.

## Captures Unreal à prévoir

Chemins au modèle `assets/images/placeholder_<sujet>_unreal.jpg`. Colonne de 715 px : une figure pleine largeur tient dans 715 × 450 px, une côte à côte dans 345 × 300 px. Les vues 3D des sections 1 à 5 sont prises sur `L_Plateau` tel que livré, sous son ciel de jour, avec `PPV_Global` en exposition de plein jour. La Yaris n'apparaît qu'en section 6, pour des gestes propres aux données réelles.

| Figure | Emplacement réservé | Ce qu'elle montre | Format |
|---|---|---|---|
| 3.1 | `placeholder_ch3_conceptcar_habillee_unreal.jpg` | Le but du chapitre : la ConceptCar habillée sur le plateau, sous le ciel de jour, en trois quarts avant : rouge cerise vernie, jantes brossées, pneus grainés, signature sur le flanc, un peu de poussière en bas de caisse | Pleine largeur |
| 3.2 | `placeholder_conceptcar_materiaux_epic_unreal.jpg` | Details de l'acteur `ConceptCar` : la rubrique *Materials*, les cinq éléments `CarPaint`, `Plastic_Black_FullGloss`, `Plastic_Black_Matte`, `Metal`, `TireRubber` et les matériaux d'Epic | Côte à côte |
| 3.3 | `placeholder_mi_carpaint_epic_unreal.jpg` | L'éditeur de `MI_CarPaint`, ouvert en lecture : le parent `M_CarPaint`, *PaintColor*, *FlakeIntensity*, *FlakeTiling* | Côte à côte |
| 3.4 | `placeholder_grille_pbr_unreal.jpg` | `BP_Grille_PBR` à côté du flanc gauche de la ConceptCar, sur le plateau, sous le ciel de jour | Pleine largeur |
| 3.5 | `placeholder_buffer_visualization_menu_unreal.jpg` | Option : *View Mode > Buffer Visualization* | Côte à côte |
| 3.6 | `placeholder_content_browser_new_material_unreal.jpg` | Le clic droit dans `Materials/Master/` : *Material* | Côte à côte |
| 3.7 | `placeholder_material_editor_overview_unreal.jpg` | Le Material Editor et ses zones | Pleine largeur |
| 3.8 | `placeholder_main_material_node_unreal.jpg` | Le nœud de sortie : entrées classiques et *Front Material* | Côte à côte |
| 3.9 | `placeholder_constant_nodes_unreal.jpg` | Trois constantes sur *Base Color*, *Metallic*, *Roughness* | Pleine largeur |
| 3.10 | `placeholder_apply_compile_shaders_unreal.jpg` | *Apply* et la notification de compilation | Côte à côte |
| 3.11 | `placeholder_convert_to_parameter_menu_unreal.jpg` | *Convert to Parameter* | Côte à côte |
| 3.12 | `placeholder_parameter_details_unreal.jpg` | Details d'un *Scalar Parameter* | Côte à côte |
| 3.13 | `placeholder_create_material_instance_menu_unreal.jpg` | *Create Material Instance* | Côte à côte |
| 3.14 | `placeholder_material_instance_editor_unreal.jpg` | L'éditeur de `MI_Peinture` : groupes, cases, parent | Pleine largeur |
| 3.15 | `placeholder_details_materials_conceptcar_unreal.jpg` | Details de `ConceptCar` : `MI_Peinture` sur `CarPaint`, et la flèche de retour au matériau d'Epic | Côte à côte |
| 3.16 | `placeholder_polyhaven_normal_dx_unreal.jpg` | Une page de lot sur Poly Haven : CC0, *Normal (DX)* et *Normal (GL)* | Côte à côte |
| 3.17 | `placeholder_texture_import_dialog_unreal.jpg` | Le dossier glissé dans `Textures/` et la fenêtre d'import | Pleine largeur |
| 3.18 | `placeholder_texture_editor_srgb_compression_unreal.jpg` | L'éditeur de `T_Brosse_R` : *sRGB*, *Compression Settings*, *Texture Group* | Pleine largeur |
| 3.19 | `placeholder_cad_uv_stretch_unreal.jpg` | Le damier en *Texture Sample* sur la pièce CTC-02, posée à côté de la voiture : déformé, découpé | Côte à côte |
| 3.20 | `placeholder_world_aligned_texture_node_unreal.jpg` | *WorldAlignedTexture* avec le damier et une taille de 50 | Pleine largeur |
| 3.21 | `placeholder_triplanar_contrast_comparison_unreal.jpg` | Le fondu des projections sur une sphère de *Place Actors* : contraste faible, puis fort | Pleine largeur |
| 3.22 | `placeholder_world_vs_local_projection_unreal.jpg` | Le cube tourné : en espace monde, le damier reste ; en espace objet, il suit | Pleine largeur |
| 3.23 | `placeholder_mf_triplanaire_lecture_unreal.jpg` | `MF_Triplanaire_Local` ouverte : les quatre zones commentées, numérotées 1 à 4 | Pleine largeur |
| 3.24 | `placeholder_master_triplanar_graph_unreal.jpg` | `M_Master` : trois chaînes et un seul `Taille` | Pleine largeur |
| 3.25 | `placeholder_instance_texture_parameters_unreal.jpg` | `MI_Alu_Brosse` : textures `T_Brosse`, `Taille` 20 | Côte à côte |
| 3.26 | `placeholder_finitions_triplanaires_conceptcar_unreal.jpg` | Trois gros plans : la jante en aluminium brossé, le flanc du pneu en caoutchouc grainé, un plastique noir mat grainé | Pleine largeur |
| 3.27 | `placeholder_decal_material_domain_unreal.jpg` | Details de `M_Decal` : *Deferred Decal*, *Translucent* | Côte à côte |
| 3.28 | `placeholder_decal_material_graph_unreal.jpg` | Le graphe de `M_Decal` | Côte à côte |
| 3.29 | `placeholder_place_actors_decal_unreal.jpg` | *Place Actors* : *Decal Actor* | Côte à côte |
| 3.30 | `placeholder_decal_actor_size_conceptcar_unreal.jpg` | La signature sur le flanc gauche de la ConceptCar : la boîte, la flèche, Details | Pleine largeur |
| 3.31 | `placeholder_decal_attach_outliner_unreal.jpg` | L'Outliner : les deux décals rattachés à `ConceptCar` | Côte à côte |
| 3.32 | `placeholder_lerp_mask_principle_unreal.jpg` | Le principe du masque et du *Lerp* | Pleine largeur |
| 3.33 | `placeholder_master_usure_graph_unreal.jpg` | Le groupe `4 Usure` : masque projeté, `MF_Degrade_Hauteur`, deux *Lerp* | Pleine largeur |
| 3.34 | `placeholder_conceptcar_usure_comparison_unreal.jpg` | Le bas de caisse sali, puis la jante poudrée par la poussière de frein | Pleine largeur |
| 3.35 | `placeholder_shading_model_clear_coat_unreal.jpg` | *Shading Model* *Clear Coat* et ses deux entrées | Côte à côte |
| 3.36 | `placeholder_peinture_vernis_conceptcar_unreal.jpg` | Le capot et le toit de la ConceptCar : `Vernis` 0, puis 1, avec le reflet du ciel | Pleine largeur |
| 3.37 | `placeholder_alu_brosse_detail_unreal.jpg` | Une jante en gros plan : les stries du brossé et le reflet étiré en travers | Côte à côte |
| 3.38 | `placeholder_translucent_settings_unreal.jpg` | Details de `M_Verre` : *Translucent*, *Surface ForwardShading*, *Refraction Method* | Côte à côte |
| 3.39 | `placeholder_verre_graph_unreal.jpg` | Le graphe de `M_Verre` | Pleine largeur |
| 3.40 | `placeholder_temoin_verre_unreal.jpg` | Le témoin de verre devant le flanc gauche de la ConceptCar : en verre clair, puis en verre teinté | Pleine largeur |
| 3.41 | `placeholder_conceptcar_vitre_opaque_unreal.jpg` | Les vitres de la ConceptCar en `MI_Verre_Fume` : un verre teinté opaque, sombre et brillant, qui reflète le ciel | Côte à côte |
| 3.42 | `placeholder_substrate_front_material_unreal.jpg` | Un *Substrate Slab* sur *Front Material* | Pleine largeur |
| 3.43 | `placeholder_substrate_vertical_layer_unreal.jpg` | `SMF_Coated` sur *Front Material* et son intérieur | Pleine largeur |
| 3.44 | `placeholder_substrate_convert_menu_unreal.jpg` | *Convert To Substrate* | Côte à côte |
| 3.45 | `placeholder_substrate_vs_clear_coat_unreal.jpg` | La ConceptCar en `MI_Peinture` (*Clear Coat*), puis en `M_Essai_Substrate` (couches Substrate), sous le même ciel | Pleine largeur |
| 3.46 | `placeholder_yaris_emplacements_details_unreal.jpg` | Details de `Garnitures` (Yaris) : une dizaine d'éléments, chacun avec le nom de son emplacement | Côte à côte |
| 3.47 | `placeholder_yaris_habillee_unreal.jpg` | La Yaris habillée dans `L_Yaris`, en trois quarts avant : peinture, plastiques grainés, chromes, vitrages, optiques | Pleine largeur |
| 3.48 | `placeholder_yaris_plaque_decal_unreal.jpg` | La plaque arrière : `MI_Plaque` et le numéro fictif en décal | Côte à côte |
| 3.49 | `placeholder_yaris_jante_usinee_unreal.jpg` | La jante d'origine en `MI_Jante` : les cercles d'usinage centrés sur l'axe | Côte à côte |
| 3.50 | `placeholder_static_mesh_editor_uv_pneu_unreal.jpg` | Le Static Mesh Editor de `SM_Pneu` : le bouton *UV*, la bande et les flancs | Pleine largeur |
| 3.51 | `placeholder_pneu_uv_graph_unreal.jpg` | `M_Pneu_UV` : trois *Texture Sample*, l'ORM sur trois entrées | Pleine largeur |
| 3.52 | `placeholder_pneu_uv_result_unreal.jpg` | Le flanc du pneu : la marque inventée « TRL Touring », la dimension, la mention « OUTSIDE » | Côte à côte |

**Renommés en v3** (la figure ne montre plus la Yaris) : `placeholder_ch3_yaris_habillee` devient `placeholder_ch3_conceptcar_habillee` ; `placeholder_details_material_slots_yaris` devient `placeholder_details_materials_conceptcar` ; `placeholder_finitions_triplanaires_yaris` devient `placeholder_finitions_triplanaires_conceptcar` ; `placeholder_decal_actor_size_yaris` devient `placeholder_decal_actor_size_conceptcar` ; `placeholder_yaris_usure_comparison` devient `placeholder_conceptcar_usure_comparison` ; `placeholder_peinture_vernis_yaris` devient `placeholder_peinture_vernis_conceptcar`. **Retirés :** le studio d'observation, l'Outliner masquant `Main`, le carbone du cache-moyeu, l'anisotropie de la jante de concept, les vitrages de la Yaris dans le fil principal, le coloris B sur une copie de la Yaris. **Nouveaux :** 3.2, 3.3, 3.37, 3.40, 3.41, 3.46, 3.47, 3.49.

**Méthode (à préciser avec le chapitre 1) :** *Application Scale* à 1,25, chemins personnels floutés. Aucune capture ne montre un numéro de pièce ou un code de matériau du constructeur : dans Details de la Yaris, seuls les noms d'emplacements du contrat apparaissent.

## En cas de retard, et pour ceux qui avancent vite

### Si vous prenez du retard

| Ordre | Ce que l'on raccourcit | Gain |
|---|---|---|
| D'abord | L'option *Buffer Visualization* ; la démo de Poly Haven réduite à la licence et aux normales DX ; la démo CTC-02 réduite à la figure 3.19 ; l'anisotropie en démo seulement | 7 min |
| Ensuite | La chaîne des normales du master (dans `M_Master_Secours`) ; la signature du flanc droit ; la poussière du pneu | 10 min |
| En dernier | Substrate réduit à la démonstration (10 min) ; la mise en situation réduite au socle, aux plaques et au pneu en UV, la jante passant dans le corrigé | 20 min |

Un apprenant qui décroche rattache ses instances à `M_Master_Secours` (Details > *Parent*) et reprend avec le groupe.

À ne jamais sauter : les canaux et le premier matériau ; paramètres et instances ; l'import des textures ; la projection triplanaire et son piège ; la lecture guidée ; le master triplanaire ; le décal rattaché ; le *Lerp* de l'usure ; le *Clear Coat* ; le *Lighting Mode* du verre ; *Front Material* ; le pneu en UV, en 30 minutes au plus ; *Save All*.

### Pour ceux qui avancent vite

Les défis servent aussi d'exercices complémentaires.

**★**
- `MI_Chrome` dès la section 1, essayée sur `Metal`.
- La comparaison du grain avec les matériaux d'Epic.
- La poussière sur les faces tournées vers le haut.
- Le coloris B, `MI_Peinture_B`, comparé puis retiré.
- La version dépolie du verre, sur le témoin.
- `MI_Pneu`, instance de `M_Pneu_UV` ; la poussière de frein sur la jante de la Yaris.

**★★**
- **Peinture :** des paillettes sous le vernis (*ClearCoatBottomNormal*, à vérifier) ; le coloris C, carbone nu, et les raccords de la projection sur une caisse courbe.
- **Ferroviaire :** une bande de livrée en décal, comme sur une rame.
- **Aéronautique :** un vitrage physiquement teinté en *Thin Translucent*, comme un hublot, sur la Yaris.
- **Projection :** `Rotation_Motif` dans `M_Master` ; relire `MF_Triplanaire_Local_Normale` zone par zone.
- **Substrate :** un voile de poussière par *Substrate Horizontal Blend*.
- **Lecture :** retrouver dans `M_CarPaint` d'Epic la texture de paillettes et sa répétition, sans rien modifier.

## Coordination avec les chapitres voisins

Les noms partagés viennent du découpage (décision 14 pour la Yaris, décisions 24 et 25 pour le plateau et la ConceptCar), pas des plans voisins, réécrits en même temps.

**Ce que le chapitre 3 prend aux chapitres précédents :**
- **Le projet de base et le chapitre 1 :**
  - `L_Plateau` remasterisé, tel que livré : le ciel de jour, `PPV_Global` à la convention de la décision 9 (compensation vers −4), et l'acteur `ConceptCar`, à l'origine, sans rotation, l'avant vers +X ;
  - la ConceptCar copiée dans `/Game/ConceptCar/Car/` avant le jour 1, et sa recette de rattrapage ;
  - l'arborescence `TRL01/`, la nomenclature, la règle « le contenu d'Epic garde ses noms et ne se modifie pas » ;
  - *Update Redirector References*, *Save All*, *Place Actors*, la recherche de l'Outliner, la navigation `Z` `Q` `S` `D` ;
  - la phrase sur Substrate ;
  - la consigne de préparation du poste, qui doit citer `C:\TRL01\Exercices\ch3\` et les deux archives du jour.
- **Le chapitre 2 :**
  - la règle des pièces transparentes, hors Nanite : la mise en situation s'y appuie pour les verres de la Yaris ;
  - la pièce CTC-02 dans `TRL01/Echantillons/`, pour la démonstration de 2:00 ;
  - **en mise en situation (contrat de la décision 14) :** `L_Yaris` né de `L_Plateau`, la hiérarchie `TRL01_Yaris`, les emplacements aux noms imposés, `SM_Pneu` et ses UV, les textures `T_Pneu_*` de son script, l'origine des pièces qui tournent au centre de la roue (la jante usinée s'y appuie), pas d'échelle négative ;
  - les paquets d'entrée `TRL01_ch3_secours.zip` et `TRL01_ch3_secours_yaris.7z`, produits avec lui. Le premier doit contenir `TRL01/Echantillons/` (CTC-02).

**Ce que le chapitre 3 laisse au chapitre 4 :**
- `L_Plateau` propre, avec la ConceptCar habillée et ses deux décals rattachés. `L_Studio` et `L_Exterieur` en naissent par *Save Current Level As* : ils héritent de la voiture habillée, sans rien à retirer ;
- **la vitre de la ConceptCar reste opaque** (`MI_Verre_Fume`, sur `Plastic_Black_FullGloss`), comme le choix d'Epic : la ConceptCar n'a sans doute pas d'habitacle à montrer derrière ses vitres ;
- **la salissure se mesure dans le repère de la voiture,** depuis son origine, au sol : elle suit la ConceptCar sur un podium ou une tournette, sans contrainte de hauteur dans les niveaux. `MI_Peinture` est partagée par tous les niveaux et par la Yaris ;
- `MI_Neutre_Provisoire` sur *Emissif_Feux_Jour*, *Emissif_Feux_Arriere* et *Emissif_Ecran* de la Yaris. D'après la décision 23, le chapitre 4 ajoute à `M_Master` le groupe `7 Emission` (`Couleur_Emission`, `Intensite_Emission` à 0), branché sur l'entrée classique *Emissive Color*, puis remplace `MI_Neutre_Provisoire` par ses instances émissives. L'écran reçoit une couleur unie ;
- Fab, annoncé en une phrase.

**Ce que le chapitre 3 laisse aux chapitres 5 et 6 :**
- des textures en projection locale et des décals rattachés à `ConceptCar` : la tournette n'en fait rien glisser. Si le chapitre 6 attache la ConceptCar à un acteur `Tournette`, les décals suivent, puisqu'ils sont enfants de la voiture ;
- au chapitre 5, la lecture de *sRGB* et de *Compression Settings*. *Texture Group* est seulement cité ; le réglage des LUT lui revient. `CAM_Detail` peut cadrer la signature du flanc ou une jante brossée ;
- en mise en situation, la Yaris habillée, ses pièces qui tournent en projection locale.

## Contrôle face aux critères du découpage

| Critère | Comment le plan y répond |
|---|---|
| 1 · Durée | 390 minutes de contenu, deux pauses de 15 minutes, de 0:00 à 7:00 ; déjeuner à 3:30 |
| 2 · Périmètre | Les points du programme, ancres `ch3_sec1_title` à `ch3_sec6_title`. Ni émissif, ni Fab, ni cours d'éclairage, ni caméra |
| 3 · Pas de redite | Les gestes des chapitres 1 et 2 sont réinvestis ; la règle Nanite des pièces transparentes est seulement rappelée, pour la Yaris |
| 4 · Continuité | Entrée : fin du chapitre 2, ou `TRL01_ch3_secours.zip` et `TRL01_ch3_secours_yaris.7z`. Sortie : `L_Plateau` et `L_Yaris` habillés ; `TRL01_ch4_secours.zip` et `TRL01_ch4_secours_yaris.7z` |
| 5 · Progression | Une notion par séquence ; démonstrations de 10 minutes au plus ; un master qui grandit ; la mise en situation réinvestit la bibliothèque, avec le seul geste propre aux données réelles (le pneu en UV) |
| 6 · Vérification | 18 quiz, au moins deux par section |
| 7 · Rédaction | Vouvoiement, libellés en anglais et en italique, unités portées |
| 8 · Captures | 52 emplacements réservés, dont 45 sur le plateau et la ConceptCar, 7 sur la Yaris pour des gestes propres aux données réelles |
| 9 · Défis | ★ et ★★ dans chaque section, qui servent d'exercices complémentaires |
| 10 · Petits groupes | Variante en solo pour l'ouverture, les décals, la revue de la mise en situation et le tour des postes |
| 11 · Deux fils | Les notions s'apprennent sur la ConceptCar ; la Yaris est une mise en situation de 90 minutes, minutée, annoncée, jamais un prérequis ; variante sans la Yaris |
| Réponses du formateur | Pneu en UV, 30 minutes, sur la Yaris ; fonctions fournies et lecture guidée ; matériaux jugés sur le plateau ; Substrate en 20 minutes, sur la ConceptCar ; rouge cerise en coloris A |

## Les points techniques vérifiés dans UE 5.8

Vérifiés les 1er et 2 décembre 2026, en lecture seule dans `C:\Program Files\Epic Games\UE_5.8` : UE 5.8.4, CL 58902052 (`Engine/Build/Build.version`). Les sources C++ livrées avec l'installation ont été lues ; les pages web ont été lues sans rien télécharger.

### La ConceptCar, ses matériaux, et Nanite pour la Yaris

- **Les assets** (`Templates/TemplateResources/Standard/ConceptCar/Content/Car/`, chaînes lues dans les `.uasset`) : `SM_AutomotiveTP_Car` ; dans `Assets/`, `MI_CarPaint`, `M_CarPaint`, `M_Glass`, `M_Metal`, `M_TireRubber`, `T_CarPaintFlakes_N`, `T_Smudges_R`.
  - `M_CarPaint` : *Shading Model* *Clear Coat* (`MSM_ClearCoat`) ; `MI_CarPaint` en est une instance, avec *PaintColor*, *FlakeIntensity* et *FlakeTiling*. Sa vignette est dorée, mais *PaintColor* vaut un bleu (lecture du chapitre 5) : la teinte rendue est à confirmer par la recette.
  - `M_Glass` : `BLEND_Opaque`, `MSM_DefaultLit`, des constantes ; un verre noir et brillant, **opaque**.
  - `M_Metal` : `BLEND_Opaque`, `MSM_DefaultLit`, des constantes sur *Metallic* et *Roughness* ; un métal sombre.
  - `M_TireRubber` : *Default Lit*.
  - `SM_AutomotiveTP_Car` : cinq emplacements, `CarPaint`, `Plastic_Black_FullGloss`, `Plastic_Black_Matte`, `Metal`, `TireRubber` (chaînes `MaterialSlotName` et `ImportedMaterialSlotName`) ; `M_Glass` sur les vitrages, `M_TireRubber` sur les plastiques mats et les pneus. Pas de Nanite : `bBuildNanite` vaut false dans les réglages d'import, et *NaniteEnabled* False d'après les chapitres 2 et 4 et la session principale. Environ 439 × 205 × 148 cm, 125 000 triangles, un canal d'UV.
  - La copie du formateur, enregistrée par UE 5.3, avait quatre emplacements, dont `Glass` : ce n'est pas celle des apprenants.
- **Un matériau translucide sur un maillage Nanite** (ce qui justifie les vitrages à part de la Yaris, décision 14 ; la ConceptCar, sans Nanite, n'est pas concernée) :
  - `r.Nanite.AllowTranslucency` vaut 0 par défaut, « Heavy WIP / R&D » (`Engine/Source/Runtime/Engine/Private/Rendering/NaniteResources.cpp`) ;
  - `Nanite::IsSupportedBlendMode` n'accepte alors que l'opaque et le masqué ; un emplacement translucide est marqué `bHasUnsupportedBlendMode`, donc `bHasAnyError` (`Engine/Source/Runtime/Engine/Public/Rendering/NaniteResourcesHelper.h`) ;
  - `FNaniteResourcesHelper::ShouldCreateNaniteProxy` renvoie alors false pour **tout le composant**, qui s'affiche sans Nanite, par son maillage de repli (`FMaterialAudit::IsValid`, `NaniteSceneProxy.h`) ;
  - l'éditeur l'écrit dans l'Output Log : « Invalid material [...] used on Nanite static mesh [...]. Only opaque or masked blend modes are currently supported, [...] blend mode was specified. » ;
  - le maillage de repli suit par défaut *Fallback Target* *Auto* et *Fallback Relative Error* 1,0 (`Engine/Source/Runtime/Engine/Classes/Engine/EngineTypes.h`) : il est simplifié.
- **Les décals sur Nanite :** la passe de base de Nanite lit les textures du *DBuffer* (`Engine/Source/Runtime/Renderer/Private/Nanite/NaniteShading.cpp`, `CreateOpaqueBasePassUniformBuffer`) : un décal projeté s'affiche aussi sur une pièce Nanite, comme celles de la Yaris.

### Substrate : ce que voit un débutant en 5.8

- **Dans les modèles :** `Templates/TP_MFG_BlankBP/Config/DefaultEngine.ini` contient `r.Substrate=True`, `r.Substrate.ProjectGBufferFormat=1`, `r.Substrate.OpaqueMaterialRoughRefraction=True` et `r.Material.EnergyConservation=True`. Les modèles AEC, MFG et *PhotoStudio* activent aussi Substrate. Le projet de base, créé depuis *MFG Blank* en version 3.1, en hérite (décision 5).
- **La conversion masquée :** dans `Engine/Source/Runtime/RenderCore/Private/RenderUtils.cpp`, la fonction `Substrate::IsHiddenMaterialAssetConversionEnabled()` contient `bSubstrateHiddenMaterialAssetConversion = true`, en dur. Conséquences, dans `Engine/Source/Runtime/Engine/Private/Materials/Material.cpp` :
  - `ConvertMaterialToSubstrateMaterial()` ne réécrit pas le graphe, sauf à la demande de l'utilisateur ;
  - `IsPropertyActive_Internal()` garde les entrées classiques et ajoute *Front Material* ;
  - `CanEditChange()` laisse *Shading Model* et *Material Domain* réglables tant que *Front Material* est libre.

  Les matériaux d'Epic de la ConceptCar sont traduits de la même façon.
- **Documentation d'Epic,** *Overview of Substrate Materials* (version 5.9, https://dev.epicgames.com/documentation/en-us/unreal-engine/overview-of-substrate-materials-in-unreal-engine) :
  - les matériaux existants fonctionnent tels quels et sont traduits à la compilation ;
  - *Convert to Substrate* relie un *Slab* à *Front Material*, et ne se défait pas.

  La page d'accueil (https://dev.epicgames.com/documentation/en-us/unreal-engine/substrate-materials-in-unreal-engine) classe Substrate en **Beta**.
- **Convert To Substrate :** le bouton « ⚠ Convert To Substrate ⚠ », au clic droit sur le nœud de sortie (`Engine/Source/Editor/GraphEditor/Private/SGraphEditorImpl.cpp`).
- **Pas d'assistant de création de matériau :** le plugin *Material Asset Wizard* est actif mais sans configuration (`MaterialWizardConfiguration` vide) : *Material* et *Create Material Instance* gardent leur comportement classique (`EditorFactories.cpp`).
- **Les nœuds Substrate** (`MaterialExpressionSubstrate.h` et `.cpp`) :
  - *Substrate Slab* : *Diffuse Albedo*, *F0*, *F90*, *Roughness*, *Anisotropy*, *Normal*, *Tangent*, *SSS MFP*, *Emissive Color*… ;
  - *Substrate Vertical Layer* : *Top*, *Bottom*, *Top Thickness* ;
  - *Substrate Horizontal Blend*, *Substrate Simple Clear Coat* (une seule couche), *Substrate Shading Models*, *Substrate Coverage Weight*.
- **`SMF_Coated`** (`Engine/Content/Functions/Substrate/`, « Substrate Coated Layer », catégorie « Substrate Building Blocks ») :
  - ses entrées : *Base Color*, *Metallic*, *Specular*, *Roughness*, *Normal*, *Coat Color*, *Coat Roughness*, *Coat Specular*, *Coat Normal*, *Thickness factor* ;
  - ses nœuds : deux *Substrate Slab*, un *Substrate Vertical Layer*, un *Substrate Transmittance-To-MeanFreePath*, entre autres.

  Un vernis fait à la main demanderait ce dernier nœud, d'où l'usage de la fonction.

### Le Material Editor et ses réglages

- **Le nœud de sortie :** *Front Material* (`MaterialAttributeDefinitionMap.cpp`).
  - *Anisotropy* et *Tangent* sont actives en *Default Lit* et *Clear Coat*.
  - *Clear Coat* et *Clear Coat Roughness* sont actives en *Clear Coat*.
  - *Metallic*, *Specular* et *Roughness* sont grisées pour une translucidité volumétrique (`IsPropertyActive_Internal`).
- **Les Shading Models :** *Unlit*, *Default Lit*, *Subsurface*, *Preintegrated Skin*, *Clear Coat*, *Subsurface Profile*, *Two Sided Foliage*, *Hair*, *Cloth*, *Eye*, *SingleLayerWater*, *Thin Translucent*, *From Material Expression* (`EngineTypes.h`).
- **La translucidité :**
  - par défaut, *Lighting Mode* vaut *Volumetric NonDirectional* et *Refraction Method* *None* (constructeur de `UMaterial`) ;
  - valeurs proposées : *Surface TranslucencyVolume*, *Surface ForwardShading* ; *Index Of Refraction*, *Pixel Normal Offset*, *2D Offset*, *None*, *Index Of Refraction From F0* ;
  - options : *Allow Front Layer Translucency*, *Screen Space Reflections*, *Contact Shadows*.
- **Les décals :** *Material Domain* *Deferred Decal* (`MaterialDomain.h`) ; `ADecalActor` et *Decal Size* (`DecalComponent.h`) ; *Receives Decals* (`PrimitiveComponent.h`).
- **Les commandes :**
  - *Apply*, *Convert to Parameter*, *Convert to Constant* (`MaterialEditorActions.cpp`) ;
  - *Create Material Instance* (`AssetDefinition_MaterialInterface.cpp`) ;
  - le bouton *UV* du Static Mesh Editor (`StaticMeshEditorActions.cpp`) ;
  - le nœud *Texture Object Parameter* (« Param Tex Object ») ;
  - *ClearCoatBottomNormal* et *Thin Translucent Material*.
- **Les raccourcis** (`Engine/Config/BaseEditorPerProjectUserSettings.ini`, `[MaterialEditorSpawnNodes]`) :
  - les lettres : `A` *Add*, `B` *BumpOffset*, `D` *Divide*, `E` *Power*, `F` *Material Function Call*, `I` *If*, `L` *Lerp*, `M` *Multiply*, `N` *Normalize*, `O` *OneMinus*, `P` *Panner*, `R` *ReflectionVector*, `S` *Scalar Parameter*, `T` *Texture Sample*, `U` *TexCoord*, `V` *Vector Parameter* ;
  - `One` à `Four` pour les constantes, `Maj + R` pour *Reroute*.

  Ce sont des touches, pas des caractères : en AZERTY, les chiffres sont ceux de la rangée du haut, sans Maj (à vérifier sur un poste).

### Projection triplanaire

- **Les fonctions livrées** (`Engine/Content/Functions/Engine_MaterialFunctions01/Texturing/`) : *WorldAlignedTexture*, *WorldAlignedNormal*, *LocalAlignedTexture*, `WorldAlignedTexture_MipBias`, `TriplanarCameraVector`. Aucun nœud natif « Triplanar ».
- **WorldAlignedTexture :**
  - entrées : *TextureObject*, *TextureSize*, *WorldPosition*, *ProjectionTransitionContrast*, *Export Float 4*, *World Space Normal* ;
  - sorties : *XYZ Texture*, *XY Texture*, *Z Texture*.

  Lues dans l'asset 5.8 et sur la page *Texturing Material Functions* d'Epic (version 5.9, https://dev.epicgames.com/documentation/en-us/unreal-engine/texturing-material-functions-in-unreal-engine). Cette page prévient que les fonctions alignées sur le monde font « nager » la texture sur un objet animé.
- **LocalAlignedTexture est écartée :** d'après la même page, ses seules entrées sont *TextureObject* et *Normal*, cette dernière marquée « nonfunctional ». Elle n'a pas de taille.
- **Les nœuds de l'espace objet** (`MaterialExpressions.cpp`) :
  - *Local Position* (*Instance*, *Exclude Material Shader Offsets*) ;
  - *Pre-Skinned Local Normal* : « la normale locale pour un maillage non squelettique ».

### Import, exposition et autres réglages

- **Interchange** (`Engine/Plugins/Interchange/Runtime/Source/Pipelines/Public/InterchangeGenericMaterialPipeline.h`) importe par défaut les matériaux en *Materials* (`ImportAsMaterials`), et non en instances. On pose donc nos instances emplacement par emplacement, sans chercher à remplacer les matériaux d'import de la Yaris en bloc.
- **Les textures par défaut :** `/Engine/EngineResources/WhiteSquareTexture` et `/Engine/EngineMaterials/FlatNormal` existent.
- **Compression Settings** (`TextureDefines.h`) : *Default (BC1 or BC3 with A)*, *Normalmap (BC5)*, *Masks (no sRGB)*, *Grayscale*, *BC7 Compressed*, *HDR Compressed (BC6H)*…
- **Texture Group :** *World*, *WorldNormalMap*, *WorldSpecular*, *ColorLookupTable*…
- **La vue :** la commande *Game Settings* du menu *Exposure* existe (`EditorViewportCommands.cpp`, `ToggleInGameExposure`).
- **Les sources des textures :**
  - Poly Haven (https://polyhaven.com/license) : CC0, sans attribution, normales DX et GL ;
  - ambientCG (https://docs.ambientcg.com/license/) : CC0 1.0 ;
  - Fab (https://www.fab.com/eula) : *Fab Standard License*, sans redistribution. Pas utilisé au chapitre 3.

### À vérifier dans l'éditeur

- Le rendu des matériaux classiques sous Substrate, en particulier le *Clear Coat* et le verre.
- *View Mode > Buffer Visualization* avec Substrate.
- Les raccourcis du Material Editor sur un clavier AZERTY : `&` pour `1`, `"` pour `3`.
- La rubrique *Materials* de l'acteur `ConceptCar` : le libellé des éléments (le nom de l'emplacement, ou *Element 0* à *3*), leur ordre, et la flèche de retour au matériau de l'asset.
- **Ce que couvre chaque emplacement de la ConceptCar,** surtout `Metal` (les jantes, et d'autres pièces ?) et `Plastic_Black_Matte`.
- La teinte rendue de `MI_CarPaint` : les vignettes des deux copies (UE 5.8 et UE 5.3) sont dorées, mais *PaintColor* vaut un bleu (0,075 ; 0,41 ; 0,75) dans les deux, et la voiture du formateur s'affiche en bleu. Les vignettes sont sans doute anciennes ; la recette confirme la teinte. Le texte dit « la peinture d'origine d'Epic », sans couleur.
- **Ce que l'on voit derrière les vitres de la ConceptCar** avec un verre translucide (`MI_Verre_Teinte` sur `Plastic_Black_FullGloss`) : un intérieur vide confirme le choix de la vitre opaque et autorise l'option de démonstration de 4:25.
- `MF_Triplanaire_Local`, construite à découvert : la normale locale (*Transform* ou *Pre-Skinned Local Normal*) sur un maillage Nanite ; l'égalité avec *WorldAlignedTexture* à l'arrêt.
- `MF_Triplanaire_Local_Normale` : **l'orientation des normales dans chacune des trois projections** (signe et ordre des composantes selon l'axe, faces tournées vers −X, −Y ou −Z comprises), puis leur passage en espace tangent. À contrôler sur une sphère, sur les jantes de la ConceptCar et sur la face extérieure de la jante de la Yaris, tournée vers −Y.
- Le brossé de `MI_Alu_Brosse` sur les jantes de la ConceptCar : le sens des stries selon les projections, et la `Taille` qui les rend lisibles de près.
- L'anisotropie sur la ConceptCar, dont on ne connaît pas les tangentes.
- La fenêtre d'import d'Interchange pour un dossier de textures, et la détection des normales.
- Le glisser-déposer d'une instance sur un maillage à plusieurs emplacements : il pose sur la zone visée.
- L'ordre des composantes de *Decal Size* ; l'emplacement du *Decal Actor* dans *Place Actors* ; le rendu du décal sur la ConceptCar.
- Le damier en *Texture Sample* sur CTC-02 : des UV assez désordonnés pour la démonstration.
- Le verre : la réfraction sur le témoin, selon les réglages de translucidité du projet et de `PPV_Global` ; *Two Sided* selon les vitrages du FBX de la Yaris.
- `BP_Grille_PBR` sous le ciel du plateau : des reflets lisibles, sans retouche d'éclairage.
- Les cercles d'usinage de `MI_Jante` sur la jante d'origine de la Yaris, avec `Taille` 100, et ceux de `MI_Disque_Frein`.
- Le nœud *ClearCoatBottomNormal* et la fonction *CustomRotator* (défis).
- La touche `Origine` dans le graphe ; *Application Scale*.
- La sortie de `SMF_Coated` et la valeur de *Coat Color* pour un vernis incolore.

### À recaler sur la lecture du plateau et sur le FBX reçu

**Le plateau** (« La lecture du plateau ») :
- la hauteur de la salissure, `Hauteur_Usure` 30 cm et `Fondu_Usure` 20 cm, selon le bas de caisse de la ConceptCar, mesurée depuis son pivot ;
- la hauteur de la poussière de frein, `Hauteur_Usure` 70 cm, selon la taille des roues de la ConceptCar ;
- la taille et la place de la signature : environ 60 × 8 cm, derrière la roue avant, vers X = 60 cm et Z = 55 cm ; sur le flanc gauche (Y vers −105 cm), flèche vers +Y ; sur le flanc droit (Y vers +105 cm), flèche vers −Y. La rotation du *Decal Actor* qui donne ce sens est à vérifier ;
- la place des objets d'essai, en axes du monde, la voiture étant alignée sur X : `BP_Grille_PBR` vers (0 ; −400 ; 0) cm, rangées parallèles à X ; le cube d'essai vers (500 ; −300 ; 50) cm ; le témoin de verre vers (0 ; −250 ; 30) cm, parallèle au flanc gauche (sol supposé à Z = 0) ;
- le ciel `ostrich_road_4k` et l'exposition de plein jour : les valeurs indicatives des instances (teintes, rugosités) se jugent sous ce ciel ; les réajuster si l'HDRI change à la validation ;
- le pivot de la ConceptCar : au sol, centré en largeur, à environ 12 cm du milieu en longueur (décision 10, à confirmer par la recette) ; la hauteur de la salissure s'y mesure.

**La Yaris** (décision 14, mesurée sur les sources par le chapitre 2) :
- les cotes : longueur 3 942 mm, de X = −1 859 à +2 083 mm ; largeur 1 745 mm (2 017 mm avec les rétroviseurs) ; hauteur 1 483 mm ; roues de 622 mm ; centres de roues en X = ±1 278 mm, Y = ±758 mm à l'avant et ±754 mm à l'arrière, Z = 311 mm ;
- la répartition des emplacements entre les maillages : *Peinture* sur `Garnitures` ou non (coques de rétroviseurs) ;
- la jante d'origine : usinée ou peinte, et son origine au centre de la roue ;
- la taille et la place des décals des plaques (52 × 11 cm) ;
- les vitrages : simple surface ou volume.

## Les points clés pour `course_data.dart`

| Ancre | Libellé court |
|---|---|
| `ch3_sec1_title` | Canaux PBR, master material et Material Instances |
| `ch3_sec2_title` | Finitions en projection triplanaire |
| `ch3_sec3_title` | Décals et masques d'usure |
| `ch3_sec4_title` | Peinture multicouche, métal brossé et verre |
| `ch3_sec5_title` | Aperçu de Substrate |
| `ch3_sec6_title` | Mise en situation : la Yaris habillée |

La version 3 ajoute la section 6 et son ancre : `course_data.dart` passe de cinq à six points clés pour le chapitre 3.

## Décisions, réponses du formateur et questions ouvertes

### Réponses du formateur (2 décembre)

| Sujet | Réponse | Ce que le plan en fait |
|---|---|---|
| Fil rouge | La Toyota Yaris, en FBX (remplacé en v3 : voir le troisième tour) | La Yaris passe en mise en situation, en section 6 |
| Pièce en UV | Le pneu convient, avec des textures à projeter comme les écritures du flanc | Le pneu de la Yaris, en 30 minutes, avec `T_Pneu_*` du script du chapitre 2 |
| Substrate | 20 minutes conviennent | Section 5 inchangée en durée, montrée sur la ConceptCar |
| Fonctions triplanaires | Fournies, avec une explication rapide de leurs zones utiles | Lecture guidée de 10 minutes |
| Studio d'observation | Rendus photoréalistes de la meilleure qualité possible | Sans objet en v3 : le plateau en tient lieu (décision 17) |
| Fab au chapitre 3 | Laissé au jugement de la session principale : non (décision 18) | Une phrase l'annonce pour le chapitre 4 |
| Effectif | De 5 à 8, parfois 1 ou 2 | Variantes en solo |
| Claviers | AZERTY uniquement | Raccourcis du Material Editor précisés pour l'AZERTY |
| Défis | Ils servent aussi d'exercices complémentaires | Dit dans le texte et dans « Pour ceux qui avancent vite » |

### Réponses du formateur, second tour

| Sujet | Réponse | Ce que le plan en fait |
|---|---|---|
| HDRI du studio | Un environnement clair | Sans objet en v3 : le studio d'observation et son HDRI disparaissent |
| Coloris A | Le rouge cerise est validé | `MI_Peinture`, sur la ConceptCar et sur la Yaris |
| Carbone | Le cache-moyeu suffit | Le cache-moyeu disparaît en v3 : le carbone passe en palier ★★ (décision 6 ci-dessous) |
| Marquage du pneu | « TRL Touring » et « OUTSIDE » validés | Texte, fiche B et figure 3.52 |
| Emblèmes | On les garde | `MI_Logo`, un chrome ordinaire |
| Diffusion de la Yaris | Jamais sur un dépôt public ; une archive protégée est envisageable | `TRL01_ch3_secours_yaris.7z` et `TRL01_ch4_secours_yaris.7z`, chiffrées, sur le Drive de la formation |

### Réponses du formateur, troisième tour (2 décembre au soir)

| Sujet | Réponse | Ce que le plan en fait |
|---|---|---|
| Base de la formation | Le projet *CarRendering*, simple et léger, avec une voiture d'appoint, suffit pour apprendre toutes les bases | Sections 1 à 5 sur `L_Plateau` et la ConceptCar ; instances posées sur l'acteur `ConceptCar` ; matériaux d'Epic intacts, en référence |
| Rôle de la Yaris | Le traitement de véritables données, en démonstration et en mise en situation | Section 6, 90 minutes, minutée, annoncée comme un travail de production, jamais un prérequis ; variante sans la Yaris |
| Support | Des visuels et des explications centrés sur le projet de base ; des captures de la Yaris au cas par cas | 45 figures sur le plateau et la ConceptCar, 7 sur la Yaris (emplacements d'un modèle complet, plaques, jante, UV du pneu) ; six emplacements réservés renommés |
| Donnée CAO parfaite | Abandonnée : la jante de concept sort du parcours | Plus de `Voile`, `Voile_Usine`, `Anneau`, `Cache_Moyeu` ; l'usinage concentrique passe sur la jante d'origine de la Yaris |
| Studio d'observation | Le plateau en tient lieu (décision 17) | `BP_Observation`, ses témoins, `Qualite_Haute`, `HDR_White_Home_Studio`, `Lighting/Observation/` et `L_Observation` disparaissent de la fiche A |
| Livrables du chapitre 6 | Sur la ConceptCar | La ConceptCar repart habillée et propre dans `L_Plateau`, décals rattachés |
| Projet fourni | L'exception « projet plutôt que fichiers » est acceptée | Les paquets de secours sont des dossiers `TRL01/`, en deux séries |

### Réponses du formateur, quatrième tour (3 décembre)

| Sujet | Réponse | Ce que le plan en fait |
|---|---|---|
| Les vitres de la ConceptCar | Opaques : la voiture semble vide, à confirmer ; ce sont les seules pièces qui pourraient logiquement être transparentes | `MI_Verre_Fume` sur `Plastic_Black_FullGloss` (décision 7, validée). La question sort des questions ouvertes ; l'habitacle reste « à vérifier à l'écran » |
| Le carbone | En défi, cela convient | Le coloris C, carbone nu, en palier ★★ (décision 6, validée) |
| Les données | Des données à jour d'UE 5.8 : un projet neuf, *CarRendering* en référence ; « une version remasterisée » | Le chapitre travaille sur `L_Plateau` remasterisé ; Substrate vient du modèle *MFG Blank* ; rien d'autre ne change dans la journée |
| L'objectif | Des rendus photoréalistes de grande qualité ; la Yaris parachève la formation sur une donnée de production réelle | Les matériaux se jugent sous le ciel de jour du plateau, en exposition de plein jour ; la mise en situation sur la Yaris est inchangée |
| Le mur du plateau | Un carré fermé à coins arrondis | Sans effet sur le chapitre, sinon les reflets du mur dans la peinture vernie |
| Les cadrages | Des compositions de qualité photographique | Ils relèvent du chapitre 5. Les captures du chapitre 3 sont des vues de travail ; la figure 3.1 gagne à suivre la même exigence |
| Le Google Drive | Le lien visible dans l'application convient ; pas de compte Google pour le dépôt | Les ressources protégées gardent le lien du Drive de la formation |

**La version 3.1 dans le chapitre :** la ConceptCar est à l'origine, sans rotation, l'avant vers +X, le flanc gauche vers −Y. Les objets d'essai et la signature sont placés en axes du monde (« À recaler »). Le ciel de jour (`ostrich_road_4k`, à valider) et l'exposition de plein jour (compensation vers −4) remplacent le ciel clair de l'éditeur. Le chapitre ne dépend d'aucun des plugins ajoutés par le modèle *MFG Blank*.

### Arbitrages de la session principale (2 décembre au soir)

- **Validés :** le carbone en palier ★★ (coloris C) ; le coloris B en ★ ; l'aluminium brossé sur `Metal` et l'usinage concentrique sur la jante d'origine de la Yaris ; `T_Brosse_R` et `T_Brosse_N` dans `TRL01_ch3_textures.zip` ; la signature en décal rattaché à `ConceptCar` ; `TRL01_ch3_outils.zip` sans studio, avec `TRL01/Materials/Demo/` ; `L_Plateau` rendu propre ; six sections ; le bloc Yaris de 90 minutes ; les deux corrigés dans leurs paquets. L'ancre `ch3_sec6_title` entre dans `course_data.dart` à l'intégration.
- **Corrigé :** la ConceptCar d'UE 5.8 n'est pas en Nanite et a cinq emplacements, dont `Plastic_Black_FullGloss` (les vitrages) et `Plastic_Black_Matte`. La vitre reste opaque, pour la raison d'Epic et non pour Nanite ; la démonstration de l'avertissement Nanite est retirée ; la règle Nanite des verres passe en mise en situation.
- **Corrigé :** le masque de hauteur de l'usure est calculé en position locale, comme la projection. La contrainte « Z = 0 dans chaque niveau » disparaît.

### Décisions prises par délégation

À confirmer par le formateur, sauf mention « validé » :
1. **Substrate :** PBR avec les entrées classiques toute la journée ; aperçu en fin d'après-midi par `SMF_Coated`, posé un moment sur la ConceptCar, sans convertir la bibliothèque.
2. **Les fonctions triplanaires sont construites à découvert (validé par la session principale, décision 8) :** trois projections planes sur la position locale divisée par une taille en centimètres, un mélange selon la normale locale, quatre zones commentées.
3. **`MF_Degrade_Hauteur`, fournie,** pour la salissure du bas de caisse, en espace objet, comme la projection (correction de la session principale) : la hauteur se mesure depuis l'origine de la pièce, au sol pour la ConceptCar et pour la `Carrosserie` de la Yaris. La salissure suit la voiture sur une tournette ou un podium ; aucune contrainte de hauteur dans les niveaux.
4. **Un seul master, `M_Master`,** en *Clear Coat* à partir de la section 4. Le vernis s'efface sous la salissure.
5. **Une instance par emplacement,** sur la ConceptCar comme sur la Yaris, sauf trois cas : le pneu de la Yaris reçoit `M_Pneu_UV` lui-même (l'instance `MI_Pneu` est un défi) ; les trois émissifs partagent `MI_Neutre_Provisoire` ; `MI_Peinture` est partagée par les deux voitures, pour un même coloris A.
6. **Le carbone passe en palier ★★ (validé le 3 décembre) :** le « coloris C, carbone nu », `MI_Carbone`, posé à l'essai sur `CarPaint`, comparé, puis retiré. La ConceptCar n'a pas d'emplacement propre au carbone ; une caisse en carbone apparent existe sur des voitures d'exception, et l'essai montre les raccords de la projection sur une grande surface courbe.
7. **La vitre de la ConceptCar reste opaque (validé le 3 décembre) :** `MI_Verre_Fume`, une instance de `M_Master`, sur `Plastic_Black_FullGloss`, comme le `M_Glass` d'Epic, noir brillant et opaque. Un vitrage transparent demande un habitacle derrière la vitre ; la ConceptCar n'en a sans doute pas à montrer (à vérifier à l'écran). Le verre translucide se construit et se juge sur un témoin, puis sert sur les vitrages de la Yaris, qui a un habitacle. La ConceptCar n'est pas en Nanite : la règle Nanite des pièces transparentes ne vaut que pour la Yaris (décision 14) et se rappelle en mise en situation.
8. **L'emplacement `Metal` reçoit un aluminium brossé rectiligne,** `MI_Alu_Brosse`, avec deux textures maison ajoutées à la fiche B (`T_Brosse_R`, `T_Brosse_N`). L'usinage concentrique passe sur la jante d'origine de la Yaris, dont l'origine est au centre de la roue : sur la ConceptCar, un seul maillage, une seule origine, des cercles impossibles à centrer sur quatre roues.
9. **Le décal et l'usure sur la ConceptCar :** la signature fictive « ÉDITION CONCEPT · TRL01 » sur les deux flancs, rattachée à `ConceptCar` ; le bas de caisse sali, la poussière de frein limitée aux pièces basses par `Hauteur_Usure` 70 cm, une poussière claire sur les pneus. Les numéros de plaque restent sur la Yaris, qui a des plaques.
10. **Le coloris B (★)** est `MI_Peinture_B`, posé à l'essai sur `CarPaint`, puis retiré, sans copie de voiture.
11. **`L_Plateau` reste propre :** la grille, le cube d'essai et le témoin sont supprimés dans la journée ; les essais de matériaux sur `CarPaint` sont retirés.
12. **La grille PBR devient un Blueprint, `BP_Grille_PBR`,** rangé dans un sous-dossier `Materials/Demo/` propre au chapitre 3, à la place du niveau `L_Observation`.
13. **La mise en situation est l'atelier du chapitre :** section 6, ancre `ch3_sec6_title`, 90 minutes : bibliothèque 40 min, plaques et jante 15 min, pneu en UV 30 min, revue 5 min.
14. **Les noms des corrigés :** `L_Habillage_Corrige` (fil principal, dans `TRL01_ch4_secours.zip`) et `L_Yaris_Habillage_Corrige` (mise en situation, dans `TRL01_ch4_secours_yaris.7z`).
15. **Un paquet protégé peut se copier seul** quand le fil principal de l'apprenant est à jour ; on ne recopie jamais un paquet public en cours de journée, car il remplacerait `L_Plateau`.
16. **`Plastic_Black_Matte` reçoit le plastique grainé,** `MI_Plastique_Noir`, en triplanaire (`T_Grain`, `Taille` 2), dès la section 2 ; la Yaris le réutilise sur *Plastique_Noir*. La ConceptCar porte ainsi cinq instances.

### Questions ouvertes pour le formateur

Aucune. Les deux points à confirmer (la vitre opaque, le carbone en palier) sont tranchés au quatrième tour. Reste à vérifier à l'écran, par la recette : l'habitacle vide derrière les vitres de la ConceptCar.
