# TRL01 · Plan du chapitre 4 · Éclairage temps réel et mise en scène studio ou extérieure

Plan v3.1 du 3 décembre 2026, projet de base remasterisé.
Formation TRL01 « Initiation à Unreal Engine pour l'imagerie ». Jour 4, journée entière de 7 h.
Unreal Engine 5.8 (5.8.4), interface en anglais. Les libellés cités ont été lus dans l'installation d'UE 5.8 (fichiers du moteur) ou dans la documentation d'Epic pour la version 5.8. Ceux qui restent à vérifier dans l'éditeur sont listés en fin de plan.
En présentiel, de 1 à 8 apprenants (validé). Chaque activité collective a sa variante pour un apprenant seul.
Ce plan suit le découpage `TRL01-decoupage-formation.md`, version 3 du 2 décembre 2026 au soir, en particulier ses décisions 9 (exposition), 15 (décor extérieur), 19 (trace de l'atelier), 23 (émissifs), 24 (implantations) et 26 (le cyclo). Il suit aussi les consignes `tool/production/consignes_production.md`, phase 3.

## En bref

**Objectif du chapitre** (à reporter dans `course_data.dart`) : éclairer une voiture de trois façons avec Lumen : par une image sur le plateau, par des lumières construites dans un studio, par le soleil au bord d'un parc. Au programme : HDRI Backdrop, Rect Lights, profils IES, émissifs, Sun & Sky, décor Megascans et PCG.

**À la fin de la journée, l'apprenant sait :**
- expliquer ce que calcule Lumen, et régler sa qualité dans un *Post Process Volume* ;
- lire et appliquer la convention d'exposition de la formation, pour juger la lumière ;
- éclairer une voiture par une image, avec un *HDRI Backdrop*, et changer d'HDRI ;
- éclairer une voiture dans un studio avec de grandes *Rect Lights* et des bandes de reflet, en unités physiques ;
- poser des profils IES sur des projecteurs, et composer un fond de studio avec leurs halos ;
- créer un émissif de studio par le master de la formation ;
- éclairer un extérieur avec *Sun and Sky* ;
- monter un décor rapidement : des assets Megascans importés depuis Fab, et une dispersion procédurale avec PCG ;
- en mise en situation, allumer les feux et l'écran d'une voiture de production, la Yaris.

**Format :** une journée de 7 h, de 0:00 à 7:00, déjeuner non compté. Il tombe à 3:30. Deux pauses de 15 minutes, soit 6 h 30 de contenu. Exemple : de 9 h 00 à 12 h 30, puis de 13 h 30 à 17 h 00.

**Principe :** une notion nouvelle à la fois. Chaque notion passe par une démonstration de 10 minutes au plus, puis une pratique guidée, puis un temps en autonomie. Les apprenants ne passent jamais plus de 15 minutes sans toucher la souris. L'atelier du cyclo réinvestit les notions du studio, sans en ajouter. La journée finit par un geste de « trace » de 5 minutes (décision 19).

**Les deux fils de la journée** (découpage, version 3) :
- **le fil principal, le projet de base et la ConceptCar :**
  - **le matin,** l'éclairage par image sur le plateau tel que livré (`L_Plateau`), puis l'éclairage naturel au bord d'un parc (`L_Exterieur`) : *Sun and Sky*, décor Megascans, arbres par PCG ;
  - **l'après-midi,** l'éclairage artificiel dans le cyclo (`L_Studio`) : *Rect Lights*, halos IES sur le fond courbe, un bandeau lumineux émissif. C'est l'atelier principal du chapitre (décision 26) ;
- **la mise en situation, la Yaris (30 minutes) :** les émissifs de ses trois emplacements, dans `L_Yaris`. En défi, les faisceaux IES de ses phares, à l'heure bleue.

`L_Studio` et `L_Exterieur` naissent de `L_Plateau` par *Save Current Level As* : ils héritent de `PPV_Global` et de la ConceptCar.

**L'affichage de travail :** la vue 3D en mode *Lit*, *Game Settings* coché dans le menu *Exposure* de la vue. Chaque niveau a un seul *Post Process Volume*, `PPV_Global`, réglé par la recette du projet de base à la convention de la décision 9. Pas de caméra cinéma : les vues de travail passent par les signets de la vue 3D, enseignés au chapitre 1. La navigation se fait en `Z` `Q` `S` `D`, réaffectée au jour 1 sur les claviers AZERTY.

### La progression

**Ordre de la journée (par délégation) :** le plateau, l'extérieur, puis le cyclo, puis la Yaris. Ses raisons :
- **du connu vers le nouveau.** Le plateau est éclairé depuis le jour 1 : on commence par expliquer ce que les apprenants voient déjà. Il ne demande aucun montage : la partie est courte ;
- **une seule source, puis plusieurs.** L'HDRI, puis le soleil, éclairent tout d'un coup. Le studio, qui part du noir et demande plusieurs lumières, vient ensuite ;
- **les imports Fab avant le déjeuner,** qui sert de marge si un import tarde ;
- **l'atelier principal l'après-midi.** Le cyclo réunit les *Rect Lights*, les IES et l'émissif, avec 25 minutes d'atelier autonome. L'émissif de studio prépare la mise en situation : le groupe d'émission ajouté au master sert ensuite aux feux de la Yaris.

**Ce que le chapitre reprend des chapitres précédents.**

| Déjà vu | Où | Ce que le chapitre 4 en fait |
|---|---|---|
| Lumen et Nanite, nommés ; le temps réel face au précalculé ; le mode *Path Tracing* | Chapitre 1 | Lumen est expliqué et réglé. Le *Path Tracing* est rappelé en une phrase, avec une image comparative |
| Le ray tracing matériel, actif dans le projet | Chapitre 1 | Il sert à Lumen. Le mode *Hit Lighting for Reflections* s'appuie sur lui |
| Le projet de base, `L_Plateau` : le mur, le sol, l'*HDRI Backdrop*, `PPV_Global`, la ConceptCar | Chapitre 1 | Son éclairage est enfin expliqué : la première section le lit et le règle |
| *Place Actors*, l'Outliner, *Details*, la navigation en `Z` `Q` `S` `D`, la saisie avec unité (`25mm`), la duplication (`Ctrl + D`, `Alt` en glissant) | Chapitre 1 | Réutilisés sans redite |
| Les signets de la vue (`Ctrl + 1`, `1`) ; la vue de jeu (*Game View*, `G`) | Chapitre 1 | Les vues de travail de la journée ; la vue de jeu sert à juger et à la trace |
| *Engine Scalability Settings* (*Epic* pour travailler, *Cinematic* pour juger) | Chapitre 1 | Réutilisé pour les postes lents |
| *Show Engine Content*, *Show Plugin Content* | Chapitre 1 | Les HDRI livrées avec *HDRI Backdrop*, dont celle du plateau, et les profils IES du moteur |
| Créer un niveau par *Save Current Level As* depuis `L_Plateau` | Chapitre 1 | `L_Exterieur` et `L_Studio` |
| *Migrate*, *Update Redirector References* ; le cyclo `SM_HalfDome` migré dans `TRL01/Environment/HalfDome/` | Chapitre 1 | Le cyclo est réutilisé sans refaire *Migrate*. Une recette de rattrapage refait le geste s'il manque |
| L'import par glisser-déposer, Interchange | Chapitre 2 | Les profils IES et le décor de repli CC0 |
| `L_Yaris` et la hiérarchie de la Yaris : `TRL01_Yaris`, `Phares`, `Feux_Arriere`, `Interieur` | Chapitre 2 (mise en situation) | Les trois emplacements émissifs ; en défi, les spots des phares attachés à `Phares` |
| `M_Master`, ses six groupes de paramètres (`Teinte`, `Rugosite`…), ses instances sur la ConceptCar ; le nœud de sortie, dont l'entrée *Emissive Color* est restée vide | Chapitre 3 | Un groupe « 7 Emission » ajouté au master (décision 23), puis des instances émissives |
| `MI_Neutre_Provisoire` sur les trois emplacements émissifs de la Yaris | Chapitre 3 (mise en situation) | Remplacé par les instances émissives |
| Les instances de la ConceptCar : `MI_Peinture` (rouge cerise, Clear Coat), `MI_Alu_Brosse`, `MI_Verre_Fume` (opaque), le plastique grainé, le caoutchouc ; le décal de signature sur le flanc gauche | Chapitre 3 | Les reflets du studio se jugent sur la peinture. Aucun matériau translucide n'est posé sur la ConceptCar |
| *Game Settings*, menu *Exposure* de la vue | — | Expliqué et vérifié une fois |

**Une notion nouvelle à la fois.**

| Séquence | Notion nouvelle | Elle s'appuie sur |
|---|---|---|
| Ouverture | Aucune : les paquets de secours et l'Outliner réinvestissent les chapitres 1 à 3 | Chapitres 1 à 3 |
| 1 · cycle 1 | Ce que calcule Lumen ; les modes de visualisation | Le plateau (ch. 1) ; les signets (ch. 1) |
| 1 · cycle 2 | Le *Post Process Volume* et la convention d'exposition | L'Outliner et les *Details* (ch. 1) |
| 1 · cycle 3 | Les réglages de qualité de Lumen | Les champs de `PPV_Global` (cycles 1 et 2) |
| 1 · cycle 4 | *HDRI Backdrop*, sa *Sky Light*, le changement d'HDRI | L'exposition (cycle 2) ; *Show Plugin Content* (ch. 1) |
| 2 | *Sun and Sky*, *Sky Atmosphere*, *Sky Light* en capture réelle, le brouillard | `PPV_Global` (section 1) ; *Save Current Level As* (ch. 1) |
| 3 · A | Fab et Megascans : chercher, ajouter, importer, récupérer une collection ; la licence ; une surface et sa répétition | L'import et Nanite (ch. 2) ; les instances de matériau (ch. 3) |
| 3 · B | PCG : volume, graphe tiré d'un modèle, densité, graine | Les assets Fab (3 · A) |
| 4 | Les *Rect Lights* : taille, intensité en lumens, température, volets ; le pilotage d'une lumière ; la bande de reflet | L'exposition (section 1) ; la *Directional Light* (section 2) |
| 5 | Les profils IES ; le *Spot Light* ; la composition d'un fond par des halos | Les réglages d'une lumière (section 4) ; *Show Engine Content* (ch. 1) |
| 6 | L'émission d'un matériau, en cd/m² ; son rapport avec Lumen. Le groupe « 7 Emission » s'ajoute à `M_Master` avec les gestes du chapitre 3 | `M_Master` et ses instances (ch. 3) ; le studio (sections 4 et 5) |
| 6 · atelier | Aucune : « votre studio », en autonomie | Sections 4 à 6 |
| 7 · Yaris | Aucune : les émissifs, transposés à une voiture de production ; en défi, attacher une lumière à une pièce | Section 6 ; la hiérarchie de la Yaris (ch. 2) ; l'IES (section 5) |
| Trace | Aucune : un geste guidé, sans réglage, dont les réglages appartiennent au chapitre 6 (décision 19) | La vue de jeu (ch. 1) |

**Aucun geste avant son explication.** Chaque séquence liste ses prérequis et ce qu'elle apporte.

### Ce que l'on survole

Ces notions restent hors séance. Certaines servent de défi.
- **MegaLights.** Production-Ready en 5.8, mais désactivé dans le projet. Une phrase suffit.
- **Le *Path Tracing*,** vu au chapitre 1 : un rappel d'une phrase et une image comparative.
- **Le Landscape.** Le sol du parc est fait de plans et d'un cube aplati : aucun terrain n'est sculpté.
- **Les réglages physiques de *Sky Atmosphere*** (diffusion de Rayleigh et de Mie), les nuages volumétriques et les *Light Functions*.
- **Lumen dans le détail :** les *Mesh Cards* et le cache de surface ne sont vus qu'en image.
- **L'exposition physique** (ISO, vitesse, ouverture), le bloom, les lens flares et l'étalonnage : chapitre 5 (décision 9). Le texte l'annonce en une phrase : « la compensation de −5 correspond à un réglage d'appareil photo en plein soleil ; vous le réglerez comme un photographe au chapitre 5 ».
  - Les réglages d'image de `PPV_Global` (exposition locale neutre, bloom léger, vignettage de 0,4 au plus), posés par la recette, restent tels quels. Le texte les signale en une phrase.
- **L'écriture d'un graphe PCG.** On part d'un modèle livré et on n'en change que les maillages, la densité et la graine.
- **Le mode d'édition PCG**, expérimental en 5.8 : un défi.
- **Megaplants**, la végétation procédurale de Quixel, expérimentale : non traitée.
- **Les réglages de *High Resolution Screenshot*** (multiplicateur, taille, masque) : chapitre 6. Le chapitre 4 ne s'en sert qu'avec ses réglages par défaut.

## Le minutage

| Horaire | Durée | Séquence | Ancre | Modalité |
|---|---|---|---|---|
| 0:00 | 15 min | Ouverture : où l'on en est, les trois éclairages du jour | `ch4_sec1_title` | Collectif 5 min, puis gestes guidés 10 min |
| 0:15 | 60 min | Le plateau : Lumen, l'exposition et l'éclairage par image | `ch4_sec1_title` | 4 cycles courts (démo 23 min, guidé 27 min), autonomie 5 min, contrôle 5 min |
| 1:15 | 40 min | Le soleil : Sun & Sky au bord du parc | `ch4_sec2_title` | Démo 8 min, guidé 15 min, démo 4 min, autonomie 8 min, contrôle 5 min |
| 1:55 | 15 min | Pause | | |
| 2:10 | 45 min | Le décor du parc : Fab et Megascans | `ch4_sec3_title` | Démo 8 min, guidé 25 min, autonomie 12 min |
| 2:55 | 35 min | Les arbres du parc : une dispersion procédurale avec PCG | `ch4_sec3_title` | Démo 8 min, guidé 20 min, autonomie 7 min |
| 3:30 | | Déjeuner (non compté) | | |
| 3:30 | 60 min | Le studio : le cyclo et les Rect Lights | `ch4_sec4_title` | Recette guidée 8 min, démo 7 min, guidé 13 min, démo 7 min, guidé 17 min, autonomie 5 min, contrôle 3 min |
| 4:30 | 40 min | Les profils IES : des halos sur le fond courbe | `ch4_sec5_title` | Démo 8 min, guidé 20 min, autonomie 8 min, contrôle 4 min |
| 5:10 | 15 min | Pause | | |
| 5:25 | 45 min | Un émissif de studio, puis l'atelier « votre studio » | `ch4_sec6_title` | Démo 6 min, guidé 12 min, atelier autonome 25 min, contrôle 2 min |
| 6:10 | 30 min | Mise en situation : les émissifs de la Yaris | `ch4_sec7_title` | Annonce et démo 5 min, guidé 15 min, autonomie ou défi 8 min, contrôle 2 min |
| 6:40 | 20 min | La trace, le tour des écrans, la clôture | `ch4_sec7_title` | Trace guidée 5 min, tour des écrans 10 min, clôture 5 min |
| 7:00 | | Fin | | |

**Les trois éclairages et la mise en situation, d'après le minutage indicatif de la session principale :**
- le plateau : 1 h 15, ouverture comprise (indicatif : 1 h) ;
- le parc : 2 h (indicatif : 2 h) ;
- le cyclo : 2 h 25, atelier autonome compris (indicatif : 2 h). C'est l'atelier principal du chapitre (décision 26) ;
- la Yaris : 30 minutes (indicatif : 30 minutes) ;
- la trace, le tour des écrans et la clôture : 20 minutes.

**La répartition des 6 h 30 de contenu :**
- 84 minutes de démonstration ;
- 187 minutes de pratique guidée, trace comprise ;
- 78 minutes en autonomie, dont 25 minutes d'atelier ;
- 41 minutes en collectif : ouverture, contrôles, tour des écrans, clôture.

La plus longue démonstration dure 8 minutes. Le plus long temps sans souris dure 10 minutes : le tour des écrans, en fin de journée.

## Avant la journée

### Les postes des apprenants
- [ ] **Le projet de base** `TRL01_Imagerie` s'ouvre sur `L_Plateau`, avec la ConceptCar dans `Content/ConceptCar/` (consigne de préparation, décision 25).
- [ ] **Le fond cyclo.** Le dossier `TRL01/Environment/HalfDome/`, migré au jour 1, contient `SM_HalfDome`, `MI_HalfDomeFloor_White`, `MI_HalfDomeFloor_Dark` et ses deux textures de métal, sous leurs noms d'Epic. Le projet `TRL01_PhotoStudio` est toujours sur le poste, pour la recette de rattrapage.
- [ ] **Fab.** Chaque apprenant se connecte au lanceur et à la fenêtre Fab avec son propre compte Epic (validé). La licence Fab interdit de redistribuer les assets : chacun les ajoute à sa propre bibliothèque. La connexion a été testée à la préparation du poste.
- [ ] **Les fichiers d'exercice :** rien n'est copié avant le jour 1. Le dossier `C:\TRL01\Exercices\ch4\`, créé par la consigne de préparation, reçoit en séance `TRL01_ch4_ies.zip` (section 5) et, si un import Fab échoue, `TRL01_ch4_decor_repli.zip` (section 3).
- [ ] **Les paquets de secours,** téléchargés en séance seulement si besoin : `TRL01_ch4_secours.zip`, public, pour le fil principal ; `TRL01_ch4_secours_yaris.7z`, protégé, pour la mise en situation. 7-Zip est installé par la consigne de préparation.

### Votre poste de démonstration
- **Les paquets de fin de chapitre** `TRL01_ch5_secours.zip` et `TRL01_ch5_secours_yaris.7z`, extraits dans un projet de démonstration, avec la ConceptCar et le cyclo en place. Leurs niveaux corrigés montrent le résultat attendu de chaque section : `L_Studio_Corrige`, `L_Exterieur_Corrige`, `L_Yaris` dans l'état du corrigé et `L_Yaris_Soir_Corrige`.
- **Les images du corrigé**, ouvertes dans une visionneuse : les visuels visés et la comparaison de Lumen avec le *Path Tracing*.
- **Fab**, connecté avec votre compte. Dans votre bibliothèque, les assets de la démonstration : une surface d'asphalte, une surface de dalles de trottoir, une pelouse, une bordure, un banc, une borne, et la collection d'arbres *Norway Maple*.
- **Votre propre `TRL01_PhotoStudio`**, pour migrer le cyclo ou recopier la ConceptCar sur un poste qui les aurait perdus.
- **L'éditeur à l'échelle du vidéoprojecteur :** *Editor Preferences > General > Appearance > User Interface > Application Scale*.

## Les sections

### 0:00 · Ouverture (15 min)

**Prérequis déjà vus :**
- `L_Plateau` et son contenu (chapitre 1) ;
- la ConceptCar habillée par `M_Master` et ses instances (chapitre 3) ;
- les paquets de secours, copiés éditeur fermé (découpage).

**Nouveau :** rien.

**Collectif (5 min)**
- **Où l'on en est :** le plateau, ouvert au jour 1 ; la ConceptCar habillée au chapitre 3. Aujourd'hui, la lumière, de trois façons. Demain, les caméras et les images.
- **Les visuels visés** du corrigé : la ConceptCar sur le plateau, dans le cyclo, au bord du parc.
- **Le déroulé de la journée :** le plateau et le parc le matin ; le cyclo l'après-midi ; puis 30 minutes de mise en situation sur la Yaris ; deux images pour finir.
- **En solo :** le même point, sur l'écran de l'apprenant, en lui demandant lequel des trois éclairages lui sert le plus dans son métier.

**Gestes guidés (10 min)**
1. **Le secours, si besoin, éditeur fermé.** Un apprenant dont le travail du chapitre 3 est absent ou abîmé télécharge `TRL01_ch4_secours.zip`, l'extrait, puis copie son dossier `TRL01/` dans `Content/`. Pour la mise en situation, il extrait **ensuite** `TRL01_ch4_secours_yaris.7z` avec 7-Zip et le mot de passe donné en séance, puis le copie de la même façon. Le texte en donne la recette.
2. **Le plateau.** Ouvrir `L_Plateau`. Dans l'Outliner : `ConceptCar`, `Mur`, `Sol`, l'*HDRI Backdrop* et `PPV_Global`. Aucune lumière artificielle.
3. **Un signet.** Placer la vue de trois-quarts avant, la ConceptCar entière dans le cadre, puis `Ctrl + 1`.

**Règle de bascule :** au bout de 3 minutes de difficulté, on passe au paquet de secours, puis on refait les gestes 2 et 3.

**Point de contrôle :** sur chaque écran, `L_Plateau` est ouvert, la ConceptCar habillée, et le signet 1 posé.

**Points d'observation**
- Un apprenant qui ne voit pas la ConceptCar : le dossier `Content/ConceptCar/` manque. Le recopier depuis `TRL01_PhotoStudio`, éditeur fermé (consigne de préparation).
- Le paquet Yaris copié avant le paquet principal : ses matériaux manquent. Recopier le paquet principal, puis le paquet Yaris.
- `L_Plateau` sert aussi aux chapitres 5 et 6 : on y lit les réglages aujourd'hui, et l'on fait les essais d'HDRI dans une copie, `L_Plateau_HDRI`.

### Section 1 · Le plateau : Lumen, l'exposition et l'éclairage par image (`ch4_sec1_title`) · 0:15 (60 min)

**Prérequis déjà vus :**
- Lumen et Nanite nommés, le temps réel face au précalculé, le mode *Path Tracing* (ch. 1) ;
- le ray tracing matériel actif dans le projet (ch. 1) ;
- les signets de la vue, le panneau *Details*, *Show Engine Content* et *Show Plugin Content* (ch. 1) ;
- les matériaux de la ConceptCar : peinture rouge cerise, alu brossé, vitrages fumés opaques (ch. 3).

**Nouveau :**
- l'illumination globale et les réflexions de Lumen, et leurs modes de visualisation ;
- le *Post Process Volume* : *Infinite Extent (Unbound)*, les cases d'override, la convention d'exposition (décision 9) ;
- les réglages de qualité de Lumen ;
- l'*HDRI Backdrop*, sa *Sky Light*, ses réglages ; tourner l'HDRI pour que son soleil sculpte la voiture ; le changement d'HDRI ;
- ce que le modèle *MFG Blank* règle déjà pour l'automobile, dans les réglages du projet.

**Notions**
- **Lumen** calcule à chaque image la lumière renvoyée par les surfaces (l'illumination globale, *Global Illumination*) et les réflexions.
  - Rien n'est précalculé : on déplace une lumière ou un objet, et tout se met à jour.
  - Lumen travaille sur une version simplifiée de la scène, le cache de surface.
  - Avec le ray tracing matériel, il peut calculer l'éclairage exact au point touché (*Hit Lighting*). C'est plus juste sur les réflexions, mais plus coûteux.
- **Les modes de visualisation :** le menu du mode d'affichage, sous-menu *Lumen*, propose *Overview*, une planche de la scène vue par Lumen, et *Surface Cache*, où une pièce rose est une pièce que Lumen voit mal.
- **Le *Post Process Volume*** porte les réglages de rendu d'une zone.
  - Coché *Infinite Extent (Unbound)*, il s'applique à tout le niveau.
  - Chaque champ ne s'applique que si sa case est cochée.
  - Le plateau en a un, `PPV_Global`, déjà réglé par la recette du projet de base. Les niveaux nés de `L_Plateau` en héritent. **On n'en ajoute jamais un second.**
  - Il porte aussi des réglages d'image posés par la recette : exposition locale neutre, bloom léger, vignettage de 0,4 au plus, aucun étalonnage. On les laisse tels quels, cités en une phrase : « le volume porte déjà quelques réglages d'image, vus au chapitre 5 ».
- **La convention d'exposition** (découpage, décision 9). Le projet désactive l'exposition automatique. Pour juger une lumière, l'exposition doit être fixe :
  - *Lens > Exposure > Metering Mode* sur *Manual* ;
  - *Apply Physical Camera Exposure* coché : l'appareil d'usine, 100 ISO, 1/60 s, f/4, soit EV100 ≈ 9,9 ;
  - l'exposition réglée par la seule *Exposure Compensation*. Sur le plateau, réglé physiquement dès sa création, l'*Intensity* de l'*HDRI Backdrop* donne une luminance de ciel de jour, et la compensation est vers −4, soit un EV100 effectif vers 14 : un réglage de plein jour (**à recaler**). Les niveaux nés du plateau en héritent, et le chapitre y règle la compensation de chacun ;
  - **valeurs de départ :** environ −5 EV en plein soleil, vers −4 EV sur le plateau (ciel de jour), −3 EV au soleil bas de `L_Exterieur`, autour de 0 EV en studio, vers +3 EV à l'heure bleue ;
  - dans la vue 3D, menu du mode d'affichage, rubrique *Exposure* : *Game Settings* coché. Cochée, la vue suit le volume ; décochée, elle prend sa propre valeur *EV100* ;
  - **la phrase d'annonce** (décision 9), dite et écrite telle quelle : « la compensation de −5 correspond à un réglage d'appareil photo en plein soleil ; vous le réglerez comme un photographe au chapitre 5 ».
- **La qualité**, dans le même volume :
  - *Global Illumination > Method* : *Lumen* ; *Reflections > Method* : *Lumen*. *None* sert à comparer ;
  - *Lumen Global Illumination* : *Lumen Scene Lighting Quality*, *Final Gather Quality*, *Max Trace Distance* et *Ray Lighting Mode* ;
  - *Lumen Reflections* : *Quality*, *Max Reflection Bounces*, *High Quality Translucency Reflections* (un verre translucide : la ConceptCar n'en a pas, ses vitrages fumés sont opaques ; la Yaris, si).

  **Ce que le modèle règle déjà pour l'automobile.** Le projet est né du modèle *MFG Blank*, préréglé par Epic pour l'automobile (`DefaultEngine.ini` du modèle ; *Project Settings > Engine > Rendering*) : *Ray Lighting Mode* sur *Hit Lighting for Reflections* (`r.Lumen.HardwareRayTracing.LightingMode=1`), l'éclairage exact dans les reflets, pour tout le projet ; *High Quality Translucency Reflections* coché (`r.Lumen.TranslucencyReflections.FrontLayer.EnableForProject=True`), des reflets nets sur le premier plan des verres translucides ; les ombres et la translucidité en ray tracing ; le Path Tracing. Le texte les montre dans les réglages du projet, sans y toucher. **Puis les réglages de `PPV_Global` pour les images fixes,** posés par la recette (**à recaler**) : *Lumen Scene Lighting Quality*, *Final Gather Quality*, *Lumen Reflections > Quality*. Le principe : 1 pendant le travail, plus haut pour juger une image.
- **Lumen face au *Path Tracing*** : un rappel d'une phrase du mode vu au chapitre 1, et une image comparative.
- **L'éclairage par image.** Une HDRI est une photographie panoramique à 360°, qui enregistre la vraie intensité de la lumière. Elle donne d'un coup le fond, la lumière ambiante et les reflets d'un lieu.
- ***HDRI Backdrop*** (plugin actif dans le projet de base) projette l'HDRI sur un dôme, avec un sol plat qui reçoit les ombres. Ses réglages :
  - *Cubemap* : l'HDRI. Sur le plateau, `ostrich_road_4k`, une HDRI de jour en 4K livrée avec le plugin, sous licence CC0, visible avec *Show Plugin Content* (à valider à l'écran avec le formateur ; en repli, une HDRI CC0 de Poly Haven, `HDR_Plateau`) ;
  - *Intensity*, en cd/m² : c'est lui qui règle la lumière, et non la compensation ;
  - *Size*, *Projection Center*, *Lighting Distance Factor*, *Use Camera Projection*, et la rotation de l'acteur en Z. Sur le plateau, les valeurs de la recette (**à recaler**).
- **Une HDRI en luminance physique.** Avec l'exposition physique, une HDRI se règle en luminance réelle : plusieurs milliers de cd/m² pour un ciel de jour. Sur le plateau, l'*Intensity* d'`ostrich_road` donne cette luminance, et la compensation vers −4 répond à un ciel de plein jour, comme pour un photographe en plein soleil. Le texte le dit en un paragraphe.
- **Tourner l'HDRI pour sculpter la voiture,** le geste qui sert la photo. La rotation de l'*HDRI Backdrop* en Z déplace le soleil de l'image autour de la voiture : de trois-quarts avant, il fait courir la lumière le long du flanc et allume l'arête du capot ; en léger contre-jour, il découpe la ligne de toit et laisse le flanc dans une ombre douce. On s'y exerce dans `L_Plateau_HDRI`. **Sur le plateau, le soleil est réglé pour l'image héros** (choix du chapitre 5, découpage) : un azimut d'environ +30°, devant la voiture et un peu sur sa droite, entre +X et +Y ; une hauteur de 30 à 35°, jamais sous 20°, sinon l'ombre du mur de 3 m atteint la voiture. La face avant, le capot et le toit sont au soleil ; le flanc gauche reste dans une ombre douce, lue par les reflets du ciel. La rotation de l'HDRI règle l'azimut ; la hauteur est propre à chaque HDRI. Le texte prend cet exemple concret.
- **Sa *Sky Light*.** L'acteur contient un composant *Sky Light* qui éclaire la scène avec la même image. C'est elle qui donne aux ombres leur douceur et à la carrosserie ses reflets. On ne le combine donc jamais avec *Sun and Sky* : deux *Sky Lights* se disputeraient la scène.
- **Sur le plateau, le sol de l'acteur n'est pas celui de la scène** : le plateau a son propre `Sol`, d'au moins 40 × 40 m, et son `Mur`, un carré fermé à coins arrondis d'environ 21 × 21 m hors tout et 3 m de haut, centré sur l'origine (face intérieure à environ 10 m sur les axes, 12 à 13 m sur les diagonales). Le dôme donne la lumière et les reflets ; le décor reste celui du plateau (à vérifier : la visibilité du dôme et de son sol projeté, **à recaler**).
- **Changer d'HDRI.** Cinq HDRI sont livrées avec le plugin, en 4K, sous licence CC0 : `approaching_storm`, `autumn_hockey`, `circus_maximus_2`, `misty_pines`, `ostrich_road` (*Show Plugin Content*). Le plateau utilise `ostrich_road` ; on essaie les quatre autres, on règle l'*Intensity*, et l'on compare, **dans une copie, `L_Plateau_HDRI`**, née de `L_Plateau` par *Save Current Level As* ; puis l'on rouvre `L_Plateau` (par délégation, tranché par la session principale). La raison : l'HDRI, son intensité et sa rotation sont réglées par la recette ; un apprenant qui oublierait de les rendre laisserait `L_Plateau` faux pour les chapitres 5 et 6 et pour les paquets de secours. La copie coûte une minute et supprime le risque.
- **Une HDRI importée** (`.hdr` ou `.exr`) deviendrait une *Texture Cube*, avec le préfixe `HDR_` (chapitre 1). Une phrase suffit.

**Quatre cycles courts, puis l'autonomie**

| Cycle | Vous montrez | Ils font |
|---|---|---|
| 1 · Ce que calcule Lumen (6 + 6 min) | Le signet 1. *Global Illumination > Method* sur *None*, puis *Lumen* : le dessous de la voiture, les passages de roue et l'habitacle s'éclairent par rebond. Le mode *Lumen > Overview*. | Comparer *None* et *Lumen* depuis le signet 1. Ouvrir *Overview*, puis revenir en *Lit*. |
| 2 · Le volume et l'exposition (5 + 6 min) | `PPV_Global` dans l'Outliner : *Infinite Extent (Unbound)*, *Lens > Exposure* : *Manual*, *Apply Physical Camera Exposure*, la compensation. La phrase d'annonce du chapitre 5. Le menu *Exposure* de la vue : *Game Settings*. | Lire les réglages. Essayer −2 puis +2, puis revenir à la valeur d'origine. Vérifier *Game Settings*. |
| 3 · La qualité (5 + 6 min) | Les réglages du modèle pour l'automobile, dans *Project Settings* : *Ray Lighting Mode* sur *Hit Lighting for Reflections*, *High Quality Translucency Reflections*. Puis ceux de `PPV_Global` pour les images fixes : *Lumen Scene Lighting Quality*, *Final Gather Quality*, *Lumen Reflections > Quality*. *Ray Lighting Mode* : *Surface Cache*, puis *Hit Lighting for Reflections*, sur le métal et la peinture. L'image Lumen et *Path Tracing* (2 min). | Lire les réglages du projet et du volume. Passer la qualité à 1, puis comparer les deux *Ray Lighting Mode* depuis le signet 1. Rendre les valeurs d'origine. |
| 4 · L'HDRI (7 + 9 min) | L'*HDRI Backdrop* sélectionné : *Cubemap* (`ostrich_road_4k`), *Intensity*, *Projection Center*, sa *Sky Light*. La rotation en Z : le soleil de l'image passe de trois-quarts avant au léger contre-jour. Une autre HDRI du plugin : la lumière et les reflets changent ; *Intensity* pour rééquilibrer. | Créer `L_Plateau_HDRI` par *Save Current Level As*. Y tourner l'HDRI pour que son soleil sculpte la carrosserie, de trois-quarts avant puis en léger contre-jour. Essayer deux des quatre autres HDRI, rééquilibrer chacune par l'*Intensity*, enregistrer, puis rouvrir `L_Plateau`. |

**Seuls (5 min) :** depuis le signet 1, juger la lumière du plateau avec les qualités d'origine de `PPV_Global` : d'où vient-elle, que reflète la carrosserie ? Rendre le plateau tel qu'on l'a trouvé, qualités comprises, enregistrer.

**Points de contrôle (5 min)**
- Chaque écran montre `L_Plateau` avec son HDRI de jour, sa rotation et sa compensation d'origine (vers −4), et **`PPV_Global` : qualité rendue** (garde-fou demandé par la session principale : une qualité oubliée à 1 ferait calculer les images des chapitres 5 et 6 en basse qualité, sans que l'apprenant s'en aperçoive ; le chapitre 6 le vérifie aussi avant ses rendus).
- Interrogez deux apprenants : « Que calcule Lumen que la lumière directe seule ne donne pas ? », puis « Pour assombrir une HDRI trop claire, que réglez-vous ? ». **En solo :** les deux questions à l'apprenant, qui répond en montrant les réglages.

**Points d'observation**
- Un champ du volume qui ne fait rien : sa case n'est pas cochée.
- L'image saute d'environ dix crans : *Apply Physical Camera Exposure* a été décochée. La recocher.
- Le volume ne change rien à la vue : *Game Settings* est décoché.
- Une HDRI trop claire ou trop sombre : on règle son *Intensity*, pas la compensation.
- L'HDRI du plateau introuvable : *Show Plugin Content* n'est pas coché.
- Un poste qui rame : qualité à 1, et *Engine Scalability Settings* sur *Epic*. *Cinematic* sert à juger.

**Quiz prévus (3)**
1. « Que calcule Lumen à chaque image ? » Réponses (choix multiple) : la lumière renvoyée par les surfaces ; les réflexions. Leurre : des ombres précalculées dans des textures (*lightmaps*).
2. « Vous changez l'HDRI du plateau : l'image devient trop claire. Que réglez-vous ? » Réponse : l'*Intensity* de l'*HDRI Backdrop*. Leurres : *Exposure Compensation* ; *Metering Mode* sur *Histogram* ; *Projection Center*.
3. « Le métal de la ConceptCar reflète une version floue et approximative de la scène. Quel réglage essayer ? » Réponse : *Ray Lighting Mode* sur *Hit Lighting for Reflections*, et *Lumen Reflections > Quality*.

**Défi :** le mode *Lumen > Surface Cache* : repérer une pièce rose, mal vue par Lumen, et en dire la cause.

### Section 2 · Le soleil : Sun & Sky au bord du parc (`ch4_sec2_title`) · 1:15 (40 min)

**Prérequis déjà vus :** *Save Current Level As* depuis `L_Plateau` (ch. 1) ; `PPV_Global` et la convention d'exposition (section 1) ; *Place Actors* et le panneau *Details* (ch. 1) ; les signets (ch. 1).
**Nouveau :** *Sun and Sky* et ses composants ; le lieu, la date et l'heure ; *North Offset* ; *Sky Atmosphere* et la perspective atmosphérique ; la *Sky Light* et *Real Time Capture* ; l'*Exponential Height Fog*.

**Notions**
- **`L_Exterieur` naît de `L_Plateau`** par *Save Current Level As*. On supprime le `Mur` et l'*HDRI Backdrop*. On garde `PPV_Global`, la ConceptCar et, jusqu'à la section 3, le `Sol` du plateau, que la chaussée remplacera.
- ***Sun and Sky*** (*Place Actors > Lights*, plugin *Sun Position Calculator*, actif dans le projet de base) est un Blueprint qui réunit :
  - une *Directional Light*, le soleil, en lux. *Atmosphere Sun Light* est cochée : elle colore le ciel ;
  - une *Sky Light*, la lumière du ciel. *Real Time Capture* la met à jour quand le ciel change ;
  - une *Sky Atmosphere*, le ciel physique : bleu le jour, orangé au couchant, avec un voile qui s'épaissit avec la distance ;
  - un nuage volumétrique et une boussole, visible dans l'éditeur seulement.
- **La position du soleil** se calcule à partir du lieu et du moment, dans les *Details* de l'acteur : *Latitude*, *Longitude*, *Time Zone* ; *Month*, *Day*, *Solar Time* en heures décimales ; les champs *DST* ; *North Offset*, qui tourne le nord sans déplacer la voiture.
- **Le soleil retenu** (décision 24) : le 15 septembre à Paris, *Solar Time* vers 18,5 h, heure d'été prise en compte. Le soleil est à environ 15° au-dessus de l'horizon ; l'ombre de la ConceptCar, haute de 148 cm, s'étire sur 5 à 6 m. Compensation à −3.
  - **L'orientation (*North Offset*) :** depuis la vue de situation (signet 1), le soleil éclaire le flanc gauche de trois-quarts avant.
  - **Le contre-jour (signet 2) :** de l'autre côté de la voiture, face au soleil, à 60 cm du sol. Le chapitre 5 y pose `CAM_Situation_Soleil` (défi), comme il pose `CAM_Situation` sur le signet 1. Les deux restent composés : intention, tiers, lignes (**à recaler**).
- **L'*Exponential Height Fog*** (*Place Actors > Visual Effects*) ajoute un voile qui sépare les plans. Le plateau n'en a pas : on le pose, et l'on n'en règle que la densité.

**Vous montrez (8 min)**
1. *Save Current Level As* : `L_Exterieur`. Supprimer `Mur` et l'*HDRI Backdrop* : la scène devient noire. *Place Actors > Lights > Sun and Sky*, à l'origine.
2. Les composants de *Sun and Sky* dans les *Details*.
3. *Latitude* 48,85, *Longitude* 2,35, *Time Zone* 1, *Month* 9, *Day* 15 ; *Solar Time* 13, puis 9,5, puis 18,5.
4. *North Offset* : le soleil passe derrière la voiture, puis de trois-quarts avant. La compensation à −3.

**Ils font (15 min)**
1. Créer `L_Exterieur`, supprimer `Mur` et l'*HDRI Backdrop*, poser *Sun and Sky*.
2. Régler le lieu, la date, puis *Solar Time* vers 18,5 h : l'ombre s'allonge à 5 ou 6 m.
3. Régler *Exposure Compensation* de `PPV_Global` à −3 : elle arrive à −4, celle du plateau en plein jour, et le soleil bas éclaire moins.
4. Placer la vue de situation : du côté gauche de la voiture, où sera la chaussée, de trois-quarts avant, à environ 8,6 m et à 160 cm du sol (décision 11). Son intention de composition : la voiture sur le tiers gauche, la bordure en ligne de fuite vers le parc, les arbres en fond. Remplacer le signet 1.
5. Avec *North Offset*, éclairer le flanc gauche de trois-quarts avant. Passer de l'autre côté, face au soleil, à 60 cm du sol, et poser le signet 2.

**Vous montrez (4 min) :** *Place Actors > Visual Effects > Exponential Height Fog*, et sa densité (*Fog Density*) en une phrase.

**Seuls (8 min) :** poser le brouillard et régler sa densité ; essayer trois heures (matin, midi, fin de journée) en adaptant la compensation ; revenir à 18,5 h et à −3 ; enregistrer.

**Points de contrôle (5 min)**
- Depuis le signet 1, le soleil éclaire le flanc gauche de trois-quarts avant. Depuis le signet 2, il est dans le cadre.
- Chacun sait dire quel champ change l'heure (*Solar Time*) et lequel tourne le soleil autour de la voiture (*North Offset*). **En solo :** l'apprenant le montre en changeant les deux champs.

**Points d'observation**
- Une scène noire après la suppression de l'*HDRI Backdrop* : c'est normal tant que *Sun and Sky* n'est pas posé.
- *Solar Time* au-delà du coucher : il fait nuit. Sans heure d'été, 18,5 h tombe une heure plus tard : vérifier les champs *DST*.
- Faire tourner l'acteur ne change rien au soleil : c'est *North Offset* qui l'oriente.
- Deux *Sky Lights* : l'*HDRI Backdrop* n'a pas été supprimé.

**Quiz prévus (2)**
1. « Vous voulez la lumière rasante d'une fin de journée. Quel champ modifiez-vous ? » Réponse : *Solar Time*. Leurres : *North Offset* ; la rotation de l'acteur ; *Exposure Compensation*.
2. « Le soleil éclaire la ConceptCar par l'arrière. Comment le placer de trois-quarts avant sans bouger la voiture ? » Réponse : *North Offset*.

### 1:55 · Pause (15 min)

### Section 3 · Le décor du parc : Fab, Megascans et dispersion PCG (`ch4_sec3_title`)

#### 2:10 · Le bord du parc : un décor depuis Fab et Megascans (45 min)

**Prérequis déjà vus :**
- l'import et Nanite (ch. 2) ;
- les instances de matériau et leurs paramètres (ch. 3) ;
- *Place Actors > Shapes*, les transformations, *Snap to Floor* (`End`), la duplication et la saisie avec unité (ch. 1).

**Nouveau :** Fab et Megascans ; la fenêtre Fab ; récupérer une collection ; la licence ; la qualité d'import ; le dossier `Fab/` ; une surface et son paramètre *Tiling*.

**Notions**
- **Fab** est la place de marché d'Epic. **Megascans** y regroupe des numérisations de matières, de roches, de plantes, d'arbres et d'objets urbains. **Depuis le 5 novembre 2026, toute la bibliothèque Megascans est gratuite sur Fab.** Ses assets portent le vendeur « Quixel Megascans ».
- **La licence** (*Fab Standard License*) permet l'usage commercial, y compris hors d'Unreal Engine. Elle interdit de redistribuer les assets tels quels. Chacun les ajoute à **sa propre bibliothèque**, avec son compte Epic personnel. Aucun contenu Fab n'entre dans nos paquets ni dans nos corrigés.
- **La fenêtre Fab :** le menu *Window*, section *Get Content*, entrée *Fab* ; ou le bouton *Fab* de la barre du Content Browser. On y cherche, on filtre (Megascans, gratuit), on ajoute à sa bibliothèque, puis on importe dans le projet.
- **Récupérer une collection (validé : le formateur veut qu'on le montre).** Une collection *Megascans Trees* (*Norway Maple* : 15 arbres, dont 2 arbres isolés) est un seul produit de Fab, au format Unreal Engine. Le bouton + de sa tuile, dans *My Library*, l'ajoute entière au projet : la documentation 5.8 ne prévoit pas d'en prendre une partie, et Fab ne vend pas ses arbres à l'unité. On la lance en premier : c'est l'import le plus long, et ses arbres servent à la séquence PCG.
- **La qualité d'import :** *Fab Settings > Megascans > Preferred Quality Tier* : *low*, *medium* (par défaut), *high*, *raw*. *Medium* suffit. Les objets 3D arrivent en Nanite ; les plantes seulement en *raw*.
- **Le rangement :** `Content/Fab/Megascans/<3D|Plants|Surfaces|Decals|Imperfections>/`, matériaux maîtres dans `Fab/Materials`. On laisse ce dossier tel quel.
- **Une surface** Megascans arrive avec son instance de matériau. On la pose sur un plan, puis on règle sa répétition (*Tiling*, *Offset X*, *Offset Y*).
- **Le thème (validé, décision 15) :** la ConceptCar garée au bord d'un parc, en ville. Le plan de masse, la voiture à sa place du plateau : à l'origine, sans rotation, son avant vers +X, son flanc gauche vers −Y (« Le plateau remasterisé »). On la voit côté chaussée, par son flanc gauche ; le parc est du côté de son flanc droit :
  - **la chaussée :** un *Plane* de 3 000 cm le long de la voiture et 1 000 cm en travers, avec une surface d'asphalte, du côté gauche (−Y) ;
  - **le trottoir :** un *Cube* aplati de 3 000 × 300 × 15 cm, avec une surface de dalles, du côté droit (+Y). La voiture, large de 205 cm, est garée à 20 cm de sa bordure ;
  - **la bordure :** un module Megascans, dupliqué dans le champ du signet 1 ;
  - **la pelouse :** un *Plane* de 3 000 × 1 500 cm derrière le trottoir, à sa hauteur ;
  - **le mobilier urbain :** un banc, deux ou trois bornes, une poubelle.

  Aucun modèle maison : les plans et le cube viennent de *Place Actors*, tout le reste de Megascans.
- **Le catalogue Megascans vérifié** (le 2 décembre 2026, sur fab.com, sans téléchargement), tous gratuits, vendeur « Quixel Megascans » :

  | Élément | Recherche en anglais | Exemples d'assets |
  |---|---|---|
  | Chaussée | `asphalt` | *Asphalt Road*, *Striped Asphalt* (surfaces) |
  | Trottoir | `sidewalk` | *Sidewalk Tiles* (surface), *Sidewalk Trim* |
  | Bordure | `curb` | *Modular Granite Curb*, *Concrete Curb*, *Modular Curb Kit* |
  | Pelouse | `lawn grass` | *Lawn Grass* (surfaces), *Grass Clumps* (plantes) |
  | Banc | `bench` | *Urban European Park Bench Concrete Medium 01*, *Wooden Bench* |
  | Bornes | `bollard` | *Metal Bollard*, *Granite Bollard*, *Cement Bollard* |
  | Poubelle | `trash can` | *Trash Can*, *Urban Trash Can Spray Metal Worn 01* |
  | Arbres | `norway maple`, `european hornbeam` | Collections *Megascans Trees*, au format Unreal Engine |

  Pas de lampadaire urbain moderne : on s'en passe.
- **Le `Sol` du plateau** est supprimé : la chaussée, le trottoir et la pelouse le remplacent.
- **Le repli,** si un import Fab échoue : `TRL01_ch4_decor_repli.zip`, des surfaces et des modèles CC0 (ambientCG, Poly Haven), dans `TRL01/Environment/Repli/`.

**Vous montrez (8 min)**
1. *Window > Fab*, la connexion. **Une collection récupérée en entier :** *Norway Maple*, ajoutée à la bibliothèque, puis au projet par le bouton + de sa tuile dans *My Library*.
2. La recherche « asphalt », le filtre Megascans, l'ajout ; *Preferred Quality Tier* sur *medium* ; le dossier `Fab/Megascans/Surfaces`.
3. Le `Sol` supprimé, `Sol_Chaussee` posé, l'instance glissée dessus, puis *Tiling*.
4. Un module de bordure, posé avec `End`, puis dupliqué avec `Alt` en glissant.

**Ils font (25 min)**
1. Lancer d'abord l'ajout de la collection *Norway Maple* au projet. Puis importer trois surfaces : de l'asphalte, des dalles de trottoir, une pelouse.
2. Supprimer le `Sol` du plateau, puis monter le sol selon le plan de masse :
   - `Sol_Chaussee` : un *Plane* de *Scale* 30 × 10, centré en (0 ; −380 ; 0) cm ;
   - `Sol_Trottoir` : un *Cube* de *Scale* 30 × 3 × 0,15, centré en (0 ; 270 ; 7,5) cm ;
   - `Sol_Pelouse` : un *Plane* de *Scale* 30 × 15, centré en (0 ; 1 170 ; 15) cm.

   Régler *Tiling* pour des dalles d'environ 40 cm et un asphalte sans motif répété visible depuis le signet 1.
3. Importer un module de bordure, le poser contre le trottoir, le dupliquer dans le champ du signet 1.
4. Ranger les acteurs du décor dans un dossier `Decor` de l'Outliner.

**Seuls (12 min) :** le mobilier. Importer un banc, une borne et une poubelle ; poser le banc au bord de la pelouse, deux ou trois bornes le long de la bordure, la poubelle près du banc. Vérifier depuis les signets 1 et 2. Enregistrer.

**Point de contrôle :** la ConceptCar est garée le long du trottoir, le décor est rangé dans `Decor`, et le dossier `Content/Fab/Megascans` existe.

**Points d'observation**
- Un import qui tarde : l'apprenant place pendant ce temps les objets déjà importés. Si un import échoue, il passe au repli CC0.
- Des dalles géantes ou minuscules : *Tiling* n'est pas réglé.
- Une bordure qui flotte ou s'enfonce : `End` la pose sur ce qui est dessous. La remonter à la main si besoin.
- Les roues dans le trottoir, ou une chaussée en travers : la voiture n'est pas placée ou tournée comme prévu (orientation à confirmer à l'écran). Caler le décor sur la voiture, et non l'inverse.

**Quiz prévu (1)**
- « Un collègue absent vous demande une copie des assets Megascans de votre décor, sur une clé. Que lui répondez-vous ? » Réponse : la licence Fab interdit de redistribuer les assets tels quels ; il les ajoute gratuitement à sa propre bibliothèque Fab.

#### 2:55 · Les arbres du parc : une dispersion procédurale avec PCG (35 min)

**Prérequis déjà vus :** le Content Browser et la nomenclature (ch. 1) ; la collection *Norway Maple* (séquence précédente) ; *Place Actors* (ch. 1).
**Nouveau :** le principe de PCG ; le graphe tiré d'un modèle ; le *PCG Volume* ; *Generate* ; les maillages du *Static Mesh Spawner* ; la densité ; la graine ; le préfixe `PCG_`.

**Notions**
- **PCG** (*Procedural Content Generation Framework*, actif par défaut, Production-Ready depuis la 5.7) peuple une zone selon des règles. Un graphe tire des points sur les surfaces, les filtre, les fait varier, puis pose un maillage sur chacun.
- **Le graphe vient d'un modèle livré** (décision 15) : clic droit dans le Content Browser, *PCG > PCG Graph*, modèle *Simple Forest* (`TPL_Showcase_SimpleForest`, libellé affiché à vérifier). Il lance des rayons vers le bas (*World Ray Hit*) : il fonctionne sur un simple plan. Ses nœuds : *Surface Sampler* (*Points Per Squared Meter*), *Transform Points*, *Self Pruning*, *Static Mesh Spawner* (*Mesh Entries*, *Weight*).

  Ses maillages d'exemple sont livrés avec le plugin : `PCG_Tree_01` à `PCG_Tree_03`, `PCG_Boulder_02`, `PCG_Seedling_01` (`/PCG/SampleContent/SimpleForest/Meshes/`). Ce sont les arbres de repli (validé).
- **Le *PCG Volume*** délimite la zone. Son composant PCG reçoit le graphe (*Graph*), puis *Generate*. La graine (*Seed*) change le tirage sans changer la règle.
- **Un parc, pas une forêt :** des arbres espacés de 8 à 10 m. La densité du modèle se divise nettement.
- **Les arbres (validé) :** deux ou trois arbres isolés (*field trees*) de la collection *Norway Maple*. En repli, les arbres d'exemple du plugin, ou le mode *Foliage*.
- **Le mode d'édition PCG** (*Modes > PCG*, *Area Tool*) est expérimental en 5.8 : un défi.

**Vous montrez (8 min)**
1. Clic droit dans `TRL01/Environment/`, *PCG > PCG Graph*, modèle *Simple Forest* : `PCG_Parc`.
2. Un *PCG Volume* sur la pelouse, le graphe affecté, *Generate* : une forêt d'exemple, trop dense.
3. *Static Mesh Spawner*, *Mesh Entries* : deux arbres isolés de *Norway Maple*, deux poids.
4. *Surface Sampler* : la densité, divisée jusqu'à un parc. Puis la graine.

**Ils font (20 min)**
1. Créer `PCG_Parc` depuis *Simple Forest*.
2. Poser un *PCG Volume* sur la pelouse, sans déborder sur le trottoir, lui affecter le graphe, puis *Generate*.
3. Remplacer les maillages par deux ou trois arbres isolés de *Norway Maple*. En repli, garder les arbres d'exemple.
4. Régler la densité pour des arbres espacés de 8 à 10 m, puis changer la graine jusqu'à une répartition qui encadre la ConceptCar depuis le signet 1.

**Seuls (7 min) :** un second volume, `PCG_Massifs`, dupliqué du premier : des touffes d'herbe ou des massifs bas le long du trottoir, plus denses. Enregistrer.

**Point de contrôle :** la pelouse porte des arbres dispersés par PCG. Un changement de graine se voit aussitôt.

**Points d'observation**
- Des arbres sur le trottoir ou sur la voiture : le volume déborde. Le réduire à la pelouse.
- Rien n'apparaît : le volume ne touche pas le sol, ou *Generate* n'a pas été lancé.
- Une vue qui rame : diviser la densité par deux.
- Des arbres d'exemple restent visibles : une entrée de *Mesh Entries* n'a pas été remplacée ; si le modèle a plusieurs *Static Mesh Spawner*, chacun a sa liste.

**Quiz prévus (2)**
1. « Vous voulez la même densité d'arbres, mais une autre répartition. Que changez-vous ? » Réponse : la graine (*Seed*).
2. « Un arbre pousse sur le toit de la ConceptCar. Que faites-vous ? » Réponse : réduire le *PCG Volume* à la pelouse.

**Défis :** le mode *Modes > PCG*, outil *Area Tool* ; des décals Megascans (flaques, fissures, marquage) sur la chaussée.

### 3:30 · Déjeuner (non compté)

### Section 4 · Le studio : le cyclo et les Rect Lights (`ch4_sec4_title`) · 3:30 (60 min)

**Prérequis déjà vus :**
- *Save Current Level As* depuis `L_Plateau` (ch. 1, section 2) ;
- le fond cyclo migré dans `TRL01/Environment/HalfDome/` (ch. 1) ;
- `PPV_Global` et la convention d'exposition (section 1) ;
- la *Directional Light* et la température d'une lumière (section 2) ;
- les signets (ch. 1) ;
- la peinture Clear Coat de la ConceptCar (ch. 3).

**Nouveau :** la *Rect Light* et ses réglages ; les lumens ; le pilotage d'une lumière (*Pilot*) ; les volets (*Barn Door*) ; le studio automobile : une grande source au-dessus, des bandes de reflet ; les dossiers de l'Outliner pour les lumières.

**Notions**
- **Le studio à éclairage artificiel** (décision 26). Le plateau est éclairé par une image et n'a aucune lumière artificielle. Les *Rect Lights*, les spots, les unités physiques, les IES et les émissifs se pratiquent dans le cyclo : c'est l'atelier principal du chapitre.
- **`L_Studio` naît de `L_Plateau`** (décision 24). On supprime le `Mur`, le `Sol` et l'*HDRI Backdrop*. `PPV_Global` et la ConceptCar restent. La compensation arrive à −4, celle du plateau en plein jour : elle repasse à 0, la valeur du studio.
- **Le cyclo à l'échelle de la voiture.** `SM_HalfDome` mesure environ 21,9 × 17,9 × 6,1 m à l'échelle 1. À l'origine et sans rotation, il va de −1 093 à +1 093 cm en X, de −700 à +1 093 cm en Y, et de −12 à +600 cm en Z (décision 24) : le côté ouvert est à 7 m du centre, vers −Y. La ConceptCar, longue de 439 cm (balise *ApproxSize* de son maillage), y tient largement, avec le recul des caméras. **Pas de mise à l'échelle.** La voiture est à l'origine, sans rotation (avant vers +X). On pose donc le cyclo à l'origine, **sans rotation** : son fond courbe est parallèle à la voiture, du côté de son flanc droit (+Y), et son côté ouvert regarde son flanc gauche (−Y), d'où regardent les caméras (orientation à confirmer à l'écran).
- **Le rayon libre de la tournette** (décision 10). Au chapitre 6, la ConceptCar fait un demi-tour sur elle-même. **Aucune lumière, aucun accessoire, aucun bord du cyclo à moins de 3 m de son pivot** (décision 10, révisée : son coin passe à 2,53 m de l'axe). Les bandes, à 4 m, et `RL_Plafond`, au-dessus du toit, restent hors de sa course.
- **Pas de *Sky Light* dans le studio (par délégation).** On part du noir. Le cyclo blanc renvoie déjà la lumière des *Rect Lights* par Lumen, et débouche les ombres. Une *Sky Light*, même faible, éclairerait tout de façon uniforme : elle noierait les bandes de reflet et les halos IES, qui se lisent justement sur un fond sombre. Le texte le dit en une phrase.
- **La *Rect Light*** (*Place Actors > Lights*) est une source rectangulaire, comme une boîte à lumière (*softbox*). Ses réglages :
  - *Intensity* et *Intensity Units* : *Candelas* par défaut, *Lumens* plus parlant. Une ampoule domestique fait environ 800 lm ; une grande boîte de studio automobile, des dizaines de milliers ;
  - *Use Temperature*, puis *Temperature* en kelvins : 5 600 K pour la lumière du jour, 3 200 K pour une lumière chaude ;
  - *Source Width* et *Source Height*, en cm (64 cm par défaut). Plus la source est grande par rapport à l'objet, plus l'ombre et le reflet sont doux ;
  - *Barn Door Angle* et *Barn Door Length* : des volets ;
  - *Attenuation Radius* : 2 000 cm dans ce studio, pour englober la voiture et le fond ;
  - option : *Source Texture*.

  En lumens, l'intensité d'une *Rect Light* ne dépend pas de sa taille : une source agrandie à lumens égaux éclaire autant, mais son reflet est moins lumineux par unité de surface (lu dans `RectLightComponent.cpp`).
- **Placer une lumière en la pilotant :** clic droit, *Pilot '…'* ; on vise en naviguant (`Z` `Q` `S` `D`, clic droit maintenu). *Stop piloting '…'* rend la vue. Le pilotage est nouveau ici ; le chapitre 5 le rappellera pour ses caméras.
- **Le studio automobile.** Une carrosserie se lit par ses reflets plus que par ses ombres :
  - **la grande source au-dessus** (`RL_Plafond`), plus large et plus longue que la voiture : un grand reflet doux sur le toit, le capot et le haut des flancs ;
  - **deux bandes latérales** (`RL_Bande_Gauche`, `RL_Bande_Droite`), longues et fines, inclinées vers la voiture : une longue ligne de lumière sur le flanc qui leur fait face, le long de la ligne de caisse ;
  - en défi, **un contre-jour** (`RL_Contre`), derrière la voiture, hors du rayon libre.

  Le même geste sert à d'autres secteurs : le fuselage d'une maquette d'avion, la caisse d'une rame de train, un électroménager brillant.
- **L'exposition du studio :** compensation 0. Les intensités du corrigé sont calculées pour elle : l'appareil d'usine (EV100 ≈ 9,9) expose pour environ 2 000 à 3 000 lux sur la voiture.
- **Le rangement :** un dossier `Eclairage_Studio` dans l'Outliner. L'œil masque une lumière dans l'éditeur ; pour l'éteindre au rendu, on décoche *Visible*.
- **Pas de Nanite sur la ConceptCar** (environ 125 000 triangles) : le dépannage du maillage de repli du ray tracing ne la concerne pas.

**Recette guidée (8 min) : le studio**
1. Ouvrir `L_Plateau`, puis *File > Save Current Level As* : `TRL01/Maps/L_Studio`.
2. Supprimer `Mur`, `Sol` et l'*HDRI Backdrop*. Garder `PPV_Global` et `ConceptCar`. La vue devient noire.
3. Glisser `SM_HalfDome` depuis `TRL01/Environment/HalfDome`, à l'origine, échelle 1, sans rotation : fond courbe parallèle à la voiture, côté ouvert devant son flanc gauche (−Y). Matériau : `MI_HalfDomeFloor_White`. Garder libre un cercle de 3 m autour de la voiture : elle tournera sur elle-même au chapitre 6.
4. *Exposure Compensation* de `PPV_Global` à 0 : elle arrive à −4, celle du plateau en plein jour ; le studio repasse autour de 0.

**Rattrapage, si le cyclo manque :** le texte donne la recette du chapitre 1.
- Ouvrir `TRL01_PhotoStudio`, puis *Migrate* de `SM_HalfDome` et `MI_HalfDomeFloor_Dark` vers le `Content` de `TRL01_Imagerie`.
- Rouvrir `TRL01_Imagerie`, puis ranger le dossier `HalfDome` dans `TRL01/Environment/`.
- Ranger aussi les deux textures de `Studios/Models/Textures/Metal`, utilisées par `MI_HalfDomeFloor_White`, dans `TRL01/Environment/HalfDome/` (*Move Here*), en gardant leurs noms d'Epic, comme au chapitre 1.
- *Update Redirector References* sur `Studios`, puis supprimer ce dossier, désormais vide.

L'apprenant le fait pendant une pause, ou le formateur depuis son poste. Le cyclo n'est dans aucun paquet : c'est du contenu d'Epic.

**Vous montrez · démo A (7 min) : une lumière**
1. Une *Rect Light* au-dessus de la voiture, en *Lumens*. *Pilot* : on vise le capot.
2. *Source Width* et *Source Height* à 50 cm, puis à 500 cm : l'ombre sous la voiture s'adoucit, le reflet sur le capot passe d'un point à une grande plage de lumière.
3. *Use Temperature* et *Temperature*. Les volets, *Barn Door Angle* à 88°, puis à 30°.

**Ils font · guidé 1 (13 min) : la grande source**
1. `RL_Plafond` : *Rect Light*, 100 000 lm, *Source Width* 500 cm, *Source Height* 250 cm, 5 600 K, *Attenuation Radius* 2 000 cm.
2. Au-dessus du centre de la voiture, à 450 cm du sol, tournée vers le bas (*Rotation* Y −90°, puis Z −90°) : sa longueur suit alors celle de la voiture, dont l'avant regarde +X.
3. Essayer deux tailles et deux hauteurs depuis un signet de trois-quarts avant (`Ctrl + 1`), puis garder le reflet le plus flatteur sur le capot et le toit.

**Vous montrez · démo B (7 min) : les bandes**
1. `RL_Bande_Gauche` : 600 × 60 cm, à 400 cm du flanc gauche, à 220 cm du sol, inclinée de 30°. La longue ligne de reflet apparaît sur la portière.
2. Sa hauteur qui monte et descend : la ligne glisse le long du flanc. On la cale sur la ligne de caisse.
3. On ferme l'œil de `RL_Plafond`, puis de la bande. Le dossier `Eclairage_Studio`.

**Ils font · guidé 2 (17 min) : le studio complet**
1. `RL_Bande_Gauche` : 600 × 60 cm, 40 000 lm, 6 500 K, *Barn Door Angle* 45°, en (0 ; −400 ; 220) cm, à 4 m du flanc gauche, *Rotation* (0 ; −30 ; 90) : tournée vers la voiture et inclinée de 30°.
2. La monter ou la descendre jusqu'à une ligne de reflet nette le long de la ligne de caisse, depuis le signet 1.
3. `RL_Bande_Droite` : la même, en (0 ; 400 ; 220) cm, *Rotation* (0 ; −30 ; −90), pour le flanc droit.
4. Ranger les trois lumières dans `Eclairage_Studio`. Les allumer une à une avec l'œil, puis toutes.

**Seuls (5 min) :** équilibrer les intensités ; poser le signet 1 du studio sur la vue héros, vers (550 ; −600 ; 120) cm (**à recaler**). Son intention de composition : la voiture de trois-quarts avant gauche, sur un tiers du cadre, avec de l'espace devant elle ; la caméra basse, vers 120 cm ; la courbe du fond comme ligne directrice, les halos IES en arrière-plan. Enregistrer.

**Points de contrôle (3 min)**
- Un grand reflet doux couvre le capot et le toit. Une ligne de lumière nette court le long du flanc gauche.
- L'Outliner montre `Eclairage_Studio` avec ses trois lumières.
- Interrogez deux apprenants : « Que fait `RL_Bande_Gauche` que `RL_Plafond` ne fait pas ? » **En solo :** la même question, réponse en fermant l'œil de la bande.

**Points d'observation**
- Une lumière qui n'éclaire rien : elle vise ailleurs, ou son *Attenuation Radius* est trop court.
- Tout est blanc ou tout est noir : une intensité dix fois trop forte ou trop faible, ou un passage de *Candelas* à *Lumens* qui a converti la valeur. Partir des valeurs du corrigé.
- *Use Temperature* décochée : *Temperature* reste grisée.
- Pas de ligne de reflet : la bande est trop haute, trop basse ou tournée vers l'arrière.
- La bande en travers de la voiture : *Source Width* et *Source Height* sont inversées, ou la rotation en Z manque.
- Une lumière ou un accessoire à moins de 3 m de la voiture : l'éloigner. Au chapitre 6, la voiture le traverserait en tournant.
- Un studio grisâtre, sans contraste : une *Sky Light* est restée. Le plateau n'en a pas d'autre que celle de l'*HDRI Backdrop*, qui doit être supprimé.

**Quiz prévus (3)**
1. « Pour adoucir l'ombre et le reflet d'une *Rect Light*, que modifiez-vous ? » Réponse : sa taille, ou la rapprocher. Pas son intensité.
2. « Quel est le rôle d'une bande latérale dans un studio automobile ? » Réponse : tracer une longue ligne de reflet sur le flanc. Leurres : déboucher les ombres sous la voiture ; éclairer le fond ; détacher la silhouette.
3. « Votre *Rect Light* est bien orientée, mais la voiture reste sombre. Que vérifiez-vous ? » Réponses (choix multiple) : *Attenuation Radius* ; *Intensity* et ses unités. Leurre : *Barn Door Length*.

### Section 5 · Les profils IES : des halos sur le fond courbe (`ch4_sec5_title`) · 4:30 (40 min)

**Prérequis déjà vus :** les réglages d'une lumière (section 4) ; l'import par glisser-déposer (ch. 2) ; *Show Engine Content* (ch. 1).
**Nouveau :** le profil IES ; la *Texture Light Profile* ; le *Spot Light* ; *IES Texture*, *Use IES Intensity* et *IES Intensity Scale* ; la composition d'un fond par des halos.

**Notions**
- **C'est le cœur de l'exercice du cyclo** (décision 26) : un spot IES dessine son motif sur le fond courbe, et l'on voit tout de suite ce que change un profil.
- **Un profil IES** est un petit fichier texte, au format normalisé IES LM-63, publié par les fabricants de luminaires. Il décrit la répartition réelle de la lumière d'un projecteur : son cône, ses halos, ses découpes.
- **Dans Unreal Engine,** un fichier `.ies` importé devient une *Texture Light Profile*. Rangement : `TRL01/Lighting/IES/`.
- **Six profils sont livrés avec le moteur,** dans `/Engine/EngineLightProfiles/` (*Show Engine Content*) : `180Degree_IES`, `90Degree_IES`, `Complex_IES`, `Narrow1000_IES`, `NarrowComplex_IES` et `Narrow10000`.
- **Sur la lumière**, rubrique *Light Profiles* :
  - *IES Texture* : le profil ;
  - *Use IES Intensity* : cochée, l'intensité vient du fichier ; décochée, le profil ne donne que la forme, et *Intensity* règle la force, en candelas ;
  - *IES Intensity Scale* : elle ajuste l'intensité du fichier.

  **Le choix du chapitre :** *Use IES Intensity* décochée, *Intensity* en candelas, comme les autres lumières du studio.
- **Composer un fond.** Deux, puis quatre halos sur le fond courbe, de part et d'autre de la voiture vue du signet 1 : un rythme, une profondeur, la voiture qui se détache. C'est l'ambiance d'un salon automobile. Les halos restent sur le fond : ils ne touchent ni la voiture ni ses reflets. Les spots restent loin du rayon libre de 3 m.
- **Ailleurs,** les mêmes profils font la liseuse d'une cabine d'avion ou le plafonnier d'une voiture de train. Sur la Yaris, ils feront les faisceaux des phares (section 7, défi).
- **La source des fichiers :** `TRL01_ch4_ies.zip`, une sélection des profils de Pixar RenderMan, placés dans le domaine public (CC PDM 1.0).

**Vous montrez (8 min)**
1. Le glisser-déposer de deux fichiers `.ies` dans `TRL01/Lighting/IES/`.
2. Un *Spot Light* à 300 cm de haut, à 150 cm du fond, tourné vers le bas du fond.
3. *IES Texture*, avec et sans profil : un cône parfait, puis un halo dessiné. *Use IES Intensity* cochée, puis décochée, avec *Intensity* en candelas.
4. Les profils du moteur ; deux halos côte à côte, puis quatre : le fond prend du rythme.

**Ils font (20 min)**
1. Télécharger `TRL01_ch4_ies.zip` dans `C:\TRL01\Exercices\ch4\`, le décompresser, puis importer les profils dans `TRL01/Lighting/IES/`.
2. `SL_Fond_G` et `SL_Fond_D`, vers (±400 ; 800 ; 300) cm, à environ 150 cm du fond, du côté du flanc droit : deux halos de part et d'autre de la voiture vue du signet 1. *Use IES Intensity* décochée, *Intensity* vers 10 000 cd.
3. Essayer trois profils. Garder celui qui met le mieux en valeur la silhouette. Ranger les spots dans `Eclairage_Studio`.

**Seuls (8 min) :** composer le fond : deux spots de plus (`SL_Fond_G2`, `SL_Fond_D2`), plus loin de l'axe, pour un rythme de quatre halos ; équilibrer les halos face aux *Rect Lights*. Enregistrer.

**Points de contrôle (4 min) :** depuis le signet 1, au moins deux halos IES sont visibles sur le fond, et la ConceptCar reste l'élément le plus lumineux de l'image. Interrogez un apprenant : « Que change le profil, que ne change pas l'intensité ? ». **En solo :** l'apprenant montre ses halos avec et sans profil.

**Points d'observation**
- Le profil ne change rien : la lumière est trop loin du fond, ou son cône (*Outer Cone Angle*) coupe le motif.
- *Use IES Intensity* cochée et un halo invisible : l'intensité du fichier est faible face aux *Rect Lights*. Décocher la case et régler *Intensity*.
- Les profils du moteur n'apparaissent pas : *Show Engine Content* n'est pas coché.
- Un halo qui éclaire la voiture : le spot est trop près d'elle. Le rapprocher du fond.

**Quiz prévus (3)**
1. « Qu'apporte un profil IES à un *Spot Light* ? » Réponse : la répartition réelle de la lumière d'un luminaire mesuré, au lieu d'un cône parfait.
2. « *Use IES Intensity* est cochée. Vous changez *Intensity* : rien ne bouge. Pourquoi ? » Réponse : l'intensité vient du fichier ; on l'ajuste avec *IES Intensity Scale*, ou l'on décoche la case.
3. « Pourquoi viser le fond courbe plutôt que la voiture avec les spots IES ? » Réponse : les halos donnent de la profondeur au fond et détachent la voiture, sans brouiller les reflets de la carrosserie, réglés par les *Rect Lights*. Leurres : un spot IES ne peut pas éclairer une voiture ; le fond est obligatoire pour un profil IES.

**Défi :** un profil IES sur une *Rect Light* ; des halos colorés (*Light Color*), pour une ambiance de salon.

### 5:10 · Pause (15 min)

### Section 6 · Un émissif de studio, puis l'atelier « votre studio » (`ch4_sec6_title`) · 5:25 (45 min)

**Prérequis déjà vus :**
- `M_Master`, ses groupes de paramètres et ses instances ; le nœud de sortie, dont l'entrée *Emissive Color* est restée vide ; les raccourcis `S` + clic et `V` + clic (ch. 3) ;
- *Place Actors > Shapes* (ch. 1) ;
- le studio (sections 4 et 5).

**Nouveau :**
- l'émission d'un matériau et son intensité, en cd/m². Le groupe « 7 Emission » s'ajoute à `M_Master` avec les gestes du chapitre 3 : ce n'est pas une notion nouvelle ;
- l'émission face à Lumen ; *Emissive Light Source*.

L'atelier n'apporte aucune notion nouvelle.

**Notions**
- **Un matériau émissif** produit sa propre lumière : il reste lumineux dans le noir. On le règle par l'entrée *Emissive Color* du nœud de sortie classique (Substrate en conversion masquée, décision 5). Sa valeur est une couleur multipliée par une intensité. Le halo qui l'entoure est le bloom, réglé au chapitre 5.
- **L'unité :** l'émission s'exprime en cd/m², la luminance d'un écran (documentation *Using Physical Lighting Units*, 5.8). Repères : un écran de voiture fait de 500 à 1 000 cd/m² ; une diode de feu de jour, des dizaines de milliers. En studio, à la compensation 0, une surface de 3 000 cd/m² paraît nettement lumineuse.
- **L'émission s'ajoute à `M_Master`** (décision 23). On le rouvre, et l'on y ajoute un groupe « 7 Emission », après les six groupes du chapitre 3 :
  - `Couleur_Emission` : un vecteur, **blanc** par défaut ;
  - `Intensite_Emission` : un scalaire, 0 par défaut ;
  - leur produit (*Multiply*) va dans *Emissive Color*.

  Avec une intensité nulle par défaut, aucune instance existante ne change. Le texte le dit en une phrase : on modifie le parent, et toutes les instances en héritent. Pas de second master émissif.
- **L'émissif de studio (par délégation) :** un bandeau lumineux en forme simple, `Bandeau_Lumineux`, un *Cube* de *Place Actors* aplati en barre de 600 × 10 × 5 cm, posé au sol au pied du fond courbe, derrière la voiture vue du signet 1, vers (0 ; 700 ; 2,5) cm, sa longueur parallèle à la voiture (*Scale* 6 × 0,1 × 0,05 ; **à recaler** sur la courbe réelle du cyclo). Il porte `MI_Emissif_Bandeau`, enfant de `M_Master` : `Teinte` noire, `Rugosite` 0,3, `Couleur_Emission` blanc froid, `Intensite_Emission` 3 000. Il dessine une ligne de lumière sur le sol et un reflet fin dans le bas de caisse. C'est le néon d'un salon automobile.
- **L'émission et Lumen.** Lumen compte une surface émissive dans la lumière renvoyée : le bandeau éclaire un peu le sol autour de lui. Mais ce n'est pas une vraie lumière : pas d'ombre nette, et du bruit avec une petite source très intense. La règle : **l'émission pour l'aspect, une vraie lumière pour éclairer.** Option : *Emissive Light Source* (rubrique *Lighting* de l'acteur, avancée).
- **L'atelier « votre studio » (25 minutes en autonomie) :** finir le studio, l'équilibrer, poser les signets. Voir « L'atelier final ».

**Vous montrez (6 min)**
1. `M_Master`, ouvert : `V` + clic pour `Couleur_Emission`, `S` + clic pour `Intensite_Emission`, *Group* `7 Emission`, puis *Multiply* vers *Emissive Color*. *Apply*, *Save* : les instances de la ConceptCar n'ont pas bougé.
2. `MI_Emissif_Bandeau` : clic droit sur `M_Master`, *Create Material Instance*. `Teinte` noire, *Intensite_Emission* 3 000.
3. `Bandeau_Lumineux` posé au pied du fond, l'instance glissée dessus. Les *Rect Lights* éteintes, puis rallumées.

**Ils font (12 min)**
1. Ajouter le groupe « 7 Emission » à `M_Master`, puis enregistrer.
2. Créer `MI_Emissif_Bandeau` et le ranger dans `TRL01/Materials/Instances/`.
3. Poser `Bandeau_Lumineux`, lui donner l'instance, le ranger dans `Eclairage_Studio`.
4. Régler l'intensité jusqu'à une ligne nette, sans écraser les halos IES.

**Atelier autonome (25 min) :** « votre studio ». Les consignes et les paliers sont dans « L'atelier final ».

**Point de contrôle (2 min) :** le bandeau brille au pied du fond ; le studio a sa grande source, ses deux bandes, au moins deux halos IES, et ses signets 1 et 2.

**Points d'observation**
- Une instance qui ne propose pas le groupe « 7 Emission » : elle n'a pas `M_Master` pour parent, ou `M_Master` n'a pas été enregistré.
- Un bandeau qui ne brille pas : *Intensite_Emission* est à 0.
- Du bruit ou du scintillement autour du bandeau : une intensité trop forte. La baisser.
- Le bandeau à moins de 3 m de la voiture : l'éloigner.

**Quiz prévus (2)**
1. « Pourquoi ajouter un groupe « 7 Emission » à `M_Master` plutôt que créer un nouveau matériau émissif ? » Réponse : un seul graphe à maintenir ; toutes les instances en héritent ; avec une intensité nulle par défaut, aucune ne change d'aspect.
2. « Le bandeau émissif brille, mais il n'éclaire presque pas la voiture. Pourquoi ? » Réponse : l'émission donne l'aspect d'une source, mais éclaire peu et sans ombre nette ; pour éclairer, on pose une vraie lumière.

### Section 7 · Mise en situation : les émissifs de la Yaris, puis la trace (`ch4_sec7_title`) · 6:10 (50 min)

**Prérequis déjà vus :**
- `L_Yaris` et la hiérarchie de la Yaris (ch. 2, mise en situation) ;
- `MI_Neutre_Provisoire` sur ses trois emplacements émissifs (ch. 3, mise en situation) ;
- le groupe « 7 Emission » de `M_Master` (section 6) ;
- les profils IES (section 5), pour le défi ;
- la vue de jeu (ch. 1), pour la trace.

**Nouveau :** aucune notion. En défi : attacher une lumière à une pièce.

#### 6:10 · Les émissifs de la Yaris (30 min)

**Notions**
- **Une mise en situation, annoncée comme telle :** 30 minutes de travail de production sur des données réelles. Les notions viennent de la section 6. Un apprenant qui saute cette partie suit le reste de la semaine sans manque (règle 11).
- **Les pièces qui s'allument** (décision 14). Elles portent depuis le chapitre 3 `MI_Neutre_Provisoire`, une instance grise de `M_Master` :

  | Élément | Acteur et emplacement | Instance du jour 4 | Couleur | Intensité de départ |
  |---|---|---|---|---|
  | Les feux de jour | `Phares`, emplacement `Emissif_Feux_Jour` | `MI_Emissif_Feux_Jour` | Blanc froid | 10 000 cd/m² |
  | Les feux arrière | `Feux_Arriere`, emplacement `Emissif_Feux_Arriere` | `MI_Emissif_Feux_Arriere` | Rouge | 2 000 cd/m² |
  | L'écran | `Interieur`, emplacement `Emissif_Ecran` | `MI_Emissif_Ecran` | Blanc bleuté | 500 cd/m² |

- **Les trois instances** sont des enfants de `M_Master`, rangés dans `TRL01/Materials/Instances/` : ce ne sont pas des données du constructeur. `Teinte` noire, `Rugosite` vers 0,3, puis le groupe « 7 Emission ». L'écran reçoit une couleur unie, sans texture (décision 23).
- **Le décor :** `L_Yaris` est le plateau, avec la Yaris à la place de la ConceptCar. On n'y change rien d'autre : le chapitre 5 y copiera ses caméras, et le chapitre 6 y montera `LS_Yaris_Presentation`.
- **Le défi ★, les faisceaux des phares (validé en défi, décision 24),** dans une copie `L_Yaris_Soir`, née de `L_Yaris` par *Save Current Level As*, pour laisser `L_Yaris` intact :
  - l'heure bleue : l'*Intensity* de l'*HDRI Backdrop* fortement baissée, et la compensation vers +3 ;
  - `SL_Phare_G` et `SL_Phare_D`, deux *Spot Lights* avec le profil `phare_etroit`, *Use IES Intensity* décochée, environ 20 000 cd, un cône de 30°, attachés d'abord à `Phares`, puis placés par leur *Location* relative, dans le repère de la voiture, vers (190 ; ±60 ; 70) cm, *Rotation* Y −3° vers le sol. La Yaris prend la place et le sens de la ConceptCar, sans rotation : le repère relatif reste le plus simple, puisque le spot suit la voiture (pivot de `Phares` à la racine, à vérifier) ;
  - **attacher une lumière :** dans l'Outliner, glisser chaque spot sur l'acteur `Phares`. Il suit alors la voiture : la tournette du chapitre 6, et la voiture qui roule en défi ;
  - les faisceaux dessinent leur tache sur le sol du plateau et le bas du mur courbe.

  **Pourquoi pas au bord du parc :** la Yaris ne doit entrer que dans `TRL01/Yaris/` et les niveaux `L_Yaris…` (découpage, arborescence) ; le plateau sombre suffit à lire les faisceaux.

**Vous montrez (5 min)**
1. L'annonce : « 30 minutes de mise en situation sur des données de production ».
2. `L_Yaris` ouvert. L'acteur `Phares`, rubrique *Materials* : l'emplacement `Emissif_Feux_Jour` reçoit `MI_Emissif_Feux_Jour`. Les feux de jour s'allument.

**Ils font (15 min)**
1. Ouvrir `L_Yaris`.
2. Créer `MI_Emissif_Feux_Jour`, `MI_Emissif_Feux_Arriere` et `MI_Emissif_Ecran`, avec les couleurs et les intensités du tableau.
3. Les affecter aux trois emplacements, à la place de `MI_Neutre_Provisoire`.
4. Enregistrer `L_Yaris`.

**Seuls ou défi (8 min) :** caler les intensités, puis, pour ceux qui avancent vite, le défi ★ des phares dans `L_Yaris_Soir`.

**Point de contrôle (2 min) :** dans `L_Yaris`, les feux de jour, les feux arrière et l'écran brillent derrière leurs glaces.

**Points d'observation**
- `L_Yaris` absent : le travail des chapitres 2 et 3 manque. Le paquet `TRL01_ch4_secours_yaris.7z` le rétablit, après le paquet principal. Sinon, l'apprenant saute la mise en situation, sans manque pour la suite.
- Un émissif qui ne brille pas : l'instance est sur le mauvais emplacement, ou son intensité est à 0.
- Un spot qui reste en place quand la voiture tourne : il n'est pas attaché.
- `L_Yaris` modifié pour le défi : refaire le défi dans la copie `L_Yaris_Soir`, et rendre `L_Yaris` à l'éclairage du plateau.

**Quiz prévu (1)**
- « À l'heure bleue, les feux de jour de la Yaris brillent, mais le sol devant elle reste sombre. Que faites-vous ? » Réponse : un *Spot Light* dans chaque phare, avec un profil IES, attaché à l'acteur `Phares`.

#### 6:40 · La trace, le tour des écrans, la clôture (20 min)

**Déroulé**
1. **La trace (5 min au plus, décision 19).** Pour `L_Studio`, puis pour `L_Exterieur` :
   - rappeler le signet 1 ;
   - passer en vue de jeu (`G`) ;
   - dans le menu de la caméra de la vue (*Perspective*), *High Resolution Screenshot...*, puis *Capture* avec les réglages par défaut ;
   - *Open Screenshot Folder* : l'image est dans `Saved/Screenshots/WindowsEditor/` du projet ;
   - avant la capture, vérifier dans `PPV_Global` que les qualités de Lumen ont leurs valeurs d'origine : « `PPV_Global` : qualité rendue ».

   Rien de plus : le multiplicateur, la taille et le masque restent au chapitre 6, qui y renverra.
2. **Le tour des écrans (10 min).** Chacun ouvre ses deux images, ou affiche ses deux vues en vue de jeu, qualité 2. Une phrase par apprenant : un choix de lumière. **En solo :** l'apprenant présente ses deux images au formateur et justifie un choix ; le formateur ouvre le corrigé à côté pour comparer.
3. **La clôture (5 min).** *File > Save All*. Les paquets de secours du chapitre 5 et ce qu'ils contiennent. Demain matin : les caméras se posent sur le plateau, et `CAM_Situation` sur le signet 1 de `L_Exterieur` ; l'exposition physique part de la compensation de chaque `PPV_Global`.

**Points d'observation**
- Une image avec les icônes des lumières : la vue de jeu n'était pas active. `G`, puis refaire la capture.
- Une vue qui rame : baisser la qualité de `PPV_Global` pour travailler, puis rendre ses valeurs d'origine avant la trace et avant de fermer.

**Point de contrôle :** à 6:45, chaque apprenant a deux images dans `Saved/Screenshots/WindowsEditor/` : la vue héros du studio et la vue de situation. Dans chaque niveau, `PPV_Global` : qualité rendue.

**Quiz prévu (1, récapitulatif)**
- « Avant de fermer, que vérifiez-vous pour que le chapitre 5 parte de vos niveaux ? » Réponses (choix multiple) : les niveaux sont enregistrés (*Save All*) ; chacun a son `PPV_Global` avec une exposition fixe ; les signets des vues voulues sont posés. Leurre : une caméra cinéma par vue.

## L'atelier final

L'atelier principal est « votre studio », dans le cyclo, à la fin de la section 6 (25 minutes). La journée se termine par la trace des deux niveaux, le studio et l'extérieur.

### Situation

« Revue de design demain. La ConceptCar sera présentée en studio, pour le catalogue, et en ville, au bord d'un parc, pour la communication. Finissez votre studio : une lumière qui dessine la carrosserie, un fond qui vit. Gardez une image de chaque scène. Demain matin, vous y placerez les caméras. »

Le cadre se transpose à chaque secteur :
- un siège ferroviaire, en studio puis sur un quai de gare ;
- un drone ou un siège d'avion, en studio puis sur le tarmac ;
- un objet de design produit, une enceinte ou une lampe, en studio puis dans un intérieur.

### Point de départ

Chacun continue dans ses niveaux du jour : `L_Studio` pour l'atelier, `L_Exterieur` pour la trace. Un apprenant perdu en cours de journée repart du niveau corrigé de la section concernée, dans le paquet de fin de chapitre, et l'enregistre sous le nom de son niveau de travail.

### Livrables

| Niveau | Contenu attendu | Signets | Image |
|---|---|---|---|
| `L_Studio` | Le cyclo à l'échelle 1 ; `PPV_Global` à 0 ; `Eclairage_Studio` : `RL_Plafond`, les deux bandes, au moins deux halos IES, `Bandeau_Lumineux` ; rien à moins de 3 m de la voiture | 1 : la vue héros, de trois-quarts avant ; 2 : un détail, la face avant | Depuis le signet 1 |
| `L_Exterieur` | *Sun and Sky* réglé ; `PPV_Global` à −3 ; chaussée, trottoir, bordure, pelouse ; le mobilier dans `Decor` ; les arbres par PCG | 1 : la vue de situation, côté chaussée, à 160 cm (future `CAM_Situation`) ; 2 : le contre-jour (défi `CAM_Situation_Soleil` du chapitre 5) | Depuis le signet 1 |
| `L_Plateau` | Tel que livré : son HDRI de jour, sa rotation, son intensité et sa compensation d'origine (vers −4) | Le signet 1 de l'ouverture | Aucune |
| `L_Yaris` (mise en situation) | Les trois instances émissives sur leurs emplacements ; l'éclairage du plateau inchangé | — | Aucune |

Aucun export d'image : l'export appartient au chapitre 6. Les deux images de la trace sont de simples captures de la vue, avec les réglages par défaut (décision 19).

### Paliers

Les paliers ne réinvestissent que des notions du chapitre. Ils servent aussi d'exercices complémentaires, en séance ou après la formation.
- **Socle :** `L_Studio` et `L_Exterieur` conformes au tableau, enregistrés, avec leurs signets et leurs deux images.
- **★ :**
  - le contre-jour `RL_Contre`, une bande verticale derrière la voiture, à plus de 3 m de son pivot ;
  - un fond à quatre halos, avec deux profils différents ;
  - en mise en situation, les faisceaux des phares de la Yaris dans `L_Yaris_Soir` (section 7).
- **★★ :**
  - le studio sombre, `L_Studio_Sombre` : le fond en `MI_HalfDomeFloor_Dark`, la lumière des seules bandes, d'un contre-jour, des halos et du bandeau ;
  - un second volume PCG au parc, avec d'autres maillages, pour une haie ou un massif en arrière-plan.

### Le contrôle des scènes (pour le formateur)

Il guide vos retours pendant le tour des postes et le tour des écrans. Ce n'est pas une grille d'autoévaluation : il reste hors de l'application.

| Point regardé | Ce que l'on attend |
|---|---|
| Exposition et qualité | Un seul `PPV_Global` par niveau, en *Manual* ; ni blanc brûlé sur la peinture, ni ombres bouchées ; les qualités de Lumen rendues à leurs valeurs d'origine |
| Lecture de la carrosserie | Un grand reflet doux sur le capot et le toit ; une ligne de reflet nette le long de la ligne de caisse ; la silhouette se détache du fond |
| Le fond du studio | Des halos IES lisibles, rythmés, qui ne touchent pas la voiture ; le bandeau sans bruit |
| Matériaux | Peinture, alu brossé, pneus et vitrages fumés se reconnaissent ; les reflets sont justes |
| Décor | Il situe la voiture sans la cacher ; les échelles sont crédibles (dalles, bordure, arbres) ; le soleil bas fait courir la lumière sur le flanc |
| Rangement | Lumières nommées et rangées ; assets à leur place (`TRL01/…`, `Fab/`) ; en studio, rien à moins de 3 m de la voiture ; `L_Plateau` rendu tel que livré |

## Les deux fils au début et à la fin du chapitre

| Moment | Le fil principal | La mise en situation |
|---|---|---|
| Début du jour 4 | `L_Plateau` tel que livré, la ConceptCar habillée par les instances de `M_Master` (chapitre 3), affectées sur l'acteur. `TRL01_ch4_secours.zip` reproduit cet état | `L_Yaris` : la Yaris habillée, ses trois emplacements émissifs en `MI_Neutre_Provisoire`. `TRL01_ch4_secours_yaris.7z` reproduit cet état |
| Après la section 3 | `L_Exterieur` : la ConceptCar garée au bord du parc, *Sun and Sky*, décor Megascans, PCG | Inchangé |
| Après la section 6 | `L_Studio` : le cyclo, ses *Rect Lights*, ses halos IES, son bandeau émissif. `M_Master` a son groupe « 7 Emission » | Inchangé |
| Fin du jour 4 | `L_Studio` et `L_Exterieur` enregistrés, avec leurs signets, un `PPV_Global` chacun, et deux images. `L_Plateau` inchangé | `L_Yaris` : les trois émissifs allumés. En défi, `L_Yaris_Soir` et ses phares |

**La ConceptCar de référence :** `SM_AutomotiveTP_Car` du modèle d'UE 5.8, environ 439 × 205 × 148 cm (balise *ApproxSize* du maillage), environ 125 000 triangles, sans Nanite. Cinq emplacements : `CarPaint`, `Plastic_Black_FullGloss` (les vitrages, en `MI_Verre_Fume`, opaque : la voiture semble vide, à vérifier), `Plastic_Black_Matte`, `Metal`, `TireRubber`. Dans `L_Plateau` (« Le plateau remasterisé ») : à l'origine, **sans rotation**, son avant vers +X, son flanc gauche vers −Y, comme la Yaris ; son coin passe à 2,53 m de l'axe de la tournette. Le décal de signature du chapitre 3 est sur son flanc gauche. Point de visée commun : `T` = (0 ; 0 ; 74) cm (**à recaler**).

**Les positions de ce plan** sont données dans le repère du monde (décision 24) : −Y du côté du flanc gauche, +Y du côté du flanc droit, +X vers l'avant. On les décrit aussi par rapport à la voiture.

**La Yaris de référence** (décision 14), pour la mise en situation : 394,2 × 174,5 × 148,3 cm ; la racine `TRL01_Yaris` à la place de la ConceptCar ; les acteurs `Phares`, `Feux_Arriere`, `Interieur` et leurs emplacements émissifs. Positions estimées des phares, vers (190 ; ±60 ; 70) cm par rapport à `TRL01_Yaris`, à vérifier sur le modèle préparé.

## Les fichiers d'exercice

### Le tableau récapitulatif

On fournit des fichiers à importer. Les niveaux corrigés sont dans les paquets de fin de chapitre, qui servent de secours au chapitre 5.

| Exercice | Moment du minutage | Fichier de travail | Où se trouve le corrigé |
|---|---|---|---|
| Ouverture | 0:00 à 0:15 | `L_Plateau` ; secours : `TRL01_ch4_secours.zip`, puis `TRL01_ch4_secours_yaris.7z` | Pas de corrigé : le plateau est rendu tel que livré |
| Section 1 · Le plateau | 0:15 à 1:15 | `L_Plateau` ; `L_Plateau_HDRI`, sa copie d'essai ; les HDRI du plugin | Pas de corrigé : `L_Plateau` reste tel que livré ; `L_Plateau_HDRI` est un niveau d'essai |
| Section 2 · Sun & Sky | 1:15 à 1:55 | `L_Exterieur` | `L_Exterieur_Corrige` : `SunSky_Corrige`, la compensation −3, les signets |
| Section 3 · Décor Fab | 2:10 à 2:55 | `L_Exterieur` ; Fab, ou `TRL01_ch4_decor_repli.zip` | `L_Exterieur_Corrige`, dossier `Decor`, monté **avec le repli CC0 seulement** : les assets Megascans ne peuvent pas entrer dans un zip |
| Section 3 · PCG | 2:55 à 3:30 | `L_Exterieur` | `L_Exterieur_Corrige` : `PCG_Parc_Corrige`, avec les arbres d'exemple du plugin PCG |
| Section 4 · Studio | 3:30 à 4:30 | `L_Studio` ; cyclo migré au chapitre 1 | `L_Studio_Corrige`, dossier `Eclairage_Studio_Corrige` |
| Section 5 · IES | 4:30 à 5:10 | `L_Studio` ; `TRL01_ch4_ies.zip` | `L_Studio_Corrige` : les quatre spots `SL_Fond_…_Corrige` |
| Section 6 · Émissif et atelier | 5:25 à 6:10 | `M_Master` ; `L_Studio` | `M_Master` et son groupe « 7 Emission » ; `MI_Emissif_Bandeau` ; `L_Studio_Corrige` : `Bandeau_Lumineux_Corrige` |
| Section 7 · Yaris | 6:10 à 6:40 | `L_Yaris` ; défi : `L_Yaris_Soir` | Les instances `MI_Emissif_Feux_Jour`, `_Feux_Arriere`, `_Ecran` (paquet public) ; `L_Yaris` dans l'état du corrigé et `L_Yaris_Soir_Corrige` (paquet protégé) |
| Trace | 6:40 à 6:45 | `L_Studio`, `L_Exterieur` | Les deux images du corrigé |

**Les paquets de fin de chapitre,** qui portent le nom du chapitre qu'ils dépannent (découpage, « Les fichiers d'exercice ») :
- **`TRL01_ch5_secours.zip`, public :** le dossier `TRL01/` à la fin du jour 4, sans `TRL01/Yaris/` ni les niveaux `L_Yaris…` ;
- **`TRL01_ch5_secours_yaris.7z`, protégé :** `TRL01/Yaris/` et les niveaux `L_Yaris…` à la fin du jour 4. Il se copie **après** le paquet public, dont il utilise les matériaux.

Aucun des deux ne contient :
- ni la ConceptCar ni le fond cyclo, contenu d'Epic copié ou migré depuis `TRL01_PhotoStudio` ;
- ni les assets Fab, liés au compte de chacun ;
- ni les arbres d'exemple du plugin PCG, que le corrigé référence dans le moteur.

**Point de reprise :** un apprenant perdu ouvre le niveau corrigé de la section, l'enregistre sous le nom de son niveau de travail, puis reprend.

**Les fichiers retirés en v3 :** `L_Exterieur_HDRI` et `L_Exterieur_Soir` n'existent plus (le plateau enseigne l'*HDRI Backdrop* ; la ConceptCar n'a pas de phares). `TRL01_ch4_secours.7z` devient la paire `TRL01_ch4_secours.zip` et `TRL01_ch4_secours_yaris.7z`.

### Règles communes

- **Version :** UE 5.8, projet de base `TRL01_Imagerie` (décision 3), Substrate actif, Lumen et ray tracing matériel actifs.
- **Niveaux :** `L_Studio` et `L_Exterieur` naissent de `L_Plateau` par *Save Current Level As*. Un seul *Post Process Volume* par niveau, `PPV_Global`, celui du plateau. `L_Yaris_Soir` naît de `L_Yaris`.
- **Le plateau dans les niveaux nés de lui :**
  - `L_Exterieur` : `Mur` et *HDRI Backdrop* supprimés à la section 2 ; `Sol` supprimé à la section 3, quand la chaussée le remplace ;
  - `L_Studio` : `Mur`, `Sol` et *HDRI Backdrop* supprimés ; aucune *Sky Light*.
- **Unités :** les positions en centimètres, dans le repère du monde, la voiture à l'origine, sans rotation (avant vers +X, flanc gauche vers −Y) ; les intensités en lumens (*Rect Lights*), en candelas (*Spot Lights* avec IES), en lux (soleil) ou en cd/m² (*HDRI Backdrop*, émission). Ce sont des valeurs de départ, à caler au montage.
- **Rotations :** dans l'ordre des *Details*, (X ; Y ; Z). Une *Rect Light* émet selon son axe X ; *Source Width* suit son axe Y.
- **Noms :** préfixes du découpage (`L_`, `MI_`, `PCG_`). Le contenu d'Epic garde ses noms. Les acteurs du corrigé portent le suffixe `_Corrige`, sauf `PPV_Global`.
- **Licences :** chaque archive livrée a sa licence dans un `LISEZ-MOI.txt`.
- **Hébergement :** `TRL01_ch4_ies.zip`, `TRL01_ch4_decor_repli.zip` et les paquets `…_secours.zip` dans la release publique `exercices` ; les paquets `…_secours_yaris.7z` sur le dossier Google Drive de la formation, chiffrés, avec le mot de passe donné en séance (lien provisoire `https://drive.google.com/drive/folders/TRL01_YARIS_A_DEFINIR`).
- **Production :** par scripts rejouables. Les niveaux corrigés se montent dans l'éditeur, avec ou sans le MCP Unreal Engine, selon le choix du formateur.

### `TRL01_ch4_secours.zip` et `TRL01_ch4_secours_yaris.7z` · le point de départ (produits par le chapitre 3)

**Moment :** ouverture, pour un apprenant sans travail du chapitre 3 exploitable.
**Contenu attendu :** l'état de fin du chapitre 3, un paquet par fil :
- **le zip, public :** `TRL01/` avec `L_Plateau` et la ConceptCar habillée, `M_Master` et ses instances, les textures et les décals ;
- **le 7z, protégé :** `TRL01/Yaris/` et `L_Yaris`, la Yaris habillée, ses emplacements émissifs en `MI_Neutre_Provisoire`.

**L'installation** (recette du texte) : éditeur fermé, extraire le zip et copier `TRL01/` dans `Content/` ; puis extraire le 7z avec 7-Zip (clic droit > *7-Zip* > *Extraire les fichiers...*, sous Windows 11 dans *Afficher d'autres options*, puis le mot de passe) et copier son `TRL01/` de la même façon. Le bloc `resource` du 7z porte la phrase : « Archive protégée : le formateur vous donne le mot de passe en séance. »

### `TRL01_ch4_ies.zip` · les profils IES

**Moment :** section 5 ; défi des phares de la Yaris.
**Contenu :** six profils `.ies` choisis dans la bibliothèque de Pixar RenderMan :
- deux halos d'ambiance pour le fond du studio ;
- un projecteur étroit pour les phares (`phare_etroit`) ;
- un projecteur large ;
- un lavage de mur ;
- un profil complexe.

Ils sont renommés `TRL01_ch4_ies_<usage>.ies`. Un `LISEZ-MOI.txt` donne le nom d'origine de chaque profil, la source et la mention de licence.
**Source et licence :** <https://renderman.pixar.com/ies-profiles>. 19 profils marqués *Public Domain* (CC PDM 1.0), page lue le 1er décembre 2026. À relire au moment du téléchargement.
**Alternative sans téléchargement :** les six profils livrés avec le moteur, `/Engine/EngineLightProfiles/`.
**Production :** téléchargement manuel par la session de production, avec l'accord du formateur. Taille estimée : moins de 100 ko. Public.

### `TRL01_ch4_decor_repli.zip` · le décor de repli, sous licence CC0

**Moment :** section 3, si un import Fab échoue ; le corrigé du décor.
**Contenu (à choisir au moment de la production) :**
- trois surfaces d'ambientCG en 2K : un asphalte, des dalles de trottoir, une pelouse. Couleur, normale DirectX (`nor_dx`), rugosité et occlusion, renommées selon la nomenclature ;
- des modèles de Poly Haven, en échelle réelle : un banc, une borne ou une poubelle s'il en existe, sinon des roches et des plantes basses. Une bordure s'il en existe ; à défaut, l'arête du trottoir en tient lieu ;
- un `LISEZ-MOI.txt` : la source, l'auteur et la licence CC0 de chaque fichier.

**Sources et licences :** ambientCG, CC0 1.0 (<https://docs.ambientcg.com/license/>) ; Poly Haven, CC0 (<https://polyhaven.com/license>). **Taille estimée :** 60 à 120 Mo. Public.

### Les paquets de fin de chapitre · `TRL01_ch5_secours.zip` et `TRL01_ch5_secours_yaris.7z`

**Moment :** démonstrations et corrigés du jour 4 ; secours du chapitre 5.

**`TRL01_ch5_secours.zip`, public,** le dossier `TRL01/` à la fin du jour 4, sans la Yaris :
- `L_Plateau` tel que livré ;
- `L_Studio` et `L_Exterieur` dans l'état du corrigé, et leurs copies `_Corrige` ;
- `M_Master` avec son groupe « 7 Emission » ; `MI_Emissif_Bandeau` ; les instances de la Yaris `MI_Emissif_Feux_Jour`, `MI_Emissif_Feux_Arriere`, `MI_Emissif_Ecran`, qui ne sont pas des données du constructeur ;
- les profils IES et le décor de repli CC0 ;
- `PCG_Parc` et `PCG_Massifs`.

**`TRL01_ch5_secours_yaris.7z`, protégé,** à copier après le zip :
- `TRL01/Yaris/` ;
- `L_Yaris`, dans l'état du corrigé : les trois émissifs allumés ;
- `L_Yaris_Soir_Corrige`, le défi des phares.

**Les valeurs de départ des corrigés** (à caler au montage, *Lit*, qualité 2 ; positions dans le repère du monde, la voiture à l'origine, sans rotation, avant vers +X, flanc gauche vers −Y) :

| Niveau | Acteur | Réglages | Position (cm) | Visée ou rotation |
|---|---|---|---|---|
| Plateau | `PPV_Global` | Réglé par la recette : *Unbound*, *Manual*, *Apply Physical Camera Exposure*, appareil d'usine, compensation vers −4 (EV100 effectif vers 14) ; exposition locale neutre, bloom léger, vignettage de 0,4 au plus ; qualité Lumen pour les images fixes (**à recaler**). Le chapitre 4 n'y touche pas | — | — |
| Plateau | *HDRI Backdrop* | `ostrich_road_4k` (à valider), *Intensity* d'un ciel de jour, plusieurs milliers de cd/m² (**à recaler**) | Celle du plateau | Tourné pour un soleil à environ +30° d'azimut, à 30 à 35° de hauteur (**à recaler**) |
| Extérieur | `PPV_Global` | *Exposure Compensation* −3 (soleil bas) | — | — |
| Extérieur | `SunSky_Corrige` | *Latitude* 48,85, *Longitude* 2,35, *Time Zone* 1, heure d'été, *Month* 9, *Day* 15, *Solar Time* 18,5 : soleil vers 15°, ombre de 5 à 6 m. *North Offset* calé pour éclairer le flanc gauche de trois-quarts avant depuis le signet 1 | (0 ; 0 ; 0) | — |
| Extérieur | *Exponential Height Fog* | *Fog Density* à caler, léger | — | — |
| Extérieur | Signet 1 | Vue de situation (future `CAM_Situation`) : la voiture sur le tiers gauche, de trois-quarts avant, la bordure en ligne de fuite vers le parc, les arbres en fond | Vers (500 ; −700 ; 160), à environ 8,6 m de la voiture, côté chaussée (**à recaler**) | `T` |
| Extérieur | Signet 2 | Contre-jour (`CAM_Situation_Soleil`, défi du chapitre 5) : caméra basse, le soleil dans le cadre au-dessus du toit, la silhouette découpée | Vers (−450 ; 450 ; 60), côté trottoir (**à recaler**) | `T`, le soleil dans le cadre |
| Extérieur | `Sol_Chaussee` | *Plane*, *Scale* 30 × 10, asphalte du repli | (0 ; −380 ; 0) | — |
| Extérieur | `Sol_Trottoir` | *Cube*, *Scale* 30 × 3 × 0,15, dalles du repli | (0 ; 270 ; 7,5) | — |
| Extérieur | `Sol_Pelouse` | *Plane*, *Scale* 30 × 15, pelouse du repli | (0 ; 1 170 ; 15) | — |
| Extérieur | Dossier `Decor` | Modèles CC0 du repli : banc, bornes, poubelle s'ils existent | Le banc vers (−300 ; 470 ; 15) | Hors de la silhouette depuis le signet 1 |
| Extérieur | `PCG_Parc_Corrige` | *Simple Forest*, maillages `PCG_Tree_01` à `_03`, arbres espacés de 8 à 10 m | Volume sur la pelouse | — |
| Studio | `SM_HalfDome` | `MI_HalfDomeFloor_White`, échelle 1 ; de −1 093 à +1 093 cm en X et de −700 à +1 093 cm en Y ; rien à moins de 3 m de la voiture | (0 ; 0 ; 0) | Sans rotation : côté ouvert vers −Y, fond courbe vers +Y (à vérifier) |
| Studio | `PPV_Global` | *Exposure Compensation* 0 | — | — |
| Studio | `RL_Plafond_Corrige` | *Rect Light*, 100 000 lm, *Source Width* 500, *Source Height* 250, 5 600 K, *Attenuation Radius* 2 000 | (0 ; 0 ; 450) | Rotation (0 ; −90 ; −90) |
| Studio | `RL_Bande_Gauche_Corrige` | 40 000 lm, 600 × 60 cm, 6 500 K, *Barn Door Angle* 45°, *Attenuation Radius* 2 000 | (0 ; −400 ; 220) | Rotation (0 ; −30 ; 90) |
| Studio | `RL_Bande_Droite_Corrige` | Les mêmes réglages | (0 ; 400 ; 220) | Rotation (0 ; −30 ; −90) |
| Studio | `SL_Fond_G_Corrige`, `SL_Fond_D_Corrige` | *Spot Light*, profil d'ambiance, *Use IES Intensity* décochée, 10 000 cd | Vers (±400 ; 800 ; 300), à environ 150 cm du fond | Le bas du fond |
| Studio | `SL_Fond_G2_Corrige`, `SL_Fond_D2_Corrige` | Le second profil d'ambiance, 8 000 cd | Vers (±800 ; 700 ; 300) | Le bas du fond |
| Studio | `Bandeau_Lumineux_Corrige` | *Cube*, *Scale* 6 × 0,1 × 0,05, `MI_Emissif_Bandeau` | Vers (0 ; 700 ; 2,5), au pied du fond courbe (**à recaler**) | — |
| Studio | Signets 1 et 2 | Vue héros : trois-quarts avant gauche, caméra basse, la voiture sur un tiers avec de l'espace devant elle, la courbe du fond en ligne directrice, les halos derrière. Détail : la face avant, serrée, une ligne de reflet en diagonale | Signet 1 vers (550 ; −600 ; 120), à environ 8 m ; signet 2 à environ 2 m de la face avant (**à recaler**) | `T` ; la face avant |
| Tous | `M_Master` | Groupe « 7 Emission » : `Couleur_Emission` blanc, `Intensite_Emission` 0, produit vers *Emissive Color* | — | — |
| Studio | `MI_Emissif_Bandeau` | Enfant de `M_Master`, `Teinte` noire, `Rugosite` 0,3, *Couleur_Emission* blanc froid, *Intensite_Emission* 3 000 | — | — |
| Yaris | `MI_Emissif_Feux_Jour` | Enfant de `M_Master`, `Teinte` noire, `Rugosite` 0,3, blanc froid (environ 6 500 K), 10 000 | Emplacement `Emissif_Feux_Jour` de `Phares` | — |
| Yaris | `MI_Emissif_Feux_Arriere` | Rouge, 2 000 | Emplacement `Emissif_Feux_Arriere` de `Feux_Arriere` | — |
| Yaris | `MI_Emissif_Ecran` | Blanc bleuté, 500 | Emplacement `Emissif_Ecran` d'`Interieur` | — |
| Yaris, défi | `L_Yaris_Soir_Corrige` | *HDRI Backdrop* à une *Intensity* très basse (heure bleue, à caler), compensation +3 | — | — |
| Yaris, défi | `SL_Phare_G_Corrige`, `SL_Phare_D_Corrige` | *Spot Light*, profil `phare_etroit`, *Use IES Intensity* décochée, 20 000 cd, *Outer Cone Angle* 30°, attachés à `Phares` | *Location* relative (190 ; ±60 ; 70), dans le repère de la voiture | *Rotation* relative (0 ; −3 ; 0) |

**Les calculs derrière les valeurs du studio** (compensation 0, appareil d'usine, EV100 ≈ 9,9 : il faut environ 2 000 à 3 000 lux sur la voiture) :
- `RL_Plafond` : 100 000 lm sur 12,5 m² donnent une luminance d'environ 2 500 cd/m². Vue du toit, à 3 m, cette source de 5 × 2,5 m donne environ 2 300 lux ;
- les bandes : 40 000 lm sur 3,6 m² donnent environ 3 500 cd/m², assez pour une ligne de reflet nette ; elles ajoutent environ 800 lux sur le flanc, à 4 m ;
- les halos : 10 000 cd à 2 ou 3 m du fond donnent de 1 000 à 2 500 lux sur le fond blanc, du même ordre que la voiture : lisibles, sans la dominer.

**Les images du corrigé**, pour les figures et l'ouverture :
- la vue héros du studio et la vue de situation, depuis les signets 1, en *High Resolution Screenshot* par défaut, comme la trace des apprenants ;
- la ConceptCar sur le plateau, sous trois HDRI ;
- la comparaison de Lumen avec le mode *Path Tracing*, sur le plateau, avec le temps de calcul et la carte graphique dans la légende ;
- les émissifs de la Yaris, et le défi des phares.

Ces captures se font dans l'éditeur, au montage, sur le projet de base après la recette (recette, section 9).

## Les captures Unreal à prévoir

Une capture par menu, bouton ou panneau cité, numérotée « Figure 4.N » sur tout le chapitre. Les captures montrent le plateau et la ConceptCar ; la Yaris n'apparaît que dans la section 7, pour des gestes propres aux données réelles (les emplacements émissifs, les feux allumés, les phares).
- **Côte à côte :** environ 600 × 400 px.
- **Pleine largeur :** les comparatifs et les captures riches en texte.

L'échelle d'affichage des consignes Blender s'applique : 715 × 450 px au plus en pleine largeur, 345 × 300 px en côte à côte, et une échelle de 0,5 au moins pour toute capture d'interface. Les panneaux *Details* étant longs, on capture la seule rubrique utile, dépliée.

**Réutilisées du chapitre 1, sans nouvelle capture** (numéros à reprendre de la v3 du chapitre 1) : les signets ; *Show Engine Content* ; *Migrate* et *Update Redirector References* ; la vue de jeu ; le mode *Path Tracing*.

### Section 1 · Le plateau

| Figure | Fichier | Contenu | Mise en page |
|---|---|---|---|
| 4.1 | `placeholder_ch4_visuels_cibles_unreal.jpg` | Les visuels visés : la ConceptCar sur le plateau, dans le cyclo, au bord du parc | Pleine largeur |
| 4.2 | `placeholder_outliner_plateau_acteurs_unreal.jpg` | L'Outliner de `L_Plateau` : `ConceptCar`, `Mur`, `Sol`, l'*HDRI Backdrop*, `PPV_Global` | Côte à côte |
| 4.3 | `placeholder_lumen_gi_on_off_unreal.jpg` | *Global Illumination > Method* sur *None*, puis *Lumen* : le dessous de la ConceptCar et ses passages de roue | Pleine largeur |
| 4.4 | `placeholder_ppv_gi_reflections_method_unreal.jpg` | Les rubriques *Global Illumination* et *Reflections*, *Method* | Côte à côte |
| 4.5 | `placeholder_view_mode_lumen_menu_unreal.jpg` | Le menu du mode d'affichage, sous-menu *Lumen* | Côte à côte |
| 4.6 | `placeholder_lumen_overview_unreal.jpg` | Le mode *Overview* sur le plateau | Pleine largeur |
| 4.7 | `placeholder_ppv_infinite_extent_unreal.jpg` | Les *Details* de `PPV_Global` : *Infinite Extent (Unbound)* | Côte à côte |
| 4.8 | `placeholder_ppv_exposure_manual_unreal.jpg` | *Lens > Exposure* de `PPV_Global` : *Manual*, *Apply Physical Camera Exposure*, la compensation du plateau | Côte à côte |
| 4.9 | `placeholder_viewport_exposure_game_settings_unreal.jpg` | Le menu du mode d'affichage, rubrique *Exposure* : *Game Settings* coché, *EV100* grisé | Côte à côte |
| 4.10 | `placeholder_exposure_comparison_unreal.jpg` | Le plateau à −6, −4 et −2 EV | Pleine largeur |
| 4.11 | `placeholder_project_settings_lumen_automobile_unreal.jpg` | *Project Settings > Engine > Rendering*, rubrique *Lumen* : *Ray Lighting Mode* sur *Hit Lighting for Reflections*, *High Quality Translucency Reflections* cochée (réglages du modèle *MFG Blank*) | Côte à côte |
| 4.12 | `placeholder_ppv_lumen_gi_settings_unreal.jpg` | *Lumen Global Illumination* : *Ray Lighting Mode*, *Lumen Scene Lighting Quality*, *Final Gather Quality*, *Max Trace Distance* | Pleine largeur |
| 4.13 | `placeholder_ppv_lumen_reflections_unreal.jpg` | *Lumen Reflections* : *Quality*, *Max Reflection Bounces*, *High Quality Translucency Reflections* | Côte à côte |
| 4.14 | `placeholder_ray_lighting_mode_comparison_unreal.jpg` | Le métal et la peinture de la ConceptCar en *Surface Cache*, puis en *Hit Lighting for Reflections* | Pleine largeur |
| 4.15 | `placeholder_lumen_path_tracer_comparison_unreal.jpg` | Lumen et *Path Tracing*, même vue du plateau, avec les temps | Pleine largeur |
| 4.16 | `placeholder_hdri_backdrop_details_unreal.jpg` | Les *Details* de l'*HDRI Backdrop* du plateau : *Cubemap* (`ostrich_road_4k`), *Intensity*, *Size*, *Projection Center*, *Lighting Distance Factor*, *Use Camera Projection* | Côte à côte |
| 4.17 | `placeholder_hdri_backdrop_skylight_unreal.jpg` | Le composant *Sky Light* de l'*HDRI Backdrop* | Côte à côte |
| 4.18 | `placeholder_hdri_projection_center_unreal.jpg` | Le repère *Projection Center* dans la vue | Côte à côte |
| 4.19 | `placeholder_hdri_rotation_soleil_unreal.jpg` | La ConceptCar sur le plateau, le soleil d'`ostrich_road` de trois-quarts avant, puis en léger contre-jour | Pleine largeur |
| 4.20 | `placeholder_hdri_backdrop_textures_unreal.jpg` | Les cinq HDRI livrées avec le plugin | Pleine largeur |
| 4.21 | `placeholder_plateau_hdri_comparison_unreal.jpg` | La ConceptCar sur le plateau sous `ostrich_road`, `circus_maximus_2` et `approaching_storm` | Pleine largeur |

### Section 2 · Le soleil

| Figure | Fichier | Contenu | Mise en page |
|---|---|---|---|
| 4.22 | `placeholder_file_menu_save_current_level_as_unreal.jpg` | Le menu *File*, *Save Current Level As* | Côte à côte |
| 4.23 | `placeholder_place_actors_lights_unreal.jpg` | *Place Actors > Lights* : *Sun and Sky*, *HDRI Backdrop*, *Rect Light*, *Spot Light* | Côte à côte |
| 4.24 | `placeholder_sun_sky_components_unreal.jpg` | Les composants de *Sun and Sky* dans les *Details* | Côte à côte |
| 4.25 | `placeholder_sun_sky_details_unreal.jpg` | Les champs du lieu et du moment | Côte à côte |
| 4.26 | `placeholder_solar_time_comparison_unreal.jpg` | La ConceptCar à 9 h 30, 13 h et 18 h 30 | Pleine largeur |
| 4.27 | `placeholder_directional_light_atmosphere_unreal.jpg` | La *Directional Light* : *Intensity* (lux), *Atmosphere Sun Light* | Côte à côte |
| 4.28 | `placeholder_sky_light_real_time_capture_unreal.jpg` | La *Sky Light* de *Sun and Sky* : *Real Time Capture* | Côte à côte |
| 4.29 | `placeholder_height_fog_comparison_unreal.jpg` | Sans, puis avec un *Exponential Height Fog* léger | Pleine largeur |

### Section 3 · Le décor du parc

| Figure | Fichier | Contenu | Mise en page |
|---|---|---|---|
| 4.30 | `placeholder_exterieur_plan_masse_unreal.jpg` | Vue de dessus : la chaussée, le trottoir et sa bordure, la pelouse, la ConceptCar garée | Côte à côte |
| 4.31 | `placeholder_window_fab_menu_unreal.jpg` | Le menu *Window*, section *Get Content*, entrée *Fab* ; le bouton *Fab* du Content Browser | Côte à côte |
| 4.32 | `placeholder_fab_window_search_unreal.jpg` | La fenêtre Fab : recherche « curb », filtre Megascans | Pleine largeur |
| 4.33 | `placeholder_fab_my_library_collection_unreal.jpg` | *My Library* : la tuile de la collection *Norway Maple* et son bouton + | Côte à côte |
| 4.34 | `placeholder_fab_settings_quality_unreal.jpg` | *Fab Settings > Megascans > Preferred Quality Tier* | Côte à côte |
| 4.35 | `placeholder_fab_megascans_folders_unreal.jpg` | Le dossier `Fab/Megascans` et ses sous-dossiers | Côte à côte |
| 4.36 | `placeholder_megascans_surface_tiling_unreal.jpg` | L'instance d'une surface : *Tiling*, *Offset X*, *Offset Y* | Côte à côte |
| 4.37 | `placeholder_exterieur_decor_fab_unreal.jpg` | Le bord du parc monté depuis Fab, autour de la ConceptCar | Pleine largeur |
| 4.38 | `placeholder_pcg_graph_templates_unreal.jpg` | Le choix du modèle à la création d'un graphe PCG | Pleine largeur |
| 4.39 | `placeholder_pcg_volume_details_unreal.jpg` | Le *PCG Volume* : *Graph*, *Seed*, *Generate* | Côte à côte |
| 4.40 | `placeholder_pcg_simple_forest_graph_unreal.jpg` | Le graphe *Simple Forest*, *Static Mesh Spawner* sélectionné, *Mesh Entries* | Pleine largeur |
| 4.41 | `placeholder_pcg_surface_sampler_unreal.jpg` | *Surface Sampler* : *Points Per Squared Meter* | Côte à côte |
| 4.42 | `placeholder_pcg_scatter_result_unreal.jpg` | La pelouse et ses arbres, à deux densités : une forêt, puis un parc | Pleine largeur |
| 4.43 | `placeholder_atelier_exterieur_corrige_unreal.jpg` | La vue de situation du corrigé, au soleil bas | Pleine largeur |

### Section 4 · Le studio

| Figure | Fichier | Contenu | Mise en page |
|---|---|---|---|
| 4.44 | `placeholder_studio_cyclo_noir_unreal.jpg` | `L_Studio` noir, la ConceptCar au centre du cyclo | Côte à côte |
| 4.45 | `placeholder_rect_light_details_unreal.jpg` | Les *Details* d'une *Rect Light* | Pleine largeur |
| 4.46 | `placeholder_rect_light_size_comparison_unreal.jpg` | Une source de 50 cm, puis de 500 cm : l'ombre sous la voiture et le reflet sur le capot | Pleine largeur |
| 4.47 | `placeholder_pilot_actor_menu_unreal.jpg` | Le menu contextuel d'une lumière : *Pilot '…'* | Côte à côte |
| 4.48 | `placeholder_rect_light_barn_doors_unreal.jpg` | Les volets à 88°, puis à 30° | Côte à côte |
| 4.49 | `placeholder_studio_lights_top_view_unreal.jpg` | Vue de dessus : `RL_Plafond` au-dessus de la ConceptCar, les deux bandes de part et d'autre, le cercle libre de 3 m | Côte à côte |
| 4.50 | `placeholder_studio_lighting_steps_unreal.jpg` | `RL_Plafond` seule ; avec `RL_Bande_Gauche` ; avec les deux bandes | Pleine largeur |
| 4.51 | `placeholder_strip_light_reflection_unreal.jpg` | La ligne de reflet de `RL_Bande_Gauche` le long de la ligne de caisse | Côte à côte |
| 4.52 | `placeholder_outliner_lighting_folder_unreal.jpg` | Le dossier `Eclairage_Studio` dans l'Outliner | Côte à côte |

### Section 5 · Les profils IES

| Figure | Fichier | Contenu | Mise en page |
|---|---|---|---|
| 4.53 | `placeholder_ies_import_asset_unreal.jpg` | Les profils importés dans `TRL01/Lighting/IES`, avec leur vignette | Côte à côte |
| 4.54 | `placeholder_engine_light_profiles_unreal.jpg` | Les profils du moteur, `EngineLightProfiles` | Côte à côte |
| 4.55 | `placeholder_spot_light_ies_details_unreal.jpg` | La rubrique *Light Profiles* d'un *Spot Light* | Côte à côte |
| 4.56 | `placeholder_ies_comparison_unreal.jpg` | Le fond éclairé par un spot sans profil, puis avec | Pleine largeur |
| 4.57 | `placeholder_ies_profiles_patterns_unreal.jpg` | Trois profils sur le fond courbe | Pleine largeur |
| 4.58 | `placeholder_studio_ies_composition_unreal.jpg` | Le studio vu du signet 1 : la ConceptCar devant un rythme de quatre halos | Pleine largeur |

### Section 6 · L'émissif de studio et l'atelier

| Figure | Fichier | Contenu | Mise en page |
|---|---|---|---|
| 4.59 | `placeholder_master_branche_emissive_unreal.jpg` | `M_Master` : le groupe « 7 Emission », `Couleur_Emission` et `Intensite_Emission` multipliés vers *Emissive Color* | Pleine largeur |
| 4.60 | `placeholder_mi_emissif_parameters_unreal.jpg` | Les paramètres de `MI_Emissif_Bandeau` | Côte à côte |
| 4.61 | `placeholder_studio_bandeau_emissif_unreal.jpg` | Le bandeau lumineux au pied du fond, et son reflet dans le bas de caisse | Pleine largeur |
| 4.62 | `placeholder_emissive_light_source_unreal.jpg` | La rubrique *Lighting* de `Bandeau_Lumineux` : *Emissive Light Source* | Côte à côte |
| 4.63 | `placeholder_atelier_studio_corrige_unreal.jpg` | La vue héros du corrigé, en studio | Pleine largeur |

### Section 7 · La Yaris et la trace

| Figure | Fichier | Contenu | Mise en page |
|---|---|---|---|
| 4.64 | `placeholder_yaris_materials_slots_emissifs_unreal.jpg` | La rubrique *Materials* de l'acteur `Phares` de la Yaris : l'emplacement `Emissif_Feux_Jour` | Côte à côte |
| 4.65 | `placeholder_yaris_emissifs_unreal.jpg` | La Yaris sur le plateau : feux de jour, feux arrière et écran allumés | Pleine largeur |
| 4.66 | `placeholder_yaris_phares_ies_unreal.jpg` | Défi ★ : `L_Yaris_Soir`, les faisceaux IES des phares sur le sol du plateau | Pleine largeur |
| 4.67 | `placeholder_high_resolution_screenshot_unreal.jpg` | La fenêtre *High Resolution Screenshot*, réglages par défaut, bouton *Capture* | Côte à côte |

## En cas de retard, et pour ceux qui avancent vite

### Si vous prenez du retard

Raccourcissez dans cet ordre. On ne sacrifie jamais :
- la convention d'exposition ;
- le studio : la grande source, une bande et deux halos IES ;
- la collection Megascans (validé : parcours principal) ;
- l'enregistrement des deux niveaux avec leurs signets, et la trace.

| Ordre | Ce que l'on coupe | Temps gagné |
|---|---|---|
| 1 | Section 1 : l'image Lumen et *Path Tracing*, réduite au rappel d'une phrase | 2 min |
| 2 | Section 2 : le brouillard, montré en une phrase | 4 min |
| 3 | Section 3 : le mobilier réduit au banc (le parc s'allège en premier) | 8 min |
| 4 | Section 3 : `PCG_Massifs` supprimé | 7 min |
| 5 | Section 4 : `RL_Bande_Droite` copiée du corrigé | 5 min |
| 6 | Section 6 : l'atelier ramené à 15 minutes | 10 min |
| 7 | Section 7 : la mise en situation Yaris réduite à la démonstration | 15 min |
| 8 | Trace : le tour des écrans réduit à une image par apprenant | 5 min |

### Pour ceux qui avancent vite

D'abord les paliers ★ et ★★ de l'atelier. Ensuite, les défis de chaque section, qui ajoutent une notion. Les uns et les autres servent aussi d'exercices complémentaires (validé) :
- le mode *Lumen > Surface Cache* (section 1) ;
- le mode d'édition PCG, outil *Area Tool* (section 3, expérimental) ;
- les décals Megascans sur la chaussée (section 3) ;
- le contre-jour `RL_Contre` et le studio sombre (section 4 et atelier) ;
- un profil IES sur une *Rect Light* ; des halos colorés (section 5) ;
- les faisceaux des phares de la Yaris (section 7).

## La coordination avec les chapitres voisins

Révisée le 2 décembre 2026 au soir d'après le découpage v3. Les noms partagés viennent du découpage.

### Ce que le chapitre 4 prend aux chapitres précédents

| Point | Chapitre | Ce que le chapitre 4 en fait |
|---|---|---|
| Le projet de base remasterisé, né du modèle *MFG Blank* et de ses réglages pour l'automobile ; `L_Plateau` : mur, sol, *HDRI Backdrop* (`ostrich_road_4k`), `PPV_Global` à la convention (vers −4), la ConceptCar sans rotation | Recette et chapitre 1 | Son éclairage est expliqué (section 1) ; `L_Studio` et `L_Exterieur` en naissent |
| Plugins : *HDRI Backdrop*, *Sun Position Calculator*, PCG et Fab actifs | Projet de base | Aucun à activer au chapitre 4 |
| Navigation en `Z` `Q` `S` `D` ; signets ; vue de jeu `G` ; *Ctrl + D* et `Alt` en glissant | 1 | Réutilisés |
| *Show Engine Content*, *Show Plugin Content* | 1 | Les HDRI du plugin, dont celle du plateau, et les profils IES du moteur |
| Le mode *Path Tracing* | 1 | Rappelé en une phrase |
| Cyclo `SM_HalfDome` migré dans `TRL01/Environment/HalfDome/`, avec ses deux textures de métal, sous leurs noms d'Epic | 1 | Réutilisé à l'échelle 1 ; recette de rattrapage en section 4 |
| Consigne de préparation : la ConceptCar copiée, 7-Zip installé, le dossier `C:\TRL01\Exercices\ch4\` créé, Fab testé | 1 | Rien n'est copié avant le jour 1 : les archives du chapitre 4 se téléchargent en séance |
| `L_Yaris` et la hiérarchie de la Yaris (`TRL01_Yaris`, `Phares`, `Feux_Arriere`, `Interieur`) | 2 | Mise en situation de la section 7 |
| La ConceptCar du modèle 5.8 : sans Nanite, environ 125 000 triangles, cinq emplacements | 2 (constat) | Aucun dépannage Nanite dans le studio |
| `M_Master` et ses six groupes (`Teinte`, `Rugosite`…), ses instances affectées sur l'acteur `ConceptCar` ; l'entrée *Emissive Color* vide | 3 | Le groupe « 7 Emission » ajouté (décision 23) |
| `MI_Neutre_Provisoire` sur les trois emplacements émissifs de la Yaris | 3 | Remplacé par les instances émissives |
| Paquets de départ | 3 | `TRL01_ch4_secours.zip` et `TRL01_ch4_secours_yaris.7z` |

### Ce que le chapitre 4 laisse aux chapitres suivants

| Point | Chapitre | Ce que le chapitre 4 livre |
|---|---|---|
| `L_Plateau` | 5 et 6 | Inchangé : on y lit les réglages ; les essais d'HDRI se font dans `L_Plateau_HDRI`, un niveau d'essai qu'aucun chapitre ne reprend |
| `L_Exterieur` | 5 | La ConceptCar au bord du parc ; `PPV_Global` à −3 ; le signet 1, côté chaussée, à 160 cm et environ 8,6 m (future `CAM_Situation`) ; le signet 2 en contre-jour (défi `CAM_Situation_Soleil`) |
| `L_Studio` | 5 et 6 | Le cyclo, ses lumières, ses halos et son bandeau ; `PPV_Global` à 0 ; signets héros et détail, composés. Le chapitre 6 pose `CAM_Studio` sur le signet héros (image héros dans le cyclo, en palier) |
| Exposition | 5 | Un seul `PPV_Global` par niveau, en *Manual*, appareil d'usine, compensation −3 dehors et 0 en studio. Le chapitre 5 passe à l'exposition physique sans saut |
| Réglages d'image du volume, bloom, lens flares, étalonnage | 5 | Non touchés |
| Pilotage | 5 | *Pilot '…'* et *Stop piloting '…'*, introduits sur une lumière ; le chapitre 5 les rappelle pour ses caméras |
| La tournette | 6 | En studio, rien à moins de 3 m de la voiture (décision 10) |
| `L_Yaris` | 5 et 6 | Les trois émissifs allumés ; l'éclairage du plateau inchangé, pour les caméras copiées au chapitre 5 et `LS_Yaris_Presentation`. Le défi des phares est dans une copie, `L_Yaris_Soir` : ses spots, attachés à `Phares`, suivraient la voiture |
| *High Resolution Screenshot* | 6 | Utilisé une fois, avec ses réglages par défaut (décision 19) |
| Lumières éteintes | 6 | Une lumière masquée par l'œil de l'Outliner reste visible au rendu |

## Le contrôle face aux critères du découpage

| Critère | Comment le plan y répond |
|---|---|
| 1 · Durée | 390 minutes de contenu, 2 pauses de 15 minutes : 7 h, de 0:00 à 7:00, déjeuner non compté à 3:30 |
| 2 · Périmètre | Les trois éclairages du découpage : par image sur le plateau, artificiel dans le cyclo (Rect Lights, IES, émissif), naturel au bord du parc (Sun & Sky, Megascans, PCG) ; Lumen et sa qualité ; l'exposition fixe (décision 9) ; les émissifs de la Yaris en mise en situation. Aucune caméra cinéma. Pas d'ISO ni de vitesse, pas d'étalonnage, pas de bloom. Pas d'export : une trace avec les réglages par défaut |
| 3 · Pas de redite | Tableau « Ce que le chapitre reprend ». Le *Path Tracing*, les signets, la vue de jeu, *Migrate*, *Show Engine/Plugin Content*, `M_Master` et ses instances sont réinvestis |
| 4 · Continuité | Entrée : la fin du chapitre 3, ou les deux paquets `TRL01_ch4_secours…`. Sortie : `L_Studio`, `L_Exterieur`, `L_Yaris`, et les deux paquets `TRL01_ch5_secours…` |
| 5 · Progression | Une notion par séquence ; démonstrations de 8 minutes au plus ; jamais plus de 10 minutes sans souris ; un atelier sans notion nouvelle ; ouverture sur « où l'on en est » |
| 6 · Vérification des acquis | 18 quiz, au moins un par section. Aucune grille d'autoévaluation |
| 7 · Rédaction | Vouvoiement, libellés d'UE 5.8 en anglais et en italique, valeurs avec leur unité. Navigation en `Z` `Q` `S` `D`. Exemples de transposition hors de l'automobile |
| 8 · Captures | 67 figures, sur le plateau et la ConceptCar ; la Yaris dans trois figures de la section 7 seulement, pour des gestes propres aux données réelles |
| 9 · Pour ceux qui avancent vite | Paliers de l'atelier et défis par section, qui servent aussi d'exercices complémentaires |
| 10 · Petits groupes | Chaque activité collective (ouverture, contrôles, tour des écrans) a sa variante en solo |
| 11 · Les deux fils | La Yaris est une mise en situation de 30 minutes, annoncée, jamais prérequise ; le fil principal ne s'appuie que sur le plateau et la ConceptCar |

## Les points techniques vérifiés dans UE 5.8

### Vérifiés dans l'installation (`C:\Program Files\Epic Games\UE_5.8`, lecture seule, les 1er et 2 décembre 2026)

| Point | Constat | Fichier |
|---|---|---|
| La ConceptCar du modèle | `SM_AutomotiveTP_Car` : *ApproxSize* 439 × 205 × 148 cm ; *NaniteEnabled* False dans le modèle ; environ 125 000 triangles et cinq emplacements, `CarPaint`, `Plastic_Black_FullGloss`, `Plastic_Black_Matte`, `Metal`, `TireRubber` (vérifiés par la session principale) ; matériaux `MI_CarPaint`, `M_CarPaint`, `M_Glass`, `M_Metal`, `M_TireRubber` | `Templates/TemplateResources/Standard/ConceptCar/Content/Car/` |
| Plugins actifs par défaut | Fab (v0.0.23) et PCG (v1.0, non bêta) | `Engine/Plugins/Fab/Fab.uplugin`, `Engine/Plugins/PCG/PCG.uplugin` |
| *Sun and Sky* et *HDRI Backdrop* | Inscrits dans *Place Actors*, catégorie *Lights* | `SunPositionPlacement.cpp`, `HDRIBackdropPlacement.cpp` |
| Composants de *Sun and Sky* | *DirectionalLight*, *SkyLight*, *SkyAtmosphere*, *VolumetricCloud*, *CompassMesh* ; champs *Latitude*, *Longitude*, *Time Zone*, *Month*, *Day*, *Solar Time*, *North Offset*, *DST* | `Engine/Plugins/Runtime/SunPosition/Content/SunSky.uasset` |
| Réglages de *HDRI Backdrop* | *Cubemap*, *Intensity* (cd/m²), *Size*, *Projection Center*, *Lighting Distance Factor*, *Use Camera Projection*, *Mesh* ; une *Sky Light* intégrée | `Engine/Plugins/Runtime/HDRIBackdrop/Content/Blueprints/HDRIBackdrop.uasset` |
| HDRI livrées | Cinq HDRI 4K, licence CC0 | `Engine/Plugins/Runtime/HDRIBackdrop/Content/Textures/` et `HDRIBackdrop.tps` |
| Exposition manuelle | En *Manual*, avec *Apply Physical Camera Exposure*, EV100 = log2(f² × vitesse × 100 / ISO), soit environ 9,9 d'usine ; *Exposure Compensation* s'y ajoute ; sans la case, la base tombe à EV100 = 0 | `PostProcessEyeAdaptation.cpp` (`CalculateManualAutoExposure`) ; `Scene.cpp` |
| *Game Settings* | Menu du mode d'affichage, section *Exposure* | `EditorViewportCommands.cpp` (`ToggleInGameExposure`) |
| Libellés du volume | *Metering Mode*, *Exposure Compensation*, *Apply Physical Camera Exposure*, *Infinite Extent (Unbound)*, *Ray Lighting Mode*, *Lumen Scene Lighting Quality*, *Final Gather Quality*, *Max Trace Distance*, *Lumen Reflections* (*Quality*, *Max Reflection Bounces*, *High Quality Translucency Reflections*) | `Scene.h`, `PostProcessVolume.h` |
| *Rect Light* | *Source Width* et *Source Height* (64 par défaut, curseur jusqu'à 1 000 cm), *Barn Door Angle*, *Barn Door Length*, *Source Texture* ; unités *Unitless*, *Candelas*, *Lumens*, *EV*, *Nits*. En *Lumens* : 1 lm = 1/π cd, sans dépendre de la taille | `RectLightComponent.h`, `RectLightComponent.cpp` (`ComputeLightBrightness`) |
| IES | *IES Texture*, *Use IES Intensity*, *IES Intensity Scale* | `LightComponent.h` |
| Profils IES du moteur | Six profils | `Engine/Content/EngineLightProfiles/` |
| Modes de vue Lumen | *Overview*, *Surface Cache*, *Lumen Scene*, *Reflection View* | `LumenVisualizationData.cpp` |
| Enregistrer sous ; piloter | *Save Current Level As...* (`Ctrl + Alt + S`) ; *Pilot '…'*, *Stop piloting '…'* | `LevelEditorActions.cpp`, `LevelEditorContextMenu.cpp` |
| *Emissive Light Source* | Propriété de composant, rubrique *Lighting*, avancée | `PrimitiveComponent.h` |
| Fab dans l'éditeur | Menu *Window*, section *Get Content*, entrée *Fab* ; bouton *Fab* du Content Browser | `FabBrowser.cpp` |
| Qualité Megascans ; répétition des surfaces | *Preferred Quality Tier* (low, medium, high, raw) ; *Tiling*, *Offset X*, *Offset Y* | `FabSettings.h` ; `M_MS_Srf.uasset` |
| Modèle de graphe PCG | `TPL_Showcase_SimpleForest` (*World Ray Hit*, *Surface Sampler*, *Transform Points*, *Self Pruning*, *Static Mesh Spawner*) ; maillages `PCG_Tree_01` à `_03`, `PCG_Boulder_02`, `PCG_Seedling_01` | `Engine/Plugins/PCG/Content/GraphTemplates/` |
| Mode d'édition PCG | Mode « PCG », outils *AreaTool*, *ScatterTool*, *PlaceTool* | `PCGEditor/Private/EditorMode/` |
| Réglages de rendu du modèle *MFG Blank* | `r.Lumen.HardwareRayTracing.LightingMode=1` (*Ray Lighting Mode* : *Hit Lighting for Reflections*) ; `r.Lumen.TranslucencyReflections.FrontLayer.EnableForProject=True` (*High Quality Translucency Reflections*) ; `r.RayTracing.Shadows=True` ; `r.RayTracedTranslucency.Allowed=1` ; `r.Substrate=True` ; `r.DefaultFeature.AutoExposure=False` | `Templates/TP_MFG_BlankBP/Config/DefaultEngine.ini` ; libellés dans `Engine/Source/Runtime/Engine/Classes/Engine/RendererSettings.h` |
| Taille du cyclo | `SM_HalfDome` : *ApproxSize* 2186 × 1793 × 613 cm | `Templates/TP_PhotoStudioBP/Content/Studios/Models/HalfDome/SM_HalfDome.uasset` |
| Textures du cyclo | `MI_HalfDomeFloor_White` utilise deux textures de `Studios/Models/Textures/Metal` | Références lues dans `MI_HalfDomeFloor_White.uasset` |
| *High Resolution Screenshot* | Menu de la caméra de la vue, rubrique des options ; *Capture*, *Open Screenshot Folder* ; PNG dans `Saved/Screenshots/WindowsEditor/` | Lu par la session du chapitre 6 |

### Vérifiés dans la documentation et les pages en ligne (lues les 1er et 2 décembre 2026, version 5.8)

| Point | Source |
|---|---|
| Megascans gratuits sur Fab depuis le 5 novembre 2026 | <https://quixel.com/news/update-megascans-are-going-free-again> |
| *Fab Standard License* : pas de redistribution « on a standalone basis » | <https://dev.epicgames.com/documentation/en-us/fab/licenses-and-pricing-in-fab> ; <https://www.fab.com/eula> |
| Le catalogue Megascans du décor, tout gratuit ; aucun lampadaire moderne | <https://www.fab.com/search>, vendeur « Quixel Megascans », le 2 décembre 2026 |
| La collection *Norway Maple* : 15 arbres, format Unreal Engine ; aucune fiche par arbre ; le bouton + d'un produit l'ajoute entier | <https://www.fab.com/listings/1f65d477-f44e-4ccb-95c1-788c99e33b56> ; <https://dev.epicgames.com/documentation/en-us/unreal-engine/fab-window-in-unreal-engine?application_version=5.8>, rubrique *My Library View* |
| L'émission d'un matériau s'exprime en cd/m² | <https://dev.epicgames.com/documentation/en-us/unreal-engine/using-physical-lighting-units-in-unreal-engine?application_version=5.8> |
| PCG Production-Ready depuis la 5.7 ; mode d'édition expérimental en 5.8 ; *Foliage* (`Maj + 3`) | Documentation d'UE 5.8 |
| *HDRI Backdrop*, *Rect Light*, IES, Lumen, exposition | Documentation d'UE 5.8 (`?application_version=5.8`) |
| Profils IES RenderMan, domaine public ; ieslibrary.com sans licence | <https://renderman.pixar.com/ies-profiles> ; <https://ieslibrary.com/help/licenses> |
| Poly Haven et ambientCG, CC0 | <https://polyhaven.com/license> ; <https://docs.ambientcg.com/license/> |

### À vérifier dans l'éditeur

1. **L'*HDRI Backdrop* du plateau :** `ostrich_road_4k` à valider avec le formateur ; sa rotation, qui fait sculpter la voiture par son soleil ; la visibilité de son dôme et de son sol projeté face au `Mur` et au `Sol` ; le lien entre son *Intensity* et sa *Sky Light* ; les libellés *Ray Lighting Mode* et *High Quality Translucency Reflections* dans *Project Settings > Engine > Rendering*.
2. **Le changement d'HDRI :** l'*Intensity* qui équilibre chacune des quatre autres HDRI du plugin à la compensation du plateau (vers −4).
3. **Le soleil bas :** environ 15° le 15 septembre à Paris vers *Solar Time* 18,5 ; l'effet des champs *DST* ; le soleil dans le cadre du signet 2.
4. **Les compensations :** −3 au soleil bas, 0 en studio avec les lumens du corrigé, +3 à l'heure bleue de `L_Yaris_Soir`.
5. **Le cyclo :** l'axe du fond courbe et le côté ouvert de `SM_HalfDome` ; sa place centrée sur la ConceptCar ; le pied du fond courbe pour le bandeau ; qu'aucune caméra du plateau transposée au studio n'en voie le bord.
6. **Le rayon libre :** 3 m autour du pivot de la ConceptCar, dont le coin passe à 2,53 m de l'axe ; l'axe avant du maillage, vers +X (à confirmer par la recette).
7. **PCG :** le nom affiché du modèle de graphe ; le nombre de ses *Static Mesh Spawner* ; la densité qui donne un parc.
8. **Les arbres Megascans :** l'ajout de *Norway Maple* depuis *My Library* ; son dossier, son temps d'import, ses maillages en Nanite ; le nom de ses arbres isolés.
9. **Les bordures Megascans :** les dimensions d'un module et sa pose.
10. **Les *Rect Lights* :** les valeurs en *Lumens* ; la conversion entre unités ; les rotations du corrigé.
11. **Les halos IES :** 10 000 cd à 150 cm du fond, face aux *Rect Lights*.
12. **L'émission :** l'entrée *Emissive Color* disponible dans `M_Master`, en *Clear Coat* sous Substrate ; les noms `Teinte` et `Rugosite` ; 3 000 cd/m² pour le bandeau à la compensation 0.
13. ***Emissive Light Source*** : sa présence dans les *Details* d'un acteur.
14. **La fenêtre Fab :** ses libellés (connexion, *My Library*, bouton +, import).
15. **Le pilotage :** les libellés exacts.
16. ***High Resolution Screenshot*** : son emplacement, ses réglages par défaut, le dossier d'arrivée.
17. **Les phares de la Yaris** (défi) : 20 000 cd et un cône de 30° sur le sol du plateau à +3.

### À recaler sur le plateau et sur le modèle préparé

1. **La place de la ConceptCar** dans `L_Plateau` (« Le plateau remasterisé ») : à l'origine, sans rotation, avant vers +X, flanc gauche vers −Y, à confirmer par la recette. Toutes les positions du décor, du studio et des signets en dépendent.
2. **L'exposition du plateau :** la compensation retenue par la recette (vers −4, EV100 effectif vers 14), l'*Intensity* et la rotation de l'*HDRI Backdrop*.
3. **Les réglages de qualité de `PPV_Global`** posés par la recette pour les images fixes (*Lumen Scene Lighting Quality*, *Final Gather Quality*, *Lumen Reflections > Quality*).
4. **Le point de visée** `T` = (0 ; 0 ; 74) cm.
5. **La distance de la voiture à la bordure** (20 cm) et la position du trottoir (bordure à Y = 120 cm).
6. **Le bandeau :** le pied du fond courbe du cyclo, vers Y = 700 cm.
7. **Les phares de la Yaris :** vers (190 ; ±60 ; 70) cm dans le repère de la voiture ; le pivot de `Phares` à la racine.

## Les points clés pour `course_data.dart`

Ils remplacent les points du chapitre 4.

| Section | Libellé court | Ancre |
|---|---|---|
| 1 | Le plateau : Lumen, exposition et éclairage par image | `ch4_sec1_title` |
| 2 | Le soleil : Sun & Sky au bord du parc | `ch4_sec2_title` |
| 3 | Le décor du parc : Fab, Megascans et PCG | `ch4_sec3_title` |
| 4 | Le studio : le cyclo et les Rect Lights | `ch4_sec4_title` |
| 5 | Les profils IES : des halos sur le fond courbe | `ch4_sec5_title` |
| 6 | Un émissif de studio, puis votre studio | `ch4_sec6_title` |
| 7 | Mise en situation : les émissifs de la Yaris | `ch4_sec7_title` |

L'objectif du chapitre, dans `course_data.dart` : « Éclairer une voiture de trois façons avec Lumen : par une image sur le plateau, par des lumières construites dans un studio, par le soleil au bord d'un parc. »

## Les décisions prises par délégation, et les questions ouvertes

### Réponses du formateur (2 décembre)

| Sujet | Réponse | Ce que le chapitre 4 en fait |
|---|---|---|
| Thème extérieur | Le parc en ville convient, décor et éclairage pour des rendus | La voiture garée au bord d'un parc : chaussée, trottoir et bordure, pelouse, arbres par PCG, mobilier Megascans |
| Export au chapitre 4 | Pas nécessaire ; une capture de scène en préambule | La trace de 5 minutes (décision 19) |
| Exposition physique au chapitre 4 | Laissée à l'avis de la session principale | Elle reste au chapitre 5 (décision 9), annoncée par la phrase fixée |
| Comptes Epic | Personnels uniquement ; le réseau n'est pas un critère | Chacun importe avec son compte. Aucune remarque sur le réseau |
| Effectif | 5 à 8 au plus, parfois 1 ou 2 | Une variante en solo pour chaque activité collective |
| Claviers | AZERTY uniquement | Navigation en `Z` `Q` `S` `D` |
| Défis | Ils servent aussi d'exercices complémentaires | Dit dans le plan et dans le texte |
| Arbres (second tour) | La collection Megascans dans le parcours principal, pour apprendre à la récupérer ; les arbres du plugin PCG en repli | La collection *Norway Maple*, montrée en démonstration ; repli PCG ou *Foliage* |
| Faisceaux des phares (second tour) | En défi | Défi ★ de la section 7, dans `L_Yaris_Soir` |
| Données de la Yaris (second tour) | Jamais sur un dépôt public ; des archives protégées | Le paquet Yaris de chaque chapitre est un 7z protégé |

### Réponses du formateur, troisième tour (2 décembre au soir)

| Sujet | Réponse | Ce que le chapitre 4 en fait |
|---|---|---|
| Base de la formation | Le projet *CarRendering*, simple et léger, avec une voiture d'appoint | Tout le chapitre s'appuie sur le plateau et la ConceptCar |
| Rôle de la Yaris | Le traitement de véritables données, en mise en situation | 30 minutes : ses émissifs, et en défi ses phares |
| Support | Visuels et explications centrés sur le projet de base ; captures de la Yaris au cas par cas | 64 figures sur le plateau et la ConceptCar ; 3 figures de la Yaris, pour ses émissifs |
| Cyclo | À garder s'il est de qualité et cohérent : un studio d'intérieur à éclairage artificiel, avec les IES appliqués à l'éclairage du studio | `L_Studio`, l'atelier principal ; les halos IES sur le fond courbe en sont le cœur |

### Réponses du formateur, quatrième tour (3 décembre)

| Sujet | Réponse | Ce que le chapitre 4 en fait |
|---|---|---|
| Les données | Travailler avec des données à jour d'UE 5.8 : un projet neuf, avec *CarRendering* comme référence ; « une version remasterisée » | La section 1 lit un plateau neuf, né du modèle *MFG Blank* : ses réglages pour l'automobile, une vraie HDRI de jour (`ostrich_road_4k`), une compensation de plein jour (vers −4) |
| Les cadrages | Des angles de vue à la composition bien pensée, de qualité photographique | Les signets de `L_Studio` et de `L_Exterieur` sont décrits par leur intention de composition ; l'HDRI se tourne pour que son soleil sculpte la carrosserie |
| L'objectif | Des rendus photoréalistes de grande qualité ; la Yaris parachève la formation | Les réglages de qualité de `PPV_Global` pour les images fixes ; la mise en situation de la Yaris, inchangée |
| Le mur du plateau | Un carré fermé à coins arrondis, et non un arc | Décrit tel quel ; le chapitre 4 n'y pose rien |
| L'exposition locale | Voulue, mais elle peut être revue | Laissée à la recette et au chapitre 5 : neutre, sans effet « HDR » |
| Les vitres de la ConceptCar | Opaques : la voiture semble vide, à confirmer | Aucun matériau translucide sur la ConceptCar ; le verre translucide se voit sur la Yaris |

### Décisions prises par délégation (à confirmer par le formateur)

Du découpage :
1. **Les trois éclairages** et leur ordre : le plateau, le parc, le cyclo ; puis la Yaris.
2. **L'exposition** (décision 9) : `PPV_Global` réglé par la recette ; −3 dehors, 0 en studio, +3 à l'heure bleue.
3. **Les niveaux** (décision 24) : `L_Studio` et `L_Exterieur` nés de `L_Plateau` ; `L_Plateau` rendu tel que livré.
4. **Le cyclo** (décision 26, validé) : à l'échelle 1, avec une recette de rattrapage ; jamais dans un paquet.
5. **Le décor** (décision 15, validé pour le thème) : Megascans depuis Fab ; la collection d'arbres dans le parcours principal (validé) ; un repli CC0.
6. **Les émissifs** (décision 23) : le groupe « 7 Emission » de `M_Master`.
7. **Les paquets :** entrée `TRL01_ch4_secours.zip` et `TRL01_ch4_secours_yaris.7z` ; sortie `TRL01_ch5_secours.zip` et `TRL01_ch5_secours_yaris.7z`.

Prises par ce plan :

8. **Le minutage :** plateau 1 h 15 (ouverture comprise), parc 2 h, cyclo 2 h 25 avec 25 minutes d'atelier autonome, Yaris 30 minutes, trace et clôture 20 minutes. Le cyclo dépasse de 25 minutes l'indication de la session principale : c'est l'atelier principal.
9. **Pas de *Sky Light* dans le studio :** le cyclo blanc renvoie déjà la lumière ; une *Sky Light* noierait les bandes et les halos.
10. **Le changement d'HDRI** se fait dans une copie, `L_Plateau_HDRI`, puis l'on rouvre `L_Plateau` (tranché par la session principale) : l'HDRI, l'intensité et la rotation du plateau ne risquent pas d'être perdues.
11. **L'émissif de studio** (validé par la session principale) : un bandeau lumineux, `Bandeau_Lumineux`, un *Cube* aplati de 600 × 10 × 5 cm au pied du fond courbe, avec `MI_Emissif_Bandeau` à 3 000 cd/m².
12. **Les halos IES :** deux spots guidés, puis deux de plus en autonomie, pour un fond rythmé ; *Use IES Intensity* décochée, intensités en candelas.
13. **Le défi des phares de la Yaris** dans une copie, `L_Yaris_Soir`, et non dans `L_Yaris` : `L_Yaris` reste intact pour les chapitres 5 et 6.
14. **`L_Exterieur_Soir` abandonné :** sans phares sur la ConceptCar, l'heure bleue au parc n'apporte rien.
15. **Le `Sol` du plateau** reste dans `L_Exterieur` jusqu'à la section 3.
16. **La trace :** au signet 1 de `L_Studio` et de `L_Exterieur`, en vue de jeu, avec les réglages par défaut.

### Questions ouvertes pour le formateur

Aucune pour le chapitre 4. Les deux questions de la v3, le changement d'HDRI et la forme de l'émissif de studio, ont été tranchées par la session principale (décisions 10 et 11 ci-dessus), qui les signale au formateur comme décisions par délégation.
