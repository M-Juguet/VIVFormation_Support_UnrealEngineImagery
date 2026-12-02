# Chapitre 1 · Découverte d'Unreal Engine et prise en main : plan de la journée

TRL01 · Initiation à Unreal Engine pour l'imagerie · Unreal Engine 5.8, interface en anglais
Jour 1 sur 5, en présentiel, de 1 à 8 apprenants · **Plan v3.1 du 3 décembre 2026, projet de base remasterisé**

Ce plan suit le découpage v3 (`TRL01-decoupage-formation.md`) et les consignes de production, phase 3. Le texte du chapitre est `TRL01-SU-26v01_chap1_decouverte_prise_en_main.md`. La consigne de préparation du poste, écrite par le chapitre 1, est `_resources/TRL01-preparation-poste.md`. Les libellés cités ont été vérifiés dans l'installation d'UE 5.8.4, en lecture seule ; ceux qui ne l'ont pas été sont listés « à vérifier dans l'éditeur ». Les valeurs qui dépendent du plateau sont listées « à recaler ».

**Ce qui change depuis la v3 (version 3.1, projet de base remasterisé) :**
- le projet de base est reconstruit à neuf depuis *Automotive Product Design & Manufacturing > Blank* : la démonstration de création de la section 1 montre exactement sa naissance ; le projet de démonstration s'ouvre sur `Main`, que le projet de base a retiré ;
- les plugins du modèle sont actifs, Datasmith compris : au jour 1, on n'active que *USD Importer*, avec un redémarrage ;
- `Content/InterchangePipeline/`, hérité du modèle, s'ajoute à l'arborescence, à côté de `ConceptCar/` et de `TRL01/`, et `Materials/Demo/` s'y ajoute pour le chapitre 3 ;
- la ConceptCar est à l'origine, **sans rotation**, l'avant vers +X, le flanc gauche vers −Y : toute mention de 90° disparaît ; la démonstration Lumen pose son panneau du côté −Y ;
- le ciel du plateau est une HDRI de jour (`ostrich_road_4k`, à valider), et l'exposition est physique ;
- les signets de l'atelier gardent leurs noms, décrits sans coordonnées, à recaler sur les caméras composées du chapitre 5 ;
- les images visées de l'ouverture viendront des captures validées par le formateur pendant la recette (`plateau_remasterise`).

Rappel de la v3 : le fil principal est le projet de base `TRL01_Imagerie`, déjà sur le poste ; l'atelier est une mise en place sur le plateau, autour d'une tournette ; le cyclo migré sert au studio du chapitre 4, sans renommage ; la consigne de préparation met en place le projet de base et la ConceptCar.

## En bref

- **Objectif du chapitre** (déclaré dans l'application) : comprendre ce qui distingue le temps réel du rendu précalculé, ouvrir et configurer le projet de la semaine, naviguer dans l'interface d'Unreal Engine, et organiser ses assets dans le Content Browser.
- **À la fin de la journée, l'apprenant sait :**
  - ouvrir le projet `TRL01_Imagerie` et dire comment un projet se crée depuis un modèle ;
  - expliquer ce que font Lumen, Nanite et le ray tracing matériel ;
  - situer les panneaux de l'éditeur utiles à l'imagerie, et remettre la disposition d'origine ;
  - réaffecter la navigation au clavier AZERTY, naviguer autour de la ConceptCar, changer de vue et de mode d'affichage, poser des signets ;
  - faire le constat des plugins, activer *USD Importer*, régler les unités, vérifier l'espace de couleurs, le ray tracing et la qualité de la vue ;
  - compléter l'arborescence `TRL01/`, nommer selon la nomenclature, créer un niveau depuis `L_Plateau`, déplacer des assets proprement, migrer le cyclo depuis `TRL01_PhotoStudio` ;
  - placer des formes simples, les transformer au millimètre en tapant l'unité, les aimanter, déplacer leur pivot, les hiérarchiser autour d'une tournette.
- **Format :** 6 h 30 de contenu, deux pauses de 15 minutes, déjeuner non compté. Minutage de 0:00 à 7:00, de 9 h 00 à 17 h 00.
- **Principe :** une notion à la fois ; démonstration de 10 minutes au plus, pratique guidée, puis pratique autonome. Jamais plus de 15 minutes sans toucher la souris. Un quiz au moins par section.
- **La règle du jour : tapez l'unité dans le champ.** Unreal Engine compte en centimètres. Une fois *Display Units on Component Transforms* coché (section 5), `25mm`, `1.2m` ou `40cm` sont compris dans les champs de transformation.
- **Les deux fils :** le fil principal porte tout le chapitre : le plateau et la ConceptCar. La mise en situation (la Yaris, le NIST) n'apparaît au jour 1 que dans l'ouverture et dans l'arborescence ; elle commence au jour 2.
- **Niveaux de travail :** `L_Plateau`, le niveau du projet de base, sert à la découverte et n'est jamais enregistré modifié. `L_Decouverte` (bac à sable, sections 6 et 7) et `L_MiseEnPlace` (atelier) naissent de `L_Plateau` par *Save Current Level As*, dans `/Game/TRL01/Maps/`.
- **Fichiers :** `TRL01_ch1_projet.zip`, le projet de base, mis en place avant le jour 1 par la consigne de préparation. Aucun fichier d'exercice pendant la journée.

## La progression

### Ce que le chapitre reprend

Rien : c'est le premier chapitre, et le seul prérequis du programme est de connaître l'environnement Windows. Le chapitre joue le rôle d'initiation. Le poste a été préparé selon la consigne `TRL01-preparation-poste.md` : `TRL01_PhotoStudio` créé, `TRL01_Imagerie` extrait, la ConceptCar copiée, les shaders compilés.

### Une notion nouvelle à la fois

| Notion nouvelle | Démo et pratique guidée | Pratique autonome |
|---|---|---|
| Le lanceur Epic Games, la bibliothèque, *Launch*, *My Projects* | 0:15 · Du lanceur au projet | 3:30 (ouvrir un second projet) |
| La création d'un projet depuis un modèle (*Automotive Product Design & Manufacturing > Blank*) | 0:15 · démonstration seule | — |
| Ouvrir un projet : *Recent Projects*, *Browse...*, `.uproject` | 0:15 · Du lanceur au projet | 3:30 · *Migrate* |
| Le projet de base : `L_Plateau`, la ConceptCar, `Content/ConceptCar`, `TRL01/` | 0:15 · Du lanceur au projet | Toute la journée |
| Précalculé et temps réel ; le budget d'une image | 0:40 · Le temps réel | — |
| Lumen, Nanite, ray tracing matériel, *Path Tracing* | 0:40 · Le temps réel | — (repris aux jours 2, 4 et 5) |
| Projet, `Content`, asset, niveau, acteur, composant | 0:40 · Le temps réel | 3:30 et 4:35 |
| Les panneaux : vue 3D, Outliner, Details, Content Drawer, *Place Actors*, barre d'outils, modes | 1:10 · L'interface | 1:10, chasse aux panneaux ; toute la journée |
| *Window > Load Layout* | 1:10 · L'interface | Au besoin |
| La réaffectation AZERTY (*Keyboard Shortcuts*, *Viewport Navigation*) | 1:55 · Naviguer, étape 0 | Toute la semaine |
| La navigation à la souris et au clavier ; *Frame Selected* (`F`) | 1:55 · Naviguer, cycle A | 1:55, autour de la ConceptCar |
| Les vues orthographiques ; les modes d'affichage ; *Game View* | 1:55 · Naviguer, cycle B | 4:35 et atelier |
| La vitesse de la caméra ; les signets | 1:55 · Naviguer, cycle C | 1:55, trois signets ; atelier |
| *Project Settings* et *Editor Preferences* | 2:40 · Configurer | — |
| Le constat des plugins ; l'activation d'*USD Importer* et le redémarrage | 2:40 · Configurer, B | — |
| Les unités : *Display Units on Component Transforms*, saisie avec unité | 2:40 · Configurer, C | 4:35 et atelier |
| L'espace de couleurs de travail (constat) | 2:40 · Configurer, D | — |
| Le ray tracing matériel, la qualité de la vue, *Show FPS* | 2:40 · Configurer, E | Au besoin |
| Le Content Browser et le Content Drawer ; *Show Engine Content* | 3:30 · Ranger, A | 4:35 (formes du moteur) |
| L'arborescence `TRL01/`, complétée | 3:30 · Ranger, B | 3:30 (guidé complet) |
| La nomenclature ; le contenu d'Epic garde ses noms ; `_ORD` ; nom d'asset et nom d'acteur | 3:30 · Ranger, C | Atelier (acteurs) |
| Créer un niveau : *Save Current Level As* depuis `L_Plateau` ; `Ctrl + S` ; *Save All* | 3:30 · Ranger, D | Atelier (`L_MiseEnPlace`) |
| *Migrate...* ; ouvrir un autre projet | 3:30 · Ranger, E | — |
| Déplacer, renommer ; *Update Redirector References* | 3:30 · Ranger, F | 3:30 (dossier d'essai) |
| Placer : *Place Actors > Shapes*, glisser un asset | 4:35 · Manipuler, A | 4:35, autonomie ; atelier |
| Transformer : `W`, `E`, `R`, gizmo, champs avec unité, échelle en mètres | 4:35 · Manipuler, B | 4:35, autonomie ; atelier |
| Aimanter : *Grid Snap*, *Rotation Snap*, `End`, *Surface Snapping* | 4:35 · Manipuler, C | Atelier (★) |
| Le pivot : `Alt` + glisser du bouton du milieu, *Set as Pivot Offset* ; sa limite pour l'animation | 4:35 · Manipuler, D | Atelier (la tournette) |
| Dupliquer, attacher (*Empty Actor*), masquer, dossiers de l'Outliner | 4:35 · Manipuler, E | Atelier |

### L'ordre de la journée

L'application et la séance suivent le même ordre. Trois choix (par délégation) :
- **la réaffectation AZERTY ouvre la section 4,** avant le premier vol ;
- **la navigation passe avant la configuration** : les apprenants bougent dans la vue avant de toucher aux réglages, plus abstraits ;
- **le rangement passe avant la manipulation** : l'arborescence et `L_Decouverte` existent avant que l'on y place des objets, et `L_Plateau` reste intact.

Comme les shaders ont été compilés pendant la préparation, l'exposé de 0:40 n'occupe plus une attente : il suit simplement l'ouverture.

### Ce que l'on survole

- *Nanite* : le principe seulement. La ConceptCar, environ 125 000 triangles, n'est pas en Nanite : elle s'en passe. Activation, visualisation et limites appartiennent au chapitre 2, sur la pièce CTC-02 et la Yaris.
- *Lumen* et l'éclairage du plateau : le principe, et une phrase : « le plateau est déjà éclairé ; le chapitre 4 vous explique comment ».
- *Substrate* : une phrase, il est actif dans le projet de base ; le chapitre 3 le présente.
- *Play*, *Blueprints*, *Platforms*, les modes autres que *Selection Mode* : cités pour être écartés. Le mode *Modeling* est annoncé pour le chapitre 2.
- *Group* (`Ctrl + G`) : cité, l'attache lui est préférée.
- Le glisser-déposer d'un fichier depuis l'Explorateur : cité, l'import appartient au chapitre 2.

## Le minutage

| Horaire | Durée | Séquence | Section | Modalité |
|---|---|---|---|---|
| 0:00 | 15 min | Ouverture : accueil, tour de table, la semaine et les visuels visés | | Collectif |
| 0:15 | 25 min | Du lanceur au projet | 1 | Démo 8 + guidé 14 + quiz 3 |
| 0:40 | 30 min | Le temps réel au service de l'image | 2 | Exposé 12 + poste 6 + exposé 5 + poste 5 + quiz 2 |
| 1:10 | 30 min | L'interface de l'éditeur | 3 | Démo 9 + guidé 13 + autonomie 5 + quiz 3 |
| 1:40 | 15 min | Pause | | |
| 1:55 | 45 min | Naviguer dans la vue 3D, réaffectation AZERTY comprise | 4 | Démo 14 + guidé 22 + autonomie 6 + quiz 3 |
| 2:40 | 50 min | Configurer le projet pour l'imagerie | 5 | Démo 19 + guidé 18 + redémarrage 5 + contrôle 5 + quiz 3 |
| 3:30 | | Déjeuner (non compté) | | |
| 3:30 | 65 min | Ranger le projet : Content Browser, niveaux, nomenclature | 6 | Démo 22 + guidé 38 + quiz 5 |
| 4:35 | 70 min | Placer et manipuler des objets | 7 | Démo 21 + guidé 30 + autonomie 9 + contrôle 5 + quiz 5 |
| 5:45 | 15 min | Pause | | |
| 6:00 | 50 min | Atelier : la mise en place sur le plateau | 8 | Lancement 3 + autonomie 40 + quiz 2 + revue 5 |
| 6:50 | 10 min | Bilan et passerelle vers le chapitre 2 | | Collectif |
| 7:00 | | Fin | | |

Sur 6 h 30 : 15 minutes d'ouverture et 10 de bilan ; 17 minutes d'exposé ; 93 minutes de démonstration ; 146 minutes de pratique guidée, plus 15 minutes de redémarrage et de contrôles ; 60 minutes en autonomie, atelier compris ; 26 minutes de quiz ; 8 minutes de lancement et de revue d'atelier. Les pauses tombent à 10 h 40 et à 15 h 45.

## Avant la journée

### Les postes des apprenants

La préparation complète est dans **`_resources/TRL01-preparation-poste.md`**, la consigne unique de la semaine. Le formateur l'applique lui-même sur les postes de l'organisme ; sinon, elle est envoyée aux apprenants. Pour le jour 1, elle garantit :
- [ ] Unreal Engine 5.8 installé par le lanceur Epic Games et lancé une fois ; une carte RTX avec un pilote à jour ;
- [ ] le compte Epic personnel de l'apprenant, connecté au lanceur, et une connexion à Fab testée ;
- [ ] les dossiers `C:\TRL01\Projets\` et `C:\TRL01\Exercices\ch1\` à `ch6\`, hors OneDrive ;
- [ ] le projet `TRL01_PhotoStudio`, créé depuis *Automotive Product Design & Manufacturing > Photo Studio*, et ouvert une fois jusqu'au bout. Il fournit la ConceptCar avant le jour 1, et le cyclo à 3:30 ;
- [ ] le projet de base `TRL01_Imagerie`, extrait de `TRL01_ch1_projet.zip` dans `C:\TRL01\Projets\`, avec le dossier `ConceptCar` copié depuis `TRL01_PhotoStudio`, et ouvert une fois jusqu'à la fin de la compilation des shaders ; la ConceptCar est visible sur le plateau ;
- [ ] 7-Zip installé, pour les archives protégées de la Yaris (à partir du jour 2) ;
- [ ] aucun plugin activé, aucun réglage modifié dans `TRL01_Imagerie` : *USD Importer* et les unités sont des gestes du jour 1.

### Votre poste de démonstration

- La même préparation.
- Pour la démonstration de 0:15 : le navigateur de projets prêt, et un dossier jetable pour créer un projet depuis *Blank*. On peut s'arrêter après *Create*, ou supprimer le projet ensuite.
- Pour le vidéoprojecteur : *Editor Preferences > General > Appearance*, *Application Scale* (à vérifier), autour de 1,25.
- Votre navigation déjà réaffectée en `Z` `Q` `S` `D` : vous refaites la recette en démonstration à 1:55, sur la ligne *Forward* seulement.

### Le matériel de la salle

- Le paperboard, préparé avant l'arrivée :
  - **la règle du jour :** « Tapez l'unité dans le champ : `25mm`. Unreal compte en centimètres. » ;
  - **l'arborescence `TRL01/`** (Maps, Environment, Yaris, Echantillons, Materials, Textures, Decals, Lighting, Cinematics) ;
  - **les raccourcis du jour,** complétés au fil de la séance : clic droit + `Z` `Q` `S` `D`, `A` et `E`, `Alt` + clic gauche, `F`, `G`, `Alt + G`/`H`/`J`/`K`, `Ctrl + 1` puis `1`, `W` `E` `R`, `Ctrl + S`, `Ctrl + Alt + S`, `Ctrl + Shift + S`, `End`, `Ctrl + D`, `Ctrl + H`.
- Les post-it vert et rose des points de contrôle ; un minuteur.

## Ouverture · 0:00 (15 min)

- **Accueil et tour de table (8 min, validé).** Chacun dit son métier et ce qu'il produit aujourd'hui en images. **En solo :** l'apprenant présente son métier et ses attentes ; vous choisissez avec lui les exemples de son secteur pour la journée.
- **La semaine (4 min).** Le parcours d'un imageur, d'un point A à un point B. Les deux fils : le projet de base, sur lequel tout s'apprend, et la mise en situation sur de vraies données, la Yaris et des pièces CAO, minutée et annoncée.
- **Les visuels visés (3 min).** Les quatre images de fin de semaine (figures 1.1 à 1.4 de l'application) : la ConceptCar sur le plateau, en détail, de profil, au bord d'un parc.

**Point de contrôle :** chacun a ouvert l'application du support au chapitre 1.

## Section 1 · Du lanceur au projet de la semaine

Ancre `ch1_sec1_title` · 25 minutes, de 0:15 à 0:40.

### Notions prévues dans l'application

- Où l'on en est, et ce que l'on construit cette semaine : le projet de base, la ConceptCar, les quatre visuels ; la mise en situation, annoncée.
- Le lanceur Epic Games : *Library*, la version 5.8, *Launch*, *My Projects*.
- **Comment naît un projet (démonstration) :** *Automotive Product Design & Manufacturing > Blank*, *Project Location*, *Project Name*, *Create*. C'est exactement ainsi qu'est né le projet de base (version 3.1). Le projet de démonstration s'ouvre sur `Main` ; une phrase dit que le projet de base l'a retiré et démarre sur `L_Plateau`.
- **Ouvrir le projet de la semaine :** *Recent Projects*, ou *Browse...* vers `C:\TRL01\Projets\TRL01_Imagerie\TRL01_Imagerie.uproject`.
- Les chemins courts, hors OneDrive : `C:\TRL01\Projets\` et `C:\TRL01\Exercices\chN\`.
- La première ouverture et la compilation des shaders, faites pendant la préparation.
- **Ce que contient le projet de base :** `L_Plateau` (la `ConceptCar`, le `Mur`, le `Sol`, l'*HDRI Backdrop*, `PPV_Global`) ; `Content/ConceptCar/`, copié depuis `TRL01_PhotoStudio`, auquel on ne touche pas ; `TRL01/Maps/`, `TRL01/Environment/Plateau/`. Le plateau est déjà éclairé : le chapitre 4 explique comment.
- Le bloc ressource `TRL01_ch1_projet.zip`, pour une réinstallation.
- Rouvrir le projet.

### 0:15 · Ouvrir le projet (25 min)

**Vous montrez (8 min) :**
1. Le lanceur Epic Games, onglet *Unreal Engine*, *Library* : la version 5.8, *Launch*, et la liste *My Projects*.
2. **La démonstration de création (5 min au plus) :** le navigateur de projets, la catégorie *Automotive Product Design & Manufacturing*, *Blank*, sa description ; *Project Location*, *Project Name* ; le projet s'ouvre sur `Main`. « C'est ainsi qu'est né notre projet de base ; il a retiré `Main` et démarre sur `L_Plateau`. Il est déjà prêt sur vos postes : vous ne le créez pas. »
3. L'ouverture de `TRL01_Imagerie` : *Recent Projects*, ou *Browse...*.

**Ils font, en guidé (14 min) :**
1. *Launch* sous la version 5.8, puis l'ouverture de `TRL01_Imagerie`.
2. Le tour du projet : la ConceptCar devant le mur ; l'Outliner ; le Content Drawer ouvert sur `ConceptCar` et `TRL01`, sans rien modifier.

**Quiz (3 min) :** le quiz de la section 1. **En solo :** l'apprenant répond, puis commente sa réponse avec vous.

**Point de contrôle :** sur chaque écran, `L_Plateau` ouvert, la ConceptCar visible, titre `TRL01_Imagerie`.

**Points d'observation :**
- La ConceptCar absente, ou remplacée par un message d'asset manquant : le dossier `ConceptCar` n'a pas été copié au bon endroit. Fermez l'éditeur, refaites l'étape de la consigne, rouvrez.
- Une longue compilation de shaders : la première ouverture n'a pas été faite pendant la préparation. Laissez-la tourner ; la section 2 occupe l'attente.
- Un projet ouvert depuis un autre dossier (téléchargements) : fermez-le, et ouvrez celui de `C:\TRL01\Projets\`.

## Section 2 · Le temps réel au service de l'image

Ancre `ch1_sec2_title` · 30 minutes, de 0:40 à 1:10.

### Notions prévues dans l'application

- **Précalculé et temps réel.** Un moteur précalculé suit la lumière jusqu'à convergence ; un moteur temps réel affiche 30 à 60 images par seconde. Le budget d'une image : environ 16 ms à 60 i/s.
- **Lumen :** l'illumination globale et les réflexions, calculées en continu.
- **Le ray tracing matériel,** activé par le projet de base.
- **Nanite :** le principe ; la ConceptCar, environ 125 000 triangles, s'en passe ; le chapitre 2 l'active sur des pièces denses. La figure montre une pièce CAO du chapitre 2.
- **Le *Path Tracing* :** la référence précalculée intégrée.
- **L'architecture :** projet, assets, niveau, acteur, composant. L'exemple : la ConceptCar est un acteur qui utilise l'asset `SM_AutomotiveTP_Car` ; trois voitures seraient trois acteurs pour un seul maillage.
- Une règle : on ne déplace jamais un asset dans l'Explorateur. La copie du dossier `ConceptCar` pendant la préparation est la seule exception : un dossier complet, au même chemin, éditeur fermé.
- Une phrase : *Substrate* est actif dans le projet de base ; le chapitre 3 le présente.

### 0:40 · Exposé, démonstration et poste (30 min)

**Exposé illustré (12 min, collectif) :** précalculé et temps réel, Lumen, ray tracing, Nanite. **Ailleurs :** la revue de design d'un intérieur de cabine d'avion en temps réel ; la présentation d'un appareil électroménager sur un salon ; la mise au point de l'éclairage d'un quai de gare.

**Démonstration, puis poste (6 min) :**
1. Vous montrez : un *Cube* posé à côté de la voiture, mis à l'échelle en grand panneau blanc (*Scale* 3, 0.1, 2, à environ 1 m du flanc gauche, côté −Y : vers Y = −200 cm, Z = 100 cm). La carrosserie le reflète et reçoit sa lumière, aussitôt. « C'est Lumen. » Puis `Ctrl + Z`.
2. Vous montrez : le mode d'affichage *Path Tracing* : l'image converge en quelques secondes. Retour à *Lit*.
3. Ils font : un *Cube* glissé depuis *Place Actors* contre le flanc de la voiture, puis `Ctrl + Z`. On n'enregistre pas `L_Plateau`.

**Exposé (5 min) :** l'architecture, au paperboard.

**Sur poste (5 min) :** chacun ouvre `C:\TRL01\Projets\TRL01_Imagerie\` dans l'Explorateur Windows : le `.uproject`, `Config\`, `Content\` avec `ConceptCar\` et `TRL01\`, `Saved\`. La règle de l'Explorateur, et son exception.

**Quiz (2 min) :** les deux quiz de la section 2.

**Point de contrôle :** la ConceptCar revenue à sa place ; `L_Plateau` non marqué modifié.

**Points d'observation :**
- La voiture ne revient pas : plusieurs `Ctrl + Z`, ou rechargez le niveau sans enregistrer (*File > Open Level...*, `L_Plateau`, *Don't Save*).
- *Path Tracing* grisé ou noir : à noter, sans insister.

## Section 3 · L'interface de l'éditeur

Ancre `ch1_sec3_title` · 30 minutes, de 1:10 à 1:40.

### Notions prévues dans l'application

- La vue d'ensemble : la barre de menus, la barre d'outils principale, la vue 3D et sa barre, l'Outliner, *Details*, le Content Drawer et la barre d'état.
- **La barre d'outils principale** ; ce que l'on ignore : *Play*, *Blueprints*, *Platforms*.
- **L'Outliner** de `L_Plateau` : `ConceptCar`, `Mur`, `Sol`, l'*HDRI Backdrop*, `PPV_Global`.
- ***Details*** de la `ConceptCar` : son composant, *Transform*, ses cinq emplacements de matériau (`CarPaint`, `Plastic_Black_FullGloss` pour les vitrages, `Plastic_Black_Matte`, `Metal`, `TireRubber`), montrés sans les modifier.
- **Le panneau *Place Actors*** : *Basic* (*Empty Actor*), *Shapes*…
- **Les modes :** *Selection Mode* ; *Modeling* annoncé.
- **Les onglets** et *Window > Load Layout*.
- *Edit > Project Settings...* et *Edit > Editor Preferences...* : situés ici, expliqués à la section 5.

### 1:10 · Le tour de l'éditeur (30 min)

**Vous montrez (9 min) :** la figure annotée de l'application (figure 1.13) sert de carte. Sélectionnez la `ConceptCar` dans l'Outliner, puis dans la vue ; *Details* change. Fermez l'Outliner, retrouvez-le par *Window*. Ouvrez *Place Actors*. Ouvrez et refermez le Content Drawer. Rétablissez la disposition par *Window > Load Layout*.

**Ils font, en guidé (13 min) :**
1. Sélectionner `ConceptCar`, `Mur`, `PPV_Global` dans l'Outliner : lire le nom des composants en haut de *Details*.
2. Sur la `ConceptCar`, repérer la catégorie des matériaux et ses cinq emplacements, sans rien changer.
3. Ouvrir *Place Actors* et parcourir *Basic* et *Shapes*, sans rien placer.
4. Détacher l'onglet de l'Outliner, l'ancrer ailleurs, puis rétablir la disposition d'origine.
5. Situer *Edit > Project Settings...* et *Edit > Editor Preferences...*.

**Ils font, en autonomie (5 min) : la chasse aux panneaux.** *World Settings*, *Output Log*, la fenêtre *Plugins*, le sélecteur de mode, le bouton d'ajout rapide, le menu *Cinematics*.

**Quiz (3 min) :** le quiz de la section 3.

**Point de contrôle :** disposition d'origine ; *Place Actors* ouvert à gauche.

**Points d'observation :**
- Un panneau perdu : *Window*, puis son nom. En dernier recours, *Load Layout*.
- La ConceptCar déplacée par erreur en cliquant dans la vue : `Ctrl + Z`.
- Un matériau changé par erreur dans *Details* : `Ctrl + Z`. Les matériaux appartiennent au chapitre 3.

## Section 4 · Naviguer dans la vue 3D

Ancre `ch1_sec4_title` · 45 minutes, de 1:55 à 2:40, dans `L_Plateau`, sans l'enregistrer.

### Notions prévues dans l'application

- **Adapter le vol au clavier AZERTY (recette pour tous, validé).** *Edit > Editor Preferences...*, *Keyboard Shortcuts*, contexte *Viewport Navigation* : `Z` sur *Forward*, `Q` sur *Left*, `A` sur *World Down* ; accepter le remplacement des raccourcis en conflit. `S`, `D` et `E` restent en place. Les flèches restent un recours.
- **Le vol libre :** clic droit maintenu, puis `Z` `Q` `S` `D` ; `A` et `E` ; la molette règle la vitesse.
- **Sans clavier :** clic gauche glissé, clic du milieu glissé, molette.
- **Tourner autour de la ConceptCar :** `F`, puis `Alt` + clic gauche ; `Alt` + clic droit ; `Alt` + clic du milieu.
- **Les vues** et **les modes d'affichage** ; ***Game View* (`G`)** ; **la vitesse de la caméra** ; **les signets**.

### 1:55 · Naviguer (45 min)

**Étape 0, la réaffectation AZERTY (démo 2 min, guidé 5 min).** Vous montrez la recette sur la ligne *Forward*, puis les deux autres lignes. Ils font les trois lignes. Contrôle immédiat : clic droit maintenu, `Z` avance.

**Cycle A, se déplacer (démo 5 min, guidé 8 min).** Vous montrez le vol libre, les gestes sans clavier, puis `F` sur la `ConceptCar` et la rotation autour avec `Alt`. Ils font : le tour de la voiture, un détail de roue, puis le recul jusqu'au mur.

**Cycle B, vues et affichage (démo 4 min, guidé 5 min).** Vues orthographiques, *Lit*, *Unlit*, *Wireframe*, `G`. Ils font : vue de dessus de la voiture (`Alt + J`), *Wireframe*, retour en perspective et *Lit* ; `G` deux fois.

**Cycle C, vitesse et signets (démo 3 min, guidé 4 min, autonomie 6 min).** Ils font, en guidé : un signet 1 sur une vue d'ensemble. En autonomie : la consigne de l'encart (vue d'ensemble, trois quarts avant, profil ; le tour de la voiture ; le retour au signet 1).

**Quiz (3 min) :** le quiz de la section 4.

**Point de contrôle :** clic droit + `Z` avance ; `1`, `2` et `3` rappellent trois vues. On n'enregistre pas `L_Plateau` : les signets de l'atelier se posent dans `L_MiseEnPlace`.

**Points d'observation :**
- `Z` ne fait rien en vol : la réaffectation n'est pas validée, ou le clic droit n'est pas maintenu.
- `Z` seul (sans clic droit) déclenche *Surface Snapping* : c'est normal hors du vol (à vérifier).
- La caméra file trop vite : molette clic droit maintenu, ou menu de vitesse.
- Un acteur déplacé par mégarde : `Ctrl + Z`.

## Section 5 · Configurer le projet pour l'imagerie

Ancre `ch1_sec5_title` · 50 minutes, de 2:40 à 3:30.

### Notions prévues dans l'application

- ***Project Settings* ou *Editor Preferences*.**
- **Le constat des plugins :** ce que le projet de base active (*HDRIBackdrop*, *Movie Render Queue* et *Movie Render Queue Additional Render Passes*, *Sun Position Calculator*, *Modeling Tools Editor Mode*) et ce qui l'est dans tout projet (*Interchange*, *Fab*, *PCG*).
- **Activer ce qui manque (décision 4) :** le seul *USD Importer* (bêta), puis *Restart Now*. Les deux plugins Datasmith sont déjà actifs, hérités du modèle *MFG Blank* : on les constate. C'est la seule activation de la semaine.
- **Les unités :** *Display Units on Component Transforms* ; *Distance/Length* reste sur *Centimeters*.
- **L'espace de couleurs de travail :** *sRGB / Rec709*, gardé.
- **Le ray tracing matériel et la qualité de la vue :** *Support Hardware Ray Tracing*, *Use Hardware Ray Tracing when available* (constat) ; *Engine Scalability Settings*, *Screen Percentage*, *Show FPS*, *Realtime*.

### 2:40 · Configurer (50 min)

**A. Où vivent les réglages (démo 3 min).** Les deux fenêtres, côte à côte ; le dossier `Config` du projet. La réaffectation AZERTY de 1:55 est une préférence de l'éditeur.

**B. Les plugins (démo 4 min, guidé 6 min, redémarrage 5 min).** Vous montrez le constat (« HDRI », « Movie Render », « Sun Position »), puis « Datasmith » et « USD » : les trois cases, l'avertissement de version bêta, *Restart Now*. Ils font : le constat, les trois activations, un seul redémarrage.

**C. Les unités (démo 4 min, guidé 5 min).** La case ; puis sur la `ConceptCar`, `1.5m` dans *Location* Z : la voiture s'envole ; `Ctrl + Z`. Ils font le même essai avec `250mm`.

**D. L'espace de couleurs (démo 3 min, guidé 2 min).**

**E. Le ray tracing et la qualité de la vue (démo 5 min, guidé 5 min).** *Show FPS*, puis *Medium* et *Epic* : comparer.

**Quiz (3 min) ; contrôle (5 min) :** les réglages du projet s'enregistrent seuls ; `Config\DefaultEditor.ini` porte l'heure du réglage des unités.

**Point de contrôle :** *USD Importer* actif, à côté des plugins Datasmith du modèle ; *Location* de la `ConceptCar` en `cm`, à sa valeur d'origine ; qualité *Epic*.

**Points d'observation :**
- *Restart Now* oublié : les plugins ne sont pas chargés. Fermez et rouvrez le projet.
- Un plugin déjà actif à l'ouverture : la recette du projet de base aurait dû le laisser inactif. Constat, rien à faire.
- La ConceptCar restée en l'air : `Ctrl + Z` ; à défaut, rechargez `L_Plateau` sans enregistrer.

## Section 6 · Ranger le projet : Content Browser, niveaux et nomenclature

Ancre `ch1_sec6_title` · 65 minutes, de 3:30 à 4:35.

### Notions prévues dans l'application

- **Le Content Browser** et le **Content Drawer** ; *Show Engine Content* ; `Engine > BasicShapes`.
- **L'arborescence v3.1** : le projet de base l'a commencée (`Maps` avec `L_Plateau`, `Environment/Plateau`) ; on la complète : `Yaris/Polygonal`, `Echantillons`, `Materials` (`Master`, `Instances`, `Functions`, `Demo`), `Textures/LUT`, `Decals`, `Lighting` (`IES`, `HDRI`), `Cinematics`. `Environment/HalfDome` arrive avec le cyclo. `ConceptCar` et `InterchangePipeline` (les piles d'import du modèle) restent à côté de `TRL01`, tels quels. Plus de `Yaris/CAO` ni de `Lighting/Observation`.
- **La nomenclature :** la page d'Epic, les préfixes de base (`SM_`, `M_`, `MI_`, `T_`, `HDR_`, `LS_`, `BP_`) et les conventions de la formation (`L_`, `MF_`, suffixes de textures) ; « d'autres préfixes viendront avec les outils qui les utilisent » ; l'exception CAO (les pièces d'essai du NIST gardent leur nom ; la Yaris prend `SM_`) ; **le contenu d'Epic garde ses noms** (ConceptCar, `SM_HalfDome`) ; le suffixe **`_ORD`** des textures du décor du plateau, avec l'exemple réel de `Environment/Plateau` ; nom d'asset et nom d'acteur (`CAM_`, `PPV_`).
- **Les niveaux :** la méthode de la semaine (ouvrir `L_Plateau`, puis *Save Current Level As...*) ; *New Level...* et sa limite ; *Editor Startup Map*, déjà réglé sur `L_Plateau`.
- ***Migrate...*** : le cyclo de `TRL01_PhotoStudio`, pour le studio du chapitre 4 (`L_Studio`, décision 26).
- **Déplacer et renommer :** *Move Here* ; le contenu d'Epic n'est pas renommé ; le renommage s'exerce sur un dossier d'essai ; les redirecteurs ; *Update Redirector References*.

### 3:30 · Ranger le projet (65 min)

**A. Le Content Browser (démo 5 min, guidé 5 min).** Le Content Drawer, puis le Content Browser ancré ; *Show Engine Content* et `Engine/BasicShapes`.

**B. L'arborescence (guidé 8 min).** Les sous-dossiers à ajouter dans `TRL01`. Le paperboard donne la liste.

**C. La nomenclature (démo 5 min).** La page d'Epic, les conventions, puis le dossier `Environment/Plateau` comme exemple vivant. **Ailleurs :** `SM_Bogie_Moteur`, `MI_Peinture_Bleu_Mat`, `T_Siege_Tissu_N`, `L_Cockpit_Revue`.

**D. Les niveaux (démo 4 min, guidé 6 min).** *Open Level...* sur `L_Plateau` ; *Save Current Level As...* dans `TRL01/Maps`, `L_Decouverte`. Ils font la même chose, puis `Ctrl + S`.

**E. *Migrate...* (démo 4 min, guidé 10 min).** *File > Open Project...* > `TRL01_PhotoStudio` ; `SM_HalfDome` et `MI_HalfDomeFloor_Dark` ; *Asset Actions > Migrate...* (chemin à vérifier) ; destination `C:\TRL01\Projets\TRL01_Imagerie\Content` ; retour à `TRL01_Imagerie`. Dites à quoi il servira : le studio à éclairage artificiel du chapitre 4.

**F. Déplacer, renommer, nettoyer (démo 4 min, guidé 9 min).** `HalfDome` sur `TRL01/Environment`, *Move Here* ; les deux textures de `Studios/Models/Textures/Metal` dans `TRL01/Environment/HalfDome` ; aucun renommage du contenu d'Epic ; le renommage d'un dossier d'essai ; *Show Redirectors* ; *Update Redirector References* sur `Studios` ; suppression de `Studios`.

**Quiz (5 min) :** les deux quiz de la section 6.

**Point de contrôle :** `TRL01/` complet ; `TRL01/Maps/L_Decouverte` ouvert ; `TRL01/Environment/HalfDome/` contient `SM_HalfDome`, `M_HalfDomeFloor`, `MI_HalfDomeFloor_White`, `MI_HalfDomeFloor_Dark`, `T_FloorDark_Glossy_Roughness` et les deux textures de métal, sous leurs noms d'origine ; `Studios` n'existe plus.

**Corrigé :** les noms et les chemins du point de contrôle.

**Points d'observation :**
- *Migrate...* vers un mauvais dossier : la destination doit être le dossier `Content` du projet. Recommencez.
- Des assets migrés absents : `TRL01_Imagerie` était resté ouvert dans un autre éditeur. Fermez-le, rouvrez-le.
- Un déplacement fait dans l'Explorateur Windows : remettez les fichiers en place, puis refaites le déplacement dans l'éditeur.
- `Studios` refuse d'être supprimé : *Update Redirector References* d'abord.
- Un apprenant qui renomme une texture d'Epic : `Ctrl + Z`. Le contenu d'Epic garde ses noms.

## Section 7 · Placer et manipuler des objets

Ancre `ch1_sec7_title` · 70 minutes, de 4:35 à 5:45, dans `L_Decouverte`.

### Notions prévues dans l'application

- **Placer :** *Place Actors > Shapes* ; le bouton d'ajout rapide ; glisser un asset du Content Browser. Les formes du moteur mesurent **1 m** : leur échelle se lit en mètres. Pivot au centre (à vérifier pour le cône).
- **Sélectionner et nommer.**
- **Transformer :** `W`, `E`, `R`, `Espace` ; X rouge, Y vert, Z bleu ; les champs avec l'unité tapée ; le cadenas ; la flèche de remise à zéro ; *World* ou *Local* (`Ctrl + ²`, à vérifier).
- **Aimanter :** *Grid Snap*, *Rotation Snap*, *Scale Snap* ; `X` ; *Surface Snapping* (`Z`) ; `End`.
- **Le pivot :** `Alt` + glisser du bouton du milieu (à vérifier) ; *Pivot > Set as Pivot Offset* ; une phrase : pour la tournette de la ConceptCar au chapitre 6, on attache à un *Empty Actor* sur l'axe. **Ailleurs :** une porte de train, un volet d'aile, le couvercle d'un appareil.
- **Dupliquer, attacher, masquer, ranger :** `Ctrl + D`, `Alt` + glisser ; l'*Empty Actor* ; `Alt + B` ; `H` (à vérifier) et `Ctrl + H` ; les dossiers de l'Outliner ; `Ctrl + G` cité. L'encart *IMPORTANT* : un enfant hérite de l'échelle de son parent ; une voiture attachée à un podium mis à l'échelle se déformerait.

### 4:35 · Manipuler (70 min)

**A. Placer (démo 4 min, guidé 6 min).** Un *Cube* depuis *Place Actors* ; un *Cylinder* par l'ajout rapide ; `SM_HalfDome` glissé depuis le Content Browser, à l'écart du plateau, puis supprimé (`Suppr`). Ils font : un cube, un cylindre, une sphère ; chacun renommé.

**B. Transformer (démo 5 min, guidé 7 min).** `W`, `E`, `R`, `Espace` ; les champs : *Scale* `0.4` (une caisse de 400 mm), *Location* Z `200mm`. Sur la `ConceptCar` de `L_Decouverte` : une rotation de 45°, puis la flèche de remise à zéro. *World* et *Local*.

**C. Aimanter (démo 4 min, guidé 5 min).** Les trois aimantations, leurs pas ; `X` ; `End` ; *Surface Snapping* sur le sol du plateau.

**D. Le pivot (démo 3 min, guidé 4 min).** Sur un cylindre couché ; *Set as Pivot Offset* ; sa limite pour l'animation.

**E. Dupliquer, attacher, ranger (démo 5 min, guidé 8 min).** `Ctrl + D` et `Alt` + glisser ; un *Empty Actor* `Pile` ; l'attache ; `H` et `Ctrl + H` ; un dossier d'Outliner `Exercices`.

**Ils font, en autonomie (9 min) : la pile de caisses** (consigne de l'encart), à l'écart de la voiture.

**Quiz (5 min) :** les deux quiz de la section 7 (l'échelle d'un podium de 5,2 m ; la voiture et son podium qui tournent ensemble).

**Contrôle (5 min).**

**Point de contrôle :** `Caisse_A` *Scale* 0,4, Z 20 cm ; `Caisse_B` 0,3, Z 55 cm ; `Caisse_C` 0,2, Z 80 cm, *Rotation* Z 45° ; toutes enfants de `Pile` ; la `ConceptCar` de `L_Decouverte` revenue à sa rotation d'origine ; `L_Decouverte` enregistré.

**Points d'observation :**
- Une caisse de 40 m : *Scale* 40 au lieu de 0,4.
- `200mm` refusé : *Display Units on Component Transforms* n'est pas coché.
- La virgule au lieu du point.
- Une caisse qui saute de 10 cm en 10 cm : c'est *Grid Snap*.
- L'attache inversée : `Pile` glissé sur une caisse. Recommencez.

## Section 8 · Atelier : la mise en place sur le plateau

Ancre `ch1_sec8_title` · 50 minutes, de 6:00 à 6:50.

**Situation :** « Avant de présenter une voiture, on prépare sa mise en place : un podium qui tourne, quelques éléments de décor, des points de vue. »

**Nouveau :** aucune notion. L'atelier réinvestit les sections 4 à 7, sans lumière nouvelle, ni import, ni matériau. Le cyclo n'y entre pas : le studio se construit au chapitre 4, dans `L_Studio`.

### La mise en place (valeurs du texte, plausibles ; à recaler sur le plateau)

| Acteur | Forme | *Scale* | *Rotation* | *Location* | Parent |
|---|---|---|---|---|---|
| `Tournette` | *Empty Actor* | 1 | 0 | 0, 0, 0 : la ConceptCar est à l'origine, sans rotation (avant vers +X, flanc gauche vers −Y), pivot au sol, centré en largeur, à environ 12 cm du milieu en longueur | — |
| `Podium` | *Cylinder* | 5.2, 5.2, 0.1 | 0 | celle de `Tournette`, Z 50 mm ; 5,2 m de diamètre, car le coin le plus éloigné de la voiture passe à 2,53 m de l'axe | `Tournette` |
| `ConceptCar` | (l'acteur du plateau) | inchangée | inchangée | montée de 100 mm (le texte : Z `100mm` si elle valait 0) | `Tournette` |
| `Panneau_G`, `Panneau_D` (★) | *Cube* | 0.05, 1.2, 2.4 | Z ±30° | au sol (`End`), à environ 3,5 m du centre, de part et d'autre de la vue héros | — (dossier `MiseEnPlace`) |
| `Plot_1`, `Plot_2` (★★) | *Cylinder* | 0.3, 0.3, 0.9 | 0 | devant le podium, posés avec `End` | — |

Signets, aux places des caméras du chapitre 5 (décision 11, à recaler ; positions en cm, rotations en *Pitch* ; *Yaw*) : 1 héros = `CAM_Heros`, (813 ; −813 ; 55), (1 ; 128,5), trois quarts avant gauche bas, depuis la diagonale, à 11,5 m, à 50 mm, la voiture sur un tiers ; la caméra porte aussi un *Roll* de −4°, que le signet ne peut pas porter ; 2 profil = `CAM_Profil`, (100 ; −950 ; 72), (0 ; 90), face au flanc gauche, à hauteur de caisse ; 3 détail = `CAM_Detail`, (718 ; −425 ; 45), (−0,4 ; 150), vers la roue avant gauche ; 4 dessus = `CAM_Dessus`, (12 ; 0 ; 2 200), (−90 ; 90), au zénith. Le texte les décrit en distances, sans coordonnées : un signet se pose en vol, il ne se tape pas. Une phrase dit qu'un signet n'a pas de focale et que le chapitre 5 posera une vraie caméra à cette place.

### Déroulement

1. **Lancement (3 min).** Projetez la figure de la mise en place terminée (figure 1.48). Lancez le minuteur.
2. **Autonomie (40 min),** par paliers :
   - **le socle :** `L_MiseEnPlace` par *Save Current Level As...* depuis `L_Plateau` ; `Tournette` au centre de la voiture ; le podium ; la voiture montée de 10 cm ; l'attache ; la rotation de 45° puis le retour à 0 ; les quatre signets ; `Ctrl + S` ;
   - **★ :** les panneaux, posés avec `End` et tournés avec *Rotation Snap* ; le dossier d'Outliner `MiseEnPlace` ; *Game View* et le choix d'une vue héros ;
   - **★★ :** les deux plots, par duplication avec `Alt` ; le contrôle du centre de la tournette à 90° en vue de dessus ;
   - **★★★ :** la mise en place d'un objet de son secteur, en formes simples.
3. **Quiz (2 min) :** le quiz de la section 8.
4. **Revue (5 min).** Deux volontaires projettent leur mise en place, en *Game View*, sur leur signet héros. Questions : « Qu'est-ce qui tourne si l'on tourne `Tournette` ? Et si l'on déplace la `ConceptCar` seule ? » **En solo :** l'apprenant vous présente sa mise en place, puis fait lui-même les deux gestes et décrit ce qui bouge.

**Point de contrôle :** `L_MiseEnPlace` enregistré dans `TRL01/Maps` ; `Podium` et `ConceptCar` enfants de `Tournette` ; à 45°, la voiture reste centrée sur le podium ; quatre signets ; `L_Plateau` intact.

**Corrigé (par délégation) :** les cotes du tableau et la figure 1.48. Pas de niveau corrigé dans un paquet : le chapitre 2 n'a pas de paquet de secours, et l'atelier ne dépend d'aucun fichier.

**Points d'observation :**
- La voiture qui tourne en sortant du podium : `Tournette` n'est pas au centre de la voiture. Relisez la *Location* de la `ConceptCar`, déplacez `Tournette` (détachez d'abord).
- La voiture déformée après l'attache : elle a été attachée au podium au lieu de `Tournette`.
- La voiture qui s'enfonce dans le podium : elle n'a pas été montée de 10 cm.
- Les coins de la voiture qui dépassent du podium pendant la rotation : le podium a gardé 5 m au lieu de 5,2 m.
- `L_Plateau` enregistré par erreur avec la mise en place : prévenez le formateur ; la recette du projet de base le rétablit.

## Bilan et passerelle · 6:50 (10 min)

- **Trois questions (5 min) :**
  - « Comment tapez-vous 25 mm dans un champ de position ? »
  - « Comment crée-t-on un niveau de travail, et où le range-t-on ? »
  - « Pourquoi attacher la voiture à un *Empty Actor* plutôt qu'au podium ? »
  **En solo :** les trois questions en dialogue ; l'apprenant montre la réponse à l'écran.
- **Passerelle (3 min) :** « Demain, on importe : des fichiers à diagnostiquer, des pièces CAO, puis, en atelier, une vraie voiture de production, la Yaris. Elle prendra la place de la ConceptCar sur le plateau, dans `L_Yaris`. »
- **Dernier contrôle (2 min) :** *Save All* ; on ferme l'éditeur proprement.

## Les quiz

Onze quiz : un par section, deux pour les sections 2, 6 et 7. **En solo,** l'apprenant répond, puis explique sa réponse.

| Section | Question | Bonne réponse | Ce qu'il garantit pour la suite |
|---|---|---|---|
| 1 | Comment ouvrir `TRL01_Imagerie` demain matin ? | *My Projects*, *Recent Projects* ou le `.uproject` | Toute la semaine |
| 2 | Que calcule Lumen en continu ? | L'éclairage indirect et les reflets | Chapitre 4 |
| 2 | Quelle technologie affiche une pièce de plusieurs millions de triangles sans versions allégées ? | Nanite | Chapitre 2 |
| 3 | Un panneau a disparu : comment retrouver la disposition d'origine ? | *Window > Load Layout* | Toute la semaine |
| 4 | Comment enregistrer, puis rappeler une vue ? | `Ctrl + 1`, puis `1` | Chapitre 4 (vues de travail) |
| 5 | `25mm` est refusé dans *Location* : quel réglage cocher ? | *Display Units on Component Transforms* | Toute la semaine |
| 6 | Comment déplacer un matériau utilisé par plusieurs maillages ? | *Move Here*, puis *Update Redirector References* | Toute la semaine |
| 6 | Quel nom pour le niveau du studio ? | `L_Studio`, dans `TRL01/Maps` | Chapitre 4 |
| 7 | Quelle échelle pour un podium de 5,2 m × 10 cm à partir du *Cylinder* ? | `5.2, 5.2, 0.1` | Atelier |
| 7 | Comment faire tourner ensemble la voiture et son podium ? | Les attacher à un même *Empty Actor* au centre | Chapitre 6 (tournette) |
| 8 | On tourne `Tournette` : qu'est-ce qui tourne ? | La ConceptCar et le podium, autour du centre | Chapitre 6 |

## Les deux fils : ce que l'apprenant a en main

**Au début de la journée :** le poste préparé ; `TRL01_Imagerie` ouvert une fois, la ConceptCar sur le plateau ; `TRL01_PhotoStudio` sur le poste.

**À la fin de la journée,** le projet `C:\TRL01\Projets\TRL01_Imagerie\` :

| Élément | État |
|---|---|
| Préférences de l'éditeur | Navigation réaffectée en `Z` `Q` `S` `D` (pour tous les projets du poste) |
| Plugins | Ceux du modèle *MFG Blank*, Datasmith compris, plus *USD Importer* |
| *Project Settings* | *Display Units on Component Transforms* coché ; *Working Color Space* *sRGB / Rec709* ; ray tracing matériel actif ; Substrate actif |
| `Content/ConceptCar/` | Tel que copié, inchangé |
| `TRL01/Maps/L_Plateau` | Tel que livré, inchangé |
| `TRL01/Maps/L_Decouverte` | Bac à sable : pile de caisses, formes d'essai |
| `TRL01/Maps/L_MiseEnPlace` | La mise en place : tournette, podium, ConceptCar, signets |
| `TRL01/Environment/HalfDome/` | Le cyclo migré, sous ses noms d'origine, pour le chapitre 4 |
| `TRL01/` | L'arborescence complète |

**La mise en situation :** aucune activité au jour 1 ; le dossier `TRL01/Yaris/Polygonal` attend l'atelier du chapitre 2.

**Ce que le chapitre 2 en attend :** *USD Importer* actif, à côté des plugins Datasmith du modèle ; l'arborescence, dont `Yaris/Polygonal` et `Echantillons` ; la saisie avec unité ; la manipulation et l'attache à un *Empty Actor* ; *Save Current Level As* depuis `L_Plateau` pour créer `L_Yaris` et `L_Echantillons`.

## Les fichiers d'exercice

### Tableau des exercices et des corrigés

| Exercice ou atelier | Moment | Fichier de travail | Où se trouve le corrigé |
|---|---|---|---|
| Ouvrir le projet | 0:15 | `TRL01_Imagerie`, préparé avant le jour 1 | Le point de contrôle |
| Le temps réel | 0:40 | `L_Plateau`, non enregistré | Sans objet |
| L'interface | 1:10 | `L_Plateau` | Sans objet |
| Réaffectation, navigation, signets | 1:55 | Préférences du poste ; `L_Plateau` | Sans objet |
| Configurer | 2:40 | Le projet | Les valeurs du point de contrôle |
| Arborescence, niveaux | 3:30 | Le projet | Les chemins du point de contrôle |
| *Migrate*, déplacer, renommer | 3:30 | `TRL01_PhotoStudio` | Les chemins et les noms du point de contrôle |
| La pile de caisses | 4:35 | `L_Decouverte` | Les valeurs du point de contrôle |
| Atelier : la mise en place | 6:00 | `L_MiseEnPlace` | Les cotes du tableau et la figure 1.48 |

### `TRL01_ch1_projet.zip` (pour mémoire : produit par la recette du projet de base)

- **Contenu :** le projet `TRL01_Imagerie`, reconstruit à neuf depuis *MFG Blank* d'UE 5.8, sans `Content\ConceptCar\` ni aucun contenu Fab : `L_Plateau`, `TRL01/Environment/Plateau/`, `InterchangePipeline/` du modèle, les réglages du projet (ceux du modèle pour l'automobile, Substrate et Path Tracing actifs ; plugins du modèle actifs ; *USD Importer*, unités et clavier non réglés).
- **Rôle au chapitre 1 :** le point de départ de la journée, mis en place par la consigne de préparation ; le bloc ressource de la section 1 permet une réinstallation.
- **Production :** `tool/production/recette_projet_base.md` (hors de ce plan).
- **Le chapitre 2 n'a pas de paquet de secours :** on repart de ce projet, plus les gestes du jour 1 (navigation, plugins, unités, arborescence, cyclo), rappelés dans l'encart de la section 8.

## Les captures Unreal à prévoir

Toutes en emplacement réservé `assets/images/placeholder_<sujet>_unreal.jpg`, prises sur le projet de base après la recette, avec la ConceptCar du modèle d'UE 5.8. « Pleine » : pleine largeur ; « Côte » : côte à côte. Les figures 1.1 à 1.4 sont des rendus de fin de semaine, à produire avec les chapitres 5 et 6. Aucune capture de la Yaris au chapitre 1.

| Figure | Emplacement réservé | Ce qu'elle montre | Mise en page |
|---|---|---|---|
| 1.1 | `placeholder_plateau_remasterise_heros_unreal.jpg` | Le visuel visé en fin de semaine : la ConceptCar sur le plateau, en trois quarts avant, caméra basse, composée sur les tiers, au format 16:9 | Pleine |
| 1.2 | `placeholder_visuel_situation_exterieur_unreal.jpg` | Le visuel de situation : la ConceptCar garée au bord d'un parc, en ville, au format 16:9 | Pleine |
| 1.3 | `placeholder_plateau_remasterise_detail_unreal.jpg` | Le visuel de détail : la roue avant et son arche, sur la ConceptCar, à faible profondeur de champ, au format carré | Côte |
| 1.4 | `placeholder_plateau_remasterise_profil_unreal.jpg` | Le visuel de profil : la ConceptCar sur le plateau, à hauteur de caisse, à longue focale, le sommet du mur comme horizon, au format 16:9 | Côte |
| 1.5 | `placeholder_epic_launcher_library_unreal.jpg` | Le lanceur Epic Games, onglet Unreal Engine, page Library : la version 5.8 installée, son bouton Launch, et la liste My Projects avec TRL01_Imagerie | Côte |
| 1.6 | `placeholder_project_browser_mfg_blank_unreal.jpg` | Le navigateur de projets : la catégorie Automotive Product Design & Manufacturing, le modèle Blank sélectionné, l'emplacement et le nom du projet en bas | Pleine |
| 1.7 | `placeholder_shader_compiling_unreal.jpg` | La notification de compilation des shaders, en bas à droite de l'éditeur, avec le nombre de shaders restants | Côte |
| 1.8 | `placeholder_plateau_outliner_unreal.jpg` | Le niveau L_Plateau à l'ouverture : la ConceptCar devant le mur courbe, et à droite la liste des acteurs du niveau | Pleine |
| 1.9 | `placeholder_lumen_panneau_conceptcar_unreal.jpg` | Un grand panneau blanc posé à côté de la ConceptCar : la carrosserie le reflète et reçoit la lumière qu'il renvoie, aussitôt, sans aucun calcul préalable | Pleine |
| 1.10 | `placeholder_nanite_triangles_piece_cao_unreal.jpg` | Une pièce CAO dense du chapitre 2, vue avec le mode de visualisation des triangles de Nanite : chaque couleur est un groupe de triangles géré à part | Côte |
| 1.11 | `placeholder_lit_path_tracing_unreal.jpg` | La même vue en mode Lit, le temps réel, à gauche, et en mode Path Tracing, après quelques secondes de calcul, à droite | Côte |
| 1.12 | `placeholder_project_folder_explorer_unreal.jpg` | Le dossier du projet TRL01_Imagerie dans l'Explorateur Windows : le fichier .uproject, les dossiers Config, Content et Saved | Côte |
| 1.13 | `placeholder_editor_overview_annotated_unreal.jpg` | L'éditeur d'Unreal Engine 5.8 et ses zones numérotées : 1 la barre de menus, 2 la barre d'outils principale, 3 la vue 3D, 4 l'Outliner, 5 le panneau Details, 6 le Content Drawer, 7 la barre d'état | Pleine |
| 1.14 | `placeholder_main_toolbar_unreal.jpg` | La barre d'outils principale : l'enregistrement, le sélecteur de mode, l'ajout rapide et Cinematics à gauche ; Play, Platforms et Settings, que la formation n'utilise pas ou peu, à droite | Pleine |
| 1.15 | `placeholder_viewport_toolbar_unreal.jpg` | La barre d'outils de la vue 3D : outils de transformation et aimantations à gauche, point de vue, mode d'affichage et menu Show à droite | Côte |
| 1.16 | `placeholder_outliner_panel_unreal.jpg` | L'Outliner du niveau L_Plateau : la liste des acteurs, l'œil de chaque ligne et la barre de recherche | Côte |
| 1.17 | `placeholder_details_panel_unreal.jpg` | Le panneau Details de l'acteur ConceptCar : son composant en haut, la barre de recherche, la catégorie Transform, puis ses cinq emplacements de matériau | Côte |
| 1.18 | `placeholder_place_actors_panel_unreal.jpg` | Le panneau Place Actors, catégorie Shapes ouverte : Cube, Sphere, Cylinder, Cone et Plane | Côte |
| 1.19 | `placeholder_modes_menu_unreal.jpg` | Le sélecteur de mode ouvert, avec Selection Mode actif | Côte |
| 1.20 | `placeholder_window_load_layout_unreal.jpg` | Le menu Window, sous-menu Load Layout, pour revenir à la disposition d'origine des panneaux | Côte |
| 1.21 | `placeholder_keyboard_shortcuts_azerty_unreal.jpg` | Editor Preferences, page Keyboard Shortcuts, contexte Viewport Navigation : Forward sur Z, Left sur Q et World Down sur A | Côte |
| 1.22 | `placeholder_navigation_mouse_keyboard_unreal.jpg` | Les gestes de navigation : le vol libre avec le clic droit et les touches Z, Q, S, D, A, E ; les gestes à la souris seule ; la rotation autour d'un objet avec Alt, après F | Pleine |
| 1.23 | `placeholder_viewport_view_menu_unreal.jpg` | Le menu du point de vue de la vue 3D : Perspective, puis les vues orthographiques Top, Bottom, Left, Right, Front et Back | Côte |
| 1.24 | `placeholder_view_modes_menu_unreal.jpg` | Le menu des modes d'affichage de la vue 3D, avec Lit actif | Côte |
| 1.25 | `placeholder_camera_speed_unreal.jpg` | Le réglage de la vitesse de la caméra, dans la barre de la vue 3D | Côte |
| 1.26 | `placeholder_bookmarks_menu_unreal.jpg` | Le sous-menu Bookmarks de la vue 3D, avec trois signets enregistrés | Côte |
| 1.27 | `placeholder_plugins_window_unreal.jpg` | La fenêtre Plugins, avec la recherche Datasmith : Datasmith Importer et Datasmith CAD Importer sont déjà cochés | Pleine |
| 1.28 | `placeholder_plugin_usd_restart_unreal.jpg` | Le plugin USD Importer coché dans la fenêtre Plugins, et le message qui propose Restart Now | Côte |
| 1.29 | `placeholder_project_settings_units_unreal.jpg` | Project Settings, rubrique Editor, page Appearance : dans Units, Display Units on Component Transforms est coché | Côte |
| 1.30 | `placeholder_transform_units_unreal.jpg` | Les champs Location d'un acteur après la saisie de 250mm en Z : le champ affiche 25 cm | Côte |
| 1.31 | `placeholder_working_color_space_unreal.jpg` | Project Settings, page Rendering, rubrique Working Color Space, réglée sur sRGB / Rec709 | Côte |
| 1.32 | `placeholder_hardware_ray_tracing_settings_unreal.jpg` | Project Settings, page Rendering : Support Hardware Ray Tracing dans la rubrique Hardware Ray Tracing, et Use Hardware Ray Tracing when available dans la rubrique Lumen | Côte |
| 1.33 | `placeholder_engine_scalability_unreal.jpg` | Le panneau Engine Scalability Settings, sur Epic, et le compteur d'images par seconde affiché dans la vue 3D | Côte |
| 1.34 | `placeholder_content_drawer_unreal.jpg` | Le Content Drawer ouvert en bas de l'éditeur : l'arborescence à gauche, les assets du dossier sélectionné à droite, la recherche et les filtres en haut | Pleine |
| 1.35 | `placeholder_content_browser_settings_unreal.jpg` | Le menu Settings du Content Browser, avec Show Engine Content coché, et le dossier Engine/BasicShapes ouvert | Côte |
| 1.36 | `placeholder_trl01_folder_tree_unreal.jpg` | L'arborescence TRL01 complète dans le Content Browser, avec ses sous-dossiers, à côté du dossier ConceptCar | Côte |
| 1.37 | `placeholder_naming_plateau_unreal.jpg` | Le dossier TRL01/Environment/Plateau, nommé selon la nomenclature : le maillage SM_Plateau_Mur, le matériau M_Decor, ses instances MI_Plateau_Mur et MI_Plateau_Sol, et les textures T_Plateau_ suffixées | Côte |
| 1.38 | `placeholder_save_current_level_as_unreal.jpg` | La fenêtre Save Current Level As : le dossier TRL01/Maps sélectionné, le nom L_Decouverte saisi | Côte |
| 1.39 | `placeholder_migrate_dialog_unreal.jpg` | La liste des assets à migrer : SM_HalfDome, ses instances de matériau, son matériau parent et ses textures | Côte |
| 1.40 | `placeholder_move_here_menu_unreal.jpg` | Le menu qui s'ouvre après un glisser sur un dossier : Move Here pour déplacer, Copy Here pour copier | Côte |
| 1.41 | `placeholder_update_redirector_references_unreal.jpg` | Le menu contextuel du dossier Studios, avec la commande Update Redirector References | Côte |
| 1.42 | `placeholder_place_shapes_drag_unreal.jpg` | Un Cube glissé depuis la catégorie Shapes du panneau Place Actors vers la vue 3D | Côte |
| 1.43 | `placeholder_gizmos_translate_rotate_scale_unreal.jpg` | Les trois gizmos sur le même cube : déplacement à gauche, rotation au centre, échelle à droite. X en rouge, Y en vert, Z en bleu | Pleine |
| 1.44 | `placeholder_details_transform_units_unreal.jpg` | La catégorie Transform du panneau Details : Location en centimètres, Rotation en degrés, Scale avec son cadenas, et la flèche de remise à zéro | Côte |
| 1.45 | `placeholder_snapping_toolbar_unreal.jpg` | Les aimantations de la barre de la vue 3D, avec le menu des pas de Grid Snap ouvert | Côte |
| 1.46 | `placeholder_pivot_offset_menu_unreal.jpg` | Un cylindre couché, son pivot déplacé à une extrémité, et le menu contextuel Pivot avec Set as Pivot Offset | Côte |
| 1.47 | `placeholder_outliner_attach_hierarchy_unreal.jpg` | Dans l'Outliner, trois caisses attachées à un Empty Actor nommé Pile : elles s'affichent en retrait sous leur parent | Côte |
| 1.48 | `placeholder_mise_en_place_plateau_unreal.jpg` | La mise en place terminée dans le niveau L_MiseEnPlace : la ConceptCar sur son podium, deux panneaux de présentation de part et d'autre, en Game View | Pleine |
| 1.49 | `placeholder_mise_en_place_outliner_unreal.jpg` | La hiérarchie de la mise en place dans l'Outliner : Tournette porte le podium et la ConceptCar ; les panneaux sont rangés dans un dossier | Côte |
| 1.50 | `placeholder_mise_en_place_tournette_unreal.jpg` | La mise en place vue de dessus, après une rotation de 45° de Tournette : la ConceptCar et le podium ont tourné ensemble, autour du même centre | Côte |

## En cas de retard, et pour ceux qui avancent vite

### Si vous prenez du retard

| Ordre | Ce que l'on coupe | Ce que l'on garde |
|---|---|---|
| D'abord | La chasse aux panneaux (1:10) : démonstration seule | *Load Layout* |
| Ensuite | Le cycle C de la navigation : un seul signet | `Ctrl + 1` et `1` |
| Ensuite | La qualité de la vue (2:40, E) : démonstration seule | Le constat du ray tracing |
| Ensuite | Le renommage du dossier d'essai (3:30, F) : démonstration seule | Le déplacement et *Update Redirector References* |
| En dernier | L'atelier s'arrête au socle | La tournette, le podium, la voiture attachée, les signets |

**Ce qui ne saute jamais :** l'ouverture du projet de base ; la réaffectation AZERTY ; *USD Importer* ; *Display Units on Component Transforms* ; l'arborescence `TRL01/` ; *Save Current Level As* depuis `L_Plateau` ; *Migrate* du cyclo, que le chapitre 4 réutilise ; la saisie avec unité ; l'attache à un *Empty Actor*.

**Un apprenant très en retard** reprend avec le groupe : les niveaux du jour ne sont pas exigés par le chapitre 2, et les gestes de configuration se rattrapent en 15 minutes (encart de la section 8).

### Pour ceux qui avancent vite (défis et exercices complémentaires)

- Les paliers ★ et ★★ de l'atelier.
- **Les signets du vendredi (★★) :** les quatre signets de `L_MiseEnPlace`, préfiguration des quatre caméras du chapitre 5.
- **Un objet de votre secteur (★★★) :** un siège de train sur son socle tournant, une maquette de nacelle d'avion sur un présentoir, un appareil électroménager entre deux panneaux.
- **Les millimètres à l'écran (★) :** *Distance/Length* sur *Millimeters*.
- **La vitesse au juste (★) :** régler la vitesse de la caméra pour longer la voiture en deux secondes.
- Le rôle de copilote. **En solo :** sans objet.

## La coordination avec les chapitres voisins

### Contrôle face aux critères du découpage

| Critère | Où le plan y répond |
|---|---|
| 1. Durée | 6 h 30 de contenu, deux pauses de 15 minutes, 7 h de 0:00 à 7:00 |
| 2. Périmètre | Huit ancres. Ni import, ni matériau, ni éclairage : le plateau est seulement montré éclairé. La création d'un projet en démonstration seule |
| 3. Pas de redite | Lumen et Nanite : le principe ; leurs réglages restent aux chapitres 2 et 4 |
| 4. Continuité | Départ : le poste préparé, le projet de base. Fin : le projet équipé et rangé, le cyclo migré ; le chapitre 2 repart du projet, sans paquet |
| 5. Progression | Une notion par cycle, démonstrations de 10 minutes au plus, un atelier sans notion nouvelle, onze quiz |
| 6. Vérification des acquis | Les quiz seulement |
| 7. Rédaction | Vouvoiement, libellés anglais en italique, toute valeur avec son unité ; exemples « Ailleurs » hors automobile |
| 8. Captures | 50 emplacements réservés, sur le plateau et la ConceptCar ; aucune capture de la Yaris |
| 9. Défis | Paliers ★ à ★★★, qui servent aussi d'exercices complémentaires |
| 10. Petits groupes | Variante en solo pour le tour de table, les quiz, la revue de l'atelier, le bilan |
| 11. Deux fils | Le fil principal porte tout le chapitre ; la mise en situation est seulement annoncée |

### Ce que le chapitre 1 laisse aux autres

- **Chapitre 2 :** l'import ; le *Static Mesh Editor* sur la ConceptCar ; Nanite (activation, visualisation, limites) sur la pièce CTC-02 et la Yaris ; le mode *Modeling* ; `L_Yaris` et `L_Echantillons`.
- **Chapitre 3 :** les matériaux de la ConceptCar ; les emplacements sont seulement montrés dans *Details*.
- **Chapitre 4 :** l'éclairage du plateau, l'*HDRI Backdrop* ; le studio dans le cyclo (`L_Studio`) ; les signets sont enseignés ici.
- **Chapitre 5 :** les caméras ; les quatre signets de l'atelier les préfigurent.
- **Chapitre 6 :** la tournette de la ConceptCar dans `L_Plateau` (décision 10) ; l'atelier en fait le geste dans `L_MiseEnPlace`, avec le même nom `Tournette`.

### Ce que le chapitre 1 suppose ou propose aux voisins

- **La recette du projet de base :** *USD Importer* inactif, les unités et le clavier non réglés ; `L_Plateau` niveau de démarrage ; `Main` retiré ; `InterchangePipeline` gardé ; le contenu d'Epic sous ses noms ; les acteurs `ConceptCar`, `Mur`, `Sol`, `PPV_Global` ; la voiture sans rotation.
- **Chapitre 4 :** le cyclo migré au jour 1 dans `TRL01/Environment/HalfDome/`, sous ses noms d'origine, avec `MI_HalfDomeFloor_Dark` ajouté à la sélection.
- **Chapitre 6 :** le geste de la tournette est vu au jour 1 ; le chapitre 6 peut y renvoyer.
- **Paquets :** `L_Decouverte` et `L_MiseEnPlace` n'ont pas à figurer dans les paquets de secours des chapitres 3 à 6.

## Les points techniques vérifiés dans UE 5.8

Installation `C:\Program Files\Epic Games\UE_5.8`, version 5.8.4, lue sans rien lancer. Détail dans la note partagée `ch1-faits-verifies-UE58.md`.

- **La ConceptCar :** paquet partagé `Templates/TemplateResources/Standard/ConceptCar` : `Content/Car/SM_AutomotiveTP_Car`, `Content/Car/Assets/` (`MI_CarPaint`, `M_CarPaint`, `M_Glass`, `M_Metal`, `M_TireRubber`, `T_CarPaintFlakes_N`, `T_Smudges_R`), `Content/SampleScene/SampleLevel`. Le modèle *Photo Studio* le monte (`SharedContentPacks=(MountName="ConceptCar")` dans `TP_PhotoStudioBP/Config/TemplateDefs.ini`) : un projet de ce modèle a `/Game/ConceptCar/Car/`. Les emplacements de matériau sont ceux du point suivant (le nom de l'asset `M_Glass` ne correspond à aucun emplacement : les vitrages sont sur `Plastic_Black_FullGloss`).
- **Le modèle *Blank* MFG** (démonstration) : catégorie « Automotive / Product Design & / Manufacturing », modèle « Blank », `HiddenSettings=All`.
- **Photo Studio :** `SM_HalfDome` dépend de `MI_HalfDomeFloor_White`, `M_HalfDomeFloor`, `T_FloorDark_Glossy_Roughness` et de deux textures de `Studios/Models/Textures/Metal`.
- **Libellés de rendu** (`RendererSettings.h`) : *Support Hardware Ray Tracing*, *Use Hardware Ray Tracing when available*, *Working Color Space* (*sRGB / Rec709* par défaut, redémarrage requis).
- **Unités :** *Project Settings > Editor > Appearance > Units* ; la saisie avec unité dans *Location* exige *Display Units on Component Transforms*.
- **Plugins** (`.uplugin`) : *HDRIBackdrop* (nom affiché du plugin), *Movie Render Queue*, *Movie Render Queue Additional Render Passes* (`MoviePipelineMaskRenderPass`, bêta, nom confirmé par le chapitre 6), *Sun Position Calculator*, *Modeling Tools Editor Mode* ; Fab, PCG, Bridge, Light Mixer et Interchange actifs par défaut ; *Datasmith Importer*, *Datasmith CAD Importer*, *USD Importer* (bêta) inactifs par défaut.
- **La ConceptCar d'UE 5.8, faits relayés par la session principale** (lectures des chapitres 2 et 5) : environ 439 × 205 × 148 cm, environ 125 000 triangles, **pas en Nanite** ; cinq emplacements : `CarPaint`, `Plastic_Black_FullGloss` (les vitrages, opaques), `Plastic_Black_Matte`, `Metal`, `TireRubber`. Sur le plateau remasterisé (v3.1) : à l'origine, **sans rotation**, l'avant vers +X, le flanc gauche vers −Y ; pivot au sol, centré en largeur, à environ 12 cm du milieu en longueur ; coin le plus éloigné à 2,53 m de l'axe ; face intérieure du mur à environ 10 m sur les axes, 12 à 13 m sur les diagonales.
- **Le modèle *MFG Blank*, lu dans l'installation** (`Templates/TP_MFG_BlankBP/TP_MFG_BlankBP.uproject`) : il active DatasmithImporter, InterchangeEditor, DatasmithCADImporter, **DatasmithC4DImporter**, DataPrepEditor, VariantManager, SunPosition, HDRIBackdrop, PythonScriptPlugin, ModelingToolsEditorMode, MovieRenderPipeline, MoviePipelineMaskRenderPass et InterchangeAxF, et il **désactive explicitement SequencerScripting** (`"Enabled": false`). Le texte ne cite donc pas *Sequencer Scripting* parmi les plugins actifs.
- **Le *Path Tracing*** est actif dans le projet de base (`r.PathTracing=True`, relevé par le chapitre 6).
- ***Place Actors*** : *Basic* (*Empty Actor*), *Shapes* (*Cube*, *Sphere*, *Cylinder*, *Cone*, *Plane*).
- **Navigation au clavier** (contexte *Viewport Navigation*, réaffectable) : *Forward* `W`, *Backward* `S`, *Left* `A`, *Right* `D`, *World Up* `E`, *World Down* `Q`, *FOV Zoom Out* `Z`.
- **Commandes et raccourcis :** *Save Current Level* `Ctrl + S` ; *Save Current Level As...* `Ctrl + Alt + S` ; *Save All* `Ctrl + Shift + S` ; *Open Level...* `Ctrl + O` ; *Frame Selected* `F` ; *Game View* `G` ; *Perspective* `Alt + G`, *Front* `Alt + H`, *Top* `Alt + J`, *Left* `Alt + K` ; *Lit* `Alt + 4`, *Unlit* `Alt + 3`, *Brush Wireframe* `Alt + 2` ; *Realtime* `Ctrl + R` ; *Show FPS* `Ctrl + Shift + H` ; `W`, `E`, `R`, `Espace` ; *Toggle Current TRS Snap* `X` ; *Surface Snapping* `Z` ; *Snap to Floor* `End` ; *Attach Selected Actors* `Alt + B` ; *Show All* `Ctrl + H` ; signets `Ctrl` + chiffre, puis chiffre.
- ***Update Redirector References***, *Migrate...*, *Move Here*, *Show Redirectors*, *Show Engine Content* : libellés présents dans les sources et les chaînes de l'éditeur.

### À recaler sur le plateau (lecture du plateau et recette du projet de base)

1. La place et le pivot de la `ConceptCar` dans `L_Plateau` remasterisé : à l'origine, sans rotation, pivot au sol à environ 12 cm du milieu en longueur ; l'axe avant du maillage est à confirmer par la recette. `Tournette` en 0, 0, 0 et la voiture montée de `100mm`.
2. Le podium de 5,2 m de diamètre : coins de la voiture à 2,53 m de l'axe ; mur à environ 10,5 m. À confirmer à l'écran.
3. La place des panneaux (environ 3,5 m du centre, ±30°), à garder hors des quatre vues du chapitre 5 ; les positions des signets suivent celles des caméras de la décision 11, elles-mêmes à recaler.
4. Les noms exacts des acteurs de `L_Plateau` après la recette, dont celui de l'*HDRI Backdrop*.
5. L'aspect de la démonstration Lumen de 0:40 : un panneau blanc (*Cube*, *Scale* 3, 0.1, 2) à environ 1 m du flanc gauche de la voiture, côté −Y (vers Y = −200 cm) ; le reflet et la lumière renvoyée doivent se voir nettement sous le ciel de jour.

### À vérifier dans l'éditeur

1. Le navigateur de projets pour *Blank* MFG : seulement l'emplacement et le nom.
2. *File > New Level...* dans `TRL01_Imagerie` : ce qu'il propose.
3. Le mode *Path Tracing* (actif dans le projet, `r.PathTracing=True`) : son aspect avec Substrate sur la ConceptCar.
4. Le libellé exact de la disposition par défaut dans *Window > Load Layout*.
5. Le raccourci du Content Drawer et le bouton d'ancrage.
6. L'emplacement d'*Application Scale* dans *Editor Preferences*.
7. Le chemin du menu *Migrate...* (*Asset Actions*) et le contrôle de la destination.
8. La saisie `250mm` et `1.5m` dans *Location*, avec et sans la case.
9. `H` pour masquer la sélection.
10. Le geste du pivot temporaire et le chemin *Pivot > Set as Pivot Offset*.
11. Le pivot des formes du moteur (centre), en particulier du *Cone*.
12. Le glisser de la souris sur un champ de transformation.
13. **La réaffectation AZERTY :** la recherche « Viewport Navigation » ; le message de conflit ; `Z` en vol (*Forward*) et `Z` hors vol (*Surface Snapping*) ; `A` (*World Down*).
14. **`Ctrl + ²`** pour *Cycle Transform Coordinate System*.
15. L'emplacement du sous-menu *Bookmarks* dans la barre de la vue 3D.
16. La forme du message *Restart Now*, après l'activation d'*USD Importer*.
17. L'emplacement d'*Engine Scalability Settings* et de *Screen Percentage*.
18. Les menus de la barre de menus.
19. En vue orthographique : clic droit glissé pour déplacer, molette pour zoomer.
20. Le filtre *Show Redirectors*.
21. *Save Current Level As...* depuis `L_Plateau` : *HDRI Backdrop*, `PPV_Global` et la ConceptCar bien copiés dans le nouveau niveau.
22. Le libellé de la catégorie des matériaux dans *Details* de la `ConceptCar`, et l'affichage des noms d'emplacements.
23. Le renommage d'un dossier du Content Browser avec `F2`.

### À vérifier pour la consigne de préparation du poste

1. Les libellés des options d'installation du lanceur pour la 5.8 : *Templates and Feature Packs*, *Editor symbols for debugging*.
2. La recommandation de 32 Go de mémoire vive, sur la page des spécifications d'Epic pour UE 5.8.
3. L'espace disque : 36 Go mesurés pour le moteur ; le reste à mesurer sur un poste RTX après le jour 4.
4. L'extraction de `TRL01_ch1_projet.zip` par *Extraire tout...* de Windows : le dossier `TRL01_Imagerie` doit arriver directement dans `C:\TRL01\Projets\`, sans dossier intermédiaire.
5. L'ouverture de `TRL01_Imagerie.uproject` par double-clic : l'association à la version 5.8 du lanceur.

## Les points clés pour `course_data.dart`

| Section | Libellé court | Ancre |
|---|---|---|
| 1 | Du lanceur au projet TRL01_Imagerie | `ch1_sec1_title` |
| 2 | Temps réel et précalculé : Lumen, Nanite | `ch1_sec2_title` |
| 3 | L'interface de l'éditeur | `ch1_sec3_title` |
| 4 | Naviguer dans la vue 3D en AZERTY | `ch1_sec4_title` |
| 5 | Configurer le projet : plugins, unités, couleurs | `ch1_sec5_title` |
| 6 | Content Browser, niveaux et nomenclature | `ch1_sec6_title` |
| 7 | Placer et manipuler des objets | `ch1_sec7_title` |
| 8 | Atelier : la mise en place sur le plateau | `ch1_sec8_title` |

L'objectif du chapitre peut devenir : « Comprendre ce qui distingue le temps réel du rendu hors ligne, ouvrir et configurer le projet de la semaine, naviguer dans l'interface d'Unreal Engine et organiser ses assets dans le Content Browser. »

## Les décisions prises par délégation, les réponses du formateur et les questions ouvertes

### Réponses du formateur (2 décembre)

| Sujet | Réponse | Effet sur le chapitre 1 |
|---|---|---|
| Claviers | AZERTY uniquement | La réaffectation `Z` `Q` `S` `D`, recette pour tous (section 4) |
| Comptes Epic | Personnels uniquement | Dans la consigne de préparation |
| Effectif | De 5 à 8, parfois 1 ou 2 | Variantes en solo |
| Préparation des postes | Par le formateur, sinon par les apprenants avec une consigne | `TRL01-preparation-poste.md` |
| Tour de table | 8 minutes suffisent | Gardé, avec sa variante en solo |
| Logiciels d'appoint | Affinity ou GIMP ; DJV ou Blender | Dans la consigne |
| Défis | Ils servent aussi d'exercices complémentaires | Paliers ★ à ★★★ |

### Réponses du formateur, troisième tour (2 décembre au soir)

| Sujet | Réponse | Effet sur le chapitre 1 |
|---|---|---|
| Base de la formation | Le projet *CarRendering*, simple et léger, avec une voiture d'appoint | Tout le chapitre s'appuie sur `L_Plateau` et la ConceptCar ; le projet est fourni |
| Projet fourni | L'exception à la règle « des fichiers plutôt que des projets » est acceptée | `TRL01_ch1_projet.zip`, mis en place avant le jour 1 ; la création d'un projet devient une démonstration |
| Rôle de la Yaris | Le traitement de véritables données, en mise en situation | Annoncée à l'ouverture ; aucune activité au jour 1 |
| Support | Centré sur le projet de base et la ConceptCar | Captures redécrites sur le plateau ; aucune capture de la Yaris |
| Cyclo | À garder, studio à éclairage artificiel | *Migrate* gardé ; le cyclo sert au chapitre 4 |
| Donnée CAO parfaite | Abandonnée | L'exception CAO s'appuie sur les pièces du NIST |
| Julietta | Écartée | Sans effet |

### Réponses du formateur, quatrième tour (3 décembre)

| Sujet | Réponse | Effet sur le chapitre 1 |
|---|---|---|
| Les données | Travailler sur des données à jour d'UE 5.8 : un projet neuf, *CarRendering* comme référence, « une version remasterisée » | La démonstration de création depuis *MFG Blank* montre la naissance du projet de base ; seul *USD Importer* s'active au jour 1 ; `InterchangePipeline` dans l'arborescence |
| Le mur du plateau | Un carré fermé à coins arrondis, pas un arc ni un anneau | Le podium de 5,2 m reste loin du mur (environ 10 m) ; les panneaux de l'atelier tiennent dedans |
| Les cadrages | Des compositions de qualité photographique, pas seulement des vues simples | Les signets de l'atelier préfigurent les caméras composées du chapitre 5, décrits sans coordonnées |
| L'objectif | Des rendus photoréalistes de grande qualité | Les images visées de l'ouverture viendront des captures validées pendant la recette |
| Les vitres de la ConceptCar | Opaques, la voiture semble vide | Sans effet : le chapitre 1 ne touche pas aux matériaux |
| La recette | Déroulée par la session principale avec le MCP | Sans effet sur le texte |

### Décisions prises par délégation, à confirmer par le formateur

1. **L'ordre :** la réaffectation AZERTY ouvre la section 4 ; la navigation avant la configuration ; le rangement avant la manipulation.
2. **La démonstration de création :** 5 minutes au plus, dans la séquence de 0:15, sans faire créer de projet aux apprenants.
3. **La démonstration Lumen :** un grand panneau blanc posé près de la ConceptCar, puis `Ctrl + Z`. Le plateau n'a pas de soleil réglable, et le mur est trop loin pour un effet net.
4. **Les unités :** *Display Units on Component Transforms* coché au jour 1 ; affichage en centimètres.
5. **L'espace de couleurs :** constaté et gardé en *sRGB / Rec709*.
6. **Les niveaux :** `L_Plateau` n'est jamais enregistré modifié au jour 1 ; `L_Decouverte` et `L_MiseEnPlace` en naissent par *Save Current Level As...*.
7. ***Migrate*** **du cyclo,** rangé dans `TRL01/Environment/HalfDome/`, sans renommage : le contenu d'Epic garde ses noms. Le renommage s'exerce sur un dossier d'essai.
8. **L'atelier :** la mise en place sur le plateau, autour d'un *Empty Actor* `Tournette`, avec un podium de 5,2 m et la ConceptCar montée de 10 cm ; ni lumière, ni matériau, ni cyclo. Validé par la session principale.
9. **Le corrigé de l'atelier :** les cotes et la figure, sans fichier.
10. **Huit sections,** dont l'atelier.

11. **Version 3.1 :** la voiture sans rotation et `Tournette` en 0, 0, 0 ; le panneau de la démonstration Lumen côté −Y ; les signets décrits sans coordonnées ; `Materials/Demo` créé dès le jour 1 avec le reste de l'arborescence ; *Sequencer Scripting* non cité parmi les plugins actifs, puisque le modèle le désactive.

### Questions ouvertes pour le formateur

- Aucune question propre au chapitre 1. Les valeurs de l'atelier viennent de la lecture du plateau par le chapitre 5, à confirmer à l'écran.
