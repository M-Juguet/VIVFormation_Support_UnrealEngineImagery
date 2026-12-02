# TRL01 · Plan du chapitre 5 · Caméras cinématographiques et traitement de l'image

Plan v3.1 du 3 décembre 2026, projet de base remasterisé.
Formation TRL01 « Initiation à Unreal Engine pour l'imagerie », jour 5, matin : 3 h 30, pause comprise (de 9 h 00 à 12 h 30).
Unreal Engine 5.8, interface en anglais, claviers AZERTY (navigation en `Z` `Q` `S` `D`). Les libellés cités ont été lus dans les sources de l'installation 5.8.4 ; ceux qui restent à voir à l'écran sont listés à la fin.
En présentiel, de 5 à 8 apprenants au plus, parfois 1 ou 2 : chaque activité collective a sa variante pour un apprenant seul.
Ce plan suit le découpage `TRL01-decoupage-formation.md`, version 3.1, ses frontières entre chapitres et ses règles pédagogiques.

**Ce qui change depuis la v3 :**
- **Le chapitre conçoit les images de la semaine comme un photographe automobile** (décision 11). Une section nouvelle, « Composer une image » (section 2), enseigne la composition :
  - les repères de composition de l'éditeur ;
  - les lignes directrices, l'espace devant la voiture, l'horizon ;
  - la hauteur de caméra, la focale et le recul ;
  - la profondeur de champ, la lumière du soleil.
- **Le plateau est remasterisé :**
  - la ConceptCar est à l'origine, **sans rotation**, l'avant vers +X, le flanc gauche vers −Y ;
  - le mur est un carré fermé à coins arrondis, et les diagonales offrent le plus grand recul ;
  - le ciel est `ostrich_road_4k` ;
  - l'exposition est de plein jour : `PPV_Global` vers −4, EV100 effectif vers 14.
- **Les caméras sont des images composées,** chacune avec son intention : `CAM_Heros` (50 mm, depuis la diagonale avant gauche, caméra basse, la voiture sur le tiers droit, la caméra inclinée de 4° : décision du formateur du 3 décembre), `CAM_Detail` (la roue avant et la ligne de flanc), `CAM_Profil` (un profil pur à hauteur de caisse), `CAM_Situation`. Les positions de la v3 (50 et 60 mm, voiture tournée de 90°) sont abandonnées.
- **`CAM_Plongee` devient `CAM_Dessus`,** une vue zénithale carrée : la voiture inscrite dans le carré du mur.
- **Les caméras s'exposent comme de vrais appareils en plein jour :** *Exposure Compensation* à 0 dans leur rubrique *Post Process*, puis f/8, 1/250 s, ISO 100 (EV 14).
- **Les images fixes ne dépendent plus de la tournette :** `CAM_Tournette` et `CAM_Travelling` sont au chapitre 6.
- **Huit sections au lieu de sept :** une ancre de plus (`ch5_sec8_title`), et les ancres 2 à 7 changent de contenu.

## En bref

**Objectif du chapitre** (déclaré dans `course_data.dart`) : réaliser un cadrage photographique avec la Cine Camera, maîtriser l'exposition et appliquer un étalonnage professionnel avec le Post Process Volume, les LUT et les effets optiques.

**À la fin de la matinée, l'apprenant sait :**
- placer une *Cine Camera Actor*, la piloter et la nommer ;
- choisir une focale et un capteur, en sachant que c'est le recul qui fait la perspective ;
- régler la mise au point et la profondeur de champ ;
- composer une image : tiers, lignes directrices, espace, horizon, hauteur de caméra, lumière, avec les repères de composition de l'éditeur ;
- exposer une image comme un photographe en plein jour, avec l'ouverture, la vitesse et l'ISO ;
- étalonner une image dans le Post Process Volume : balance des blancs, contraste, saturation, correction par plages ;
- régler la courbe de ton et appliquer une LUT ;
- doser le bloom, le vignettage, l'aberration chromatique et les lens flares ;
- reporter un jeu de caméras sur des données de production.

**Format :** 3 h 15 de contenu et une pause de 15 minutes, soit 3 h 30, de 0:00 à 3:30. Le déjeuner suit, puis le chapitre 6.

**Principe :** une démonstration de 10 minutes au plus, puis la pratique guidée, puis un court temps en autonomie. Jamais plus de 15 minutes sans toucher la souris. L'atelier final réinvestit les notions, sans en ajouter.

**Les deux fils (règle 11 du découpage) :**
- **Le fil principal :** la ConceptCar, rouge cerise, sur le plateau du projet de base (`L_Plateau`) et au bord du parc (`L_Exterieur`). Toutes les notions s'y apprennent. À midi, quatre images composées sont prêtes (décision 11) :

| Caméra | Niveau | Format | Focale | L'intention |
|---|---|---|---|---|
| `CAM_Heros` | `L_Plateau` | 16:9 | 50 mm | L'image héros : un trois quarts avant gauche, caméra basse, depuis la diagonale du plateau. La voiture sur le tiers droit, l'avant ouvert sur l'espace libre ; les deux pans du mur filent vers elle ; une inclinaison de 4° fait monter le pan gauche vers l'avant |
| `CAM_Detail` | `L_Plateau` | 1:1 | 100 mm | Un détail qui raconte le dessin : la roue avant gauche au premier plan, nette, et la ligne de flanc qui file vers l'arrière, dans le flou |
| `CAM_Profil` | `L_Plateau` | 16:9 | 40 mm | Un profil pur, à hauteur de caisse, avec beaucoup d'air devant la voiture ; le sommet du mur comme ligne d'horizon |
| `CAM_Situation` | `L_Exterieur` | 16:9 | 35 mm | La voiture dans son décor de parc, composée avec la bordure et les arbres, depuis le signet 1 du chapitre 4 |

- **La mise en situation (12 minutes, section 8) :** `CAM_Heros`, `CAM_Detail` et `CAM_Profil` sont copiées dans `L_Yaris`. On y reprend la mise au point, on recadre pour une voiture plus courte, et `CAM_Detail` cadre le phare avant gauche. C'est un travail de production, annoncé comme tel, qui n'est le prérequis d'aucune suite.

Chaque niveau garde son `PPV_Global`, étalonné le matin. Aucune Level Sequence n'est créée : le chapitre 6 pose ses propres caméras pour la séquence, et calcule les images fixes depuis les caméras du matin.

**Affichage et niveau de travail :** `L_Plateau`, la vue 3D en *Lit*, *Game Settings* coché sous *Exposure*. On juge l'image à travers la caméra pilotée, et l'on compose dans la vue cinématique (*Cinematic Viewport*) avec la grille des tiers.

### La progression

Le chapitre suit la règle 5 du découpage.
- **Du connu vers le nouveau :**
  - les signets de la vue 3D du chapitre 1 (héros, profil, détail, dessus) deviennent de vraies caméras ;
  - le `PPV_Global` du plateau, posé par la recette du projet de base, reçoit l'étalonnage ;
  - les cases d'override du Post Process Volume, vues au chapitre 4, servent à chaque réglage.
- **D'abord l'outil, puis l'image.** La section 1 apprend la caméra : la placer, la focale, la mise au point. La section 2 apprend à composer, avec ces outils, les trois images du plateau. La section 3 les expose.
- **L'exposition après la profondeur de champ.** La section 1 fait constater qu'à f/8 l'image est plus sombre qu'à f/2,8. La section 3 l'explique et le corrige, comme un photographe en plein jour.
- **La quatrième caméra par copie.** À la fin de la section 2, `CAM_Profil` naît d'une copie de `CAM_Heros`.
- **L'atelier** fait refaire seul, dans `L_Exterieur`, toute la chaîne pour `CAM_Situation`, composition comprise.
- **La mise en situation** reporte le jeu du plateau sur la Yaris. Aucune notion nouvelle.

### Une notion nouvelle à la fois

| Moment | Notion nouvelle | Appui déjà vu |
|---|---|---|
| 0:08 | La *Cine Camera Actor*, *Create Camera* ; pour le pilotage, seulement `Ctrl + Maj + P`, le bouton d'éjection de la vue et les bandes du format | Le pilotage (*Pilot*), enseigné sur une lumière au chapitre 4 ; les signets (chapitres 1 et 4) ; l'Outliner et la navigation en `Z` `Q` `S` `D` (chapitre 1) |
| 0:21 | La focale (*Current Focal Length*), le capteur (*Filmback*) ; le recul fait la perspective | La caméra posée et pilotée (cycle précédent) |
| 0:34 | La mise au point (*Focus Settings*) et l'ouverture (*Current Aperture*) | Le capteur et la focale (cycle précédent) |
| 0:46 | La composition : la vue cinématique et ses repères (*Grid (3x3)*, cadres), les tiers, les lignes directrices, l'espace, l'horizon, la hauteur de caméra, la lumière | La caméra et ses réglages (section 1) |
| 1:08 | Rien : `CAM_Profil`, par copie de `CAM_Heros` | La copie (`Ctrl + D`) et la saisie d'une position (chapitre 1) ; la composition (cycle précédent) |
| 1:16 | L'exposition physique en plein jour : ouverture, vitesse, ISO, en crans ; la compensation propre à la caméra ; l'exposition locale, expliquée | Le `PPV_Global` en *Manual* et l'*Exposure Compensation* (chapitre 4) |
| 1:56 | La balance des blancs, le contraste et la saturation | Les rubriques du Post Process Volume (chapitre 4), la température des lumières (chapitre 4) |
| 2:08 | La correction par plages : ombres, tons moyens, hautes lumières | Les roues de la rubrique *Global* (cycle précédent) |
| 2:20 | La courbe de ton (*Film*) | L'étalonnage (section 4) |
| 2:28 | La LUT | L'import d'une texture (chapitre 3) |
| 2:40 | Le bloom, le vignettage, l'aberration chromatique, les lens flares | Les reflets du ciel sur la peinture (chapitres 3 et 4) |
| 2:55 | Rien : l'atelier | Tout le matin |
| 3:15 | Rien : la mise en situation sur la Yaris | Copier et coller des acteurs (chapitre 1) ; la mise au point (section 1) ; `L_Yaris` et `Roue_AVG` (chapitre 2) |

### Ce que le chapitre ne refait pas

| Déjà vu | Où | Ce que le chapitre 5 en fait |
|---|---|---|
| Navigation en `Z` `Q` `S` `D`, Outliner, *Details*, renommer, *Game View*, dupliquer (`Ctrl + D`), copier et coller (`Ctrl + C`, `Ctrl + V`), taper une position | Chapitre 1 | Réutilisés sans explication |
| Les quatre signets de `L_Plateau` : héros, profil, détail, dessus | Chapitre 1 | Points de départ des caméras, posés aux places des images de ce chapitre |
| Le pilotage d'un acteur (*Pilot '…'*), sur une lumière | Chapitre 4 (figure 4.42) | Rappelé en une phrase. Seuls `Ctrl + Maj + P`, le bouton d'éjection de la vue et les bandes du format sont nouveaux |
| Taper l'unité dans un champ (`25mm`) | Chapitre 1 | Les distances de mise au point, les positions et les tailles de capteur se tapent avec leur unité |
| L'import d'une texture et sa fenêtre Interchange | Chapitre 3 | Même geste pour les LUT |
| Le Post Process Volume, *Infinite Extent (Unbound)*, les cases d'override | Chapitre 4 | Le `PPV_Global` reçoit l'étalonnage et les effets |
| La convention d'exposition : *Manual*, *Apply Physical Camera Exposure*, *Exposure Compensation* | Chapitre 4 (décision 9) | Gardée pour la vue de travail ; chaque caméra prend sa propre compensation, 0, et les réglages du plein jour |
| L'*HDRI Backdrop* du plateau et son soleil ; le soleil de `L_Exterieur` | Chapitre 4 | La lumière de la composition ; le contre-jour des paliers |
| La ConceptCar habillée : `MI_Peinture` rouge cerise, vitres fumées, aluminium brossé, la signature « ÉDITION CONCEPT · TRL01 » sur le flanc gauche | Chapitre 3 | Sujet des images ; la signature est lisible dans `CAM_Heros` et `CAM_Profil` |
| `L_Yaris`, la hiérarchie de la Yaris, l'acteur `Roue_AVG` | Chapitre 2 (décision 14) | La mise en situation y reprend la mise au point |
| Le geste de trace : *Game View*, puis *High Resolution Screenshot* avec ses réglages par défaut | Chapitre 4 (décision 19) | Sert à capturer la vue pour le défi de la LUT personnelle, sans aucun réglage de l'outil |

### Ce que l'on survole

Hors séance, ou en défi :
- la mise au point par suivi (*Tracking*) : un défi ;
- l'étalonnage propre à une caméra, dans sa rubrique *Post Process* : un défi ;
- la création de sa propre LUT dans Affinity ou GIMP : un défi ★★ ;
- la vue comme posemètre (le curseur *EV100*, *Game Settings* décoché) : un défi ★★ ;
- les caméras en plus (`CAM_Dessus`, `CAM_Arriere`, `CAM_Situation_Soleil`, `CAM_Heros_Cinema`) : des paliers ★ et des exercices complémentaires ;
- les autres repères de composition (*Grid (2x2)*, *Crosshair*, *Rabatment*, les cadres de sécurité) : montrés, non pratiqués ;
- *Local Exposure* : ses réglages, posés par la recette, sont expliqués mais non retouchés ; *Exposure Compensation Curve* et *Exposure Metering Mask* ne sont pas traités ;
- *Film Grain*, le noyau du bloom *Convolution* : cités, ou en défi ;
- *Crop Settings* : le recadrage 2,39:1 des images du formateur, en palier ★, hors livrables ; le facteur anamorphique et *Petzval Bokeh* ne sont pas traités ;
- les réglages du Path Tracer du volume : relèvent du chapitre 6 ;
- les rails et grues de caméra : relèvent du mouvement, au chapitre 6 s'il le retient ;
- le panneau *Color Grading* : une option, montrée en une phrase ;
- OpenColorIO : non traité.

## Le minutage

| Horaire | Durée | Séquence | Ancre | Modalité |
|---|---|---|---|---|
| 0:00 | 8 min | Ouverture : où l'on en est, la cible, le point de départ | — | Collectif 5 min + geste guidé 3 min |
| 0:08 | 38 min | Cine Camera : objectifs, capteurs, profondeur de champ | `ch5_sec1_title` | 3 cycles : démo 6 + guidé 7 ; démo 6 + guidé 7 ; démo 6 + guidé 6 |
| 0:46 | 30 min | Composer une image | `ch5_sec2_title` | Démo 8 + guidé 14 + autonomie 8 (`CAM_Profil`) |
| 1:16 | 25 min | Exposition : ISO, vitesse, ouverture | `ch5_sec3_title` | Démo 7 + guidé 13 + autonomie 5 |
| 1:41 | 15 min | Pause | | |
| 1:56 | 24 min | Étalonnage dans le Post Process Volume | `ch5_sec4_title` | 2 cycles : démo 5 + guidé 7 ; démo 5 + guidé 5 ; autonomie 2 |
| 2:20 | 20 min | Courbe de ton et LUT | `ch5_sec5_title` | 2 cycles : démo 4 + guidé 4 ; démo 5 + guidé 6 ; autonomie 1 |
| 2:40 | 15 min | Effets d'optique | `ch5_sec6_title` | Démo 5 + guidé 8 + autonomie 2 |
| 2:55 | 20 min | Atelier : quatre images prêtes à calculer | `ch5_sec7_title` | Lancement 2 + autonomie 15 + contrôle 3 |
| 3:15 | 12 min | Mise en situation : les caméras sur la Yaris | `ch5_sec8_title` | Démo 2 + guidé 10 |
| 3:27 | 3 min | Clôture et passage à l'après-midi | — | Collectif |
| 3:30 | | Déjeuner | | |

Sur 3 h 15 de contenu : 59 minutes de démonstration, 90 minutes de pratique guidée, 33 minutes en autonomie et 13 minutes en collectif. La section 2 prend ses 30 minutes à la section 1 (9 minutes), à l'exposition (5), à l'étalonnage (6), à la courbe et à la LUT (3), aux effets (3), à la mise en situation (3) et à la clôture (1).

## Avant la journée

### Les postes des apprenants
- [ ] Le projet `TRL01_Imagerie` de la semaine s'ouvre sur `L_Plateau`, avec la ConceptCar et son `PPV_Global`. `L_Exterieur` et `L_Yaris` sont dans `/Game/TRL01/Maps/`. Les quatre signets du chapitre 1 sont dans `L_Plateau`.
- [ ] 7-Zip est installé (consigne de préparation du poste, écrite par le chapitre 1).
- [ ] Pour un poste sans travail exploitable :
  - `TRL01_ch5_secours.zip` est extrait, et son dossier `TRL01/` copié dans `Content/`, **éditeur fermé** ;
  - puis, pour la mise en situation, `TRL01_ch5_secours_yaris.7z` est extrait avec 7-Zip et le mot de passe de la semaine, et copié **après** le paquet principal ;
  - si la ConceptCar manque, `Content\ConceptCar\` se recopie depuis `TRL01_PhotoStudio`.
- [ ] L'archive `TRL01_ch5_luts.zip` est décompressée dans `C:\TRL01\Exercices\ch5\` (convention commune, hors OneDrive).
- [ ] Les shaders du projet sont compilés : ouvrir `L_Plateau`, `L_Exterieur` et `L_Yaris` une fois avant 9 h 00.
- [ ] Facultatif, pour le défi ★★ de la LUT personnelle : Affinity ou GIMP est installé. Photoshop convient s'il est déjà présent.

### Le poste de démonstration
- Le projet du formateur, avec les niveaux corrigés :
  - `L_Plateau_Cameras_Corrige` et `L_Exterieur_Cameras_Corrige`, dans le paquet `TRL01_ch6_secours.zip` ;
  - `L_Yaris_Cameras_Corrige`, dans le paquet `TRL01_ch6_secours_yaris.7z`.
- Les quatre images du corrigé ouvertes dans une visionneuse, pour l'ouverture, avec quelques images de référence de photographie automobile (trois quarts bas, profil pur, détail en faible profondeur de champ), au choix du formateur.
- Le projet de référence *CarRendering* et ses trois caméras `Stillshot_Cam01` à `03`, pour montrer l'intention d'origine.
- *Editor Preferences* : l'échelle de l'interface agrandie pour le vidéoprojecteur.

### Le matériel de la salle
- Au paperboard :
  - l'échelle des crans : ouverture f/2,8 · f/4 · f/5,6 · f/8 · f/11 · f/16 ; vitesse 1/60 · 1/125 · 1/250 · 1/500 · 1/1000 · 1/2000 ; ISO 50 · 100 · 200 · 400 ;
  - la règle de la matinée : « Plein jour sur le plateau : EV 14, soit f/8, 1/250 s, ISO 100. »
- Un schéma du plateau vu de dessus (figure 5.13) : le carré du mur, la voiture, les caméras, le soleil.

## Les sections

### 0:00 · Ouverture (8 min)

**Prérequis déjà vus :** ouvrir un niveau (chapitre 1) ; le `PPV_Global` et la convention d'exposition (chapitre 4).
**Nouveau :** rien.

- **Où l'on en est.** La ConceptCar a reçu ses matériaux (jour 3). Le plateau, le cyclo et le parc sont éclairés (jour 4). Côté production, la Yaris a été importée, habillée et ses émissifs posés. Ce matin, on conçoit les images de la semaine, comme un photographe automobile : cadrer, composer, exposer, traiter l'image. Cet après-midi, on anime et on calcule.
- **La promesse du chapitre 4.** « La compensation de −5 correspond à un réglage d'appareil photo en plein soleil ; vous le réglerez comme un photographe au chapitre 5 ». C'est ce matin.
- **La cible.** Les quatre images du corrigé (figure 5.1), et ce qu'elles ont de plus qu'une vue d'avant, de trois quarts ou de côté : une intention, une composition, une lumière. « À midi, vos quatre images sont prêtes à calculer. »
- **Le point de départ.** Chacun ouvre `L_Plateau`. Sans travail exploitable : le paquet de secours, copié avant le lancement.
- **Geste guidé (3 min) :**
  1. sélectionner `PPV_Global` et vérifier *Lens > Exposure* : *Metering Mode* sur *Manual*, *Apply Physical Camera Exposure* coché, la valeur d'*Exposure Compensation* notée sur un post-it (vers −4) ;
  2. dans le menu des modes d'affichage, rubrique *Exposure*, vérifier que *Game Settings* est coché.

**Point de contrôle :** chaque écran montre `L_Plateau`, et le post-it porte la compensation du niveau.

**Point d'observation :** un apprenant qui a décoché *Game Settings* au chapitre 4 voit une exposition fixe, qui ne réagira à aucun réglage du matin.

### Section 1 · Cine Camera : objectifs, capteurs, profondeur de champ (`ch5_sec1_title`) · 0:08 (38 min)

**Prérequis déjà vus :** le pilotage d'un acteur (*Pilot*), enseigné sur une lumière (chapitre 4, figure 4.42) ; le menu de caméra de la vue 3D et les signets (chapitres 1 et 4) ; l'Outliner, le panneau *Details*, renommer avec `F2`, la navigation en `Z` `Q` `S` `D` (chapitre 1) ; taper une valeur avec son unité (chapitre 1).
**Nouveau :** *Create Camera > Cine Camera Actor* ; pour le pilotage, seulement `Ctrl + Maj + P` (*Pilot Selected Actor*), le bouton d'éjection de la vue et les bandes du format ; *Current Focal Length* ; *Filmback* et ses préréglages ; le format de l'image ; *Focus Settings* ; *Current Aperture* ; *Draw Debug Focus Plane*.

**Notions**
- **La Cine Camera Actor** imite une caméra de cinéma : un capteur, un objectif, une mise au point. On la crée depuis le menu de caméra de la vue 3D (*Create > Create Camera > Cine Camera Actor*) : elle naît à l'endroit et dans la direction de la vue. Le panneau *Place Actors* la propose aussi, rubrique *Cinematic*.
- **Piloter, en rappel.** Le chapitre 4 l'a enseigné sur une lumière. Sur une caméra, la vue 3D regarde à travers elle, et naviguer la déplace : c'est le geste du cadrage. Nouveau ici : `Ctrl + Maj + P` (*Pilot Selected Actor*) ; la rubrique *Cameras* du menu de caméra de la vue ; le bouton d'éjection ; les bandes du format. Pour sortir : *Stop piloting '…'* dans le menu contextuel, *Stop Piloting Actor* dans le menu de caméra de la vue, ou le bouton d'éjection. À vérifier à l'écran.
- **La focale** (*Current Focal Length*) règle l'angle de vue. **Le recul, lui, fait la perspective.** Deux images prises du même endroit, à 50 et à 70 mm, ont exactement la même perspective : la seconde est un recadrage de la première. Ce qui « tasse » et flatte une voiture, c'est la distance ; la longue focale est le moyen de garder la voiture grande dans le cadre à cette distance. Sur le plateau, le plus grand recul est sur les diagonales, vers les coins arrondis du mur (environ 11,5 m utiles, à recaler).
- **Le capteur** (*Filmback*) fixe le format de l'image et le champ : *16:9 DSLR* (36 × 20,25 mm) pour les vues en 16:9 ; un capteur carré tapé à la main (24 × 24 mm) pour le 1:1. Le préréglage d'usine est *16:9 Digital Film* (23,76 × 13,365 mm). Les caméras du formateur emploient le même capteur 36 mm.
- **L'objectif** (*Lens Settings*) : le préréglage d'usine *Universal Zoom* couvre de 4 à 1000 mm et de f/1,2 à f/22. On le garde.
- **La mise au point** (*Focus Settings*) :
  - *Focus Method* sur *Manual* (valeur d'usine), *Manual Focus Distance* en centimètres. **Une caméra neuve fait le point à 100 000 cm, soit 1 km** ;
  - la pipette à droite de *Manual Focus Distance* prend la distance d'un clic dans la vue ;
  - *Draw Debug Focus Plane* affiche le plan de netteté en violet ;
  - autres méthodes : *Tracking* (en défi), *Disable* (le choix du formateur sur ses caméras d'origine), *Do Not Override*.
- **L'ouverture** (*Current Aperture*, en f-stop, 2,8 d'usine). Plus le nombre est petit, plus la zone nette est courte. Elle change aussi la luminosité : la section 3 y revient.

**Cycle 1 · Placer et piloter (0:08, démo 6 min + guidé 7 min)**

*Vous montrez :*
1. Le signet héros de `L_Plateau`, posé au chapitre 1, rappelé, puis *Create Camera > Cine Camera Actor* : la caméra apparaît à la place de la vue.
2. `F2` : `CAM_Heros`. Clic droit dans l'Outliner, *Pilot 'CAM_Heros'*, en une phrase. Le nouveau : `Ctrl + Maj + P`, le libellé du pilote et le bouton d'éjection, les bandes du format.
3. **Les deux surprises de la première pose** (2 min sur les 6) :
   - l'image pilotée est environ **un cran plus claire** que la vue libre : la caméra impose son ouverture d'usine, f/2,8, au lieu du f/4 de la vue de travail. « C'est normal ; on le règle à la section 3 » ;
   - la mise au point d'usine est à **100 000 cm (1 km)**. Dès qu'on allonge la focale, la voiture devient floue. « On le règle au cycle 3. »

*Ils font :*
1. Dans `L_Plateau`, rappeler le signet héros.
2. Créer la Cine Camera, la nommer `CAM_Heros`, la piloter, puis l'éjecter.
3. Comparer la vue pilotée et la vue libre : la vue pilotée est un peu plus claire.
4. La piloter de nouveau avec `Ctrl + Maj + P`.

**Cycle 2 · Focale, capteur et recul (0:21, démo 6 min + guidé 7 min)**

*Vous montrez :*
1. *Current Camera Settings* : *Filmback*, *Lens Settings*, *Focus Settings*, *Current Focal Length*, *Current Aperture*.
2. La même taille de voiture à 24 mm de près, puis à 70 mm de loin : la calandre enfle à 24 mm, les proportions reviennent à 70 mm. Puis, **sans bouger la caméra**, 50 puis 70 mm : la perspective ne change pas, seul le cadre se resserre. « C'est le recul qui fait la perspective. »
3. *Filmback* : la liste des préréglages, puis *16:9 DSLR*.

*Ils font :*
1. `CAM_Heros` : *Filmback* sur *16:9 DSLR*, *Current Focal Length* à `50`.
2. Piloter, reculer le long de la diagonale avant gauche jusqu'à environ 11,5 m, sans sortir du mur. La voiture est floue : c'est la mise au point à 1 km.
3. Sans bouger, essayer 70 mm, puis revenir à 50 mm : constater que seul le cadre change.

**Cycle 3 · Mise au point et profondeur de champ (0:34, démo 6 min + guidé 6 min)**

*Vous montrez :*
1. *Manual Focus Distance* : 100 000 cm. *Draw Debug Focus Plane*, puis la pipette sur le centre de la roue avant gauche : le plan violet le traverse.
2. *Current Aperture* à 2,8, puis à 8 : la zone nette s'allonge, et l'image s'assombrit. « On y revient à la section 3. »
3. Un capteur carré : *Sensor Width* `24mm`, *Sensor Height* `24mm`.

*Ils font :*
1. `CAM_Heros` : la pipette sur la roue avant gauche, *Current Aperture* `8`. Toute la voiture est nette ; l'image est plus sombre.
2. Rappeler le signet détail, créer `CAM_Detail`, *Sensor Width* `24mm`, *Sensor Height* `24mm`, *Current Focal Length* `100`, *Current Aperture* `2.8`, la pipette sur le centre de la jante. Son cadrage se compose à la section 2.

**Points de contrôle**
- L'Outliner montre `CAM_Heros` et `CAM_Detail`, sans `.1`.
- `CAM_Heros` : 50 mm, *16:9 DSLR*, f/8, nette. `CAM_Detail` : 100 mm, 24 × 24 mm, f/2,8.

**Points d'observation**
- Une caméra qui saute à chaque mouvement de souris : elle est pilotée. Éjecter dès que le cadrage est bon.
- Une focale de 10 à 20 mm après la création : la caméra a pris le champ de la vue. Taper la focale.
- « Ma caméra est plus claire que la vue » : f/2,8 d'usine contre f/4, un cran d'écart. Ne pas toucher l'*Exposure Compensation* du volume.
- Le bord ou le dos du mur dans le cadre : la caméra est passée derrière le mur. La ramener à l'intérieur, à moins de 11,5 m sur la diagonale.
- Tout est flou : *Manual Focus Distance* est restée à 100 000 cm, ou la pipette a pris le sol ou le mur.
- *Current Aperture* refuse une valeur : elle est bornée par *Lens Settings*.

**Quiz prévus (3)**
1. « Deux images de la ConceptCar, prises du même endroit à 50 et à 70 mm : laquelle tasse le plus la perspective ? » Réponse : aucune, elles ont la même perspective ; la seconde est un recadrage. C'est le recul qui fait la perspective. Leurres : celle à 70 mm ; celle à 50 mm ; cela dépend du capteur.
2. « Votre caméra neuve montre la ConceptCar toute floue. Pourquoi ? » Réponse : la mise au point d'usine est à 100 000 cm (1 km). Leurres : l'ouverture est trop petite ; le capteur est trop petit ; *Game Settings* est décoché.
3. « Qu'est-ce qui rend le cadre de `CAM_Detail` carré ? » Réponse : un capteur aux côtés égaux. Leurre : la focale de 100 mm.

**Défi (★) :** la mise au point qui suit. Copier `CAM_Heros` (`Ctrl + D`) et nommer la copie `CAM_Heros_Suivi`. *Focus Method* sur *Tracking*, *Actor to Track* sur `ConceptCar`, *Relative Offset* vers le centre de la roue avant gauche, environ (155 ; −87 ; 38) cm (à recaler). Piloter la copie autour de la voiture : la netteté reste sur la roue ; le chapitre 6 en tirera une image fixe, en palier (`LS_Fixe`), mais ne la reprend pas dans sa séquence. On garde `CAM_Heros_Suivi` ; `CAM_Heros` n'est jamais touchée.

### Section 2 · Composer une image (`ch5_sec2_title`) · 0:46 (30 min)

**Prérequis déjà vus :** la caméra, sa focale, son capteur, sa mise au point (section 1) ; les signets (chapitre 1) ; la lumière de l'HDRI du plateau (chapitre 4).
**Nouveau :** la vue cinématique (*Viewport Type > Cinematic Viewport*) et ses repères de composition (*Composition Overlays* : *Grid (3x3)*, *Grid (2x2)*, *Crosshair*, *Rabatment* ; cadres *Action Safe*, *Title Safe*, *Custom Safe*, *Letterbox Mask*) ; *Default Viewport* pour revenir ; les règles de composition d'une image automobile.

**Notions**
- **Une image, une intention.** Avant de régler, on sait ce que l'image doit dire : la présence (héros), le dessin (détail), la ligne (profil), l'usage (situation). Les règles qui suivent servent cette intention ; elles ne s'appliquent pas toutes à chaque image.
- **Les repères de l'éditeur.** La vue 3D ordinaire n'a pas de grille. Dans le menu de caméra de la vue, la rubrique *Viewport Type* propose *Cinematic Viewport* : la vue devient une vue cinématique, au format de la caméra pilotée, avec un bouton de repères. Le formateur et l'apprenant y trouvent :
  - les *Composition Overlays* : *Grid (3x3)*, la grille des tiers ; *Grid (2x2)*, les axes ; *Crosshair*, le centre ; *Rabatment*, les deux carrés du rabattement ;
  - les cadres : *Action Safe* (95 %), *Title Safe* (90 %), *Custom Safe* (85 %), et *Letterbox Mask*, un masque au format cinéma, 2,35:1 par défaut ;
  - une teinte réglable pour les repères.

  On revient à la vue ordinaire par la même rubrique, *Default Viewport*. Libellés lus dans les sources (`FilmOverlays.cpp`, `LevelSequenceEditorCommands.cpp`, `LevelViewportActions.cpp`) ; leur place exacte et leur emploi hors séquence sont à vérifier à l'écran.
- **Les tiers.** On place le sujet, ou son point fort, sur une ligne ou une intersection des tiers, plutôt qu'au centre. Quand la voiture remplit le cadre, la règle s'applique à son point fort (la face avant, la roue) et aux lignes horizontales (le sommet du mur, l'horizon).
- **Les lignes directrices.** Les lignes du décor et de la carrosserie conduisent le regard vers le sujet. Sur le plateau : le sommet du mur, ses deux pans qui filent vers un coin, la ligne d'épaule et le bas de caisse de la voiture.
- **L'espace.** On laisse de l'air devant la voiture, du côté où elle « regarde » : une voiture qui touche le bord du cadre par l'avant paraît bloquée.
- **L'horizon et la hauteur de caméra.** La hauteur de la caméra place l'horizon et donne le caractère de l'image :
  - basse (40 à 60 cm) : la voiture domine, elle a de la présence ;
  - à hauteur de caisse (70 à 75 cm, mi-hauteur de la voiture) : un profil pur, sans toit ni dessous de caisse, comme un plan ;
  - haute : une vue graphique, la voiture dessinée sur le sol.
  Par défaut, on garde la caméra horizontale pour que les verticales restent droites.
- **L'inclinaison** (le Roll, *Rotation X* dans *Details*), demandée par le formateur pour l'image héros. Une phrase à enseigner : une inclinaison de quelques degrés dynamise l'image ; à 1 ou 2°, elle passe pour une erreur de niveau ; au-delà d'une dizaine de degrés, la voiture semble glisser et l'image tourne à l'effet de style. Dans `CAM_Heros`, −4° rend horizontal le pan droit du mur et fait monter le pan gauche vers l'avant de la voiture, à environ 8° : la voiture semble prendre son élan vers l'espace libre.
- **La focale et le recul** (section 1). Le recul tasse et flatte ; la focale cadre. Sur le plateau, le plus grand recul est sur les diagonales.
- **La profondeur de champ comme outil de lecture.** La zone nette dit où regarder : nette sur la roue, floue sur le reste, l'image parle de la roue.
- **La lumière.** Le soleil de l'HDRI sculpte la carrosserie. Pour l'image héros, la recette le tourne devant la voiture, un peu sur sa droite, à 30 à 35° de hauteur (à recaler) : la face avant et le capot au soleil, le flanc dans une ombre douce lue par les reflets du ciel, un filet de lumière sur la ligne d'épaule.

**Les images du plateau et leur composition** (positions dans le repère du monde : voiture à l'origine, avant vers +X, flanc gauche vers −Y ; toutes à recaler)

| Caméra | L'intention | Position, visée, hauteur | Focale | Les règles appliquées |
|---|---|---|---|---|
| `CAM_Heros` | La présence : la voiture qui domine, en trois quarts avant | Sur la diagonale avant gauche, à environ 11,5 m : (813 ; −813 ; 55) cm, visée (191 ; −31 ; 72), rotation (−4 ; 1 ; 128,5) | 50 mm | Caméra basse ; la voiture sur le tiers droit, environ la moitié de la largeur du cadre, l'avant ouvert sur un bon tiers d'espace libre à gauche ; le coin du mur, derrière la voiture, calé sur le tiers droit au-dessus du toit ; le Roll de −4° rend horizontal le pan droit du mur et fait monter le pan gauche vers l'avant ; le ciel en haut, plus large à droite ; f/8, toute la voiture nette |
| `CAM_Detail` | Le dessin : la roue et la ligne de flanc qui part d'elle | Devant et à gauche de la roue avant gauche, à environ 6,5 m d'elle, en rasant le flanc : (718 ; −425 ; 45) cm, visée (155 ; −100 ; 40), rotation (0 ; −0,4 ; 150) | 100 mm, 1:1 | La roue sur l'intersection basse gauche des tiers ; la ligne de flanc en diagonale vers le coin opposé ; f/2,8, environ 50 cm nets autour de la roue, le flanc qui file dans le flou |
| `CAM_Profil` | La ligne : un profil pur, comme un plan | Face au flanc gauche, contre le mur : (100 ; −950 ; 72) cm, rotation (0 ; 0 ; 90), horizontale | 40 mm | Hauteur de caisse ; la caméra décalée de 90 cm vers l'avant, sans être tournée, pour faire glisser la voiture à droite et laisser un tiers d'air devant elle ; le sommet du mur, ligne horizontale, près du tiers supérieur ; f/8 |

Pour `CAM_Profil`, le mur limite le recul à environ 8,5 m du flanc : 40 mm y cadre la voiture avec de l'air ; une focale plus longue la couperait. La perspective est celle de ce recul, quelle que soit la focale.

**Vous montrez (8 min)**
1. Le schéma du plateau vu de dessus (figure 5.13) : le carré du mur, ses diagonales, la voiture, les trois caméras, le soleil.
2. `CAM_Heros` pilotée, puis *Viewport Type > Cinematic Viewport* ; le bouton des repères, *Grid (3x3)*. Une ou deux minutes sur les autres repères et les cadres.
3. `CAM_Heros` composée en direct : la hauteur à 55 cm, la voiture décalée à droite, l'air devant, les pans du mur qui filent vers elle, le ciel en haut. Puis la même voiture à 1,6 m de haut : « Laquelle a de la présence ? »

**Ils font (14 min)**
1. `CAM_Heros` : piloter, passer en vue cinématique, *Grid (3x3)*. Descendre à environ 55 cm (ou taper *Location* `813cm`, `-813cm`, `55cm` et *Rotation* `-4`, `1`, `128.5`). Composer : la voiture sur le tiers droit, l'air devant, le coin du mur au-dessus du toit ; vérifier l'inclinaison (pan droit horizontal, pan gauche qui monte vers l'avant). Reprendre la mise au point sur la roue avant gauche. Ceux qui ont `CAM_Heros_Suivi` lui tapent les mêmes *Location* et *Rotation*.
2. `CAM_Detail` : piloter, se placer devant et à gauche de la roue avant, à environ 45 cm du sol, en rasant le flanc (ou taper *Location* `718cm`, `-425cm`, `45cm`, *Rotation* `0`, `-0.4`, `150`). Composer : la roue sur un tiers bas, la ligne de flanc en diagonale. Reprendre la mise au point sur le centre de la jante.
3. Comparer à la figure 5.16 et à la figure 5.18.

**Seuls (8 min) : `CAM_Profil`, par copie de `CAM_Heros`.**
1. Éjecter la vue. Sélectionner `CAM_Heros`, `Ctrl + D`, puis `F2` : `CAM_Profil`.
2. *Details*, *Transform* : *Location* X `100cm`, Y `-950cm`, Z `72cm` ; *Rotation* X `0`, Y `0`, Z `90`.
3. *Current Focal Length* : `40`.
4. Piloter, en vue cinématique avec la grille : la voiture à droite, un tiers d'air devant elle ; le sommet du mur au-dessus, près du tiers supérieur. Ne pas tourner la caméra.
5. Refaire la mise au point avec la pipette, sur la portière avant gauche (environ 850 cm).

**Points de contrôle**
- Chacun sait dire l'intention de chacune de ses trois images, et une règle de composition qu'elle applique.
- `CAM_Profil` : 40 mm, horizontale, la voiture entière, l'air devant elle.

**Points d'observation**
- La vue cinématique ne montre pas le bouton des repères : la caméra n'est pas pilotée, ou le bouton est dans la barre de la vue cinématique (à vérifier à l'écran).
- Un cadrage centré, la voiture au milieu : rappeler l'espace devant elle.
- Une caméra trop haute pour `CAM_Heros` (hauteur d'œil) : la voiture paraît petite et plate. Descendre.
- Un profil qui « fuit » : la caméra n'est pas horizontale, ou elle a été tournée au lieu d'être décalée.
- Le dos du mur dans le cadre : la caméra est sortie du carré.
- Un apprenant qui veut 85 mm pour l'image héros : sur le plateau, la voiture déborderait du cadre ; il faudrait 14 à 15 m de recul, que le mur n'offre pas.

**Quiz prévus (3)**
1. « Votre ConceptCar regarde vers la gauche du cadre. Où laissez-vous le plus d'air ? » Réponse : à gauche, devant elle. Leurres : à droite ; au-dessus ; nulle part, la voiture au centre.
2. « Pour un profil pur, sans voir ni le toit ni le dessous de caisse, à quelle hauteur placez-vous la caméra ? » Réponse : à hauteur de caisse, environ la mi-hauteur de la voiture. Leurres : au ras du sol ; à hauteur d'œil ; au-dessus du toit.
3. « Vous dupliquez `CAM_Heros` pour créer `CAM_Profil`. Que réglez-vous de nouveau ? » Plusieurs bonnes réponses : la position et l'orientation, la focale, la mise au point, le nom. Leurre : l'ouverture, qui peut rester à f/8.

**Défi (★) :** la même place, deux images. Copier `CAM_Heros`, passer la copie à 70 mm sans la déplacer, et la recadrer en la tournant vers la voiture (*Rotation Z* vers 132,6) : la voiture remplit le cadre. C'était l'image héros de la première v3.1 ; elle reste en défi, sans nom imposé. Comparer avec `CAM_Heros` : la perspective est identique, seule la composition change.

### Section 3 · Exposition : ISO, vitesse, ouverture (`ch5_sec3_title`) · 1:16 (25 min)

**Prérequis déjà vus :** le `PPV_Global`, *Metering Mode* sur *Manual*, *Exposure Compensation* (chapitre 4) ; *Current Aperture* (section 1) ; la case d'override d'un réglage de post-process (chapitre 4).
**Nouveau :** le cran ; le triangle ouverture, vitesse, ISO ; EV100 et le plein jour ; *Exposure Method* de la Cine Camera ; la rubrique *Post Process* de la caméra : *Lens > Exposure* (*Exposure Compensation*) et *Lens > Camera* (*Shutter Speed (1/s)*, *ISO*) ; les réglages équivalents ; l'exposition locale, expliquée.

**Notions**
- **Trois réglages, une même unité : le cran.** L'ouverture, la vitesse et l'ISO doublent ou divisent la lumière par deux à chaque cran. La vitesse ne règle ici que la luminosité ; l'ISO ne fait pas de bruit dans Unreal Engine.
- **Le plateau est en plein jour.** Son HDRI donne une lumière de jour, et le `PPV_Global` est en *Manual*, *Apply Physical Camera Exposure* coché, compensation vers −4 (à recaler). La vue de travail imite un appareil d'usine, f/4, 1/60 s, ISO 100 (EV100 9,9), que la compensation de −4 ramène à un EV100 effectif d'environ 14 : celui d'un jour lumineux.
- **Vos caméras sont de vrais appareils.** Un photographe, en plein jour, n'utilise pas de compensation : il règle son appareil sur la lumière. Chaque caméra prend donc, dans sa propre rubrique *Post Process* :
  - *Lens > Exposure > Exposure Compensation* : coché, `0`. La caméra ne reprend plus la correction de la vue de travail ;
  - *Lens > Camera* : *Shutter Speed (1/s)* et *ISO*, cochés ;
  - et son ouverture, *Current Aperture*.

  Pour EV 14 : f/8, 1/250 s, ISO 100. C'est un cran sous la règle des photographes au soleil franc, f/16 à 1/125 s (EV 15).
- **Les réglages équivalents, à EV 14 et ISO 100 :** f/2,8 à 1/2000 s ; f/4 à 1/1000 s ; f/5,6 à 1/500 s ; f/8 à 1/250 s ; f/11 à 1/125 s. On choisit l'ouverture pour la netteté, puis la vitesse rend la lumière.
- **Exposer volontairement.** Une image un demi-cran plus claire ou plus dense est un choix ; en contre-jour, on ouvre d'un cran pour déboucher la face à l'ombre.
- **L'exposition locale** (*Lens > Local Exposure*), posée par la recette, neutre et sans effet « HDR » (à relever). Elle sépare l'image en une couche de base et une couche de détail, et réduit le contraste de la base : les ombres se débouchent, les hautes lumières se tiennent. Ses réglages : *Highlight Contrast* et *Shadow Contrast* (sous 1, l'effet est actif ; Epic conseille 0,6 à 1), *Detail Strength* (1 dans la plupart des cas), *Blurred Luminance Blend* (0,4 à 0,6), *Middle Grey Bias* (logarithmique, 0 par défaut ; la référence du formateur était à 10, pour compenser son exposition non physique). On le montre, on n'y touche pas.
- **Une caméra copiée emporte tout,** rubrique *Post Process* comprise : `CAM_Profil`, copiée avant l'exposition, se règle comme les autres ; les copies faites après sont justes d'emblée.

**Vous montrez (7 min)**
1. L'échelle des crans et la règle « Plein jour : EV 14, f/8, 1/250 s, ISO 100 ».
2. `PPV_Global`, *Lens > Exposure* : la compensation vers −4, la case *Apply Physical Camera Exposure*. Puis *Lens > Local Exposure* : ses réglages, *Shadow Contrast* décoché puis recoché.
3. `CAM_Heros` pilotée, à f/8 : sombre. Sa rubrique *Post Process* : *Exposure Compensation* coché à `0` (l'image s'éclaircit de quatre crans : trop), puis *Shutter Speed (1/s)* à `250` et *ISO* à `100`. La lumière revient.
4. Les réglages équivalents sur `CAM_Detail` (figure 5.25).

**Ils font (13 min)**
1. `CAM_Heros` : *Post Process*, *Lens > Exposure* : *Exposure Compensation* coché, `0` ; *Lens > Camera* : *Shutter Speed (1/s)* `250`, *ISO* `100`. Comparer avec la vue libre : même luminosité.
2. `CAM_Profil`, et `CAM_Heros_Suivi` pour ceux qui l'ont : la même chose (f/8, 1/250 s, ISO 100).
3. `CAM_Detail` (f/2,8) : *Exposure Compensation* `0`, *Shutter Speed (1/s)* `2000`, *ISO* `100`.
4. Équivalences sur `CAM_Detail` : f/5,6 à 1/500 s, puis f/8 à 1/250 s : même lumière, zone nette qui s'allonge. Revenir à f/2,8 à 1/2000 s.

**Seuls (5 min) :** l'exposition voulue. Pour chaque caméra, décider d'une image un peu plus claire ou plus dense, et la régler d'un tiers ou d'un demi-cran de vitesse. Noter les réglages sur le post-it.

**Points de contrôle**
- `CAM_Heros` et `CAM_Profil` : compensation 0, f/8, 1/250 s, ISO 100 ; `CAM_Detail` : compensation 0, f/2,8, 1/2000 s, ISO 100.
- Chacun sait dire pourquoi ses caméras n'ont pas de compensation, et pourquoi `CAM_Detail` a une vitesse si rapide.

**Points d'observation**
- Une image quatre crans trop sombre : la caméra a les réglages du plein jour, mais garde la compensation −4 du volume. Cocher *Exposure Compensation* à 0 dans la caméra.
- Une image quatre crans trop claire : la compensation de la caméra est à 0, mais la vitesse et l'ISO sont restés d'usine (1/60 s).
- L'ISO ne change rien : sa case d'override n'est pas cochée.
- Rien ne bouge : *Game Settings* décoché dans la vue.
- La vitesse est un nombre : `2000` veut dire 1/2000 s.
- Les valeurs exactes dépendent de la compensation retenue par la recette : la méthode compte, pas le chiffre.

**Quiz prévus (2)**
1. « Le plateau est en plein jour, à EV 14. Votre caméra est à f/8 et ISO 100. Quelle vitesse, et quelle compensation dans la caméra ? » Réponse : 1/250 s, compensation 0. Leurres : 1/60 s et compensation −4 ; 1/250 s et compensation −4 ; 1/2000 s.
2. « Dans Unreal Engine, monter l'ISO de 100 à 1600 ajoute-t-il du bruit ? » Réponse : non ; le grain est un réglage à part (*Film Grain*).

**Défi (★★) :** la vue comme posemètre. Dans la vue libre, décocher *Game Settings* (rubrique *Exposure*) et régler le curseur *EV100* jusqu'à une image juste. Lire la valeur : c'est l'EV de la scène. Recocher *Game Settings*, puis régler une caméra sur cet EV, à l'ouverture de son choix.

### 1:41 · Pause (15 min)

### Section 4 · Étalonnage dans le Post Process Volume (`ch5_sec4_title`) · 1:56 (24 min)

**Prérequis déjà vus :** le `PPV_Global`, ses rubriques et ses cases d'override (chapitre 4) ; la température des lumières en kelvins (chapitre 4) ; les caméras exposées (section 3).
**Nouveau :** *Color Grading > Temperature* (*Temperature Type*, *Temp*, *Tint*) ; *Color Grading > Global* : *Saturation*, *Contrast*, *Gamma*, *Gain*, *Offset*, et leurs roues ; *Shadows*, *Midtones*, *Highlights* ; *ShadowsMax*, *HighlightsMin*, *HighlightsMax*.

**Notions**
- **Étalonner,** c'est corriger puis orienter les couleurs de l'image finale. Le `PPV_Global` agit sur toutes les caméras du niveau. La recette n'y a posé aucun étalonnage : on part des valeurs d'usine.
- **La balance des blancs** (*Color Grading > Temperature*) : *Temperature Type* sur *White Balance* (valeur d'usine) ; *Temp* à 6500 K rend neutre la lumière du jour ; plus bas, l'image refroidit ; plus haut, elle se réchauffe. *Color Temperature* fait l'opération inverse. *Tint* corrige l'axe vert-magenta.
- **La rubrique *Global*** : *Saturation*, *Contrast*, *Gamma*, *Gain*, *Offset*, avec une roue et une valeur. 1 est neutre (0 pour *Offset*). On commence par la valeur.
- **La correction par plages** : *Shadows*, *Midtones*, *Highlights*, et les seuils *ShadowsMax*, *HighlightsMin*, *HighlightsMax*. Des ombres un peu plus froides, des hautes lumières un peu plus chaudes détachent la carrosserie du mur.
- **Comparer avant et après :** décocher puis recocher la case d'override.
- **Doser.** Des écarts de 5 à 10 % suffisent. Une image de catalogue reste fidèle au rouge cerise ; une image d'ambiance peut s'en écarter.
- **Option :** le panneau *Color Grading* (menu *Window*).

**Cycle 1 · Balance des blancs, contraste et saturation (1:56, démo 5 min + guidé 7 min)**

*Vous montrez :* *Temperature Type* sur *White Balance*, *Temp* à 6500 K, puis 5500 et 7500 ; *Global* : *Contrast*, puis *Saturation*.
*Ils font :* piloter `CAM_Heros` ; *Temp* à la valeur où le mur clair paraît neutre ; *Contrast* `1.1`, *Saturation* `1.05` ; comparer avec et sans.

**Cycle 2 · La correction par plages (2:08, démo 5 min + guidé 5 min)**

*Vous montrez :* *Shadows > Gain* légèrement vers le bleu, *Highlights > Gain* légèrement vers l'orange ; *ShadowsMax*.
*Ils font :* la même chose ; vérifier sur `CAM_Detail` et `CAM_Profil`.

**Seuls (2 min) :** choisir une intention, catalogue ou ambiance, et la dire à son voisin. En solo : l'écrire en une phrase sur le post-it.

**Points de contrôle**
- *Temperature Type* sur *White Balance* ; le mur paraît neutre dans `CAM_Heros`.
- Chacun montre son image avec et sans étalonnage, et nomme son intention.

**Points d'observation**
- Une roue poussée trop loin teinte toute l'image : revenir au centre (double-clic, à vérifier).
- Un réglage sans effet : sa case d'override n'est pas cochée.
- *White Balance* et *Color Temperature* vont en sens inverse.
- Un rouge cerise qui vire à l'orangé ou au rose : la saturation ou une roue va trop loin.

**Quiz prévus (2)**
1. « La lumière de votre scène est à 4500 K, et le mur clair paraît orangé. Avec *White Balance*, quelle valeur de *Temp* le rend neutre ? » Réponse : 4500 K.
2. « Des ombres plus froides sans toucher aux hautes lumières : où agissez-vous ? » Réponse : *Shadows* (*Gain* ou *Offset*, roue vers le bleu).

**Défi (★) :** un étalonnage propre à `CAM_Detail`, dans sa rubrique *Post Process* : *Global > Saturation* à `1.15`.

### Section 5 · Courbe de ton et LUT (`ch5_sec5_title`) · 2:20 (20 min)

**Prérequis déjà vus :** l'étalonnage (section 4) ; l'import d'une texture, le Texture Editor (chapitre 3) ; ranger dans un dossier (chapitre 1).
**Nouveau :** la courbe de ton ; *Film* : *Method* (*Filmic*, *Standard ACES*), *Slope*, *Toe*, *Shoulder*, *Black clip*, *White clip* ; *Tone Curve Amount* ; la LUT ; *Texture Group* = *ColorLookupTable* ; *Color Grading LUT* et *Color Grading LUT Intensity*.

**Notions**
- **La courbe de ton** transforme la lumière calculée, sans limite haute, en couleurs d'écran. Sa forme en S écrase doucement les hautes lumières (*Shoulder*) et les ombres profondes (*Toe*) ; *Slope* donne le contraste des tons moyens. Elle s'applique après l'étalonnage.
- ***Film > Method*** : *Filmic*, réglable ; *Standard ACES*, sur laquelle les réglages *Film* ne s'appliquent pas. *Black clip* et *White clip* : à laisser.
- ***Tone Curve Amount*** (*Color Grading > Misc*) atténue la courbe ; à 0, avec *Expand Gamut* à 0, elle est coupée. On le montre, on le remet à 1.
- **La LUT** : une table de correspondance de 256 × 16 pixels (un cube de 16 × 16 × 16 couleurs). Elle s'applique en fin de chaîne, sur l'image en sRGB ; Epic la recommande pour un look rapide. *Color Grading LUT Intensity* la dose.
- **Préparer une LUT importée :** *Texture Group* sur *ColorLookupTable* (sans mipmaps, sans sRGB, sans compression).
- **Où ranger :** `/Game/TRL01/Textures/LUT/`, dossier qui existe depuis le jour 1, sous le nom `T_LUT_<Nom>`.
- **Les LUT du moteur :** `LUT_Afternoon`, `LUT_Daytime`, `LUT_Morning`, `LUT_Night`, dans `/Engine/MapTemplates/lut/`.

**Cycle 1 · La courbe de ton (2:20, démo 4 min + guidé 4 min)**

*Vous montrez :* le schéma de la courbe (figure 5.33), *Filmic* et *Standard ACES*, *Toe*, *Shoulder*, *Tone Curve Amount*.
*Ils font :* comparer *Filmic* et *Standard ACES* sur `CAM_Heros`, garder *Filmic* ; essayer *Toe* et *Shoulder*.

**Cycle 2 · La LUT (2:28, démo 5 min + guidé 6 min)**

*Vous montrez :* les quatre LUT (figure 5.36), l'import de `TRL01_ch5_lut_chaud.png`, *Texture Group*, *Color Grading LUT*.
*Ils font :* ouvrir `/Game/TRL01/Textures/LUT/`, importer les quatre PNG, les renommer, régler leur *Texture Group*, appliquer `T_LUT_Neutre` (contrôle), puis `T_LUT_Chaud` à 0,5.

**Seuls (1 min) :** garder une LUT et son intensité, ou aucune.

**Points de contrôle**
- Les quatre LUT sont dans `/Game/TRL01/Textures/LUT/`, en *ColorLookupTable*.
- `T_LUT_Neutre` ne change rien à l'image.

**Points d'observation**
- Une LUT en bandes ou en couleurs fausses : son *Texture Group* n'est pas sur *ColorLookupTable*.
- *Slope*, *Toe* et *Shoulder* sans effet : *Method* est restée sur *Standard ACES*.

**Quiz prévus (2)**
1. « Une LUT importée couvre l'image de bandes. Que vérifiez-vous d'abord ? » Réponse : son *Texture Group*.
2. « Où agit la LUT dans la chaîne ? » Réponse : en fin de chaîne, après la courbe de ton.

**Défi (★★) :** votre propre LUT, dans Affinity, avec GIMP en note, Photoshop s'il est présent. Environ 15 à 20 minutes. La méthode place la LUT neutre dans la capture : les réglages globaux touchent les deux de la même façon, puis on ne garde que la LUT.
1. Décocher *Color Grading LUT*. Piloter `CAM_Heros`, puis le geste de trace du chapitre 4 : *Game View*, *High Resolution Screenshot*, réglages par défaut. L'image PNG part dans `Saved/Screenshots/WindowsEditor/`.
2. Affinity, studio *Pixel* : *File > Open*, la capture ; *File > Place…*, `TRL01_ch5_lut_neutre.png`, *Original Size*, puis X `0`, Y `0` dans le panneau *Transform*.
3. *Layer > New Adjustment Layer* : *White Balance*, *Curves*, *HSL*, *Levels*… en haut du panneau *Layers*. Réglages globaux seulement.
4. *Document > Flatten*, puis *Document > Resize Canvas* à 256 × 16 px, ancre en haut à gauche.
5. *File > Export*, PNG, taille inchangée, RGB/8 sRGB : `TRL01_ch5_lut_perso.png`.
6. Importer, `T_LUT_Perso`, *ColorLookupTable*, appliquer.

**En note, GIMP 3 :** *File > Open as Layers…* la LUT neutre, placée en 0, 0 (*Edit Layer Attributes…*) ; *Image > Flatten Image* avant de régler ; *Colors > Curves…* et les autres ; *Rectangle Select* 0, 0, 256 × 16, *Image > Crop to Selection* ; *File > Export As…*, PNG 8 bits. **Photoshop :** la méthode d'Epic, les calques de réglage glissés sur la LUT neutre. Affinity demande un compte Canva gratuit ; GIMP n'en demande aucun. Libellés d'Affinity documentés pour Affinity Photo 2 : à vérifier dans la version 3 (points 20 et 21).

### Section 6 · Effets d'optique (`ch5_sec6_title`) · 2:40 (15 min)

**Prérequis déjà vus :** l'HDRI du plateau et son soleil (chapitre 4) ; le `PPV_Global` et ses cases d'override (chapitre 4) ; `CAM_Heros` étalonnée (sections 4 et 5).
**Nouveau :** *Lens > Bloom* (*Preferred Method*, *Intensity*) ; *Lens > Image Effects* (*Vignette Intensity*, *Vignette Type*) ; *Lens > Chromatic Aberration* (*Intensity*, *Start Offset*) ; *Lens > Lens Flares* (*Intensity*, *Threshold*, *Tint*, *BokehSize*).

**Notions**
- **Les imperfections d'un objectif** rendent une image crédible, à petite dose, dans la rubrique *Lens* du volume.
- **Ce que la recette a posé** (à relever) : un bloom léger, un vignettage de 0,4 au plus, aucun étalonnage. Le volume du formateur, la référence, portait en plus un *Dirt Mask* à 30, des lens flares à 0,2 et une netteté (*Sharpen*) de 1 : un style plus marqué, cité pour montrer qu'il s'agit de choix.
- **Le bloom** : un halo autour des zones très lumineuses (les reflets du soleil sur la peinture rouge, l'aluminium brossé, les vitres fumées). *Intensity* le dose ; *Preferred Method* : *Standard* ou *Convolution* (plus réaliste, plus coûteux).
- **Le vignettage** (*Image Effects > Vignette Intensity*) : assombrit les coins, ramène le regard au centre. *Vignette Type* en options avancées.
- **L'aberration chromatique** : frange les contours vers les bords. *Start Offset* fixe où elle commence.
- **Les lens flares** : coupées pour tout le projet ; cocher *Lens Flares > Intensity* dans un volume les rallume. Seuls les pixels plus lumineux que *Threshold* (8) en produisent : le soleil de l'HDRI et ses reflets.

**Vous montrez (5 min)** les quatre rubriques, chacune de 0 à une valeur forte puis à une valeur juste, sur `CAM_Heros`.

**Ils font (8 min)**
1. Régler le bloom pour que les reflets rayonnent sans baver.
2. Choisir un vignettage entre 0 et 0,4.
3. Régler l'aberration chromatique : 0 pour une image de catalogue, ou une valeur discrète.
4. Allumer les lens flares, juger, puis les éteindre ou les garder discrètes.

**Seuls (2 min) :** arrêter le jeu d'effets du plateau, cohérent avec l'intention de la section 4. Enregistrer le niveau.

**Points de contrôle :** les reflets ont un léger halo ; chacun annonce ses réglages et son intention.

**Points d'observation**
- Les lens flares ne s'allument pas : la case *Intensity* n'est pas cochée, ou rien ne dépasse *Threshold* dans le cadre.
- Un bloom qui voile toute l'image : *Intensity* trop forte.
- Une vue lente en *Convolution* sur un poste modeste : travailler en *Standard*.
- L'aberration chromatique se juge dans les coins, en plein cadre.

**Quiz prévus (2)**
1. « Vous cochez *Lens Flares > Intensity*, mais rien n'apparaît. Pourquoi ? » Réponse : aucun pixel ne dépasse *Threshold*.
2. « Pour une image de catalogue, quelle aberration chromatique ? » Réponse : 0, ou une valeur très discrète.

**Défi (★) :** la saleté de l'objectif, comme dans le volume de référence du formateur : *Lens > Dirt Mask*, `T_ScreenDirt02_w`, *Dirt Mask Intensity* de 2 à 4. Elle n'apparaît que dans le halo du bloom.

### Section 7 · Atelier : quatre images prêtes à calculer (`ch5_sec7_title`) · 2:55 (20 min)

**Prérequis déjà vus :** toutes les notions des sections 1 à 6 ; le soleil et les signets de `L_Exterieur` (chapitre 4).
**Nouveau :** rien. `CAM_Situation` se crée, se compose, s'expose et s'étalonne avec les gestes du matin.

**Déroulement**
1. **Lancement (2 min).** La situation, les livrables, l'heure de fin : 3:12.
2. **Autonomie (15 min).** Enregistrer `L_Plateau`, ouvrir `L_Exterieur`, créer `CAM_Situation` depuis le signet 1, la composer, l'exposer, étalonner le volume, enregistrer.
3. **Contrôle (3 min).** Par deux : chacun pilote la `CAM_Situation` de son voisin et vérifie le nom, le format, la netteté, l'exposition, et l'intention de la composition. En solo : la même liste sur sa caméra, puis la comparaison avec l'image du corrigé (figure 5.46), ou un contrôle avec le formateur.

**Points d'observation**
- `L_Exterieur` est éclairé par un soleil bas, compensation −3 : son EV100 effectif est d'environ 13. `CAM_Situation` prend compensation 0, f/5,6, 1/250 s, ISO 100.
- L'étalonnage du plateau n'est pas là : chaque niveau a son `PPV_Global`.
- *Temp* : le soleil bas est chaud ; 6500 garde sa chaleur, 5000 la neutralise.
- Le soleil dans le cadre brûle le ciel : fermer d'un cran, ou accélérer la vitesse.
- Une composition sans lignes : chercher la bordure du trottoir, la file d'arbres.

**Quiz prévu (1, récapitulatif)**
- « Avant de passer au calcul, que vérifiez-vous sur chaque caméra ? » Plusieurs bonnes réponses : son nom, son format, sa mise au point, son exposition, l'intention de sa composition. Distracteur : « la même focale sur les quatre caméras ».

### Section 8 · Mise en situation : les caméras sur la Yaris (`ch5_sec8_title`) · 3:15 (12 min)

**Prérequis déjà vus :** copier et coller des acteurs (chapitre 1) ; `L_Yaris` et `Roue_AVG` (chapitre 2) ; la mise au point (section 1) ; la composition (section 2).
**Nouveau :** rien. C'est un travail de production, annoncé comme tel.

**Ce que l'on annonce (1 phrase) :** « 12 minutes de mise en situation : vous posez vos images sur une vraie voiture de production. Rien de l'après-midi n'en dépend. »

**Notions**
- **La Yaris prend la place de la ConceptCar,** même centre au sol, même sens de marche, sans rotation : les caméras collées gardent leur place.
- **Ce qui se reprend :**
  - la mise au point, sur `Roue_AVG` pour `CAM_Heros`, sur la portière pour `CAM_Profil` ;
  - le cadrage : la Yaris mesure 3,94 m, la ConceptCar 4,39 m ; elle paraît plus petite, on recompose (avancer de 50 à 80 cm, ou garder l'air) ;
  - le détail : la Yaris a des phares ; `CAM_Detail` cadre le phare avant gauche.
- **L'étalonnage :** on remplace le `PPV_Global` de `L_Yaris`, né avant l'étalonnage du matin, par celui du plateau.

**Vous montrez (2 min)** le copier-coller de `CAM_Heros`, `CAM_Detail`, `CAM_Profil` et `PPV_Global`, puis la pipette sur la roue avant gauche.

**Ils font (10 min)**
1. Dans `L_Plateau`, sélectionner les trois caméras et `PPV_Global`, `Ctrl + C`.
2. Ouvrir `L_Yaris`, supprimer son `PPV_Global`, `Ctrl + V`.
3. `CAM_Heros` : la mise au point sur la roue avant gauche ; recomposer si besoin.
4. `CAM_Profil` : la mise au point sur la portière avant gauche ; recomposer.
5. `CAM_Detail` : recadrer le phare avant gauche, la pipette sur le bord du boîtier, f/2,8.
6. *File > Save All*.

**Points d'observation**
- La pipette sur le phare donne une distance trop longue : elle ne voit pas la glace transparente. Viser le boîtier.
- Deux volumes dans `L_Yaris` : supprimer l'ancien.
- L'ouverture de `L_Yaris` est lente : environ 10 millions de triangles.

**Quiz prévu (1)**
- « Vous collez `CAM_Heros` dans `L_Yaris`. Que reprenez-vous ? » Réponse : la mise au point, et le cadrage pour une voiture plus courte. Leurres : l'exposition ; la focale ; la position, perdue au collage.

**Défi (★) :** dans `L_Yaris`, `CAM_Heros_Suivi` sur `Roue_AVG`, sans *Relative Offset*.

### 3:27 · Clôture et passage à l'après-midi (3 min)

- Les quatre images, pilotées une dernière fois. En solo, sur l'écran de l'apprenant.
- Ce que l'après-midi en fait : le chapitre 6 calcule ces images fixes, et pose ses propres caméras pour la séquence (`CAM_Tournette`, `CAM_Travelling`), sur les mêmes principes de composition.
- Enregistrer tout (*File > Save All*).

## L'atelier

### Situation

« Le service marketing veut quatre visuels de la ConceptCar pour la page produit : une image héros, un détail du dessin, un profil et une mise en situation au bord d'un parc, en ville. Des images de photographe, pas des vues techniques. Ce matin, vous avez composé les trois images du plateau ; l'atelier compose la quatrième. »

Le cadre se transpose à d'autres secteurs : l'image héros, le détail et le profil d'une rame de tramway, d'un siège de cabine d'avion ou d'un petit électroménager se composent de la même façon.

### Livrables

| Caméra | Niveau | Format | Contenu | Réglages de départ du corrigé |
|---|---|---|---|---|
| `CAM_Heros` | `L_Plateau` | 16:9, *16:9 DSLR* | Trois quarts avant gauche bas, depuis la diagonale ; la voiture sur le tiers droit, l'air devant ; les pans du mur qui filent vers elle ; inclinée de 4° | 50 mm, Roll −4° ; compensation 0, f/8, 1/250 s, ISO 100 ; mise au point sur la roue avant gauche |
| `CAM_Detail` | `L_Plateau` | 1:1, 24 × 24 mm | La roue avant gauche nette, la ligne de flanc qui file dans le flou | 100 mm ; compensation 0, f/2,8, 1/2000 s, ISO 100 ; mise au point sur le centre de la jante |
| `CAM_Profil` | `L_Plateau` | 16:9 | Profil gauche pur, à hauteur de caisse, un tiers d'air devant | 40 mm ; compensation 0, f/8, 1/250 s, ISO 100 ; mise au point sur la portière avant gauche |
| `CAM_Situation` | `L_Exterieur` | 16:9 | La voiture au bord du parc, depuis la chaussée, composée avec la bordure et les arbres | 35 mm ; compensation 0, f/5,6, 1/250 s, ISO 100 ; mise au point sur la roue avant gauche |

### Paliers

Ils ne réinvestissent que des notions du matin, et servent aussi d'exercices complémentaires (règle 9 du découpage).
- **Socle :** `CAM_Situation` créée, nommée, composée, nette et exposée ; le `PPV_Global` de `L_Exterieur` étalonné ; les deux niveaux enregistrés.
- **★ :**
  - `CAM_Dessus`, la vue graphique : depuis le signet dessus, en 1:1, à 24 mm, à environ 22 m au-dessus de la voiture, caméra tournée vers le sol. La voiture, au centre, est inscrite dans le carré du mur ; son ombre dit la direction du soleil ;
  - `CAM_Arriere`, le trois quarts arrière gauche en contre-jour : sur la diagonale arrière gauche, à 70 mm, caméra basse ; le soleil derrière la voiture dessine ses contours ; on ouvre d'un cran (1/125 s) ;
  - `CAM_Situation_Soleil`, au parc, depuis le signet 2 du chapitre 4, en contre-jour ;
  - `CAM_Heros_Cinema`, une copie de `CAM_Heros` recadrée en 2,39:1 par *Crop Settings*, comme les images d'origine du formateur ; hors livrables. Elle hérite de la focale (50 mm) et du Roll (−4°) ; on la relève d'un degré (*Rotation Y* à 2) pour garder du ciel au-dessus du pan gauche du mur dans le format large ;
  - `T_LUT_Froid` dosée sur l'extérieur.
- **★★ :** les défis des sections : mise au point par suivi, la même place à deux focales, la vue comme posemètre, étalonnage propre à une caméra, LUT personnelle.

## Le fil rouge

| Moment | Le fil principal | La mise en situation |
|---|---|---|
| Début du chapitre | La ConceptCar habillée (rouge cerise), sur `L_Plateau` réglé ; `L_Studio` et `L_Exterieur` éclairés. Chaque niveau a son `PPV_Global` à la convention d'exposition. Aucune Cine Camera. Les quatre signets du chapitre 1 dans `L_Plateau` | La Yaris importée, habillée, ses émissifs posés, dans `L_Yaris` |
| Fin du chapitre (midi) | `L_Plateau` : `CAM_Heros`, `CAM_Detail`, `CAM_Profil`, composées et exposées ; `PPV_Global` étalonné, avec une LUT ou non, et ses effets. `L_Exterieur` : `CAM_Situation`. `/Game/TRL01/Textures/LUT/` : les quatre LUT. Aucune Level Sequence | `L_Yaris` : les trois caméras du plateau, mise au point reprise, `CAM_Detail` sur le phare ; le `PPV_Global` du plateau |

## Les fichiers d'exercice

Des fichiers à importer et des paquets de secours, deux par chapitre, un par fil. Ce plan les décrit sans les créer ni rien télécharger.

### Le récapitulatif

| Exercice ou atelier | Moment | Fichier de travail | Corrigé |
|---|---|---|---|
| Ouverture | 0:00 | Son projet ; sinon `TRL01_ch5_secours.zip`, puis `TRL01_ch5_secours_yaris.7z` | Sans objet |
| Section 1 · Cine Camera | 0:08 à 0:46 | `L_Plateau` | `CAM_Heros` et `CAM_Detail` de `L_Plateau_Cameras_Corrige` |
| Section 2 · Composer | 0:46 à 1:16 | `L_Plateau` | Les trois caméras du même niveau, composées ; `CAM_Profil` |
| Section 3 · Exposition | 1:16 à 1:41 | `L_Plateau` | Rubrique *Post Process* des mêmes caméras |
| Section 4 · Étalonnage | 1:56 à 2:20 | `L_Plateau` | `PPV_Global` de `L_Plateau_Cameras_Corrige` |
| Section 5 · Courbe et LUT | 2:20 à 2:40 | `L_Plateau` et `TRL01_ch5_luts.zip` | Même volume ; les quatre LUT |
| Section 6 · Effets | 2:40 à 2:55 | `L_Plateau` | Même volume |
| Section 7 · Atelier | 2:55 à 3:15 | `L_Exterieur` | `CAM_Situation` et `PPV_Global` de `L_Exterieur_Cameras_Corrige` ; `CAM_Situation_Soleil` ; `CAM_Dessus`, `CAM_Arriere`, `CAM_Heros_Cinema` et `CAM_Heros_Suivi` dans `L_Plateau_Cameras_Corrige` |
| Section 8 · Mise en situation | 3:15 à 3:27 | `L_Yaris` | `L_Yaris_Cameras_Corrige`, dans `TRL01_ch6_secours_yaris.7z` |

### `TRL01_ch5_luts.zip` · les LUT

**Moment :** section 5, cycle 2 (2:28) ; atelier, palier ★ ; défi de la LUT personnelle.
**Contenu :** quatre PNG, 8 bits par canal, RVB sans alpha, 256 × 16 pixels, sans profil ICC.

| Fichier | Nom dans le projet | Contenu |
|---|---|---|
| `TRL01_ch5_lut_neutre.png` | `T_LUT_Neutre` | La LUT neutre : dans le carré `b`, le pixel (`r`, `g`) vaut (r/15, g/15, b/15). Contrôle et base du défi |
| `TRL01_ch5_lut_chaud.png` | `T_LUT_Chaud` | « Catalogue chaleureux » : courbe en S douce (contraste + 8 %), hautes lumières légèrement chaudes, saturation + 8 % |
| `TRL01_ch5_lut_froid.png` | `T_LUT_Froid` | « Aube » : ombres et tons moyens légèrement bleutés, noirs relevés, saturation − 15 % |
| `TRL01_ch5_lut_nb.png` | `T_LUT_NB` | Noir et blanc : luminance Rec. 709, contraste + 10 % |

**Production :** script Python rejouable (`tool/exercices_ch5/generer_luts.py`, à écrire en production), NumPy et Pillow, dans l'espace sRGB. Licence maison.
**Contrôle :** `T_LUT_Neutre`, appliquée à 1, ne change pas l'image. **Taille :** moins de 50 ko. **Hébergement :** release publique `exercices`, en `.zip`.

### `TRL01_ch5_secours.zip` et `TRL01_ch5_secours_yaris.7z` · le point de départ

**Contenu :** l'état de fin du chapitre 4, produit par le chapitre 4 :
- **`TRL01_ch5_secours.zip`,** public : `TRL01/` du fil principal, sans la Yaris. Le chapitre 5 en attend `L_Plateau` (ConceptCar à l'origine, sans rotation ; `PPV_Global` à la convention ; les quatre signets du chapitre 1), `L_Exterieur` (volume, soleil bas, signets 1 et 2), aucune Cine Camera.
- **`TRL01_ch5_secours_yaris.7z`,** protégé : `TRL01/Yaris/` et les niveaux `L_Yaris…`, à copier **après** le paquet principal.

**Format du paquet protégé :** 7z chiffré, mot de passe donné en séance, lien provisoire `https://drive.google.com/drive/folders/TRL01_YARIS_A_DEFINIR`. Extraction avec 7-Zip : clic droit > *7-Zip* > *Extraire les fichiers...*, puis le mot de passe.
**Ce que les paquets ne contiennent pas :** la ConceptCar, le cyclo, les Megascans. Recettes des chapitres 1 et 4.

### `TRL01_ch6_secours.zip` et `TRL01_ch6_secours_yaris.7z` · la fin du chapitre 5 et son corrigé

- **`TRL01_ch6_secours.zip`,** public : le dossier `TRL01/` du fil principal à la fin de la matinée, sans la Yaris : `L_Plateau` avec ses trois caméras et son volume étalonné ; `L_Studio` ; `L_Exterieur` avec `CAM_Situation` ; `L_Echantillons` ; `L_Plateau_Cameras_Corrige` et `L_Exterieur_Cameras_Corrige`, avec les caméras des paliers et des défis ; les matériaux, les textures et les quatre LUT ; le décor du plateau. Le palier ★★ du chapitre 6 en a besoin.
- **`TRL01_ch6_secours_yaris.7z`,** protégé : `TRL01/Yaris/`, `L_Yaris` avec les caméras de la mise en situation, `L_Yaris_Cameras_Corrige`, et les autres niveaux `L_Yaris…` du chapitre 4.

**Les réglages du corrigé.** Repère : la ConceptCar d'UE 5.8 à l'origine, sans rotation, l'avant vers +X, le flanc gauche vers −Y ; bornes X de −206,8 à +231,8, Y ±102,4, Z de 0 à 148 cm ; centre de la roue avant gauche vers (155 ; −87 ; 38) cm. Le mur : face intérieure à environ 10 m sur les axes, plus loin sur les diagonales. Le soleil de l'HDRI : azimut d'environ +30°, hauteur 30 à 35°. Tout est à recaler par la recette du projet de base.

| Caméra | L'intention | Position (cm) | Rotation (X ; Y ; Z) | Capteur, focale | Mise au point | Exposition (compensation 0 dans la caméra) |
|---|---|---|---|---|---|---|
| `CAM_Heros` | La présence | (813 ; −813 ; 55) : diagonale avant gauche, 11,5 m, caméra basse | (−4 ; 1 ; 128,5), visée (191 ; −31 ; 72) | *16:9 DSLR*, 50 mm | Roue avant gauche, environ 980 cm | f/8, 1/250 s, ISO 100 |
| `CAM_Detail` | Le dessin | (718 ; −425 ; 45) : devant et à gauche de la roue avant gauche, à 6,5 m, en rasant le flanc | (0 ; −0,4 ; 150), visée (155 ; −100 ; 40) | 24 × 24 mm, 100 mm | Centre de la jante, environ 650 cm | f/2,8, 1/2000 s, ISO 100 |
| `CAM_Profil` | La ligne | (100 ; −950 ; 72) : face au flanc gauche, contre le mur, hauteur de caisse | (0 ; 0 ; 90) | *16:9 DSLR*, 40 mm | Portière avant gauche, environ 850 cm | f/8, 1/250 s, ISO 100 |
| `CAM_Situation` | L'usage | Le signet 1 du chapitre 4 : côté chaussée, 160 cm, 8 à 9 m, vers le parc | Celle du signet | *16:9 DSLR*, 35 mm | Roue avant gauche | f/5,6, 1/250 s, ISO 100 |
| `CAM_Dessus` (★) | Le graphisme | (12 ; 0 ; 2200) : à la verticale de la voiture | (0 ; −90 ; 90) | 24 × 24 mm, 24 mm | Sur le toit, environ 2 050 cm | f/8, 1/250 s, ISO 100 |
| `CAM_Arriere` (★) | Le contre-jour | (−813 ; −813 ; 60) : diagonale arrière gauche, 11,5 m | (0 ; 0,5 ; 44,6), visée (12 ; 0 ; 70) | *16:9 DSLR*, 70 mm | Roue arrière gauche | f/8, 1/125 s, ISO 100 (+1 cran) |
| `CAM_Situation_Soleil` (★) | Le contre-jour au parc | Le signet 2 du chapitre 4, 60 cm | Celle du signet | *16:9 DSLR*, 35 mm | Sur la voiture | f/8, 1/250 s, ISO 100, puis ajusté |
| `CAM_Heros_Cinema` (★) | Le format cinéma | Celle de `CAM_Heros` | (−4 ; 2 ; 128,5) : relevée d'un degré | *16:9 DSLR*, 50 mm, *Crop Settings* 2,39:1 | Comme `CAM_Heros` | Comme `CAM_Heros` |
| `CAM_Heros_Suivi` (défi) | — | Celle de `CAM_Heros` | Celle de `CAM_Heros` (−4 ; 1 ; 128,5) | *16:9 DSLR*, 50 mm | *Tracking* sur `ConceptCar`, *Relative Offset* (155 ; −87 ; 38) | Comme `CAM_Heros` |

**Les zones nettes théoriques** (cercle de confusion de 0,02 mm, environ un pixel en 1080 p ; hyperfocale) :

| Caméra | Réglage | Mise au point | Zone nette |
|---|---|---|---|
| `CAM_Heros` | 50 mm, f/8 | 980 cm | de 6,0 à 26 m : toute la partie visible de la voiture (9,2 à 13,5 m) et le coin du mur (24 m) |
| `CAM_Heros` | 50 mm, f/2,8 | 980 cm | de 8,0 à 12,5 m : l'arrière et le mur s'adoucissent |
| `CAM_Detail` | 100 mm, f/2,8 | 650 cm | de 6,27 à 6,75 m : la roue nette, le flanc qui file dans le flou |
| `CAM_Detail` | 100 mm, f/8 | 650 cm | de 5,9 à 7,3 m |
| `CAM_Profil` | 40 mm, f/8 | 850 cm | de 4,6 à 57 m : tout est net, mur compris |
| `CAM_Dessus` | 24 mm, f/8 | 2 050 cm | de 3,1 m à l'infini |
| `CAM_Situation` | 35 mm, f/5,6 | 800 cm | de 4,6 à 30 m |

**Les volumes du corrigé :**
- `PPV_Global` de `L_Plateau_Cameras_Corrige` : la convention de la recette (compensation vers −4 pour la vue de travail) ; *White Balance*, *Temp* autour de 6500 K ; *Contrast* 1,1, *Saturation* 1,05 ; *Shadows > Gain* légèrement bleu, *Highlights > Gain* légèrement orangé ; *Filmic* ; `T_LUT_Chaud` à 0,5 ; les réglages d'image de la recette gardés (exposition locale neutre, bloom léger, vignettage 0,3).
- `PPV_Global` de `L_Exterieur_Cameras_Corrige` : compensation −3 inchangée ; *White Balance* à 6000 K ; *Contrast* 1,05 ; pas de LUT ; aberration 0,1 ; lens flares à 1 pour la variante au soleil.

**Contrôles au montage :** chaque image a son intention lisible ; aucun dos de mur ni bord de sol dans un cadre ; chaque caméra porte sa compensation à 0 ; les réglages du plein jour donnent la luminosité de la vue de travail.

### Les images du corrigé

Calculées en production depuis les niveaux corrigés, en 1920 × 1080 et 1080 × 1080. Publiques, celles de la Yaris comme les autres.

| Image | Figure |
|---|---|
| Les quatre images, assemblées | 5.1 |
| `CAM_Heros` avec la grille des tiers | 5.16 |
| Les hauteurs de caméra | 5.17 |
| `CAM_Detail` | 5.18 |
| `CAM_Profil` | 5.19 |
| `CAM_Situation` | 5.46 |
| Les trois caméras sur la Yaris | 5.48 |
| Les comparatifs (recul et focale, capteurs, ouvertures, équivalences, balance des blancs, étalonnage, courbe, LUT, effets) | 5.6, 5.8, 5.11, 5.25, 5.28, 5.31, 5.35, 5.39, 5.41, 5.45 |

## Les captures Unreal à prévoir

Une capture par menu, bouton ou panneau cité, numérotée « Figure 5.N ». Côte à côte : environ 600 × 400 px ; pleine largeur pour les comparatifs, les schémas et les panneaux riches en texte. Captures en anglais, dans UE 5.8.4, sur le projet de base remasterisé, la ConceptCar rouge cerise, sans rotation. La Yaris n'apparaît qu'en figure 5.48.

### Section 1 · Cine Camera

| Figure | Emplacement réservé | Ce qu'elle montre | Mise en page |
|---|---|---|---|
| 5.1 | `placeholder_ch5_quatre_vues_cible_unreal.jpg` | Les quatre images du corrigé : l'image héros (la signature lisible sur le flanc gauche), le détail de la roue, le profil, la situation au parc | Pleine largeur |
| 5.2 | `placeholder_viewport_create_camera_menu_unreal.jpg` | Le menu de caméra de la vue 3D, rubrique *Create* : *Create Camera > Cine Camera Actor* | Côte à côte |
| 5.3 | `placeholder_outliner_pilot_camera_unreal.jpg` | Clic droit sur `CAM_Heros` dans l'Outliner : *Pilot 'CAM_Heros'* | Côte à côte |
| 5.4 | `placeholder_viewport_piloting_camera_unreal.jpg` | La vue pilotée sur le plateau : libellé du pilote, bouton d'éjection, bandes du format | Pleine largeur |
| 5.5 | `placeholder_cine_camera_current_settings_unreal.jpg` | *Current Camera Settings* (*Filmback*, *Lens Settings*, *Focus Settings*, *Current Focal Length*, *Current Aperture*, *Exposure Method*) | Pleine largeur |
| 5.6 | `placeholder_focal_length_comparison_unreal.jpg` | En haut : la même taille de voiture à 24 mm de près et à 70 mm de loin, perspectives différentes. En bas : du même endroit, 50 et 70 mm, perspective identique, cadres différents | Pleine largeur |
| 5.7 | `placeholder_filmback_presets_menu_unreal.jpg` | Les préréglages de *Filmback*, *16:9 DSLR* en surbrillance | Côte à côte |
| 5.8 | `placeholder_sensor_size_comparison_unreal.jpg` | La même focale (50 mm) avec *16:9 DSLR* et *Super 16mm* | Pleine largeur |
| 5.9 | `placeholder_focus_settings_panel_unreal.jpg` | *Focus Settings* : *Focus Method*, *Manual Focus Distance* et sa pipette, *Draw Debug Focus Plane* | Côte à côte |
| 5.10 | `placeholder_debug_focus_plane_unreal.jpg` | Le plan de mise au point violet qui traverse le centre de la roue avant gauche | Pleine largeur |
| 5.11 | `placeholder_aperture_dof_comparison_unreal.jpg` | `CAM_Detail` à f/2,8 puis à f/8, sans correction d'exposition | Pleine largeur |
| 5.12 | `placeholder_cam_detail_square_frame_unreal.jpg` | La vue pilotée de `CAM_Detail`, cadre carré | Côte à côte |

### Section 2 · Composer une image

| Figure | Emplacement réservé | Ce qu'elle montre | Mise en page |
|---|---|---|---|
| 5.13 | `placeholder_ch5_plan_plateau_cameras_schema_unreal.jpg` | Schéma vu de dessus : le carré du mur à coins arrondis, ses diagonales, la voiture (avant vers +X), les axes de `CAM_Heros`, `CAM_Detail`, `CAM_Profil`, `CAM_Dessus`, `CAM_Arriere`, et la direction du soleil | Pleine largeur |
| 5.14 | `placeholder_viewport_type_cinematic_menu_unreal.jpg` | Le menu de caméra de la vue, rubrique *Viewport Type* : *Default Viewport*, *Cinematic Viewport* | Côte à côte |
| 5.15 | `placeholder_cinematic_composition_overlays_unreal.jpg` | Le menu des repères de la vue cinématique : *Composition Overlays* (*Grid (3x3)*, *Grid (2x2)*, *Crosshair*, *Rabatment*), *Frames* (*Action Safe*, *Title Safe*, *Custom Safe*, *Letterbox Mask*), la teinte | Côte à côte |
| 5.16 | `placeholder_cam_heros_grid_thirds_unreal.jpg` | `CAM_Heros` composée, avec la grille des tiers : la voiture sur le tiers droit, l'air devant ; l'image inclinée de 4°, le pan droit du mur horizontal, le pan gauche qui monte vers l'avant ; le coin du mur sur le tiers droit, au-dessus du toit ; le ciel en haut | Pleine largeur |
| 5.17 | `placeholder_camera_height_comparison_unreal.jpg` | La même voiture vue de 55 cm, de 72 cm (hauteur de caisse) et de 4 m : la présence, la ligne, le graphisme | Pleine largeur |
| 5.18 | `placeholder_cam_detail_flank_line_unreal.jpg` | `CAM_Detail` composée : la roue avant gauche nette sur un tiers bas, la ligne de flanc en diagonale, floue vers l'arrière | Côte à côte |
| 5.19 | `placeholder_cam_profil_view_unreal.jpg` | `CAM_Profil` : le profil pur à 40 mm, la voiture à droite, un tiers d'air devant, le sommet du mur près du tiers supérieur, la signature lisible | Pleine largeur |

### Section 3 · Exposition

| Figure | Emplacement réservé | Ce qu'elle montre | Mise en page |
|---|---|---|---|
| 5.20 | `placeholder_exposure_triangle_unreal.jpg` | Schéma : ouverture, vitesse, ISO, l'échelle des crans, les réglages équivalents à EV 14 | Pleine largeur |
| 5.21 | `placeholder_ppv_exposure_manual_unreal.jpg` | `PPV_Global`, *Lens > Exposure* : *Manual*, *Exposure Compensation* vers −4, *Apply Physical Camera Exposure* coché | Côte à côte |
| 5.22 | `placeholder_ppv_local_exposure_unreal.jpg` | `PPV_Global`, *Lens > Local Exposure* : les réglages neutres de la recette, *Middle Grey Bias* à 0 dans les options avancées | Côte à côte |
| 5.23 | `placeholder_cine_camera_exposure_method_unreal.jpg` | *Exposure Method* (*Enabled*) et *Current Aperture* | Côte à côte |
| 5.24 | `placeholder_camera_post_process_lens_camera_unreal.jpg` | Rubrique *Post Process* de `CAM_Heros` : *Lens > Exposure > Exposure Compensation* coché à 0 ; *Lens > Camera* : *Shutter Speed (1/s)* 250, *ISO* 100 | Côte à côte |
| 5.25 | `placeholder_exposure_equivalence_unreal.jpg` | `CAM_Detail` à f/2,8 - 1/2000 s, f/5,6 - 1/500 s, f/8 - 1/250 s : même lumière, netteté différente | Pleine largeur |
| 5.26 | `placeholder_viewport_exposure_game_settings_unreal.jpg` | Le menu des modes d'affichage, rubrique *Exposure* : *Game Settings*, *EV100* | Côte à côte |

### Section 4 · Étalonnage

| Figure | Emplacement réservé | Ce qu'elle montre | Mise en page |
|---|---|---|---|
| 5.27 | `placeholder_ppv_color_grading_temperature_unreal.jpg` | *Color Grading > Temperature* | Côte à côte |
| 5.28 | `placeholder_white_balance_comparison_unreal.jpg` | `CAM_Heros` avec *Temp* à 5500, 6500 et 7500 K | Pleine largeur |
| 5.29 | `placeholder_ppv_color_grading_global_wheels_unreal.jpg` | *Color Grading > Global* : les roues | Pleine largeur |
| 5.30 | `placeholder_ppv_color_grading_ranges_unreal.jpg` | *Shadows* et *Highlights*, leurs seuils | Pleine largeur |
| 5.31 | `placeholder_grading_before_after_unreal.jpg` | `CAM_Heros` avant et après l'étalonnage | Pleine largeur |
| 5.32 | `placeholder_color_grading_panel_unreal.jpg` | Option : le panneau *Color Grading* | Pleine largeur |

### Section 5 · Courbe de ton et LUT

| Figure | Emplacement réservé | Ce qu'elle montre | Mise en page |
|---|---|---|---|
| 5.33 | `placeholder_tone_curve_diagram_unreal.jpg` | Schéma de la courbe en S | Côte à côte |
| 5.34 | `placeholder_ppv_film_tonemapper_unreal.jpg` | Rubrique *Film* | Côte à côte |
| 5.35 | `placeholder_filmic_aces_comparison_unreal.jpg` | `CAM_Heros` en *Filmic* et en *Standard ACES* | Pleine largeur |
| 5.36 | `placeholder_lut_strips_unreal.jpg` | Les quatre bandes de LUT | Pleine largeur |
| 5.37 | `placeholder_texture_group_color_lookup_unreal.jpg` | *Texture Group* sur *ColorLookupTable* | Côte à côte |
| 5.38 | `placeholder_ppv_color_grading_misc_lut_unreal.jpg` | *Color Grading > Misc* : *Tone Curve Amount*, *Color Grading LUT Intensity*, *Color Grading LUT* | Côte à côte |
| 5.39 | `placeholder_lut_comparison_unreal.jpg` | `CAM_Heros` sans LUT, avec `T_LUT_Chaud` à 0,5, avec `T_LUT_NB` | Pleine largeur |

### Section 6 · Effets d'optique

| Figure | Emplacement réservé | Ce qu'elle montre | Mise en page |
|---|---|---|---|
| 5.40 | `placeholder_ppv_bloom_panel_unreal.jpg` | *Lens > Bloom* | Côte à côte |
| 5.41 | `placeholder_bloom_comparison_unreal.jpg` | Les reflets du soleil sur la ConceptCar avec un bloom à 0, léger et fort | Pleine largeur |
| 5.42 | `placeholder_ppv_image_effects_vignette_unreal.jpg` | *Lens > Image Effects* : *Vignette Intensity* | Côte à côte |
| 5.43 | `placeholder_ppv_chromatic_aberration_unreal.jpg` | *Lens > Chromatic Aberration* | Côte à côte |
| 5.44 | `placeholder_ppv_lens_flares_unreal.jpg` | *Lens > Lens Flares* | Côte à côte |
| 5.45 | `placeholder_optical_effects_comparison_unreal.jpg` | Le vignettage, l'aberration chromatique (coin agrandi) et les lens flares, chacun seul | Pleine largeur |

### Section 7 · Atelier

| Figure | Emplacement réservé | Ce qu'elle montre | Mise en page |
|---|---|---|---|
| 5.46 | `placeholder_cam_situation_corrige_unreal.jpg` | `CAM_Situation` du corrigé, composée avec la bordure et les arbres | Pleine largeur |
| 5.47 | `placeholder_outliner_cameras_unreal.jpg` | L'Outliner de `L_Plateau` : les trois caméras, `PPV_Global`, `ConceptCar`, `Mur`, `Sol` | Côte à côte |

### Section 8 · Mise en situation

| Figure | Emplacement réservé | Ce qu'elle montre | Mise en page |
|---|---|---|---|
| 5.48 | `placeholder_yaris_cameras_mise_en_situation_unreal.jpg` | Les vues de `CAM_Heros`, `CAM_Profil` et `CAM_Detail` (sur le phare) dans `L_Yaris` | Pleine largeur |

48 figures, dont 27 captures d'interface et 21 images ou schémas.

## En cas de retard, et pour ceux qui avancent vite

### Si vous prenez du retard

On ne sacrifie jamais la section 2 ni les quatre caméras du fil principal.

| Ordre | Ce que l'on coupe | Temps gagné |
|---|---|---|
| 1 | Section 8 : la mise en situation devient une démonstration, ou un exercice du soir | 10 min |
| 2 | Section 6 : l'aberration chromatique et les lens flares restent une démonstration | 4 min |
| 3 | Section 5 : les LUT du moteur au lieu de celles de la formation | 4 min |
| 4 | Section 4 : la correction par plages reste une démonstration | 5 min |
| 5 | Section 3 : l'exposition voulue (autonomie) est sautée | 5 min |
| 6 | Atelier : `CAM_Situation` sans étalonnage | 6 min |

### Pour ceux qui avancent vite

Les défis ★ et ★★ servent aussi d'exercices complémentaires. D'abord les paliers de l'atelier : `CAM_Dessus`, `CAM_Arriere`, `CAM_Situation_Soleil`, `CAM_Heros_Cinema`. Puis les défis des sections : la mise au point par suivi, la même place à deux focales, la vue comme posemètre, l'étalonnage d'une caméra, la LUT personnelle, la saleté de l'objectif.

## La coordination avec les chapitres voisins

### Ce que le chapitre 5 prend aux autres

| Point | Chapitre | Ce que ce plan en attend |
|---|---|---|
| Le projet de base remasterisé : `L_Plateau`, la ConceptCar (acteur `ConceptCar`) à l'origine sans rotation, `Mur`, `Sol`, l'*HDRI Backdrop* `ostrich_road_4k`, `PPV_Global` (compensation vers −4, exposition locale neutre, bloom léger, vignettage ≤ 0,4) | Recette, chapitre 1 | Point de départ ; le soleil de l'HDRI tourné vers l'azimut +30°, à 30 à 35° de hauteur (demande du chapitre 5) |
| Les quatre signets de `L_Plateau` : héros, profil, détail, dessus, aux places de `CAM_Heros`, `CAM_Profil`, `CAM_Detail` et `CAM_Dessus` | 1 | Points de départ des caméras |
| La consigne de préparation du poste | 1 | 7-Zip ; Affinity ou GIMP, facultatif |
| `L_Yaris`, la Yaris à la place de la ConceptCar, sans rotation ; `Roue_AVG` | 2 | La mise en situation |
| La ConceptCar habillée, rouge cerise, la signature sur le flanc gauche | 3 | Sujet des images ; la signature lisible dans `CAM_Heros` et `CAM_Profil` |
| L'import d'une texture, le Texture Editor | 3 | Réutilisés pour les LUT |
| `L_Exterieur` : volume à −3, signets 1 et 2, soleil bas | 4 | L'atelier et ses paliers |
| Le geste de trace | 4 | Le défi de la LUT personnelle |

### Ce que le chapitre 5 laisse au chapitre 6

- Quatre caméras composées, nommées, exposées comme de vrais appareils (compensation 0 dans la caméra, EV 14 sur le plateau). Formats : 16:9 pour `CAM_Heros`, `CAM_Profil`, `CAM_Situation` ; 1:1 pour `CAM_Detail`. La résolution de sortie suit ce rapport (1920 × 1080, 1080 × 1080).
- Les images fixes ne dépendent pas de la tournette. **Conseil de composition pour la séquence :**
  - `CAM_Tournette` : sur la diagonale avant gauche, vers 11,5 m, à 50 mm, à 1 à 1,2 m de haut pour lire le dessus pendant le mouvement, la voiture centrée. Son coin passe à 2,53 m de l'axe : sa diagonale de 5,07 m occupe environ 61 % du cadre. À 70 mm, elle en prendrait 86 %, trop juste ;
  - `CAM_Travelling` : parallèle au flanc gauche, à 5 ou 6 m de lui, 35 à 50 mm, vers 80 cm de haut, glissant de l'arrière vers l'avant selon X ; le sommet du mur reste une horizontale stable dans le haut du cadre.
  - Retenu par le chapitre 6 (3 décembre) : `CAM_Tournette` en (813 ; −813 ; 110), à 50 mm ; `CAM_Travelling` à 5,5 m du flanc gauche, à 35 mm, de l'arrière vers l'avant.
- `CAM_Heros_Suivi` (défi) : le chapitre 6 n'en fait pas une caméra de sa séquence, car `CAM_Tournette`, à plus de 10 m, est trop loin pour que la profondeur de champ détache la roue. Il en tire une image fixe, en palier (`LS_Fixe`).
- Les caméras en plus existent chez ceux qui ont fait les paliers, et dans les niveaux corrigés.
- En mise en situation, `L_Yaris` porte les trois caméras du plateau.
- Aucune Level Sequence n'est créée.

### Ce que le chapitre 5 ne touche pas

L'éclairage, Lumen, l'HDRI, la compensation et l'exposition locale de `PPV_Global`, les matériaux, la géométrie, la place des voitures.

## Le contrôle face aux critères du découpage

| Règle | Comment le plan y répond |
|---|---|
| 1 · Durée | 195 minutes de contenu et 15 minutes de pause : 3 h 30 |
| 2 · Périmètre | Les points du programme (caméra, cadrage et composition, exposition, étalonnage, LUT et courbe, effets), l'atelier et la mise en situation : ancres `ch5_sec1_title` à `ch5_sec8_title`. Ni capture ni export (chapitre 6) ; ni éclairage (chapitre 4) ; ni caméras de séquence (chapitre 6) |
| 3 · Pas de redite | Tableau « Ce que le chapitre ne refait pas » |
| 4 · Continuité | Entrée : fin du chapitre 4, ou les deux paquets de secours. Sortie : les deux paquets du chapitre 6 |
| 5 · Progression | Une notion par cycle ; démonstrations de 8 minutes au plus ; `CAM_Profil`, l'atelier et la mise en situation sans notion nouvelle |
| 6 · Vérification des acquis | 16 quiz, au moins un par section |
| 7 · Rédaction | Libellés d'UE 5.8 en anglais, en italique ; valeurs avec leur unité |
| 8 · Captures | 48 figures, sur le plateau et la ConceptCar ; une seule de la Yaris |
| 9 · Défis | Paliers ★ et ★★ de l'atelier, un défi par section ; ils servent aussi d'exercices complémentaires |
| 10 · Petits groupes | Variante en solo pour l'intention (section 4), le contrôle de l'atelier et la clôture |
| 11 · Les deux fils | Toutes les notions sur la ConceptCar ; la Yaris en section 8 seulement, 12 minutes, coupée en premier en cas de retard |

## Les points techniques vérifiés dans UE 5.8

Vérifiés dans l'installation `C:\Program Files\Epic Games\UE_5.8`, version 5.8.4, en lecture seule. Chemins relatifs à `Engine/`.

| Point | Constat | Source |
|---|---|---|
| Les repères de composition | La vue cinématique (*Cinematic Viewport*) est un type de vue enregistré par l'éditeur de séquences, proposé dans la rubrique *Viewport Type* du menu de caméra de la vue, avec *Default Viewport* pour revenir. Ses repères : *Composition Overlays* (*Grid (3x3)*, *Grid (2x2)*, *Crosshair*, *Rabatment*) ; *Frames* : *Action Safe* (95 %), *Title Safe* (90 %), *Custom Safe* (85 %), *Letterbox Mask* (2,35:1 par défaut) ; *Tint* | `Plugins/MovieScene/LevelSequenceEditor/Source/LevelSequenceEditor/Private/CinematicViewport/FilmOverlays.cpp`, l. 78-640 ; `LevelSequenceEditorCommands.cpp`, l. 19-31 ; `LevelSequenceEditorModule.cpp`, l. 160-165 ; `Source/Editor/UnrealEd/Private/ViewportToolbar/UnrealEdViewportToolbar.cpp`, l. 3884-3920 ; `Source/Editor/LevelEditor/Private/LevelViewportActions.cpp`, l. 77-80 ; `LevelEditorSubmenus.cpp`, l. 2975 |
| La vue ordinaire | Pas de grille ; seulement les drapeaux d'affichage *Camera Safe Frames* (actif d'usine, un cadre à 7,5 %) et *Camera Aspect Ratio Bars* | `Source/Runtime/Engine/Public/ShowFlagsValues.inl`, l. 318-321 ; `Source/Editor/UnrealEd/Private/EditorViewportClient.cpp`, l. 471 et 2685-2725 |
| Exposition *Manual* | EV100 = log2(F² × vitesse × 100 / ISO) si *Apply Physical Camera Exposure* est vrai ; l'*Exposure Compensation* s'ajoute (2^valeur) | `Source/Runtime/Renderer/Private/PostProcess/PostProcessEyeAdaptation.cpp`, l. 446 et 520 |
| La compensation propre à la caméra | La rubrique *Post Process* de la caméra porte les mêmes réglages que le volume, *Exposure Compensation* compris, et s'applique par-dessus les volumes | `Source/Runtime/Engine/Classes/Camera/CameraComponent.h` ; `Scene.h` |
| Valeurs d'usine du post-process | ISO 100 ; *Shutter Speed (1/s)* 60 ; *Aperture (F-stop)* 4 ; *Exposure Compensation* 1,0 ; *Temp* 6500 ; *Filmic* ; bloom *Standard* 0,675 ; *Vignette Intensity* 0,4 ; aberration 0 ; *Lens Flares > Intensity* 1, *Threshold* 8 ; exposition locale : *Detail Strength* 1, *Blurred Luminance Blend* 0,6, *Middle Grey Bias* 0 | `Source/Runtime/Engine/Private/Scene.cpp`, l. 395-610 |
| Exposition locale | « décompose la luminance en une couche de base et une couche de détail » ; contrastes 0,6 à 1 ; *Detail Strength* à 1 ; *Blurred Luminance Blend* 0,4 à 0,6 ; *Middle Grey Bias* logarithmique | `Scene.h`, l. 2024-2115 |
| Courbe de ton, balance des blancs, plages, bloom, vignettage, lens flares, LUT | Comme en v2 et v3 | `Scene.h`, `Scene.cpp`, `SceneView.cpp`, `Texture.cpp` |
| Cine Camera | *Current Camera Settings* ; *Exposure Method* sur *Enabled* d'usine ; la caméra impose *Current Aperture* ; *16:9 Digital Film* et *Universal Zoom* d'usine ; *Manual Focus Distance* 100 000 cm ; *Tracking Focus Settings* (*Actor to Track*, *Relative Offset*) | `Source/Runtime/CinematicCamera/` ; `Config/BaseEngine.ini`, l. 3608-3639 |
| Créer, piloter, dupliquer | *Create Camera*, *Pilot '…'*, *Pilot Selected Actor* (`Ctrl + Maj + P`), *Stop Piloting Actor* ; *Duplicate* (`Ctrl + D`) | `LevelEditorSubmenus.cpp`, `LevelEditorContextMenu.cpp`, `LevelViewportActions.cpp`, `GenericCommands.cpp` |
| Exposition de la vue 3D | Rubrique *Exposure* : *Game Settings*, *EV100* | `UnrealEdViewportToolbar.cpp` ; `EditorViewportCommands.cpp`, l. 223 |
| Le projet de référence du formateur | Lecture du 2 décembre : voir le découpage, « Le plateau remasterisé » | `CarRendering\Content\_MyFolder\`, fichiers lus en lecture seule |
| Geste de trace | *High Resolution Screenshot* : PNG dans `Saved/Screenshots/WindowsEditor/` | Note de faits du chapitre 6 |
| Affinity et GIMP, pour la LUT personnelle | Menus vérifiés dans l'aide d'Affinity Photo 2 et de GIMP 3.0 (voir la v3) | `affinity.help/photo2`, `docs.gimp.org/3.0/en/`, lus le 2 décembre 2026 |

### Le détail des constats

**1. L'exposition, les valeurs du chapitre** (formule de `CalculateManualAutoExposure`) :

| Réglage | EV100 | Usage |
|---|---|---|
| f/4, 1/60 s, ISO 100 (vue de travail) | 9,9 | Avec la compensation de −4 du plateau : effectif vers 13,9 |
| f/2,8, 1/60 s, ISO 100 (Cine Camera neuve) | 8,9 | Avec −4 : un cran plus clair que la vue |
| f/8, 1/250 s, ISO 100 (`CAM_Heros`, `CAM_Profil`, `CAM_Dessus`) | 14,0 | Compensation 0 dans la caméra |
| f/2,8, 1/2000 s, ISO 100 (`CAM_Detail`) | 13,9 | Compensation 0 |
| f/8, 1/125 s, ISO 100 (`CAM_Arriere`, contre-jour) | 13,0 | +1 cran |
| f/5,6, 1/250 s, ISO 100 (`CAM_Situation`) | 12,9 | `L_Exterieur` à −3 : effectif 12,9 |
| f/16, 1/125 s, ISO 100 (règle du soleil franc) | 15,0 | Repère des photographes |

Sans compensation à 0 dans la caméra, les réglages du plein jour se cumulent avec le −4 du volume : l'image serait quatre crans trop sombre.

**2. Les compositions.** Calcul par projection des coins de la ConceptCar (boîte de 438,6 × 204,9 × 148 cm), voiture à l'origine sans rotation. Positions en fraction de la demi-largeur du cadre (−1 à +1) :
- `CAM_Heros`, 50 mm, (813 ; −813 ; 55), rotation (−4 ; 1 ; 128,5), visée (191 ; −31 ; 72). Mur modélisé avec des coins de 4 m de rayon (face intérieure à 12,5 m sur la diagonale) ; la caméra est à environ 1 m du coin arrière.
  - La voiture (boîte englobante) va de −0,31 à +0,84 en largeur : son centre est à +0,27, près du tiers droit (+0,33). L'air devant, à gauche, vaut environ 35 % du cadre, et 8 % derrière. En hauteur, elle va de −0,42 à +0,41 : son pied est sur le tiers bas.
  - Le coin du mur opposé, derrière la voiture, est en (+0,33 ; +0,38), sur le tiers droit. Le toit passe sous lui d'environ 4 % de la hauteur de l'image : à surveiller, une tangente gênerait. Si le toit touche le sommet du mur, monter la caméra de 10 à 15 cm.
  - Sans Roll, les deux pans montent vers les bords d'environ 4° chacun. Avec −4°, le pan droit est horizontal (0,4°) et le pan gauche monte de 8° vers l'avant. Le bas de caisse monte de 2° vers l'avant, la ligne d'épaule de 6°.
  - Le roulis suit la convention d'UE 5.8 (`Rotator.h` : Roll positif dans le sens horaire, vu le long de +X ; `RotationTranslationMatrix.h`). Un Roll négatif fait donc monter la gauche de l'image.
  - À 70 mm, depuis la même place, rotation (−4 ; 1 ; 132,6) : la voiture va de −0,72 à +0,87, elle remplit le cadre (le défi). À 85 mm, la voiture déborderait (de −1,21 à +0,78, voiture centrée sur sa roue) : il faudrait 14 à 15 m de recul.
  - `CAM_Heros_Cinema`, en 2,39:1 et relevée à 2° : la voiture va de −0,68 à +0,43 de la hauteur recadrée, et le pan gauche du mur arrive à +0,83 au bord gauche. À 1°, il arriverait à +0,95, presque sans ciel ;
- `CAM_Profil`, 40 mm, (100 ; −950 ; 72), horizontale : la voiture de −0,35 à +0,80, de −0,34 à +0,35 ; le sommet du mur, au fond, à +0,46 ;
- `CAM_Detail`, 100 mm, 1:1, à 6,5 m de la roue : cadre de 1,56 m de côté, la roue en occupe environ la moitié ;
- `CAM_Dessus`, 24 mm, 1:1, à 22 m : le cadre couvre 19 m au sommet du mur ; la voiture en occupe 21 % ;
- `CAM_Arriere`, 70 mm, (−813 ; −813 ; 60) : la voiture de −0,71 à +0,82.

**3. Le soleil.** Pour l'image héros, un soleil à l'azimut +30° et à 35° de hauteur éclaire la face avant (0,71), le capot et le toit (0,57), laisse le flanc gauche à l'ombre (−0,41) et effleure la ligne d'épaule (0,12) : c'est le volume. `CAM_Arriere` reçoit un contre-jour (soleil à environ 15° de son axe, hors cadre). Au-dessous de 20° de hauteur, l'ombre du mur de 3 m atteindrait la voiture.

**4. Les zones nettes.** Hyperfocale H = f² / (N × c), c = 0,02 mm, limites s × H / (H ± s). Unreal Engine calcule sa propre profondeur de champ : ordres de grandeur à confirmer.

### Les points à vérifier dans l'éditeur

1. Le menu de caméra de la vue et le chemin *Create > Create Camera > Cine Camera Actor*.
2. La rubrique *Cinematic* du panneau *Place Actors*.
3. La pipette de *Manual Focus Distance*.
4. La saisie avec unité dans *Manual Focus Distance*, *Sensor Width* et *Location*.
5. L'affichage des bandes du format en pilotage.
6. La rubrique *Post Process* de la Cine Camera : *Lens > Exposure > Exposure Compensation* et *Lens > Camera*.
7. La catégorie de *Color Grading LUT* : *Misc* (source) ou *Global* (documentation).
8. Le libellé du groupe *ColorLookupTable*.
9. Le double-clic qui remet une roue de couleur au centre.
10. *Bloom > Intensity* et *Bloom > Gaussian > Intensity*.
11. Le panneau *Color Grading* dans le menu *Window*.
12. Les réglages réels de `PPV_Global` après la recette : compensation, exposition locale, bloom, vignettage.
13. L'EV100 effectif du plateau, et les vitesses du corrigé qui en découlent.
14. Les lens flares sur le plateau, face au soleil de l'HDRI.
15. Les libellés de fin de pilotage.
16. **Le plateau :** les distances réelles du mur sur les diagonales ; la place de `CAM_Heros` (11,5 m) et de `CAM_Profil` (contre le mur) ; l'axe avant de la ConceptCar.
17. Les zones nettes de `CAM_Detail` et de `CAM_Heros`.
18. La pipette sur les pièces transparentes de la Yaris.
19. Le suffixe d'une copie après `Ctrl + D`.
20. Les libellés d'Affinity version 3.
21. Les options PNG d'Affinity et de GIMP.
22. **La vue cinématique :**
    - sa place dans *Viewport Type* ;
    - le bouton de ses repères, et son menu (*Composition Overlays*, *Frames*) ;
    - son emploi sans séquence ouverte, avec une caméra pilotée ;
    - le retour par *Default Viewport*.
23. Le menu de 7-Zip sous Windows 11.
24. La direction du soleil de `ostrich_road_4k` après la rotation de la recette, et l'effet sur `CAM_Heros`, `CAM_Profil` et `CAM_Arriere`.
25. `CAM_Dessus` : la caméra à 22 m sous l'HDRI, le cadre sur le carré du mur.
26. Le *Relative Offset* de `CAM_Heros_Suivi`.
27. Le copier-coller vers `L_Yaris`.
28. **Le Roll de `CAM_Heros` :**
    - le signe de *Rotation X* dans *Details* : −4 doit faire monter la gauche de l'image ;
    - le pan droit du mur doit être horizontal ;
    - le toit doit rester sous le coin du mur, sans tangente.

### Les points à recaler

Par la recette du projet de base, puis à l'écran :
- la place de la ConceptCar, son axe avant, le centre de sa roue avant gauche ;
- les distances du mur sur les axes et sur les diagonales, donc le recul de `CAM_Heros` (11,5 m) et de `CAM_Profil` ;
- la direction du soleil de l'HDRI (azimut +30°, hauteur 30 à 35° demandés) ;
- la compensation de `PPV_Global` (vers −4) et l'EV100 effectif (vers 14), donc les vitesses des caméras ;
- toutes les positions, rotations, visées et distances de mise au point du corrigé ;
- les zones nettes et les proportions de cadre annoncées.

## Les points clés pour `course_data.dart`

| Section | Libellé court | Ancre |
|---|---|---|
| 1 | Cine Camera : objectifs, capteurs, profondeur de champ | `ch5_sec1_title` |
| 2 | Composer une image | `ch5_sec2_title` |
| 3 | Exposition : ISO, vitesse, ouverture | `ch5_sec3_title` |
| 4 | Post Process Volume : étalonnage | `ch5_sec4_title` |
| 5 | Courbe de ton et LUT | `ch5_sec5_title` |
| 6 | Effets d'optique : bloom, vignettage, aberration, flares | `ch5_sec6_title` |
| 7 | Atelier : quatre images prêtes à calculer | `ch5_sec7_title` |
| 8 | Mise en situation : les caméras sur la Yaris | `ch5_sec8_title` |

L'objectif du chapitre reste juste. Les ancres 2 à 7 changent de contenu ; la 8 est nouvelle.

## Les décisions prises par délégation, et celles du formateur

### Décisions prises par délégation (à confirmer par le formateur)

Reprises des versions précédentes :
1. **Sections :** une par point du programme, plus l'atelier et la mise en situation. En v3.1, la composition a sa propre section, la deuxième.
2. **L'ISO, la vitesse et l'exposition propres à chaque caméra** (rubrique *Post Process*), l'étalonnage dans le `PPV_Global` du niveau.
3. **Les capteurs :** *16:9 DSLR* pour le 16:9, 24 × 24 mm pour le carré.
4. **La balance des blancs** sur *White Balance*.
5. **Les LUT :** quatre PNG maison, dans `/Game/TRL01/Textures/LUT/` ; la LUT personnelle en défi ★★, dans Affinity, GIMP en note.
6. **Le corrigé :** des niveaux `_Cameras_Corrige`, dans les paquets de fin du chapitre 5.
7. **`CAM_Profil` par copie de `CAM_Heros`,** position tapée.
8. **Le défi de suivi sur une copie, `CAM_Heros_Suivi`,** que l'on garde ; *Relative Offset* sur l'acteur `ConceptCar`.
9. **La mise en situation :** copier les trois caméras et `PPV_Global` dans `L_Yaris`, reprendre la mise au point et le cadrage, `CAM_Detail` sur le phare. Coupée en premier en cas de retard.

Nouvelles, de la v3.1 (3 décembre 2026) :

10. **Une section « Composer une image », de 30 minutes,** prise sur les autres sections (voir « Le minutage »). Elle enseigne la composition avec les repères de la vue cinématique, lus dans les sources d'UE 5.8.
11. **`CAM_Heros` à 50 mm, la voiture sur le tiers droit, inclinée de 4° (Roll −4°)** : validée par le formateur le 3 décembre. Elle est placée sur la diagonale avant gauche, à 11,5 m, à 55 cm du sol, avec la rotation (−4 ; 1 ; 128,5).
   - Le Roll rend horizontal le pan droit du mur et fait monter le pan gauche vers l'avant de la voiture.
   - 85 mm reste impossible : il faudrait 14 à 15 m de recul.
   - La version à 70 mm, qui remplit le cadre, devient le défi « la même place, deux images ».
   - `CAM_Heros_Cinema` et `CAM_Heros_Suivi` héritent de la focale et du Roll ; `CAM_Heros_Cinema` est relevée d'un degré pour le format large.
12. **`CAM_Profil` à 40 mm, contre le mur, décalée sans être tournée.** Le mur limite le recul à 8,5 m du flanc ; c'est ce recul qui fait la perspective. 40 mm y laisse un tiers d'air devant la voiture.
13. **`CAM_Detail` : la roue avant gauche et la ligne de flanc,** en rasant le flanc depuis l'avant, à 100 mm, f/2,8. La profondeur de champ guide la lecture.
14. **`CAM_Plongee` devient `CAM_Dessus`,** une vue zénithale en 1:1, à 24 mm, à 22 m : la voiture inscrite dans le carré du mur, le nom du signet « dessus » du chapitre 1.
15. **`CAM_Arriere` en contre-jour,** sur la diagonale arrière gauche, à 70 mm, un cran plus clair.
16. **`CAM_Heros_Cinema`,** le recadrage 2,39:1 du formateur, en palier, hors livrables.
17. **Le soleil demandé à la recette :** azimut d'environ +30°, hauteur 30 à 35°, pour sculpter l'image héros et donner un contre-jour à `CAM_Arriere`. Validé par le formateur le 3 décembre, à confirmer sur visuel.
18. **La compensation à 0 dans chaque caméra,** puis les réglages du plein jour (EV 14 : f/8, 1/250 s, ISO 100). Sans elle, la compensation de −4 du volume s'ajouterait aux réglages de l'appareil (écart de mise en œuvre de la décision 9, signalé à la session principale le 3 décembre ; validé, il devient la règle de toute la semaine, chapitre 6 compris : chaque caméra prend ensuite les réglages de son niveau).
19. **Le défi ★★ « exposition entièrement physique » devient « la vue comme posemètre » :** les caméras sont désormais entièrement physiques.
20. **Les conseils de composition pour `CAM_Tournette` et `CAM_Travelling`** sont transmis au chapitre 6 (voir « Ce que le chapitre 5 laisse au chapitre 6 »).

### Réponses du formateur, troisième tour (2 décembre au soir)

| Sujet | Réponse | Ce que le plan en fait |
|---|---|---|
| Base de la formation | Le projet *CarRendering* suffit pour apprendre toutes les bases | Remasterisé en v3.1 (voir le quatrième tour) |
| Rôle de la Yaris | Le traitement de véritables données | Section 8, 12 minutes |
| Support | Centré sur le projet de base et la ConceptCar ; la Yaris au cas par cas | 48 figures, une seule de la Yaris |

### Réponses du formateur, quatrième tour (3 décembre)

| Sujet | Réponse | Ce que le plan en fait |
|---|---|---|
| Les cadrages | Des angles de vue à la composition bien pensée, de qualité photographique ; pas seulement des vues simples | Section 2, « Composer une image » ; quatre images composées, chacune avec son intention ; trois paliers composés |
| Les données | Un projet neuf, remasterisé, avec *CarRendering* comme référence | La voiture sans rotation, le plateau remasterisé ; les positions de la v3 abandonnées |
| Le mur | Un carré fermé à coins arrondis | Le recul est sur les diagonales : `CAM_Heros` et `CAM_Arriere` y sont ; `CAM_Dessus` inscrit la voiture dans ce carré |
| L'exposition locale | Voulue, révisable | Neutre, posée par la recette ; expliquée en section 3 |
| L'objectif | Des rendus photoréalistes de grande qualité ; la Yaris parachève | Images de qualité photographique ; mise en situation sur la Yaris |
| Les vitres de la ConceptCar | Opaques | Les figures montrent des vitres fumées |

Les réponses des tours précédents restent intégrées (logiciels d'image, diffusion protégée de la Yaris, quatrième vue, effectif, AZERTY, défis).

### Arbitrage de la session principale (3 décembre)

Les compositions de la v3.1 sont validées et reportées dans le découpage (plateau remasterisé, décisions 9, 10 et 11) et dans la recette :
- **le soleil,** à un azimut de +30°, à 30 à 35° de hauteur, jamais sous 20° : la recette le règle et le contrôle depuis `CAM_Heros`. La hauteur du soleil étant propre à chaque HDRI, elle compte désormais dans le choix de l'HDRI ;
- **les caméras :** `CAM_Heros` à 11,5 m sur la diagonale, la recette vérifiant qu'elle reste à l'intérieur du mur (70 mm à l'arbitrage ; 50 mm et Roll −4° après la décision du formateur, ci-dessous), `CAM_Detail`, `CAM_Profil` à 40 mm décalée d'environ 90 cm vers l'avant, `CAM_Situation` ; les paliers `CAM_Dessus`, `CAM_Arriere`, `CAM_Situation_Soleil`, `CAM_Heros_Cinema` et `CAM_Heros_Suivi`. Elles sont aussi les signets du chapitre 1 ;
- **l'exposition :** la compensation à 0 dans chaque caméra devient une règle de la semaine (décision 9) ;
- **la structure** en huit sections et la section 2 : les ancres `ch5_sec1_title` à `ch5_sec8_title` iront dans `course_data.dart` à l'intégration ;
- **le chapitre 6** reçoit les conseils de composition ; il ne reprend pas `CAM_Heros_Suivi` dans sa séquence, mais en tire une image fixe, en palier.

### Décisions du formateur sur l'image héros et le soleil (3 décembre)

| Sujet | Réponse | Ce que le plan en fait |
|---|---|---|
| L'image héros | 50 mm, la voiture sur un tiers ; éventuellement une légère rotation de la caméra sur son axe de vue pour dynamiser le plan | **Validée par le formateur :** `CAM_Heros` à 50 mm, la voiture sur le tiers droit, Roll −4° (décision 11) ; la version à 70 mm devient un défi |
| Le soleil | Un peu sur la droite de la voiture, à 30 à 35° de hauteur ; la composition et l'ambiance sont à confirmer sur visuel | **Validé par le formateur** (décision 17) |

Il ne reste aucune question ouverte pour le chapitre 5.

Pour information : Affinity demande un compte Canva gratuit ; GIMP n'en demande aucun.
