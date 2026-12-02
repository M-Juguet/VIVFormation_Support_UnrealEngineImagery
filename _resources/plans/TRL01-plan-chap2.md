# TRL01 · Chapitre 2 · Ingestion de données et géométrie : plan

TRL01 · Initiation à Unreal Engine pour l'imagerie · Unreal Engine 5.8, interface en anglais
Jour 2, journée complète · En présentiel, de 1 à 8 apprenants · Plan v3.1 du 3 décembre 2026, projet de base remasterisé

**Ce qui change en v3.1 (le projet de base remasterisé, 3 décembre) :**
- **Le projet de base** est reconstruit à neuf depuis le modèle *MFG Blank* d'UE 5.8. *Datasmith Importer* et *Datasmith CAD Importer* y sont actifs d'origine ; seul *USD Importer* est activé au jour 1. Le projet a les piles d'Interchange du modèle (`/Game/InterchangePipeline/`).
- **La ConceptCar est alignée sur X :** à l'origine, sans rotation, l'avant vers +X. La racine de la Yaris l'est aussi : son repère et celui du monde coïncident, et l'apprenant n'a plus rien à taper pour la placer. La tournette de démonstration va de 0° à 90°, puis revient à 0°.
- **Le reste ne change pas :** le ciel, l'exposition et le mur du plateau ne touchent pas aux gestes d'import.

**Ce qui changeait en v3 (depuis la v2) :**
- **Le fil principal est le projet de base.** Les gestes du jour s'apprennent sur des données simples et sur `L_Plateau` : la ConceptCar pour le *Static Mesh Editor* et Nanite, les cinq FBX à diagnostiquer et la roue USD pour l'import polygonal, la pièce CTC-02 du NIST pour la CAO.
- **La Yaris passe en mise en situation :** c'est l'atelier du jour, dans `L_Yaris`, né de `L_Plateau`. Son import est lancé juste avant le déjeuner et tourne pendant la pause.
- **La jante de concept est abandonnée :** son import, sa retessellation, son réimport, la fusion de ses écrous et son montage sur les roues disparaissent. Les jantes d'origine de la Yaris restent visibles.
- **La CAO repose sur le NIST seul :** CTC-02 en CATIA et en STEP ; le réimport se montre en changeant la tessellation.
- **La hiérarchie, les pivots et la fusion** se pratiquent sur la roue USD.
- **Les paquets :**
  - plus de paquet d'entrée : on repart de `TRL01_ch1_projet.zip` et de la recette du jour 1 ;
  - le paquet de fin est en deux parties, `TRL01_ch3_secours.zip` (public) et `TRL01_ch3_secours_yaris.7z` (protégé).
- **La ConceptCar d'UE 5.8 telle qu'elle est :** sans Nanite, à cinq emplacements de matériaux, son verre opaque. On la lit sans la modifier (décision 25) ; Nanite se pratique sur CTC-02 et sur la Yaris.

## En bref

- **Objectif du chapitre :** amener dans Unreal Engine des données 3D de plusieurs sources, polygonales et CAO, et les rendre propres et légères pour l'imagerie.
- **À la fin de la journée, l'apprenant sait :**
  - lire un asset dans le *Static Mesh Editor* ;
  - choisir le bon chemin d'import, Interchange ou Datasmith, selon le format ;
  - importer un FBX ou un USD sans erreur d'échelle, d'axe, de pivot ni de normales, et donner la recette d'export à un collègue qui travaille sous Blender ;
  - importer une CAO en CATIA ou en STEP, régler sa tessellation, lire sa hiérarchie et la réimporter ;
  - nettoyer et réparer : faire tourner une pièce sur son pivot, préparer le côté droit, fusionner, corriger un pivot ou des normales ;
  - activer Nanite, le contrôler, et traiter à part les pièces transparentes.
- **Format :** 6 h 30 de contenu, deux pauses de 15 minutes, soit 7 h, de 0:00 à 7:00. Le déjeuner, à 3:30, n'est pas compté.
- **Principe :** une notion nouvelle à la fois. Une démonstration de 10 minutes au plus, puis une pratique guidée, puis une pratique autonome. Les apprenants ne passent jamais plus de 15 minutes sans toucher la souris.
- **Les deux fils (règle 11 du découpage) :**
  - **le fil principal** porte toutes les notions : la ConceptCar et le plateau, les cinq FBX à diagnostiquer, la roue USD, la pièce CTC-02 du NIST ;
  - **la mise en situation** est l'atelier : la Yaris complète, importée, vérifiée, placée, rangée. C'est la seule activité Yaris du jour, et la seule de la semaine qui soit au cœur d'un chapitre : l'import est le sujet du jour. Elle est minutée et annoncée comme un travail de production ;
  - **l'exception du chapitre 2 (validé) :** les cinq fichiers à diagnostiquer et la roue USD, tirés de la Yaris, servent dès la section 1. L'archive protégée s'ouvre donc à l'ouverture du jour, avec le mot de passe. Le découpage étend ainsi la règle 11 (« Les règles de la mise en situation »), à la demande du formateur : les données de la Yaris servent aux exercices d'import et de traitement des données.
- **Les niveaux :**
  - `L_Plateau`, livré par le projet de base, qu'on lit sans le modifier ;
  - `L_Essai_Import`, pour les essais polygonaux ;
  - `L_Echantillons`, pour le NIST ;
  - `L_Yaris`, pour l'atelier.

  Les trois derniers naissent de `L_Plateau` par *File > Save Current Level As*. Ils gardent le plateau, son éclairage et `PPV_Global` ; on y supprime l'acteur de la ConceptCar. La lumière du plateau suffit pour juger la géométrie : l'éclairage appartient au chapitre 4.
- **Les matériaux :** ceux qui arrivent avec les fichiers sont provisoires. Ceux de la Yaris portent déjà les noms des emplacements du contrat ; le chapitre 3 les remplace tous. Les assets d'Epic (la ConceptCar) ne sont jamais modifiés (décision 25).
- **Les corrigés :** `L_Echantillons_Corrige` dans `TRL01_ch3_secours.zip`, et `L_Yaris_Corrige` dans `TRL01_ch3_secours_yaris.7z`, qui servent aussi de secours au chapitre 3. Le diagnostic a son corrigé dans le fichier lui-même : le rétroviseur « ok ».
- **Effectif :** de 1 à 8 apprenants. Chaque activité collective a sa variante en solo, en une phrase.

## La progression

### Ce que le chapitre reprend des chapitres précédents

| Déjà vu | Où | Ce que le chapitre 2 en fait |
|---|---|---|
| Le projet de base `TRL01_Imagerie`, son plateau `L_Plateau` et la ConceptCar | Chapitre 1 | Le point de départ du jour ; la ConceptCar lue dans le *Static Mesh Editor* |
| Les plugins d'import : *Datasmith Importer* et *Datasmith CAD Importer*, actifs d'origine dans le projet de base (modèle *MFG Blank*) ; *USD Importer*, activé au jour 1 | Chapitre 1 | Les trois servent aujourd'hui ; on vérifie seulement qu'ils sont actifs |
| La navigation en `Z` `Q` `S` `D` | Chapitre 1 | Le vol autour des pièces et de la Yaris |
| Les unités, la saisie avec unité (`75.8cm`) | Chapitre 1 | La lecture des dimensions et des positions importées |
| L'arborescence `TRL01/`, dont `Yaris/Polygonal` et `Echantillons`, et la nomenclature | Chapitre 1 | Le rangement des imports |
| Créer un niveau : ouvrir `L_Plateau`, puis *Save Current Level As* | Chapitre 1 | `L_Essai_Import`, `L_Echantillons`, `L_Yaris` |
| L'Outliner, *Details*, le Content Browser ; supprimer un acteur sans toucher à l'asset | Chapitre 1 | La lecture d'une hiérarchie importée ; la ConceptCar retirée des niveaux d'essai |
| Les transformations, le pivot temporaire, l'attache, la duplication (`Ctrl + D`) | Chapitre 1 | Le pivot permanent d'un asset ; la copie d'une roue pour le côté droit |
| Les modes d'affichage (*Lit*, *Wireframe*) | Chapitre 1 | Le contrôle de la tessellation |
| Nanite et Lumen, présentés en théorie | Chapitre 1 | Nanite mis en pratique |

### Une notion nouvelle à la fois

Chaque ligne passe par la démonstration, la pratique guidée, puis la pratique autonome, avant la suivante.

| Séquence | La notion nouvelle | Elle s'appuie sur |
|---|---|---|
| Ouverture | L'extraction d'une archive protégée | Le dossier d'exercices |
| Lire un asset | Le *Static Mesh Editor* : triangles, *Approx Size*, *Material Slots*, *Nanite Settings* ; ne jamais enregistrer un asset d'Epic | Le Content Browser |
| Deux chemins, un premier FBX | Interchange et Datasmith ; la fenêtre d'import d'Interchange | Le *Static Mesh Editor* |
| Échelles et axes | *Convert Scene Unit*, *Offset Uniform Scale*, *Convert Scene*, *Force Front X Axis* | La fenêtre d'import |
| Pivots et normales | *Bake Meshes* ; *Recompute Normals* ; reconnaître des normales inversées | La fenêtre d'import, le pivot temporaire |
| La recette Blender | Les réglages d'export de Blender | Les réglages précédents |
| USD et *Import Into Level* | *Import Into Level* ; USD, *metersPerUnit*, *upAxis* | La fenêtre d'import |
| Un import Datasmith | La fenêtre de Datasmith, la Datasmith Scene ; CATIA | Les deux chemins d'import |
| La tessellation | *Chord Tolerance*, *Normal Tolerance*, *Max Edge Length* ; la retessellation | La vue *Wireframe* |
| Le réimport | *Reimport* avec une autre tessellation ; ce que le réimport garde | La Datasmith Scene |
| Lancer l'import de la Yaris | Aucune : *Import Into Level* réinvesti | *Import Into Level*, *Save Current Level As* |
| STEP AP242 | Le format d'échange ; ce qu'il faut demander | L'import Datasmith |
| Alias, à la demande | *Stitching Technique* | L'import Datasmith |
| La hiérarchie et les pivots | Le pivot d'un ensemble sans rotation propre ; *Select All Descendants* ; le côté droit tourné de 180° | L'attache et la duplication (chapitre 1) |
| Réparer un asset | Le Modeling Mode : *Edit Pivot*, *Normals*, *Bake Transform* ; l'échelle 1 | Les défauts diagnostiqués le matin |
| Fusionner et ranger | *Merge Actors* et son *Pivot Type* | L'Outliner, le Content Browser |
| Nanite : voir et activer | L'activation de Nanite et sa visualisation | Le *Static Mesh Editor*, les modes d'affichage |
| Limites et repli | Ce que Nanite ne dessine pas ; le maillage de repli | L'activation de Nanite |
| Atelier | Aucune | Sections 1 à 4 |

## Le minutage

| Horaire | Durée | Séquence | Section | Modalité |
|---|---|---|---|---|
| 0:00 | 15 min | Ouverture, check-up et extraction de l'archive | | Collectif 6 min + sur poste 9 min |
| 0:15 | 15 min | Lire un asset : la ConceptCar dans le *Static Mesh Editor* | 1 | Démo 5 min + guidée 8 min + autonomie 2 min |
| 0:30 | 25 min | Deux chemins d'import, un premier FBX : le rétroviseur | 1 | Démo 8 min + guidée 12 min + autonomie 5 min |
| 0:55 | 20 min | Échelles et axes | 1 | Démo 7 min + guidée 8 min + autonomie 5 min |
| 1:15 | 20 min | Pivots et normales | 1 | Démo 7 min + guidée 10 min + quiz 3 min |
| 1:35 | 15 min | Pause | | |
| 1:50 | 10 min | La recette d'export de Blender | 1 | Démo 6 min + quiz 4 min |
| 2:00 | 20 min | *Import Into Level* et USD : la roue | 1 | Démo 6 min + guidée 10 min + autonomie 2 min + quiz 2 min |
| 2:20 | 25 min | Un import Datasmith : CTC-02 depuis CATIA | 2 | Démo 10 min + guidée 12 min + autonomie 3 min |
| 2:45 | 20 min | La tessellation | 2 | Démo 7 min + guidée 10 min + autonomie 3 min |
| 3:05 | 15 min | Le réimport | 2 | Démo 5 min + guidée 7 min + quiz 3 min |
| 3:20 | 10 min | Mise en situation : lancer l'import de la Yaris | Atelier | Guidée 10 min ; l'import tourne pendant le déjeuner |
| 3:30 | | Déjeuner (non compté) | | |
| 3:30 | 20 min | Le même modèle en STEP AP242 | 2 | Démo 6 min + guidée 11 min + quiz 3 min |
| 3:50 | 10 min | Alias à la demande, données des apprenants, défi | 2 | Démo 5 min ou autonomie, + autonomie 5 min |
| 4:00 | 25 min | La hiérarchie et les pivots : la roue USD | 3 | Démo 8 min + guidée 12 min + autonomie 3 min + quiz 2 min |
| 4:25 | 25 min | Réparer un asset : le Modeling Mode | 3 | Démo 9 min + guidée 12 min + autonomie 4 min |
| 4:50 | 15 min | Fusionner et ranger | 3 | Démo 5 min + guidée 8 min + quiz 2 min |
| 5:05 | 15 min | Pause | | |
| 5:20 | 20 min | Nanite : voir et activer | 4 | Démo 7 min + guidée 10 min + autonomie 3 min |
| 5:40 | 15 min | Limites et maillage de repli | 4 | Démo 6 min + autonomie 6 min + quiz 3 min |
| 5:55 | 55 min | Atelier · La Yaris en production | Atelier | Lancement 3 min + autonomie 47 min + revue 5 min |
| 6:50 | 10 min | Tour des postes, bilan et passerelle | | Collectif |
| 7:00 | | Fin | | |

**Répartition :** ouverture 15 minutes ; section 1, 110 minutes ; section 2, 90 minutes ; section 3, 65 minutes ; section 4, 35 minutes ; atelier 65 minutes (10 avant le déjeuner, 55 en fin de journée) ; bilan 10 minutes. Total : 390 minutes de contenu, plus 30 minutes de pause, soit 420 minutes.

**Le temps libéré par la jante de concept** va à l'atelier de la Yaris (65 minutes, contre 40 en v2) et à la CAO du NIST, qui occupe toute la section 2 (90 minutes) : CATIA, tessellation, réimport et STEP sur la même pièce.

**Les pauses et le déjeuner :**
- **la pause du matin,** à 1:35, après les pivots et les normales ;
- **le déjeuner :** l'import de la Yaris, lancé à 3:20, tourne pendant la pause de midi. Personne n'attend devant une barre de progression ;
- **la pause de l'après-midi,** à 5:05, sépare les réparations de Nanite.

**Pratique autonome :** environ 85 minutes, dont 47 dans l'atelier. Les pratiques guidées ajoutent environ 140 minutes de manipulation. Les démonstrations durent 10 minutes au plus.

**Les 10 minutes de 3:50 :**
- **si un apprenant a demandé Alias,** le formateur, qui l'a installé, fait l'encart en démonstration ;
- **sinon,** chacun importe ses propres données s'il en a apporté, ou fait le défi de la section 2 ;
- **en cas de retard,** c'est la marge de la journée.

## Avant la journée

### Les postes des apprenants

- [ ] Le projet `TRL01_Imagerie` s'ouvre sur `L_Plateau`, avec la ConceptCar, et les trois plugins d'import sont actifs : les deux de Datasmith d'origine, *USD Importer* depuis le jour 1. Sinon : `TRL01_ch1_projet.zip`, la ConceptCar recopiée depuis `TRL01_PhotoStudio`, puis la recette du jour 1 (*USD Importer*, le cyclo). Il n'y a pas de paquet d'entrée propre au chapitre 2.
- [ ] La navigation est réaffectée en AZERTY (chapitre 1).
- [ ] Les fichiers du chapitre sont copiés dans le dossier d'exercices de la semaine, **hors du projet et hors de OneDrive** : `C:\TRL01\Exercices\ch2\`. La Datasmith Scene retient le chemin du fichier source : ce dossier ne doit plus bouger de la semaine.
- [ ] 7-Zip est installé (consigne de préparation) : l'archive de la Yaris s'ouvre avec lui. Sur un poste préparé par le formateur, l'archive peut être déjà copiée, mais elle n'est extraite qu'en séance, avec le mot de passe.
- [ ] Au moins 10 Go libres sur le disque du projet : la Yaris préparée pour Nanite pèse lourd (volume exact à mesurer à la production).
- [ ] Aucun poste n'a besoin d'Alias ni de CATIA.
- [ ] Les apprenants qui travaillent avec CATIA, Alias ou un autre logiciel de CAO ont apporté, s'ils le souhaitent, un fichier d'essai non confidentiel (consigne de préparation). Les données Alias s'apportent en STEP, exporté depuis Alias avant la formation : le `.wire` ne s'importe que sur un poste où Alias est installé.

### Votre poste de démonstration

- **Le projet :** `TRL01_Imagerie` à l'état de fin du chapitre 1, et une copie à l'état de fin du chapitre 2 (paquets `TRL01_ch3_secours.zip` puis `TRL01_ch3_secours_yaris.7z`), pour l'ouverture et les points de contrôle.
- **La Yaris déjà importée** dans une copie de `L_Yaris` : si un import échoue pendant le déjeuner, l'apprenant suit l'atelier sur votre écran le temps de le relancer.
- **Alias Surface :** installé seulement si un apprenant l'a demandé. Préparez alors un `.wire` de votre choix : aucun fichier Alias n'est fourni dans nos paquets.
- **Blender 5.3** ouvert sur un fichier quelconque, pour montrer la fenêtre d'export FBX. Ce n'est qu'une démonstration : les apprenants n'ont pas besoin de Blender.

### Les fichiers à copier dans `C:\TRL01\Exercices\ch2\`

| Fichier | Contenu | Fiche |
|---|---|---|
| `TRL01_ch2_yaris.7z` | L'archive protégée, à extraire en séance avec le mot de passe. Elle contient les fichiers marqués ↳ | I |
| ↳ `TRL01_ch2_diag_retro_ok.fbx`, `_retro_echelle`, `_retro_y_up`, `_retro_normales`, `TRL01_ch2_diag_roue_pivot.fbx` | Les cinq FBX à diagnostiquer : le rétroviseur gauche de la Yaris (sain, échelle, Y-Up, normales inversées) et sa roue avant gauche au pivot décalé | C |
| ↳ `TRL01_ch2_roue.usd` | La roue avant gauche, en USD, en Y-Up, avec sa racine `Roue_USD` | D |
| ↳ `TRL01_ch2_yaris.fbx` | La Yaris complète, préparée, pour l'atelier | B |
| `TRL01_ch2_nist_catia.zip` | La pièce CTC-02 du NIST, en CATPart et en STEP AP242 | F |

**En option**, pour le défi ★★ de l'atelier : `TRL01_ch2_nist_step.zip` (fiche G). Le formateur garde les paquets de fin `TRL01_ch3_secours.zip` et `TRL01_ch3_secours_yaris.7z` (fiche H).

**La diffusion de la Yaris (validé) :** les fichiers qui contiennent la Yaris ne vont jamais sur le dépôt public.
- **Les archives :** `TRL01_ch2_yaris.7z` et `TRL01_ch3_secours_yaris.7z` sont des archives 7z chiffrées en AES-256, noms de fichiers compris.
- **Le mot de passe :** un seul pour la semaine, donné par le formateur en séance, jamais écrit dans l'application ni dans le dépôt.
- **L'hébergement (validé) :** le dossier des archives protégées du Google Drive de la formation. Le lien provisoire `https://drive.google.com/drive/folders/TRL01_YARIS_A_DEFINIR` est à remplacer le jour venu.
- **Le reste** est dans la release publique `exercices` : les échantillons du NIST, `TRL01_ch1_projet.zip` et `TRL01_ch3_secours.zip`.

### Le matériel de la salle

- Les post-it vert et rose des points de contrôle.
- **Le paperboard des raccourcis et des chemins du jour :**
  - *Import* du Content Browser ;
  - *File > Import Into Level* ;
  - *Create > Datasmith > File Import* ;
  - `Alt + 2` (*Wireframe*) et `Alt + 4` (*Lit*) ;
  - `F` pour cadrer la sélection ;
  - `Ctrl + Maj + D` (*Select All Descendants*) ;
  - le chemin du Modeling Mode, depuis le menu des modes.

## Ouverture · 0:00 (15 min)

**Où l'on en est (6 min, collectif) :**
- Le chapitre 1 a ouvert et équipé le projet de base. Sur le plateau, la ConceptCar. Aujourd'hui, des données arrivent de l'extérieur.
- Projetez `L_Echantillons_Corrige`, puis `L_Yaris_Corrige` : la pièce du NIST en vue *Triangles*, puis la Yaris posée sur le plateau. « Les gestes s'apprennent sur des données simples ; en fin de journée, vous préparez une vraie voiture de production. »
- Le travail d'un imageur commence presque toujours par des fichiers qui ne viennent pas de lui : la maquette numérique d'une rame de train, le modèle polygonal d'une cabine d'avion, la CAO d'un appareil électroménager.
- **Les données de la Yaris :** des données de production d'un constructeur, préparées pour la formation. Elles arrivent dans une archive protégée et restent dans la salle. Donnez le mot de passe de la semaine, de vive voix ou au tableau le temps de l'extraction.

**Le check-up et l'extraction (9 min, sur poste) :**
1. le projet s'ouvre sur `L_Plateau`, avec la ConceptCar, et les dossiers `TRL01/Yaris/Polygonal` et `TRL01/Echantillons` existent ;
2. les plugins *Datasmith CAD Importer* et *USD Importer* sont actifs ;
3. la navigation `Z` `Q` `S` `D` fonctionne ;
4. les fichiers du jour sont dans `C:\TRL01\Exercices\ch2\`. L'archive `TRL01_ch2_yaris.7z` est extraite avec 7-Zip (*Extraire les fichiers...*, destination `C:\TRL01\Exercices\ch2\`, le mot de passe) : sept fichiers.

Un projet absent ou abîmé ? `TRL01_ch1_projet.zip`, la ConceptCar recopiée, la recette du jour 1 (*USD Importer*, le cyclo).

**Point de contrôle :** un post-it vert sur chaque écran. **En solo :** le formateur fait le check-up avec l'apprenant, au même rythme.

## Section 1 · Import polygonal : FBX et USD

Ancre `ch2_sec1_title` · 110 minutes, de 0:15 à 2:20, pause comprise · Niveaux `L_Plateau`, puis `L_Essai_Import`

**Prérequis déjà vus :** le Content Browser, les dossiers et la nomenclature ; *Save Current Level As* depuis `L_Plateau` ; *Details* et la saisie avec unité ; la navigation (chapitre 1).

### Notions prévues dans l'application

- Le *Static Mesh Editor* : triangles et sommets, *Approx Size*, *Material Slots*, *Nanite Settings* ; ne jamais enregistrer un asset d'Epic.
- Les deux chemins d'import : Interchange (*Import*, *File > Import Into Level*) et Datasmith (*Create > Datasmith > File Import*) ; le tableau des formats.
- La fenêtre *Interchange Pipeline Configuration* : rubriques, menu `…` du traducteur FBX, *Asset Name*.
- L'échelle : *Convert Scene Unit*, *Offset Uniform Scale* ; l'échelle 1 des acteurs.
- Les axes : *Convert Scene*, *Force Front X Axis*.
- Le pivot : *Bake Meshes* ; un pivot laissé à l'origine du modèle complet.
- Les normales : *Recompute Normals* ; les normales inversées.
- La recette d'export de Blender.
- *Import Into Level* ; USD : *metersPerUnit*, *upAxis* ; *USD Stage* cité.

### 0:15 · Lire un asset : la ConceptCar dans le Static Mesh Editor (15 min)

**Nouveau :** le *Static Mesh Editor*. **Déjà vu :** le Content Browser.

**Démonstration (5 min) :**
- **L'ouverture :** `ConceptCar/Car/SM_AutomotiveTP_Car`, double-clic.
- **Ce qu'on lit :**
  - environ 125 000 triangles ;
  - *Approx Size*, environ 439 × 205 × 148 cm ;
  - cinq *Material Slots* ;
  - *Nanite Settings* : *Enable Nanite Support* décoché.
- **La règle :** on regarde, on ne modifie rien, on ferme avec *Don't Save* si l'éditeur le demande (décision 25).
- **L'annonce :** « Vous lirez chaque import de la même façon. »

**Pratique guidée (8 min) :** la même lecture, puis la fermeture sans enregistrer.

**Autonomie (2 min) :** sélectionner l'acteur `ConceptCar` sur le plateau, lire sa *Location* et sa *Rotation* : 0 partout, l'avant vers +X. La Yaris de l'atelier arrivera dans le même repère.

**Point de contrôle :** chacun dit la taille de la voiture et son nombre de triangles.

### 0:30 · Deux chemins d'import, un premier FBX : le rétroviseur (25 min)

**Nouveau :** les deux chemins d'import ; la fenêtre d'Interchange. **Déjà vu :** le *Static Mesh Editor*, *Save Current Level As*.

**Démonstration (8 min) :**
- **Les trois entrées** et le tableau des formats.
- **Le niveau d'essai :** `L_Essai_Import` depuis `L_Plateau`, acteur ConceptCar supprimé (« l'asset reste intact »), dossier `Yaris/Polygonal/Essais/`.
- **L'import de `TRL01_ch2_diag_retro_ok.fbx` :**
  - la fenêtre d'Interchange : la pile de pipelines, *Basic Layout*, les rubriques ;
  - *Build Nanite*, annoncé pour la section 4 ;
  - le menu `…` du traducteur FBX ;
  - *Asset Name* `SM_Retro_OK`.
- **Le contrôle :** *Approx Size* dans le *Static Mesh Editor*, environ 24 × 32 × 21 cm. Posé à la *Location* 0, le rétroviseur garde sa place dans le repère de la voiture : c'est l'annonce de *Bake Meshes*.

**Pratique guidée (12 min) :** la même chose.

**Autonomie (5 min) :** poser le rétroviseur à la *Location* 0, voler autour, dire où il est par rapport à l'origine.

**Point de contrôle :** `SM_Retro_OK` dans `Essais`, posé à gauche de l'origine.

### 0:55 · Échelles et axes (20 min)

**Nouveau :** *Convert Scene Unit*, *Offset Uniform Scale*, *Convert Scene*, *Force Front X Axis*. **Déjà vu :** la fenêtre d'import.

**Démonstration (7 min) :**
- **L'unité :** le rétroviseur réimporté sous le nom `SM_Retro_Essai`, *Convert Scene Unit* décoché, arrive cent fois trop petit.
- **Un fichier écrit trop petit :** `_echelle`. *Offset Uniform Scale* à 100 dépanne ; le vrai remède est un nouvel export.
- **La règle de l'échelle 1** des acteurs.
- **Les axes :** `_y_up` sans *Convert Scene*. *Force Front X Axis* est à laisser décoché avec la recette du chapitre.

**Pratique guidée (8 min) :** les deux fichiers fautifs, puis leur correction.

**Autonomie (5 min) :** les deux rétroviseurs corrigés à côté de `SM_Retro_OK`.

**Point de contrôle :** trois rétroviseurs alignés.

### 1:15 · Pivots et normales (20 min)

**Nouveau :** *Bake Meshes* ; *Recompute Normals* ; reconnaître des normales inversées. **Déjà vu :** le pivot temporaire (chapitre 1).

**Démonstration (7 min) :**
- **Le pivot :**
  - `SM_Retro_Pivot`, avec *Bake Meshes* décoché : le pivot est au pied du rétroviseur ;
  - `SM_Roue_Pivot` : la roue tourne en orbite. « Le défaut le plus courant d'une pièce extraite d'un modèle complet » ; la réparation se fait en section 3.
- **Les normales :** *Recompute Normals* coché, puis décoché (`SM_Retro_Recalcule`, `SM_Retro_Fichier`) ; on compare le reflet de la coque.
- **Les normales inversées :** `SM_Retro_Normales`, une coque qui semble transparente ; *Recompute Normals* ne la répare pas.

**Pratique guidée (10 min) :** les quatre imports, puis les comparaisons. On garde `SM_Roue_Pivot` et `SM_Retro_Normales` pour la section 3.

**Quiz (3 min) :** l'unité, puis les facettes.

### 1:35 · Pause (15 min)

### 1:50 · La recette d'export de Blender (10 min)

**Nouveau :** les réglages d'export de Blender. **Déjà vu :** les réglages d'import du matin.

**Démonstration (6 min) :** la fenêtre *Export FBX* de Blender, réglage par réglage, avec le texte. « C'est avec cette recette que les fichiers de la Yaris ont été préparés. » La note sur les réglages d'usine.

**Quiz (4 min) :** le chemin d'un STEP ; puis un rappel oral des cinq réglages qui comptent à l'import.

### 2:00 · Import Into Level et USD : la roue (20 min)

**Nouveau :** *Import Into Level* ; le format USD et ses métadonnées. **Déjà vu :** la fenêtre d'import.

**Démonstration (6 min) :**
- ***Import Into Level*,** qui importe une scène, pour un FBX comme pour un USD.
- **USD,** un format de scène ouvert ; *metersPerUnit* et *upAxis*.
- **L'import :** `TRL01_ch2_roue.usd` dans `L_Essai_Import`, dossier `Essais`. La roue, exportée en Y-Up, arrive debout. Sa hiérarchie : `Roue_USD` au centre de la roue, puis `Pneu_USD` et `Jante_USD`.
- **Le *USD Stage Editor*,** cité.

**Pratique guidée (10 min) :** la même chose ; la position de `Roue_USD` lue dans *Details*.

**Autonomie (2 min) :** déplier la hiérarchie, sélectionner chaque pièce.

**Quiz (2 min) :** la roue qui tourne en orbite.

### Quiz de la section 1

Quatre questions, dans le texte :
- l'unité : *Convert Scene Unit* ;
- les facettes : *Recompute Normals* ;
- le chemin d'un STEP : Datasmith ;
- une roue qui tourne en orbite : le pivot à l'origine du fichier.

### Défi de la section 1 (encart CAUTION)

Redresser le rétroviseur Y-Up par *Offset Rotation* seulement, puis expliquer pourquoi la conversion du fichier vaut mieux.

## Section 2 · Import CAO avec Datasmith

Ancre `ch2_sec2_title` · 90 minutes, de 2:20 à 3:20, puis de 3:30 à 4:00 après le déjeuner · Niveau `L_Echantillons`

**Prérequis déjà vus :** les deux chemins d'import, le *Static Mesh Editor* (section 1) ; l'Outliner ; la vue *Wireframe* (chapitre 1).

### Notions prévues dans l'application

- La CAO n'est pas un maillage : surfaces exactes (B-Rep), tessellation ; surfacique ou solide.
- La pièce CTC-02 du NIST : son origine, sa licence, sa citation.
- La fenêtre *Datasmith Import Options* : *Process*, *Geometry & Tessellation Options* ; le choix du dossier.
- Ce que Datasmith crée : la Datasmith Scene (asset) et le Datasmith Scene Actor ; *Geometries*, *Materials* ; la hiérarchie du produit.
- CATIA V5 : CATPart, CATProduct, `.cgr` ; versions lues.
- La tessellation : *Chord Tolerance*, *Normal Tolerance*, *Max Edge Length* ; des valeurs de départ ; *Datasmith > Retessellate*.
- Le réimport : *Reimport* avec d'autres réglages, *Reimport With New File*, *Sync Current Level Actors*, *Update actors from Scene* ; ce que le réimport garde. Le cas d'une source modifiée, en une phrase.
- STEP AP242 ; ce qu'il faut demander au bureau d'études.
- Alias, à la demande : Alias installé, ou un export STEP ; *Stitching Technique*.
- Les données des apprenants, rangées dans `Echantillons`.

### 2:20 · Un import Datasmith : CTC-02 depuis CATIA (25 min)

**Nouveau :** la fenêtre de Datasmith, la Datasmith Scene ; CATIA. **Déjà vu :** les chemins d'import, *Save Current Level As*.

**Démonstration (10 min) :**
- **La CAO n'est pas un maillage :** le schéma ; surfacique ou solide.
- **La pièce :** CTC-02 du NIST, un carter usiné d'environ 68 × 86 × 40 cm. Elle est publique : on cite le NIST, sans son logo.
- **Le niveau :** `L_Echantillons` depuis `L_Plateau`, acteur ConceptCar supprimé ; dossier `Echantillons/NIST_CTC02`.
- **CATIA :** CATPart, CATProduct, `.cgr` ; Datasmith lit jusqu'à V5-6 R2024, sans CATIA.
- **L'import du CATPart :** *Process* avec *Geometry* et *Materials & Textures* ; tessellation par défaut.
- **Le résultat :** la Datasmith Scene et ses dossiers ; le Datasmith Scene Actor et l'arbre. Si la pièce traverse le sol, on monte le Datasmith Scene Actor (valeur à relever à la production).

**Pratique guidée (12 min) :** la même chose.

**Autonomie (3 min) :** explorer l'arbre ; ouvrir un maillage dans le *Static Mesh Editor* et lire ses triangles.

**Point de contrôle :** la pièce posée sur le plateau de `L_Echantillons`, ses assets dans `Echantillons/NIST_CTC02`.

### 2:45 · La tessellation (20 min)

**Nouveau :** *Chord Tolerance*, *Normal Tolerance*, *Max Edge Length*, la retessellation. **Déjà vu :** la vue *Wireframe*.

**Démonstration (7 min) :** les trois réglages, avec le schéma de la corde ; les valeurs de départ. Puis un perçage de CTC-02 comparé à trois tessellations, avec le nombre de triangles relevé à chaque fois :
- par défaut ;
- grossière, à 1 cm et 30°, où les facettes se voient en *Lit* ;
- fine, à 0,02 cm et 10°.

**Pratique guidée (10 min) :** les deux retessellations du texte, puis la comparaison en *Wireframe* et en *Lit*.

**Autonomie (3 min) :** relever le nombre de triangles de la pièce fine.

**Point de contrôle :** des perçages ronds de près ; les triangles notés.

### 3:05 · Le réimport (15 min)

**Nouveau :** le réimport avec d'autres réglages ; ce qu'il garde. **Déjà vu :** la Datasmith Scene, la retessellation.

**Démonstration (5 min) :**
- ***Reimport*** sur la Datasmith Scene : la fenêtre d'options revient, avec les réglages du premier import. On règle 0,05 cm et 15° : toute la pièce est retessellée.
- **Ce qui est gardé :** la pièce reste là où on l'a posée, car sa position est une modification suivie.
- **La différence avec *Retessellate*,** qui ne traite que les maillages sélectionnés.
- **Une phrase :** pour une source modifiée, *Reimport* sous le même nom, *Reimport With New File* sous un autre nom.

**Pratique guidée (7 min) :** le réimport ; le contrôle en *Wireframe*.

**Quiz (3 min) :** la tessellation, puis le réimport de toute une scène.

### 3:20 · Mise en situation : lancer l'import de la Yaris (10 min, compté dans l'atelier)

**Nouveau :** aucune notion. C'est un geste de production, annoncé comme tel. **Déjà vu :** *Import Into Level* (section 1), *Save Current Level As*, supprimer un acteur.

**Pratique guidée (10 min) :**
- `L_Yaris` créé depuis `L_Plateau` ;
- la place de la ConceptCar vérifiée (à l'origine, sans rotation), puis l'acteur supprimé ;
- *File > Import Into Level*, `TRL01_ch2_yaris.fbx`, dossier `Yaris/Polygonal/` ;
- *Recompute Normals* décoché, *Build Nanite* coché ;
- *Import*, puis le déjeuner.

Le formateur vérifie poste par poste, avant le clic, que *Recompute Normals* est décoché.

**Point d'observation :** la durée réelle de l'import, à mesurer à la production. Si elle dépasse la pause de midi, la fiche A prévoit d'alléger l'intérieur.

### 3:30 · Déjeuner (non compté)

### 3:30 · Le même modèle en STEP AP242 (20 min)

**Nouveau :** le STEP AP242 ; ce qu'il faut demander au bureau d'études. **Déjà vu :** l'import Datasmith, la tessellation.

**Démonstration (6 min) :**
- **Le STEP :** le format d'échange, l'AP242 et ce qu'il transporte.
- **L'import** du STEP de CTC-02 dans `Echantillons/NIST_CTC02_STEP`, à 0,05 cm et 15° ; la pièce posée à côté de celle du CATPart.
- **La comparaison** des arbres, des teintes et des triangles.
- **La liste de ce qu'il faut demander au bureau d'études.**

**Pratique guidée (11 min) :** la même chose.

**Quiz (3 min) :** la nouvelle version sous un autre nom ; les fichiers CATIA d'un assemblage.

**Point de contrôle :** deux pièces côte à côte sur le plateau de `L_Echantillons`.

### 3:50 · Alias à la demande, données des apprenants, défi (10 min)

- **Si un apprenant a demandé Alias,** et que le formateur l'a installé (démonstration, 5 min) :
  - l'import d'un `.wire` de son choix ;
  - *Stitching Technique* ;
  - « Datasmith utilise une bibliothèque installée avec Alias ».

  Aucun fichier Alias dans nos paquets, aucun quiz.
- **Sinon, ou ensuite (autonomie) :**
  - ceux qui ont apporté leurs données, en CATIA ou en STEP, les importent dans un dossier à leur nom sous `Echantillons/`, et peuvent y essayer un réimport de source modifiée. Leurs données Alias arrivent en STEP, exporté depuis Alias avant la formation ;
  - les autres font le défi de la section (*Max Edge Length*).
- **En retard :** cette séquence est la marge de la journée.

**En solo :** identique.

### Quiz de la section 2

Quatre questions, dans le texte :
- les facettes des perçages : *Chord Tolerance* ;
- une tessellation plus fine sur toute la scène : *Reimport* ;
- une nouvelle version sous un autre nom : *Reimport With New File* ;
- les fichiers CATIA d'un assemblage.

Alias n'a pas de quiz, puisqu'il n'est montré qu'à la demande.

### Défi de la section 2 (encart CAUTION)

Un troisième import du STEP de CTC-02, avec *Max Edge Length* à 5 cm : comparer les grandes faces planes en *Wireframe*, puis supprimer l'essai.

## Section 3 · Nettoyage : hiérarchie, réparations et fusions

Ancre `ch2_sec3_title` · 65 minutes, de 4:00 à 5:05 · Niveaux `L_Essai_Import` et `L_Plateau`

**Prérequis déjà vus :** l'attache et la duplication (chapitre 1) ; la saisie avec unité ; les défauts diagnostiqués en section 1 ; la roue USD et sa hiérarchie (section 1).

### Notions prévues dans l'application

- Le pivot d'un ensemble : un acteur sans géométrie, sans rotation propre, au centre de la roue ; le signe de la rotation (−360° par tour vers l'avant).
- *Select > Hierarchy > Select All Descendants* (`Ctrl + Maj + D`), puis `Ctrl + D`.
- Le côté droit : une copie dont les pièces tournent de 180° autour de Z, la racine sans rotation ; jamais une échelle négative.
- La tournette de la ConceptCar : un seul maillage, qui tourne autour de son pivot.
- Le Modeling Mode comme boîte à réparations : *Edit Pivot* (palette *XForm*), *Normals* (palette *Attribs*, *Invert Normals*, *Fix Inconsistent Normals*), *Bake Transform* ; l'échelle 1 ; jamais sur un asset partagé ni sur un asset d'Epic.
- *Merge Actors* : type *Merge*, *Pivot Type* (*Automatic*, *World Origin*, *Custom*), *Replace Source Actors*.
- Le rangement par origine ; l'exception CAO.

### 4:00 · La hiérarchie et les pivots : la roue USD (25 min)

**Nouveau :** le pivot d'un ensemble ; *Select All Descendants* ; le côté droit tourné de 180°. **Déjà vu :** l'attache et la duplication (chapitre 1), la roue USD (section 1).

**Démonstration (8 min) :**
- **Le pivot d'un ensemble :** `Roue_USD`, au centre de la roue, *Rotation* Y à −90, puis −360 ; le signe négatif pour une roue qui avance.
- **La copie pour le côté droit :**
  - *Select All Descendants*, puis `Ctrl + D` ;
  - la racine de la copie renommée `Roue_USD_Droite`, *Location* Y à 75,8 cm, sans rotation ;
  - le pneu et la jante de la copie en *Rotation* Z à 180, comme les roues droites de la Yaris.

  « Jamais une *Scale* de −1. » Les deux roues tournent dans le même sens, puisque leurs racines n'ont pas de rotation propre.
- **La tournette de la ConceptCar :** dans `L_Plateau`, *Rotation* Z de 0, sa place, à 90, puis retour à 0. Son pivot, au sol, sert à la tournette du chapitre 6 (décision 10).

**Pratique guidée (12 min) :** la rotation, la copie droite, la tournette annulée.

**Autonomie (3 min) :** les deux roues à −90 puis 0 ; vérifier *Scale* 1 sur la copie.

**Quiz (2 min) :** le côté droit tourné plutôt que retourné.

**Point de contrôle :** deux roues symétriques qui tournent dans le même sens ; `L_Plateau` non enregistré s'il a changé.

### 4:25 · Réparer un asset : le Modeling Mode (25 min)

**Nouveau :** le Modeling Mode, *Edit Pivot*, *Normals*, *Bake Transform* ; l'échelle 1. **Déjà vu :** les défauts du matin.

**Démonstration (9 min) :**
- **Le Modeling Mode et ses palettes.** « Aucune modélisation : des réparations. »
- ***Edit Pivot*** sur `SM_Roue_Pivot` : *Center*, *Accept* ; la roue tourne sur son axe. Les avertissements :
  - jamais sur un asset partagé, comme le pneu des deux roues USD ;
  - jamais sur un asset d'Epic ;
  - *Set as Pivot Offset* ne touche que l'éditeur.
- ***Normals*** sur `SM_Retro_Normales` : *Invert Normals*, *Accept*.
- **L'échelle 1 :** *Bake Transform*, puis le contrôle par *Select All Descendants* et *Multiple Values*.

**Pratique guidée (12 min) :** les deux réparations, puis le contrôle de l'échelle des deux roues USD.

**Autonomie (4 min) :** comparer les pièces réparées aux pièces saines.

**Point de contrôle :** la roue tourne sur son axe ; le rétroviseur est plein ; *Scale* à 1.

### 4:50 · Fusionner et ranger (15 min)

**Nouveau :** *Merge Actors* et son *Pivot Type*. **Déjà vu :** l'Outliner, *Update Redirector References*.

**Démonstration (5 min) :**
- **La fusion de la roue USD gauche :**
  - la *Location* de `Roue_USD` lue d'abord ;
  - `Pneu_USD` et `Jante_USD` sélectionnés, *Merge Actors* avec *Pivot Type* *Custom* au centre de la roue et *Replace Source Actors* ;
  - l'asset `SM_Roue_USD`, un seul acteur, et les emplacements de matériaux gardés.
- **Le rangement :** les dossiers par origine, *Update Redirector References*. L'exception CAO : on ne renomme pas les assets de Datasmith.

**Pratique guidée (8 min) :** la fusion, puis le rangement.

**Quiz (2 min) :** *Edit Pivot* sur un asset partagé ; l'échelle 1.

### Quiz de la section 3

Trois questions, dans le texte :
- *Edit Pivot* sur `Pneu_USD`, qui fait bouger la copie droite ;
- une taille fausse corrigée par *Offset Uniform Scale* ou *Bake Transform* ;
- le côté droit tourné de 180°, plutôt qu'une échelle négative.

### Défi de la section 3 (encart CAUTION)

`SM_Roue_Pivot_B` et l'outil *Pivot Actor* au lieu d'*Edit Pivot* : dire laquelle des deux méthodes garde l'asset intact.

## Section 4 · Nanite et pièces transparentes

Ancre `ch2_sec4_title` · 35 minutes, de 5:20 à 5:55 · Niveaux `L_Plateau` et `L_Echantillons`

**Prérequis déjà vus :** Nanite en théorie (chapitre 1) ; *Build Nanite* à l'import ; la ConceptCar dans le *Static Mesh Editor* (section 1).

### Notions prévues dans l'application

- Nanite asset par asset :
  - *Build Nanite* à l'import d'Interchange ;
  - pas d'option dans Datasmith ;
  - *Nanite > Enable* et *Disable* dans le Content Browser ;
  - *Enable Nanite Support* et *Apply Changes* dans le *Static Mesh Editor* ;
  - jamais sur un asset d'Epic.
- *Nanite Visualization* : *Mask*, *Triangles*, *Clusters*.
- La ConceptCar sans Nanite (environ 125 000 triangles) : Nanite sert aux pièces denses.
- Ce que Nanite ne dessine pas : le translucide. Un seul emplacement translucide fait quitter Nanite à toute la pièce. Les verres vont dans des pièces à part ; le verre opaque de la ConceptCar.
- Le maillage de repli : *Fallback Target*, *Fallback Relative Error* ; le ray tracing calculé par défaut sur le repli ; *Show > Nanite Fallback* (`Ctrl + N`).

### 5:20 · Nanite : voir et activer (20 min)

**Nouveau :** l'activation de Nanite et sa visualisation. **Déjà vu :** *Build Nanite*, le *Static Mesh Editor*.

**Démonstration (7 min) :**
- **`L_Plateau` en vue *Mask* :** la ConceptCar est rouge. Elle n'est pas en Nanite et n'en a pas besoin : environ 125 000 triangles.
- **`L_Echantillons` :** CTC-02 rouge. Datasmith n'a pas d'option Nanite. *Nanite > Enable* sur les maillages des deux imports, puis vert.
- **Les vues *Triangles* et *Clusters*.**

**Pratique guidée (10 min) :** la même chose.

**Autonomie (3 min) :** s'éloigner et se rapprocher de la pièce en vue *Triangles*.

**Point de contrôle :** les deux pièces du NIST vertes en *Mask*.

### 5:40 · Limites et maillage de repli (15 min)

**Nouveau :** ce que Nanite ne dessine pas ; le maillage de repli. **Déjà vu :** l'activation (séquence précédente).

**Démonstration (6 min) :**
- **Le translucide :** il n'est pas dessiné par Nanite, et un seul emplacement translucide fait quitter Nanite à toute la pièce. D'où la règle : les verres dans des pièces à part.
- **La ConceptCar contourne la question :** ses vitres portent un matériau opaque, noir et brillant. La Yaris de l'atelier, elle, a de vrais verres, déjà séparés.
- **Le maillage de repli** et le ray tracing, qui l'utilise par défaut. *Fallback Relative Error* pour une pièce de premier plan.
- **Sur CTC-02 :** *Show > Nanite Fallback*. Annonce du chapitre 4.

**Autonomie (6 min) :** lire le repli de CTC-02 (consigne du texte).

**Quiz (3 min) :** les trois quiz de la section.

### Quiz de la section 4

Trois questions, dans le texte :
- les glaces des phares d'une voiture, hors de Nanite ;
- la ConceptCar rouge en *Mask* ;
- le ray tracing calculé sur le maillage de repli.

### Défi de la section 4 (encart CAUTION)

Le repli de CTC-02 à *Fallback Relative Error* 1, puis 0,2 : noter la valeur qui garde des perçages ronds.

## Atelier · La Yaris en production · 3:20 (10 min) et 5:55 (55 min)

**Situation :** « Vous êtes imageur dans une agence. Le constructeur vous livre sa Yaris : dix millions de triangles, une hiérarchie, des verres transparents. Demain, l'équipe matériaux doit pouvoir l'habiller sans rien réparer. »

**Objectif :** la Yaris dans `L_Yaris`, à la place de la ConceptCar sur le plateau, vérifiée, ses roues qui tournent, Nanite sur ses pièces opaques et ses verres hors de Nanite, ses assets rangés.

**Gestes :** aucun nouveau.
- ***Import Into Level*** (section 1) ;
- **la lecture d'une hiérarchie et d'un pivot d'ensemble, le côté droit tourné de 180°, *Select All Descendants*** (section 3, sur la roue USD) ;
- ***Nanite > Disable*** (section 4) ;
- **le rangement** (section 3).

**Déroulé :**
1. **3:20, le lancement (10 min).** Voir la section 2 : `L_Yaris`, la place de la ConceptCar vérifiée, l'import lancé avant le déjeuner.
2. **5:55, la reprise (3 min).** La liste de contrôle à l'écran. Un import qui a échoué se relance tout de suite ; l'apprenant suit sur l'écran du formateur pendant ce temps.
3. **Autonomie (47 min).** Les quatre consignes du texte, dans l'ordre :
   - vérifier et placer la Yaris ;
   - faire tourner les roues ;
   - sortir les verres de Nanite ;
   - ranger et enregistrer.

   Passez voir chaque poste au moins une fois. Ceux qui ont fini passent aux paliers.
4. **Revue (5 min).** Chacun montre à son voisin la vue *Mask*, puis une roue qui tourne, annulée. **En solo :** l'apprenant compare sa vue *Mask* à la figure 2.48, puis montre la roue qui tourne au formateur.

**La liste de contrôle (palier Socle) :**
1. la Yaris est complète dans `L_Yaris`, à la place de la ConceptCar, qui n'est plus dans ce niveau ;
2. tous les acteurs ont une *Scale* de 1, 1, 1 (exigence du chapitre 3) ;
3. les quatre roues tournent dans le même sens pour une même *Rotation* Y, puis reviennent à 0 (exigence du chapitre 6) ;
4. Nanite est actif sur les pièces opaques, inactif sur `SM_Vitrages`, `SM_Glaces_Phares` et `SM_Glaces_Feux_Arriere` ;
5. les assets de la Yaris sont tous dans `Yaris/Polygonal` ;
6. `L_Plateau` n'a pas changé, et aucun asset d'Epic n'a été modifié ;
7. les échantillons du NIST sont dans `L_Echantillons`, en Nanite ;
8. tout est enregistré.

**Paliers :**
- **★ :** le repli de `SM_Carrosserie` (*Fallback Relative Error* 1 puis 0,2, le reflet d'une portière dans le pare-brise), puis le défi de la section 3 (*Pivot Actor*).
- **★★ :** les pièces FTC-07 à 10 du NIST (`TRL01_ch2_nist_step.zip`, fiche G), dans `L_Echantillons` :
  - importées dans `Echantillons/NIST_FTC` ;
  - deux tessellations comparées ;
  - Nanite ;
  - les quatre pièces rangées côte à côte, puisqu'elles n'ont pas de repère commun.

  C'est aussi l'exercice complémentaire du chapitre.

**Points d'observation :**
- **Les points 2 à 4** sont ceux que les chapitres 3 et 6 exigent : vérifiez-les sur chaque poste.
- **La place de la Yaris :** son origine est au milieu de l'empattement, à 11,2 cm du milieu de sa longueur. La ConceptCar a son pivot au sol, à environ 12 cm du milieu de la sienne (décision 10). Si les deux pivots sont décalés du même côté, l'écart ne se voit pas ; sinon, la Yaris paraît décalée d'une vingtaine de centimètres. À recaler à la lecture du plateau.
- **Un apprenant très en retard :** les paquets `TRL01_ch3_secours.zip`, puis `TRL01_ch3_secours_yaris.7z`, donnent l'état attendu, à copier éditeur fermé, ce soir ou demain matin.

## Tour des postes, bilan et passerelle · 6:50 (10 min)

- **Tour des postes (4 min) :** les écrans en vue *Mask*, puis une roue de la Yaris qui tourne, annulée. **En solo :** le formateur fait le tour des niveaux de l'apprenant avec lui.
- **Une question (2 min) :** « Quel réglage avez-vous le plus touché aujourd'hui, et pourquoi ? » **En solo :** la même question, en tête-à-tête.
- **Passerelle (2 min) :** « Demain, la ConceptCar s'habille de vos propres matériaux, puis la même bibliothèque habille la Yaris, emplacement par emplacement. »
- **Pour aller plus loin (2 min) :** les quiz du chapitre 2 dans l'application, et les défis.

## Les deux fils

### Au début du chapitre

- **Le fil principal :** le projet de base, équipé et rangé au chapitre 1 ; `L_Plateau` tel que livré, avec la ConceptCar ; les dossiers `Yaris/Polygonal` et `Echantillons`, vides.
- **La mise en situation :** pas encore de Yaris.

### En fin de chapitre

- **Le fil principal :**
  - `L_Plateau` inchangé ;
  - `L_Echantillons`, né de `L_Plateau`, sans la ConceptCar, avec CTC-02 importée depuis CATIA (`Echantillons/NIST_CTC02`) et depuis STEP (`Echantillons/NIST_CTC02_STEP`), réimportée, en Nanite ; en palier, les pièces FTC (`Echantillons/NIST_FTC`) ;
  - `L_Essai_Import`, avec les pièces de diagnostic réparées et la roue USD, sa copie droite et sa version fusionnée, dans `Yaris/Polygonal/Essais`.
- **La mise en situation :** `L_Yaris`, né de `L_Plateau`, la ConceptCar remplacée par la Yaris :

```text
TRL01_Yaris                      [racine, à la place de la ConceptCar : à l'origine, sans rotation, l'avant vers +X ; Scale 1]
├─ Carrosserie                   SM_Carrosserie          Nanite
├─ Garnitures                    SM_Garnitures           Nanite (étriers avant et plaques compris)
├─ Vitrages                      SM_Vitrages             sans Nanite
├─ Phares                        SM_Phares               Nanite
├─ Glaces_Phares                 SM_Glaces_Phares        sans Nanite
├─ Feux_Arriere                  SM_Feux_Arriere         Nanite
├─ Glaces_Feux_Arriere           SM_Glaces_Feux_Arriere  sans Nanite
├─ Interieur                     SM_Interieur            Nanite
├─ Roue_AVG                      [pivot, (127,8 ; −75,8 ; 31,1) cm relatifs à la racine, rotation nulle]
│  ├─ Pneu_AVG                   SM_Pneu                 Nanite
│  ├─ Jante_AVG                  SM_Jante                Nanite, visible
│  └─ Frein_AVG                  SM_Frein_Avant          Nanite
├─ Roue_AVD                      [pivot, (127,8 ; 75,8 ; 31,1) cm]
│  └─ Pneu_AVD, Jante_AVD, Frein_AVD   [tous en Rotation Z 180]
├─ Roue_ARG                      [pivot, (−127,8 ; −75,4 ; 31,1) cm]
│  └─ Pneu_ARG, Jante_ARG, Frein_ARG (SM_Frein_Arriere)
└─ Roue_ARD                      [pivot, (−127,8 ; 75,4 ; 31,1) cm]
   └─ Pneu_ARD, Jante_ARD, Frein_ARD   [tous en Rotation Z 180]
```

### Le contrat de données de la Yaris (décision 14 v3, détail)

Ce chapitre en est propriétaire. Les autres chapitres s'y réfèrent sans le modifier ; toute modification passe par la session principale. La décision 14 du découpage en donne le résumé ; voici le détail que le script de préparation (fiche A) applique.

**Ce que la v3 change :** la jante de concept sort du contrat ; les jantes d'origine (`Jante_*`) restent visibles ; la Yaris prend la place de la ConceptCar dans `L_Yaris`. Les freins, les étriers et les emplacements de matériaux ne changent pas.

**Les données reçues.**
- **Le formateur a confirmé** que ce sont les données complètes de la formation (second tour, 2 décembre). `RE` signifie « remontage » : son contenu peut être redondant avec les fichiers isolés, d'où l'étape de dédoublonnage du script (fiche A, étape 2).
- Elles sont dans `_resources/yaris_data_src/` du poste, exclues du dépôt : ce sont des données de production du constructeur. Elles ne vont jamais sur un dépôt public et ne circulent qu'en archives 7z chiffrées (fiche I). Ni ce plan, ni le texte, ni les fichiers d'exercice ne citent leurs numéros de pièce ou leurs codes de matériaux.
- **Le contenu :** des FBX exportés de Maya 2022, en centimètres, en Y-Up, pour environ 10,6 millions de triangles et 1 590 maillages. Ils couvrent :
  - l'extérieur, avec une version où optiques et vitrages sont séparés ;
  - la planche de bord ;
  - les garnitures intérieures ;
  - les sièges ;
  - les roues.
- **L'état des données :** aucune UV exploitable, tous les pivots à l'origine, les symétries cuites sans échelle négative, une conduite à gauche.
- **L'inventaire détaillé,** avec les identifiants du constructeur, est dans une note de travail hors dépôt (dossier de notes partagé des sessions, `ch2_yaris_inventaire.md`).

**Le repère.**
- Origine au sol, au milieu de l'empattement ; X vers l'avant, Y vers la droite, Z vers le haut ; échelle 1. **La gauche de la voiture est en Y négatif** dans Unreal Engine : `Roue_AVG` est en Y = −758 mm.
- **Dans Blender,** repère direct, cela donne l'avant vers +X, la gauche vers **+Y**, le haut vers +Z : la conversion d'un FBX vers Unreal Engine inverse Y. L'export de la recette (*-Y Forward*, *Z Up*) le transmet. Le contrôle de la gauche est fait à trois endroits (fiche A, étapes 1 et 8 ; fiche B) : une roue gauche qui arriverait en Y positif se corrige par les axes d'export, jamais par une échelle négative.
- **La conversion depuis les sources** (repère de Maya, centimètres) : X = −(x − 227,015) ; Y = −z ; Z = y − 76,90. Le sol est le bas des pneus, à y = 76,90 cm dans les sources.
- **La voiture n'est pas centrée en X :** l'avant est à X = +2 083 mm, l'arrière à X = −1 859 mm. Le coin le plus éloigné passe à environ 2,26 m du pivot ; le chapitre 6 exige un rayon libre de 3 m autour de lui (décision 10), et le mur du plateau, un carré fermé à coins arrondis, a sa face intérieure à environ 10 m sur les axes, plus loin sur les diagonales.
- **La place dans `L_Yaris` (décision 14, v3.1) :** la racine `TRL01_Yaris` prend la place de la ConceptCar du plateau : à l'origine, **sans rotation**, l'avant vers +X. Le repère propre de la Yaris et celui du monde coïncident : `Roue_AVG` est en (127,8 ; −75,8 ; 31,1) cm dans les deux. Le pivot de la ConceptCar est au sol, à environ 12 cm du milieu de sa longueur (décision 10, à confirmer par la recette) ; celui de la Yaris, à 11,2 cm. Un écart se corrige sur la *Location* de la racine, jamais dans le FBX.

**Les cotes, mesurées sur les sources** (à recaler si le formateur livre d'autres fichiers) :

| Mesure | Valeur |
|---|---|
| Longueur | 3 942 mm ; avant à X = +2 083, arrière à X = −1 859 ; milieu de la voiture à X = +112 |
| Largeur | 1 745 mm hors rétroviseurs ; 2 017 mm avec |
| Hauteur | 1 483 mm |
| Empattement | 2 556 mm |
| Voies | 1 516 mm à l'avant, 1 508 mm à l'arrière (la valeur que donnent les centres arrondis à ±754 mm ; 1 507,2 mm mesurés) |
| Roues | Ø 622 mm, largeur du pneu environ 200 mm ; pneu de type 185/65 R15, Ø intérieur 418 mm |
| `Roue_AVG` / `Roue_AVD` | (1 278 ; ∓758 ; 311) mm |
| `Roue_ARG` / `Roue_ARD` | (−1 278 ; ∓754 ; 311) mm |
| Rétroviseur gauche | 237 × 323 × 211 mm, de X = 594 à 831, Y = −1 020 à −697, Z = 924 à 1 135 mm |

**Les acteurs et les maillages.** Un acteur porte un seul Static Mesh, fusionné par le script. Les noms d'acteurs sont sans préfixe ; les assets polygonaux prennent `SM_`.

| Acteur | Maillage | Contenu | Emplacements de matériaux | Nanite |
|---|---|---|---|---|
| `TRL01_Yaris` | — | La racine | — | — |
| `Carrosserie` | `SM_Carrosserie` | Les panneaux peints | `Peinture` | Oui |
| `Garnitures` | `SM_Garnitures` | Plastiques extérieurs, chromes, joints, rétroviseurs, poignées, essuie-glaces, calandre, échappement, emblèmes, les deux plaques, les étriers avant | `Plastique_Noir`, `Chrome`, `Joint_Caoutchouc`, `Plaque`, `Logo`, `Etrier` | Oui |
| `Vitrages` | `SM_Vitrages` | Pare-brise, vitres, lunette, et tous les verres extérieurs restants (répétiteurs, antibrouillards) | `Verre_Clair`, `Verre_Teinte` | **Non** |
| `Phares` | `SM_Phares` | Boîtiers, réflecteurs, feux de jour | `Plastique_Noir`, `Reflecteur`, `Chrome`, `Emissif_Feux_Jour` | Oui |
| `Glaces_Phares` | `SM_Glaces_Phares` | Les glaces extérieures et les lentilles internes des phares | `Glace_Optique` | **Non** |
| `Feux_Arriere` | `SM_Feux_Arriere` | Les blocs des feux arrière, le troisième feu stop | `Plastique_Noir`, `Reflecteur`, `Emissif_Feux_Arriere` | Oui |
| `Glaces_Feux_Arriere` | `SM_Glaces_Feux_Arriere` | Les glaces rouges, fumées et claires des feux arrière | `Feu_Rouge`, `Glace_Optique` | **Non** |
| `Interieur` | `SM_Interieur` | Planche de bord, volant, combiné, écran, console, sièges, ceintures, garnitures, pavillon ; ses verres rendus opaques | `Interieur`, `Chrome`, `Emissif_Ecran` | Oui |
| `Roue_AVG`, `Roue_AVD`, `Roue_ARG`, `Roue_ARD` | — | Pivots, sans rotation, au centre de la roue | — | — |
| `Pneu_AVG`… | `SM_Pneu` | Le pneu, pris sur la roue avant gauche | `Pneu` | Oui |
| `Jante_AVG`… | `SM_Jante` | La jante d'origine, ses cinq écrous et son cache, pris sur la roue avant gauche ; visible (v3) | `Jante`, `Chrome`, `Plastique_Noir` | Oui |
| `Frein_AVG`, `Frein_AVD` | `SM_Frein_Avant` | Le disque avant | `Disque_Frein` | Oui |
| `Frein_ARG`, `Frein_ARD` | `SM_Frein_Arriere` | Le tambour arrière | `Disque_Frein` | Oui |

**Les règles du contrat :**
- **Côté droit :** `Pneu_`, `Jante_` et `Frein_` des roues droites sont en *Rotation* Z = 180°, *Scale* 1. Jamais d'échelle négative.
- **L'origine des pièces qui tournent :** `SM_Pneu`, `SM_Jante`, `SM_Frein_Avant` et `SM_Frein_Arriere` ont leur origine au centre de la roue, c'est-à-dire sur l'axe, au milieu de la boîte englobante du pneu. L'axe de rotation est selon Y, la face extérieure tournée vers −Y dans le repère de la pièce. La rotation des roues au chapitre 6 et les finitions projetées dans le repère de la pièce au chapitre 3 en dépendent.
- **Les étriers :** les sources n'en ont qu'à l'avant ; l'arrière a des freins à tambour. Les deux étriers avant vont dans `Garnitures` : ils ne tournent pas.
- **Aucun emplacement transparent dans une pièce Nanite.** Les verres restés dans l'extérieur rejoignent `Vitrages`, `Glaces_Phares` ou `Glaces_Feux_Arriere`. Ceux de l'intérieur prennent un emplacement opaque : `Emissif_Ecran` pour l'écran central et l'écran du combiné, `Interieur` pour le reste.
- **Les faces cachées** (surfaces internes peintes en noir dans les sources, environ 0,3 million de triangles) sont supprimées.
- **Les plaques :** les sources n'en ont pas. Le script ajoute deux plaques vierges de 520 × 110 × 2 mm, aux emplacements des plaques avant et arrière, dans `Garnitures`, emplacement `Plaque`.
- **Les emblèmes :** ils restent en géométrie, emplacement `Logo` (validé par le formateur, second tour).
- **Les UV :** seul `SM_Pneu` en a, au canal 0, créées par le script ; le reste passe par la projection triplanaire.
- **L'allègement :** si l'import dépasse 15 minutes sur un poste de la salle, le script allège `SM_Interieur` (pièces invisibles, puis décimation), sans toucher à l'extérieur.

**Les emplacements de matériaux.** Le script regroupe les quelque 150 matériaux d'origine par familles, selon le tableau de correspondance de la note d'inventaire :
- **la peinture de caisse :** `Peinture` ;
- **les plastiques noirs extérieurs :** `Plastique_Noir` ;
- **les chromes et les métaux nus :** `Chrome`, glace de rétroviseur comprise ;
- **les joints de vitres et de portes :** `Joint_Caoutchouc`, choisis pièce par pièce à l'inventaire ;
- **les verres :** pare-brise et vitres avant en `Verre_Clair`, vitres arrière et lunette en `Verre_Teinte` ;
- **les optiques :** les glaces en `Glace_Optique`, les blancs des réflecteurs en `Reflecteur`, les glaces rouges en `Feu_Rouge` ;
- **les DEL :**
  - blanches des feux de jour : `Emissif_Feux_Jour` ;
  - rouges : `Emissif_Feux_Arriere` ;
  - orange des clignotants : `Reflecteur`, faute d'emplacement propre ;
- **l'intérieur :** `Interieur`, sauf ses chromes et ses écrans ;
- **les roues :** `Pneu`, `Jante`, `Disque_Frein`, `Etrier`.

**Les textures du pneu,** produites par le script sur les UV de `SM_Pneu`, distribuées par le chapitre 3 dans le dossier `pneu_uv\` de `TRL01_ch3_textures.zip` :
- `T_Pneu_BC`, `T_Pneu_N`, `T_Pneu_ORM`, en 2 048 px, PNG ; ORM : R occlusion, G rugosité, B métal (noir partout) ;
- **le marquage moulé du flanc :**
  - une marque inventée, « TRL Touring » (validé par le formateur) ;
  - la dimension « 185/65 R15 88H » ;
  - « TUBELESS » ;
  - la mention « OUTSIDE », comme sur un pneu asymétrique non directionnel, et aucune flèche de rotation : le même pneu, tourné de 180° du côté droit, montrerait la flèche dans le mauvais sens, alors que « OUTSIDE » reste juste des deux côtés (validé par délégation, découpage, décision 14) ;
- la bande de roulement : sculptures, légère usure ; aucune marque réelle.

**Ce que la v3 retire du contrat :**
- la jante de concept : ses acteurs `Jante_Concept_*`, sa Datasmith Scene, le dossier `Yaris/CAO/` et la fusion de ses écrous (fiche E) ;
- le masquage des jantes d'origine : `Jante_*` restent visibles ;
- la copie `Yaris_ColorisB` du chapitre 3.

## Les fichiers d'exercice

Tous les fichiers suivent le modèle `TRL01_ch2_<sujet>.<ext>`. Ils sont copiés dans `C:\TRL01\Exercices\ch2\` et ne bougent plus de la semaine.

### Où trouver le corrigé, exercice par exercice

| Exercice | Moment | Fichier de travail | Corrigé |
|---|---|---|---|
| Lire la ConceptCar | 0:15 | L'asset d'Epic, en lecture seule | Les valeurs du texte |
| Premier import, échelles, axes, pivots, normales | 0:30 à 1:35 | `TRL01_ch2_diag_*.fbx`, dans `TRL01_ch2_yaris.7z` | Le rétroviseur `ok`, référence du diagnostic |
| USD et *Import Into Level* | 2:00 | `TRL01_ch2_roue.usd`, dans `TRL01_ch2_yaris.7z` | Aucun : un essai, gardé pour la section 3 |
| CTC-02 : CATIA, tessellation, réimport, STEP | 2:20 à 4:00 | `TRL01_ch2_nist_catia.zip` | `L_Echantillons_Corrige` (fiche H) |
| Hiérarchie, réparations, fusion | 4:00 à 5:05 | Les essais du matin | Aucun : les contrôles du texte |
| Nanite, limites, repli | 5:20 à 5:55 | Le travail du jour | `L_Echantillons_Corrige` |
| Atelier : la Yaris | 3:20 et 5:55 | `TRL01_ch2_yaris.fbx`, dans `TRL01_ch2_yaris.7z` | `L_Yaris_Corrige` (fiche H) |
| Palier ★★ | 5:55 | `TRL01_ch2_nist_step.zip` | `L_Echantillons_Corrige` |

### Les fiches de construction

### Règles communes

- **Aucun téléchargement dans cette phase :** ce plan spécifie les fichiers. La production vient ensuite, par le script rejouable de la fiche A, puis par un passage dans l'éditeur pour les paquets de secours.
- **Les données de la Yaris ne sont jamais commitées.** Le script lit `_resources/yaris_data_src/` et écrit dans `tool/exercices_ch2/out/`, que le `.gitignore` exclut (`/tool/exercices_ch2/out/`, comme `/_resources/yaris_data_src/`).
- **Aucune marque réelle dans ce que nous créons :** textures du pneu, plaques.
- **La diffusion (validé) :** tout fichier qui contient la Yaris voyage dans une archive 7z chiffrée (`TRL01_ch2_yaris.7z`, `TRL01_ch3_secours_yaris.7z`), hébergée hors du dépôt public. Le reste va dans la release publique `exercices`.
- **Aucun contenu Epic dans nos archives :** ni la ConceptCar, ni le cyclo. La ConceptCar se recopie depuis `TRL01_PhotoStudio` (décision 25).

### Fiche A · Le script de préparation `tool/exercices_ch2/preparer_yaris.py`

**Rôle :** mettre les FBX reçus aux normes du contrat, et produire tous les fichiers polygonaux du chapitre.

**Exécution :** Blender 5.3 en ligne de commande, sans interface :

```text
blender -b --factory-startup -P tool/exercices_ch2/preparer_yaris.py -- --source _resources/yaris_data_src/Yaris_Prod --out tool/exercices_ch2/out [--etape inventaire|doublons|tout|emballage]
```

Rejouable : chaque exécution repart des sources et réécrit `out/`.

**Les sources lues (validé par le formateur) :** les FBX sources, et non le fichier Blender « CMFTool » ni le fichier Maya :
- l'extérieur du dossier `RE/` (« remontage ») : la carrosserie sans optiques ni vitrages, les optiques avant, les glaces, les feux arrière, les vitrages ;
- plus les fichiers isolés de la planche de bord, des garnitures intérieures, des sièges et des roues.

D'après le formateur, le contenu de `RE/` peut être redondant avec les fichiers isolés : l'étape 2 élimine les doublons.

**Étape 1 · L'inventaire à la réception.** Elle tourne seule (`--etape inventaire`) et sert à recaler le contrat avant toute préparation. Elle écrit `out/inventaire_yaris.md` et `out/inventaire_yaris.json` :
- par fichier : l'application et la date d'export, l'unité, les axes, le nombre d'objets, de maillages, de matériaux, de triangles ;
- par objet : le nom, les matériaux, la présence d'UV, les transformations, la boîte englobante dans le repère du contrat ;
- les cotes du contrat recalculées : sol, centres de roues, longueur, largeur avec et sans rétroviseurs, hauteur, empattement, voies, diamètre et largeur du pneu, Ø intérieur du pneu ;
- la densité : les triangles par famille d'acteurs du contrat ;
- la présence d'un intérieur, de roues séparées, de pièces transparentes séparées ;
- le tableau de correspondance des matériaux vers les emplacements, avec les matériaux non classés en tête : la préparation s'arrête s'il en reste ;
- **le contrôle de la gauche,** bloquant :
  - la roue désignée comme avant gauche par les sources doit être du côté du volant, puisque la conduite est à gauche ;
  - dans le repère du contrat, elle doit tomber en Y négatif (Y = −758 mm) ;
  - les quatre roues doivent tomber aux signes attendus.

  En cas d'écart, la préparation s'arrête : on ne corrige jamais un côté par une échelle négative.

L'inventaire du 2 décembre a été fait en lecture seule, sans Blender, par un lecteur FBX en Python. Ses résultats sont dans le contrat ci-dessus.

**Étape 2 · Les doublons entre `RE/` et les fichiers isolés** (`--etape doublons`, validé). Toutes les sources lues sont chargées, puis chaque maillage est comparé aux autres, d'un fichier à l'autre, dans le repère du contrat. Trois critères :
- **le nom :** le nom de la pièce, débarrassé des espaces de noms et des suffixes ajoutés à l'import (`.001`…) ;
- **la boîte englobante :** identique à 0,1 mm près ;
- **le nombre de triangles :** identique.

Ce que le script en fait :
- **trois critères sur trois :** c'est un doublon, écarté. La copie de `RE/` est gardée, puisque c'est le remontage, exporté après les fichiers isolés ; deux copies du même fichier gardent la première ;
- **deux critères sur trois :** c'est un doublon probable, gardé et signalé. Il est à trancher à la main, puis la décision est inscrite dans une liste d'exceptions du script, pour que la préparation reste rejouable ;
- **les pièces symétriques,** gauche et droite, ont le même nombre de triangles mais des boîtes opposées en Y : elles ne sont pas des doublons.

Le rapport, `out/doublons_ecartes.md` et `.json` :
- **pour chaque pièce écartée :** son nom, son fichier, la copie gardée, la boîte, les triangles et les critères remplis ;
- **les doublons probables,** à trancher ;
- **les totaux :** les pièces et les triangles écartés.

Ce rapport cite les noms des sources : il reste dans `out/`, exclu du dépôt.

**Étape 3 · Le repère.** Import des FBX, conversion vers le repère du contrat (rotation de 180° autour de Z après la conversion de Y-Up en Z-Up, translation de l'origine au sol et au milieu de l'empattement, mètres), transformations appliquées. Contrôle automatique : les centres de roues à ±1 mm des valeurs du contrat.

**Étape 4 · Les roues.** Sur la roue avant gauche :
- **le découpage par matériau :**
  - le pneu donne `SM_Pneu` ;
  - le disque donne `SM_Frein_Avant` ;
  - la jante, ses écrous et son cache donnent `SM_Jante` ;
- **le tambour arrière :** pris sur la roue arrière gauche, en séparant du maillage noir les faces de rayon inférieur à 13,5 cm. Il donne `SM_Frein_Arriere` ;
- **l'origine** de chaque maillage au centre de la boîte englobante du pneu, sans rotation ;
- **les objets :** les empties `Roue_*` aux centres mesurés, puis les quatre jeux d'objets liés au même maillage (*Alt + D* dans Blender), à gauche en rotation nulle, à droite en rotation de 180° autour de Z ;
- les étriers avant passent dans les garnitures ; les maillages des roues d'origine sont abandonnés.

**Étape 5 · Les familles.**
- **La répartition :** chaque maillage source va vers un acteur du contrat, selon la famille de son matériau et le fichier d'origine :
  - l'intérieur pour les fichiers intérieurs ;
  - un acteur transparent pour tout verre ;
  - les phares ou les feux arrière pour les optiques, selon X.
- **Les maillages :**
  - fusion par acteur ;
  - renommage des matériaux en emplacements ;
  - suppression des faces cachées ;
  - ajout des deux plaques.

**Étape 6 · Les normales.** Les normales des sources sont gardées (normales personnalisées). Le script vérifie l'orientation des faces par objet (faces retournées, maillages non fermés) et liste les anomalies dans le rapport, sans corriger en aveugle les maillages ouverts.

**Étape 7 · Les UV et les textures du pneu.**
- **Les UV de `SM_Pneu`, au canal 0 :**
  - les deux flancs en projection plane selon l'axe, chacun en couronne dans sa moitié haute de l'espace UV ;
  - la bande de roulement en projection cylindrique, déroulée dans la moitié basse ;
  - aucun chevauchement.
- **Les textures**, à 2 048 px, cuites par Cycles :
  - les marquages en courbes de texte extrudées, posés sur le flanc extérieur (celui qui regarde −Y) ;
  - les sculptures de la bande en relief ;
  - `T_Pneu_N` en convention DirectX (vert inversé), celle d'Unreal Engine ;
  - `T_Pneu_BC` en sRGB, `T_Pneu_ORM` en linéaire.

**Étape 8 · Les exports.**
- `out/TRL01_ch2_yaris.fbx`, avec la recette du chapitre (fiche B).
- Les cinq FBX du diagnostic, `out/TRL01_ch2_diag_*.fbx` (fiche C), sans archive à part : ils vont dans l'archive protégée (étape 9).
- `out/TRL01_ch2_roue.usd` (fiche D), avec sa racine `Roue_USD` au centre de la roue.
- `out/pneu_uv/` : `T_Pneu_BC.png`, `T_Pneu_N.png`, `T_Pneu_ORM.png`. Le script les produit ; le chapitre 3 les distribue, dans le dossier `pneu_uv\` de `TRL01_ch3_textures.zip`.
- **Le contrôle de sortie :** le script relit `TRL01_ch2_yaris.fbx` dans une scène vide. Il vérifie que `Roue_AVG` est en Y = +0,758 m dans Blender, c'est-à-dire en Y = −75,8 cm une fois converti pour Unreal Engine, et que les trois autres roues sont aux signes attendus. Le contrôle définitif se fait dans l'éditeur (fiche B).
- `out/rapport_preparation.md` : les cotes finales, les triangles par acteur, les doublons écartés (étape 2), les anomalies, la durée.

**Étape 9 · L'emballage** (`--etape emballage`, validé : la Yaris ne va jamais sur un dépôt public).
- **L'archive :** `out/TRL01_ch2_yaris.7z` réunit `TRL01_ch2_yaris.fbx`, les cinq `TRL01_ch2_diag_*.fbx` et `TRL01_ch2_roue.usd`, à plat (plus aucun STEP depuis la v3), sans dossier, pour que l'extraction les dépose directement dans `C:\TRL01\Exercices\ch2\`.
- **La commande :** 7-Zip en ligne de commande. Le format `-t7z` chiffre en AES-256 dès qu'il y a un mot de passe, et `-mhe=on` chiffre aussi les noms de fichiers :

  ```text
  7z a -t7z -mhe=on -mx=5 -p<mot de passe> out/TRL01_ch2_yaris.7z out/TRL01_ch2_yaris.fbx out/TRL01_ch2_diag_*.fbx out/TRL01_ch2_roue.usd
  ```

- **Le mot de passe :** le script le lit dans une variable d'environnement, `TRL01_ARCHIVE_MDP`, définie par le formateur dans sa session. Il n'est jamais écrit dans un script, dans le dépôt ni dans un journal : le script le passe à 7-Zip en mémoire et s'arrête si la variable est vide.
- **Les contrôles :**
  - `7z t` avec le mot de passe : l'archive est intègre ;
  - `7z l` sans mot de passe : la liste des fichiers doit être refusée, ce qui prouve que les noms sont chiffrés.
- **Le même emballage** sert à tous les paquets protégés de la semaine, avec le même mot de passe : `TRL01_ch3_secours_yaris.7z` (fiche H) jusqu'à `TRL01_ch6_secours_yaris.7z`, et `TRL01_ch6_corrige_yaris.7z`.

**Mesures à faire à la production :** la taille du FBX, la durée de l'import Interchange avec *Build Nanite* sur un poste RTX de la salle, la place prise dans le projet. Si l'import dépasse 15 minutes, l'allègement de l'intérieur. En v3, l'import tourne pendant le déjeuner ; le seuil de 15 minutes reste celui du contrat.

### Fiche B · `TRL01_ch2_yaris.fbx`

- **Contenu :** la Yaris complète selon le contrat : la racine `TRL01_Yaris`, huit acteurs maillés, quatre pivots `Roue_*` avec leurs pneus, jantes et freins. Environ 10 millions de triangles.
- **Format :** FBX binaire, exporté avec la recette du chapitre :
  - *FBX Units Scale*, *-Y Forward*, *Z Up* ;
  - *Normals Only*, *Apply Modifiers* ;
  - *Empty* et *Mesh* seulement.

  Maillages partagés écrits une seule fois : un asset `SM_Pneu` pour quatre pneus (à vérifier dans l'éditeur).
- **Unités :** le mètre dans Blender, converti en centimètres par Interchange.
- **Sources et diffusion :** les données de production du formateur. Le FBX n'est diffusé que dans l'archive protégée `TRL01_ch2_yaris.7z` (fiche I), jamais seul ni sur un dépôt public.
- **Production :** fiche A.
- **Rôle dans le minutage :** l'import lancé à 3:20, avant le déjeuner, puis l'atelier de 5:55.
- **Contrôle dans l'éditeur, à la production :** l'import par *File > Import Into Level* dans `L_Yaris`, la ConceptCar supprimée, *Recompute Normals* décoché. On vérifie :
  - les noms des acteurs et des assets ;
  - un seul `SM_Pneu` et un seul `SM_Jante` ;
  - `Roue_AVG` en (127,8 ; −75,8 ; 31,1) cm, relativement à la racine ;
  - la place de la Yaris : `TRL01_Yaris` à l'origine, sans rotation, comme la ConceptCar qu'elle remplace ;
  - les rotations du côté droit ;
  - la *Scale* à 1 partout ;
  - les emplacements de matériaux ;
  - et l'on mesure la durée de l'import.

### Fiche C · Les cinq FBX à diagnostiquer, dans `TRL01_ch2_yaris.7z`

Cinq FBX, produits par le script (fiche A) à partir de la Yaris préparée, et livrés dans l'archive protégée de la Yaris (fiche I) :

| Fichier | Contenu | Défaut volontaire |
|---|---|---|
| `TRL01_ch2_diag_retro_ok.fbx` | Le rétroviseur gauche, un seul maillage `SM_Retro`, à sa place dans le repère de la voiture, origine d'objet à son pied, contre la portière | Aucun : la référence, exportée avec la recette |
| `TRL01_ch2_diag_retro_echelle.fbx` | Le même | Exporté avec *Scale* 0,01 : cent fois trop petit, même avec *Convert Scene Unit* |
| `TRL01_ch2_diag_retro_y_up.fbx` | Le même | Exporté avec *Forward -Z* et *Up Y*, sans *Use Space Transform*, de sorte qu'il arrive couché sans *Convert Scene* (à vérifier) |
| `TRL01_ch2_diag_retro_normales.fbx` | Le même | Toutes les faces retournées (*Flip*), normales écrites dans le même sens |
| `TRL01_ch2_diag_roue_pivot.fbx` | La roue avant gauche, pneu et jante, en un maillage `SM_Roue` | Origine d'objet à l'origine de la voiture : pivot à 1,5 m de la roue |

- **Le rétroviseur :** 18 pièces des sources, environ 98 000 triangles, 237 × 323 × 211 mm. Ses emplacements sont réduits à `Peinture`, `Plastique_Noir` et `Chrome` : un seul asset sans verre, pour un diagnostic lisible.
- **Unités :** le mètre, comme la Yaris.
- **Rôle dans le minutage :** de 0:30 à 1:35, puis les réparations de 4:25.
- **Ce que ces fichiers sont en v3 :** les seules pièces de la Yaris du fil principal, avec la roue USD. Le découpage l'admet par une exception à la règle 11, propre au chapitre 2 (validé par la session principale). Le diagnostic porte sur des défauts réels d'export, et la règle des captures l'admet aussi : ce sont des gestes propres aux données réelles.
- **Corrigé :** le fichier `ok` ; les réparations de la section 3 se vérifient à l'œil.
- **Le nom :** il n'y a plus d'archive propre au diagnostic. `TRL01_ch2_diagnostic.zip`, qui remplaçait le `TRL01_ch2_bloc.zip` de la v1, disparaît : ces fichiers contiennent des pièces de la Yaris, donc ils vont dans l'archive protégée.

### Fiche D · `TRL01_ch2_roue.usd`

- **Contenu :** la roue avant gauche de la Yaris, pneu et jante, organisée comme une petite scène :
  - une racine `Roue_USD`, un *Xform* posé au centre de la roue, sans rotation ;
  - deux maillages enfants, `Pneu_USD` et `Jante_USD`, en transformation identité. Leur géométrie est centrée sur le centre de la roue, l'axe selon Y et la face extérieure vers −Y, comme `SM_Pneu` et `SM_Jante`.
- **La position :** le centre de la roue doit arriver en (127,8 ; −75,8 ; 31,1) cm dans Unreal Engine, à gauche (Y négatif). La conversion d'*USD Importer* est à vérifier.
- **Format :** USD (`.usd`, couche binaire), exporté par Blender en Y-Up, `metersPerUnit` = 1. Sans matériaux propres : les emplacements `Pneu` et `Jante` suffisent.
- **Diffusion :** dans l'archive protégée `TRL01_ch2_yaris.7z` (fiche I), puisque ce sont des pièces de la Yaris.
- **Rôle dans le minutage :**
  - à 2:00, l'import par *Import Into Level* et la conversion des axes ;
  - à 4:00, le pivot d'un ensemble, la copie droite tournée de 180° et l'échelle 1 ;
  - à 4:50, la fusion `SM_Roue_USD`.
- **Pourquoi cette roue :** elle porte les gestes de hiérarchie du fil principal (la ConceptCar n'a ni roues séparées ni hiérarchie), et l'atelier les retrouve sur les quatre roues de la Yaris.
- **À vérifier :** l'option d'axe de l'export USD de Blender 5.3 ; le nom des assets et des acteurs créés par *USD Importer* (`Roue_USD`, `Pneu_USD`, `Jante_USD` attendus) ; la racine importée comme acteur sans géométrie.

### Fiche E · La jante de concept (abandonnée)

La jante de concept en STEP sort du parcours (validé, troisième tour). Ses deux STEP ne sont plus produits pour les apprenants et ne vont plus dans `TRL01_ch2_yaris.7z`. Le script `tool/exercices_ch2/jante_concept.py` et ses aperçus restent dans le dépôt de travail pour mémoire, hors du parcours (décision 16). Le constat sur la conversion des axes de la CAO par Datasmith, fait pour elle, reste dans « Les points techniques ».

### Fiche F · `TRL01_ch2_nist_catia.zip`

- **Contenu :**
  - la pièce CTC-02 (*Combined Test Case 2*) en `.CATPart`, CATIA V5-6 R2019 ;
  - son STEP AP242 ;
  - `LISEZMOI_NIST.txt` : la source, les conditions (« without any restrictions »), le remerciement au NIST, l'interdiction du logo.
- **La pièce :** un carter usiné d'environ 680 × 860 × 400 mm, en millimètres (relevé sur son STEP par la session principale, le 2 décembre).
- **Source :** la page *Download Free CAD Models, STEP Files, and Test Results* du projet *MBE PMI Validation and Conformance Testing* du NIST, https://www.nist.gov/el/systems-integration-division-73400/mbe-pmi-validation-and-conformance-testing/download-free-cad (relue le 2 décembre 2026).
- **Production :**
  - les STEP du NIST (archive `NIST-PMI-STEP-Files`, 14 Mo) ont été téléchargés avec l'accord du formateur ;
  - le `.CATPart` de CTC-02 reste à extraire de l'archive CATIA du NIST, qui dépasse 10 Mo et dont le contenu exact n'est pas vérifié ;
  - puis le reconditionnement avec le LISEZMOI.
- **Rôle dans le minutage :** toute la section 2 (2:20 à 4:00), puis Nanite et le repli (5:20 à 5:55). Le CATPart sert à l'import, à la tessellation et au réimport ; le STEP, à la comparaison.
- **Le niveau :** `L_Echantillons`, né de `L_Plateau` ; la ConceptCar y est supprimée. La hauteur de la pièce sur le sol dépend de son origine, à relever à la production : le texte fait monter le Datasmith Scene Actor si elle traverse le sol.
- **Corrigé :** `L_Echantillons_Corrige`.

### Fiche G · `TRL01_ch2_nist_step.zip`

- **Contenu :**
  - les pièces FTC-07, FTC-08, FTC-09 et FTC-10 (*Fully-Toleranced Test Cases*) en STEP AP242, conçues pour s'assembler d'après le NIST ;
  - `LISEZMOI_NIST.txt`.
- **Ce qu'a relevé la session principale (2 décembre),** sur l'archive téléchargée avec l'accord du formateur :
  - **les unités :** des millimètres ;
  - **pas de repère commun :** chaque fichier est à sa propre origine, et les pièces ne s'assemblent pas d'elles-mêmes à l'import. Le palier ne promet donc pas d'assemblage : importer, comparer deux tessellations, Nanite, ranger les quatre pièces côte à côte (découpage, décisions 16 et 22) ;
  - **les tailles :**

    | Pièce | Dimensions | Remarque |
    |---|---|---|
    | FTC-07 | environ 352 × 136 × 263 mm | |
    | FTC-08 | environ 312 × 223 × 48 mm | |
    | FTC-09 | environ 227 × 5 × 279 mm | une plaque |
    | FTC-10 | environ 158 × 31 × 75 mm | |
- **Source et licence :** comme la fiche F.
- **Rôle :** le palier ★★ de l'atelier, qui sert aussi d'exercice complémentaire.
- **Corrigé :** `L_Echantillons_Corrige` (les quatre pièces dans `Echantillons/NIST_FTC`, en Nanite).

### Fiche H · Les paquets de fin : `TRL01_ch3_secours.zip` et `TRL01_ch3_secours_yaris.7z`

Deux paquets, un par fil (découpage, « Les paquets de secours »). Ils servent de corrigé au chapitre 2 et de secours au chapitre 3. On copie le premier, puis le second, éditeur fermé.

**`TRL01_ch3_secours.zip` (public, release `exercices`) :** le dossier `TRL01/` à la fin du jour 2, sans `TRL01/Yaris/` ni les niveaux `L_Yaris…` :
- `Echantillons/NIST_CTC02/`, `Echantillons/NIST_CTC02_STEP/` et `Echantillons/NIST_FTC/`, en Nanite ;
- `Maps/L_Echantillons` et `Maps/L_Echantillons_Corrige` ;
- l'arborescence vide de la semaine ;
- ni `L_Essai_Import` ni les essais du dossier `Yaris/Polygonal/Essais`, qui contiennent des pièces de la Yaris et ne servent plus.

Pas de ConceptCar ni de cyclo : c'est du contenu d'Epic, que l'apprenant a déjà. Les Datasmith Scenes pointent vers des fichiers sources absents du poste : *Reimport With New File* (encart du texte).

**`TRL01_ch3_secours_yaris.7z` (protégé, Google Drive de la formation) :** seulement la Yaris :
- `TRL01/Yaris/Polygonal/` : ses assets, Nanite réglé (transparents sans Nanite) et ses matériaux provisoires ;
- `TRL01/Maps/L_Yaris`, prêt à l'emploi, et `TRL01/Maps/L_Yaris_Corrige`.

Il est chiffré comme `TRL01_ch2_yaris.7z` (fiche A, étape 9), avec le même mot de passe. Il se copie après le paquet public.

**Production :** un projet de base neuf, la recette du jour 1, puis les étapes du chapitre jouées par un script Python d'éditeur ou par le MCP Unreal Engine (à discuter avec le formateur). On zippe ensuite `Content/TRL01` sans la Yaris, puis on emballe la partie Yaris.

**Taille :** à mesurer. La Yaris en Nanite pèse probablement plus d'un gigaoctet.

### Fiche I · `TRL01_ch2_yaris.7z`

- **Contenu :** à plat, sans dossier :
  - `TRL01_ch2_yaris.fbx` (fiche B) ;
  - les cinq `TRL01_ch2_diag_*.fbx` (fiche C) ;
  - `TRL01_ch2_roue.usd` (fiche D).

  Plus aucun STEP depuis la v3 : la jante de concept est abandonnée (fiche E).
- **Format (validé) :** 7z chiffré en AES-256, noms de fichiers chiffrés ; un seul mot de passe pour la semaine, le même que pour les paquets de secours de la Yaris. Il est donné par le formateur en séance et n'est écrit ni dans l'application, ni dans le dépôt, ni dans un script.
- **Production :** fiche A, étape 9.
- **Hébergement (validé) :** le dossier des archives protégées du Google Drive de la formation, partagé par lien en lecture ; noms et chemins à décider (découpage). Le lien provisoire, `https://drive.google.com/drive/folders/TRL01_YARIS_A_DEFINIR`, est à remplacer partout le jour venu : texte du chapitre 2 (deux blocs `resource`) et paquets des chapitres suivants. Le lien est visible dans l'application, mais l'archive reste illisible sans le mot de passe.
- **Dans le texte :**
  - un seul bloc `resource`, « Les données de la Yaris », en début de journée, avec la phrase de protection ;
  - une recette d'extraction : 7-Zip, *Extraire les fichiers...*, destination `C:\TRL01\Exercices\ch2\`, le mot de passe ;
  - les sections suivantes renvoient aux fichiers extraits.
- **Outil :** 7-Zip, gratuit, installé par la consigne de préparation (chapitre 1).
- **Rôle dans le minutage :** extraite pendant le check-up de l'ouverture (0:00), elle sert à la section 1 (les fichiers de diagnostic et la roue USD), à la section 3 (les réparations) et à l'atelier (la Yaris).

**Alias :** aucun fichier. Le formateur fournit son propre `.wire` s'il fait la démonstration.

## Les captures Unreal à prévoir

Toutes en emplacement réservé `assets/images/placeholder_<sujet>_unreal.jpg`. La légende du texte dit ce que montre chaque figure. Les captures montrent le plateau, la ConceptCar et les données simples ; la Yaris n'apparaît que pour les gestes propres aux données réelles : les fichiers de diagnostic tirés de la Yaris et l'atelier.

| Figure | Emplacement réservé | Ce qu'elle montre | Mise en page |
|---|---|---|---|
| 2.1 | `placeholder_ch2_objectif_unreal.jpg` | CTC-02 en vue *Triangles* ; la Yaris de l'atelier à la place de la ConceptCar sur le plateau | Pleine largeur |
| 2.2 | `placeholder_static_mesh_editor_conceptcar_unreal.jpg` | Le *Static Mesh Editor* de `SM_AutomotiveTP_Car` : triangles, *Approx Size*, cinq *Material Slots*, *Nanite Settings* | Côte à côte |
| 2.3 | `placeholder_content_browser_import_button_unreal.jpg` | Le bouton *Import* du Content Browser | Côte à côte |
| 2.4 | `placeholder_toolbar_datasmith_menu_unreal.jpg` | *Create > Datasmith > File Import* | Côte à côte |
| 2.5 | `placeholder_interchange_import_dialog_unreal.jpg` | La fenêtre *Interchange Pipeline Configuration* d'un FBX | Pleine largeur |
| 2.6 | `placeholder_static_mesh_editor_approx_size_unreal.jpg` | Le *Static Mesh Editor* de `SM_Retro_OK`, *Approx Size* | Pleine largeur |
| 2.7 | `placeholder_fbx_convert_scene_unit_unreal.jpg` | Le rétroviseur avec et sans *Convert Scene Unit* | Pleine largeur |
| 2.8 | `placeholder_fbx_convert_scene_y_up_unreal.jpg` | Le rétroviseur Y-Up, couché puis debout | Pleine largeur |
| 2.9 | `placeholder_fbx_force_front_x_axis_unreal.jpg` | *Force Front X Axis* coché : le rétroviseur tourné d'un quart de tour | Côte à côte |
| 2.10 | `placeholder_fbx_bake_meshes_pivot_unreal.jpg` | Deux rétroviseurs : gizmo à l'origine du fichier, gizmo au pied | Pleine largeur |
| 2.11 | `placeholder_yaris_diag_roue_pivot_unreal.jpg` | `SM_Roue_Pivot`, gizmo à l'origine de la voiture (pièce de la Yaris) | Pleine largeur |
| 2.12 | `placeholder_fbx_recompute_normals_option_unreal.jpg` | *Common Meshes* : *Bake Meshes* et *Recompute Normals* | Côte à côte |
| 2.13 | `placeholder_fbx_normals_comparison_unreal.jpg` | La coque du rétroviseur : normales recalculées, normales du fichier | Pleine largeur |
| 2.14 | `placeholder_yaris_diag_normales_inversees_unreal.jpg` | `SM_Retro_Normales`, la coque qui semble transparente (pièce de la Yaris) | Pleine largeur |
| 2.15 | `placeholder_blender_fbx_export_recipe_unreal.jpg` | La fenêtre *Export FBX* de Blender 5.3, réglée selon la recette | Pleine largeur |
| 2.16 | `placeholder_file_import_into_level_unreal.jpg` | Le menu *File* : *Import Into Level* | Côte à côte |
| 2.17 | `placeholder_usd_roue_import_unreal.jpg` | La roue USD debout dans `L_Essai_Import`, la fenêtre d'import USD, l'Outliner avec `Roue_USD` | Pleine largeur |
| 2.18 | `placeholder_cad_brep_vs_mesh_unreal.jpg` | Schéma : surface CAO exacte, puis triangles | Pleine largeur |
| 2.19 | `placeholder_datasmith_import_dialog_unreal.jpg` | *Datasmith Import Options* pour un fichier CATIA | Pleine largeur |
| 2.20 | `placeholder_datasmith_import_folder_unreal.jpg` | *Choose a location in your project*, `TRL01/Echantillons/NIST_CTC02` | Côte à côte |
| 2.21 | `placeholder_datasmith_scene_asset_unreal.jpg` | Le dossier `NIST_CTC02` : Datasmith Scene, *Geometries*, *Materials* | Côte à côte |
| 2.22 | `placeholder_datasmith_scene_actor_outliner_unreal.jpg` | L'Outliner : le Datasmith Scene Actor de CTC-02 et son arbre | Côte à côte |
| 2.23 | `placeholder_nist_catpart_import_unreal.jpg` | CTC-02 importée depuis son CATPart, posée sur le plateau de `L_Echantillons` | Pleine largeur |
| 2.24 | `placeholder_tessellation_chord_tolerance_unreal.jpg` | Schéma de la *Chord Tolerance* | Côte à côte |
| 2.25 | `placeholder_datasmith_tessellation_advanced_unreal.jpg` | Les options avancées : *Max Edge Length*, *Normal Tolerance*, *Stitching Technique* | Côte à côte |
| 2.26 | `placeholder_tessellation_wireframe_comparison_unreal.jpg` | Un perçage de CTC-02 en *Wireframe* : par défaut, puis à 0,02 cm et 10° | Pleine largeur |
| 2.27 | `placeholder_datasmith_retessellate_unreal.jpg` | *Datasmith > Retessellate* et sa fenêtre | Pleine largeur |
| 2.28 | `placeholder_datasmith_reimport_menu_unreal.jpg` | Le clic droit sur la Datasmith Scene : *Reimport*, *Reimport With New File* | Côte à côte |
| 2.29 | `placeholder_nist_reimport_tessellation_unreal.jpg` | CTC-02 en *Wireframe*, avant et après le réimport à 0,05 cm et 15°, à la même place | Pleine largeur |
| 2.30 | `placeholder_nist_step_catia_comparaison_unreal.jpg` | CTC-02 depuis le CATPart et depuis le STEP, côte à côte, avec leurs deux arbres | Pleine largeur |
| 2.31 | `placeholder_alias_wire_import_unreal.jpg` | Une surface Alias sans couture puis avec *Stitching Heal* (capture du formateur, sur un `.wire` de son choix) | Pleine largeur |
| 2.32 | `placeholder_select_menu_all_descendants_unreal.jpg` | Le menu *Select > Hierarchy* : *Select All Descendants* et son raccourci | Côte à côte |
| 2.33 | `placeholder_usd_roue_pivot_rotation_unreal.jpg` | `Roue_USD` à −90° sur *Rotation* Y | Pleine largeur |
| 2.34 | `placeholder_usd_roue_copie_droite_unreal.jpg` | La roue USD et sa copie droite, vues de dessus ; *Details* du pneu de la copie : *Rotation* Z 180° ; la racine en Y 75,8 cm, sans rotation | Pleine largeur |
| 2.35 | `placeholder_modeling_mode_xform_palette_unreal.jpg` | Le Modeling Mode, palette *XForm* | Côte à côte |
| 2.36 | `placeholder_edit_pivot_tool_unreal.jpg` | *Edit Pivot* sur `SM_Roue_Pivot` | Pleine largeur |
| 2.37 | `placeholder_modeling_mode_normals_tool_unreal.jpg` | L'outil *Normals*, palette *Attribs* : *Invert Normals* | Côte à côte |
| 2.38 | `placeholder_bake_transform_tool_unreal.jpg` | *Bake Transform* (*BakeRS*) | Côte à côte |
| 2.39 | `placeholder_merge_actors_window_unreal.jpg` | *Merge Actors* réglée pour le pneu et la jante de la roue USD : *Pivot Type* *Custom* | Pleine largeur |
| 2.40 | `placeholder_content_browser_ch2_folders_unreal.jpg` | Le Content Browser rangé : `Yaris/Polygonal`, `Echantillons`, `ConceptCar` intact | Côte à côte |
| 2.41 | `placeholder_content_browser_nanite_enable_unreal.jpg` | Le clic droit *Nanite > Enable* dans le Content Browser | Côte à côte |
| 2.42 | `placeholder_static_mesh_nanite_settings_unreal.jpg` | *Nanite Settings* dans le *Static Mesh Editor* d'une pièce du NIST | Côte à côte |
| 2.43 | `placeholder_viewport_nanite_visualization_menu_unreal.jpg` | Le menu *Nanite Visualization* de la vue 3D | Côte à côte |
| 2.44 | `placeholder_nanite_mask_plateau_echantillons_unreal.jpg` | La vue *Mask* : `L_Plateau` (ConceptCar rouge), `L_Echantillons` (pièces du NIST vertes) | Pleine largeur |
| 2.45 | `placeholder_nanite_fallback_comparison_unreal.jpg` | CTC-02 : maillage Nanite complet, puis repli | Pleine largeur |
| 2.46 | `placeholder_yaris_import_into_level_unreal.jpg` | Atelier : la Yaris dans `L_Yaris`, à la place de la ConceptCar, l'Outliner déplié | Pleine largeur |
| 2.47 | `placeholder_yaris_roue_pivot_rotation_unreal.jpg` | Atelier : `Roue_AVG` à −90° ; `Pneu_AVD` en *Rotation* Z 180 | Pleine largeur |
| 2.48 | `placeholder_yaris_nanite_transparent_parts_unreal.jpg` | Atelier : la Yaris en *Mask*, vitrages et glaces en rouge | Pleine largeur |
| 2.49 | `placeholder_yaris_ch2_livree_unreal.jpg` | Atelier : la Yaris livrée sur le plateau, trois quarts avant gauche | Pleine largeur |

## En cas de retard

- **L'import de la Yaris échoue pendant le déjeuner :** il se relance à 5:55 ; l'apprenant suit l'atelier sur l'écran du formateur pendant ce temps. Le soir, il peut copier les deux paquets de secours.
- **Retard en section 1 :**
  - la recette de Blender reste une démonstration ;
  - le défi est sauté ;
  - la lecture de la ConceptCar se réduit à la démonstration.
- **Retard en section 2 :**
  - l'autonomie de la tessellation est sautée ;
  - la séquence de 3:50 devient la marge ;
  - la comparaison STEP peut se faire en démonstration.
- **Retard en section 3 :**
  - *Bake Transform* est cité sans pratique ;
  - les normales inversées deviennent une démonstration ;
  - la fusion de la roue USD est montrée par le formateur.
- **Retard en section 4 :** les vues *Clusters* et le repli sont montrés, sans autonomie.
- **L'atelier :** les points 1 à 4 de la liste sont le socle, puisque les chapitres 3 et 6 en dépendent ; les autres peuvent attendre.

## Pour ceux qui avancent vite

- Les défis des quatre sections et les paliers ★ et ★★ de l'atelier (encarts CAUTION et consignes du texte).
- **Les exercices complémentaires, par secteur (texte, « Pour ceux qui avancent vite ») :**
  - la recette d'export pour un siège de train (ferroviaire) ;
  - la tessellation des pièces du NIST comparée (aéronautique) ;
  - la roue USD fusionnée sur un plateau de présentation (design produit) ;
  - la roue dans le *USD Stage Editor*.
- **Pour un apprenant qui a apporté ses données :** les importer, régler leur tessellation, les réimporter, les passer en Nanite, dans `Echantillons/<son nom>/`.

## La coordination avec les chapitres voisins

**Ce que le chapitre 2 prend du chapitre 1 :**
- le projet de base ouvert, avec ses deux plugins Datasmith actifs d'origine (modèle *MFG Blank*) et *USD Importer* activé au jour 1 ; la navigation AZERTY ;
- l'arborescence, dont `Yaris/Polygonal` et `Echantillons` ;
- la saisie avec unité ;
- l'attache et la duplication ;
- *Save Current Level As* depuis `L_Plateau` ;
- la suppression d'un acteur sans toucher à son asset ;
- l'annonce du Modeling Mode et de l'exception CAO ;
- 7-Zip, installé par la consigne de préparation ;
- la consigne de préparation, qui invite les apprenants concernés à apporter des données CAO d'essai (Alias en STEP).

**Ce que le chapitre 2 livre au chapitre 3 :**
- **sur le fil principal :**
  - la ConceptCar intacte ;
  - la règle de ne jamais enregistrer un asset d'Epic ;
  - l'échelle 1 ;
  - le *Static Mesh Editor*, qui montre les emplacements de matériaux ;
- **sur la mise en situation :**
  - la Yaris de `L_Yaris` selon le contrat : acteurs, maillages, emplacements de matériaux ;
  - les UV de `SM_Pneu` ;
  - `T_Pneu_BC`, `T_Pneu_N`, `T_Pneu_ORM`, produites par le script du chapitre 2 et distribuées par le chapitre 3 dans `TRL01_ch3_textures.zip` (`pneu_uv\`) ;
  - les transparents hors de Nanite ;
  - les jantes d'origine visibles ;
- **les paquets :** `TRL01_ch3_secours.zip` et `TRL01_ch3_secours_yaris.7z`.
- **Les cinq emplacements de la ConceptCar d'UE 5.8,** repris par le découpage :
  - `Plastic_Black_Matte` ;
  - `CarPaint` ;
  - `Plastic_Black_FullGloss`, qui porte `M_Glass` ;
  - `Metal` ;
  - `TireRubber`.

  Son verre est opaque (voir « Les points techniques »).

**Ce que le chapitre 2 livre au chapitre 4 :**
- les trois emplacements émissifs de la Yaris (`Emissif_Feux_Jour` sur `SM_Phares`, `Emissif_Feux_Arriere` sur `SM_Feux_Arriere`, `Emissif_Ecran` sur `SM_Interieur`) ;
- l'acteur `Phares`, auquel le défi ★ du chapitre 4 attache des spots IES ;
- le maillage de repli, et la remarque sur les facettes dans les reflets ;
- les transparents de la Yaris hors de Nanite.

**Ce que le chapitre 2 livre au chapitre 5 :** `L_Yaris`, où les caméras du plateau seront copiées, et `Roue_AVG`, cible de la mise au point reprise sur la Yaris.

**Ce que le chapitre 2 livre au chapitre 6 :**
- **la ConceptCar :** son pivot, observé en section 3 (décision 10 : au sol, à environ 12 cm du milieu en longueur) ;
- **la Yaris :**
  - la racine `TRL01_Yaris` au sol, au milieu de l'empattement, à la place de la ConceptCar ;
  - les quatre `Roue_*` sans rotation propre, essieu selon Y ;
  - le côté droit en rotation de 180° autour de Z ;
  - le signe : −360° par tour vers l'avant ;
  - aucun ouvrant.

**Ce que le chapitre 2 ne fait pas :** aucun matériau (les teintes restent provisoires), aucun éclairage (celui du plateau), aucune caméra, aucune animation enregistrée.

## Le contrôle face aux critères du découpage

| Critère | Où dans le plan |
|---|---|
| 1. Durée | 390 minutes de contenu, deux pauses, 7 h ; minutage de 0:00 à 7:00 |
| 2. Périmètre | Interchange et Datasmith ; FBX et USD sur les fichiers à diagnostiquer et la roue USD ; CATIA et STEP sur CTC-02, Alias à la demande ; tessellation ; hiérarchie, Datasmith Scene, réimport ; *Static Mesh Editor* et Nanite sur la ConceptCar ; nettoyage ; pièces transparentes ; atelier Yaris |
| 3. Pas de redite | Attache, duplication, unités, navigation et *Save Current Level As* réutilisés du chapitre 1 sans être réenseignés ; aucun matériau, aucune lumière |
| 4. Continuité | Départ : le projet de base du chapitre 1 (secours : `TRL01_ch1_projet.zip` et la recette du jour 1). Fin : `L_Echantillons` et `L_Yaris` ; secours `TRL01_ch3_secours.zip` et `TRL01_ch3_secours_yaris.7z` |
| 5. Progression | Une notion par séquence ; démonstrations de 10 minutes au plus ; jamais plus de 15 minutes sans souris ; atelier sans notion nouvelle (les gestes de hiérarchie sont appris sur la roue USD) |
| 6. Quiz | 14 quiz : 4, 4, 3, 3 |
| 7. Rédaction | Vouvoiement, libellés anglais en italique, valeurs avec unité, réglages présentés comme des options |
| 8. Captures | 49 figures. La Yaris n'apparaît que dans les fichiers de diagnostic tirés d'elle et dans l'atelier |
| 9. Défis | Un défi par section, deux paliers d'atelier, qui servent aussi d'exercices complémentaires |
| 10. Petits groupes | Variantes en solo du check-up, de la revue de l'atelier et du bilan |
| 11. Les deux fils | Toutes les notions sur le fil principal ; la Yaris en atelier, minutée, annoncée comme production, avec ses paquets protégés. Exception du chapitre 2, validée : les fichiers à diagnostiquer et la roue USD, tirés de la Yaris, dès la section 1 |

## Les points techniques vérifiés dans UE 5.8

Vérifiés les 1er et 2 décembre 2026 (complétés le 2 au soir pour la v3) dans les fichiers de l'installation `C:\Program Files\Epic Games\UE_5.8`, en lecture seule, sans lancer l'éditeur, et dans la documentation d'Epic pour UE 5.8.

**Les chemins d'import :**
- **FBX :** Interchange par défaut (`Interchange.FeatureFlags.Import.FBX = true` ; import dans un niveau : `Interchange.FeatureFlags.Import.FBX.ToLevel = true`). Source : `Engine/Plugins/Interchange/Runtime/Source/Import/Private/Fbx/InterchangeFbxTranslator.cpp`.
- **USD :** plugin *USD Importer*, Beta, désactivé par défaut (`Engine/Plugins/Importers/USDImporter/USDImporter.uplugin`). Le traducteur *Interchange OpenUSD* est expérimental et désactivé par défaut (`Engine/Plugins/Interchange/Extensions/OpenUSD/InterchangeOpenUSD.uplugin`).
- **STEP, CATIA, Alias :** plugin *Datasmith CAD Importer*, actif d'origine dans le modèle MFG Blank (`Templates/TP_MFG_BlankBP/TP_MFG_BlankBP.uproject`), dont le projet de base est né (décision 4 du découpage, v3.1). *Datasmith Importer* l'est aussi ; seul *USD Importer* est activé au jour 1.
  - **Extensions déclarées :**
    - `step`, `stp`, `stpz`, `stpx`, `stpxz`, `xml` (AP242 XML) ;
    - `CATPart`, `CATProduct`, `CATShape`, `cgr` ;
    - `3dxml`, `3drep` ;
    - CATIA V4 : `model`, `session`, `exp`, `dlv`.

    Source : `Engine/Plugins/Enterprise/DatasmithCADImporter/Source/DatasmithCADTranslator/Private/DatasmithCADTranslator.cpp`.
  - **Le moteur de lecture TechSoft est livré** (`Engine/Binaries/ThirdParty/TechSoft/Win64/A3DLIBS.dll`) : CATIA n'est pas requis.
- **Alias :** le traducteur Wire ne charge que `libalias_api.dll` et ses dépendances, dans le même dossier. Il la cherche dans le dossier de la variable de console `WireTranslator.Binary.Directory`, sinon dans le `PATH`, pour les versions d'Alias 2022.2 à 2026.0 (décision 13 ; `DatasmithWireTranslator.cpp`, `GetRequiredAliasVersion`). Sans elle, le format est désactivé.
  - Copier cette bibliothèque hors d'une installation sous licence demande l'accord d'Autodesk : on ne le prévoit pas. La voie sans Alias reste l'export STEP depuis Alias.
  - Le texte le dit en une phrase : « Datasmith utilise une bibliothèque installée avec Alias ».
- **Interchange pour la CAO :** le plugin *Interchange Datasmith* existe, expérimental et désactivé par défaut. On ne l'utilise pas.

**Les piles d'Interchange du modèle MFG Blank, donc du projet de base** (`Templates/TP_MFG_BlankBP/Config/DefaultEngine.ini`, rubrique `InterchangeProjectSettings` ; le dossier `/Game/InterchangePipeline/` est gardé par la recette, décision 3) :
- l'import par le Content Browser utilise la pile « Static Meshes », qui pointe vers `/Game/InterchangePipeline/Pipeline_StaticMeshes` ;
- *File > Import Into Level* utilise la pile « Scene » : *Default Scene Assets Pipeline* et *Default Scene Level Pipeline* ;
- `bShowImportDialog=True`, `bShowReimportDialog=False` : la fenêtre s'ouvre à l'import, pas au réimport ;
- `ShowEssentials=True` (`DefaultEditorPerProjectUserSettings.ini`) : la fenêtre s'ouvre sur les réglages essentiels.
Vérifié de nouveau le 3 décembre dans l'installation.

**Les options d'Interchange (pipeline par défaut) :**
- *FBX Translator* : *Convert Scene* (coché), *Force Front X Axis* (décoché), *Convert Scene Unit* (coché), *Keep Fbx Namespace* (`InterchangeFbxTranslator.h`).
- *Common* : *Offset Translation*, *Offset Rotation*, *Offset Uniform Scale* (1), *Use Source Name For Asset*, *Asset Name* (`InterchangeGenericAssetsPipeline.h`).
- *Common Meshes* : *Bake Meshes* (coché), *Bake Pivot Meshes*, *Recompute Normals* (coché), *Recompute Tangents* (`InterchangeGenericAssetsPipelineSharedSettings.h`).
- *Static Meshes* : *Combine Static Meshes*, *Import Collisions*, *Build Nanite* (coché), *Nanite Triangle Threshold* (0), *Generate Lightmap UVs* (décoché) (`InterchangeGenericMeshPipeline.h`).

**La tessellation de Datasmith** (`Engine/Plugins/Enterprise/DatasmithContent/Source/DatasmithContent/Public/DatasmithImportOptions.h`) :
- *Chord Tolerance* 0,2 cm par défaut, minimum 0,005 cm ;
- *Max Edge Length* 0 (sans limite) ; *Normal Tolerance* 20°, de 5° à 90° ; *Stitching Technique* (*None*, *Heal*, *Sew*) ;
- *Process* : *Geometry*, *Materials & Textures*, *Lights*, *Cameras*, *Animations* ;
- réimport : *Datasmith Scene Actors*, *Re-Spawn Deleted Actors*.

**La conversion des axes de la CAO (vérifiée le 2 décembre) :**
- **Pour un STEP ou un CATIA :** `ImportParameters.SetModelCoordinateSystem(ZUp_RightHanded)` (`DatasmithCADImporter/Source/DatasmithCADTranslator/Private/DatasmithCADTranslator.cpp`, ligne 183).
- **L'effet :** `ConvertVector(ZUp_RightHanded, V)` rend (−x, y, z) (`Engine/Source/Runtime/Datasmith/DatasmithCore/Public/DatasmithUtils.h`). Les transformations passent par la même symétrie diag(−1, 1, 1) (`DatasmithUtils.cpp`, `ConvertTransform` ; `DatasmithSceneGraphBuilder.cpp`, ligne 83).
- **Les exceptions :** SolidWorks, Inventor et Creo en `YUp_RightHanded` ; l'IFC en `ZUp_RightHanded_FBXLegacy` (inversion de Y).
- **La conséquence :** Unreal Engine est en repère indirect, la CAO en repère direct : l'inversion de X garde la forme des pièces, sans miroir, et change seulement leur orientation. La direction +X du fichier devient −X dans Unreal Engine. Pour CTC-02, une pièce isolée, cela ne change que son orientation sur le plateau. Pour une CAO livrée dans le repère d'un véhicule (X vers l'arrière), la voiture arrive l'avant vers +X.
- **Une erreur de la v2 corrigée :** la fiche de la jante de concept annonçait une torsion des branches inversée « comme dans un miroir ». C'était faux, pour la raison ci-dessus ; la remarque sort avec la jante.

**Le réimport de Datasmith (vérifié le 2 décembre) :**
- **Le suivi des acteurs :** le Datasmith Scene Actor garde une table `RelatedActors`, du nom de l'élément source vers **un** acteur (`DatasmithContent/Public/DatasmithSceneActor.h`). Au réimport, l'acteur existant est retrouvé par cette table et mis à jour. Un acteur supprimé n'est pas recréé, sauf en import complet (`DatasmithImporter/Private/DatasmithActorImporter.cpp`, `ImportActor`).
- **Les copies :** une copie faite dans l'éditeur n'est pas dans la table : elle n'est pas mise à jour comme acteur. Seul son maillage, partagé, l'est. Le recollage d'un acteur coupé est rattaché par son identifiant Datasmith (`DatasmithSceneActor.cpp`, `OnAssetPostImport`).
- **La fusion à trois voies :** pour la mobilité, la visibilité, l'ombre, le parent et la transformation relative, la valeur de la source n'est appliquée que si l'utilisateur n'a pas modifié la propriété depuis le dernier import. Un acteur rattaché ailleurs garde son nouveau parent ; un acteur déplacé garde sa position (`DatasmithContent/Private/ObjectTemplates/DatasmithSceneComponentTemplate.cpp`, `UpdateObject`).
- **Le libellé de l'acteur** est remis à celui de la source au réimport (`DatasmithActorImporter.cpp`). Un acteur de Datasmith se renomme donc après le dernier réimport, jamais avant.
- **Ce que dit la documentation :**
  - *Datasmith Reimport Workflow* : les acteurs non modifiés sont mis à jour ; les *overrides* (dont les transformations et les matériaux affectés) sont conservés ; la parenté suit la source ; un asset recréé met à jour tous les acteurs qui l'utilisent. https://dev.epicgames.com/documentation/en-us/unreal-engine/datasmith-reimport-workflow-in-unreal-engine?application_version=5.8
  - *Reimporting Datasmith Content* : *Reimport*, *Reimport With New File* ; *Sync Current Level Actors* > *Datasmith Scene Actors*, *Re-Spawn Deleted Actors* ; *Details* > *Datasmith* > *Update actors from Scene*. https://dev.epicgames.com/documentation/en-us/unreal-engine/reimporting-datasmith-content-into-unreal-engine?application_version=5.8
  - Aucune page ne traite des copies : d'où la règle « réimporter avant de copier », sans objet en v3, où l'on ne copie aucun acteur de Datasmith.

**Nanite :**
- le translucide n'est pas pris en charge : `r.Nanite.AllowTranslucency = 0` (`Engine/Source/Runtime/Engine/Private/Rendering/NaniteResources.cpp`) ;
- **un seul emplacement translucide suffit à faire quitter Nanite à tout le composant :** le maillage est marqué `bHasUnsupportedBlendMode`, `FMaterialAudit::IsValid` devient faux, `ShouldCreateNaniteProxy` refuse le proxy Nanite, et tout le composant est dessiné avec son maillage de repli (`NaniteResourcesHelper.h`). D'où la règle du contrat : les verres dans des pièces à part ;
- `r.RayTracing.Nanite.Mode` vaut 0 par défaut dans le moteur (« fallback mesh (default) », `Engine/Source/Runtime/Engine/Private/Rendering/NaniteResources.cpp`, lignes 192 à 198) : le ray tracing utilise le maillage de repli. Le modèle MFG Blank, dont naît le projet de base, le règle aussi à 0 (`Templates/TP_MFG_BlankBP/Config/DefaultEngine.ini`, ligne 43) ;
- les réglages : *Enable Nanite Support*, *Fallback Target* (*Auto*, *Percent Triangles*, *Relative Error*), *Fallback Relative Error* (1,0 par défaut) (`EngineTypes.h`, `FMeshNaniteSettings`).

**Le Modeling Mode :**
- palettes : *XForm* (*Transforms & Conversion*), *Attribs* (*Mesh Attributes*) (`ModelingToolsManagerActions.cpp`, lignes 281 et 284) ;
- *XForm* : *Edit Pivot* (*Pivot*), *Pivot Actor* (*PivotAct*), *Bake Transform* (*BakeRS*) ;
- *Edit Pivot* modifie l'asset (`EditPivotTool.h`) ;
- *Normals* (bouton *Nrmls*, « Recompute or Repair Normals ») dans *Attribs* (`ModelingToolsManagerActions.cpp`, ligne 174 ; `ModelingToolsEditorModeToolkit.cpp`). Ses options : *Recompute Normals*, *Fix Inconsistent Normals*, *Invert Normals* (« Invert (flip) all mesh normals and associated triangle orientations ») (`MeshModelingToolsExp/Public/EditNormalsTool.h`).

**La sélection d'une hiérarchie :** menu *Select > Hierarchy* : *Select Immediate Children* (`Ctrl + Alt + D`) et *Select All Descendants* (`Ctrl + Maj + D`) (`LevelEditorActions.cpp`, lignes 4600 et 4601 ; `LevelEditorMenu.cpp`, `RegisterSelectMenu`).

***Merge Actors* :** en 5.8, *Pivot Type* (*Automatic*, *World Origin*, *Custom* avec *Custom Pivot Location*) (`MeshMergingSettings.h`).

**La documentation d'Epic pour UE 5.8,** déjà citée en v1 et toujours valable :
- *Datasmith Supported Software and File Types* : CATIA V5 et 3DXML jusqu'à V5-6 R2024 ; STEP AP203, AP214, AP242 ; Alias jusqu'à 2025. https://dev.epicgames.com/documentation/en-us/unreal-engine/datasmith-supported-software-and-file-types?application_version=5.8
- *Importing Datasmith Content*, *Importing CAD Files Using Datasmith*, *Retessellating CAD Geometry*, *Datasmith Plugins Overview*.
- *Nanite Virtualized Geometry*, *Nanite Technical Details*.
- *Edit Pivot Tool*, *Merging Actors*, *Interchange Import Reference*, *Universal Scene Description*.

**Le NIST (2 décembre) :**
- **La page *Download Free CAD Models*** liste les FTC 06 à 11, les STC et les CTC 01 à 05 : CATIA V5-6R2019 pour les FTC et les CTC, V5-6R2023 pour les STC. Elle a des STEP AP203 et AP242.
- **Les assemblages :** « FTC 07, 08, 09, and 10 fit together in an assembly » ; « CTC 02 and 04 fit together in an assembly ». Mais à l'import, chaque fichier est à sa propre origine : les pièces ne s'assemblent pas d'elles-mêmes (constat de la session principale sur les STEP, le 2 décembre).
- **Les conditions :** « can be used without any restrictions » ; un remerciement est apprécié ; le logo du NIST est interdit dans les supports promotionnels.

**La ConceptCar d'UE 5.8 (2 décembre au soir).** Lue dans les étiquettes du registre d'assets de `Templates/TemplateResources/Standard/ConceptCar/Content/Car/SM_AutomotiveTP_Car.uasset`, sans ouvrir l'éditeur :
- **Nanite inactif** (`NaniteEnabled False`) ;
- 124 818 triangles, 164 560 sommets, un canal d'UV, un LOD ;
- *Approx Size* 439 × 205 × 148 cm ;
- **cinq emplacements de matériaux :**
  - `Plastic_Black_Matte`, qui porte `M_TireRubber` ;
  - `CarPaint`, qui porte `MI_CarPaint` ;
  - `Plastic_Black_FullGloss`, qui porte `M_Glass` ;
  - `Metal`, qui porte `M_Metal` ;
  - `TireRubber`, qui porte `M_TireRubber` ;
- `M_Glass` est opaque (`BLEND_Opaque`, `MSM_DefaultLit`) : les vitres de la ConceptCar ne sont pas transparentes.

**L'arbitrage de la session principale (2 décembre au soir) :**
- **la décision 25 tient :** la recette n'active pas Nanite sur la ConceptCar, et aucun chapitre ne modifie l'asset d'Epic ;
- **le chapitre 2** la lit dans le *Static Mesh Editor*, sans modification : une voiture légère qui se passe de Nanite, rouge en vue *Mask*. L'activation de Nanite et le maillage de repli se pratiquent sur CTC-02, puis sur la Yaris en atelier. Aucune copie de la voiture dans `Essais` ;
- **le découpage le reprend partout :** cinq emplacements, pas de Nanite, pas d'emplacement `Glass` ;
- **la copie du formateur,** enregistrée par UE 5.3, est une autre version de la voiture : environ 367 × 172 × 124 cm, 140 000 triangles, quatre emplacements (`CarPaint`, `Glass`, `Metal`, `TireRubber`), sans Nanite non plus. La recette la remplace par celle d'UE 5.8 (décision 25) : les valeurs de ce plan sont celles de la version 5.8.

**L'inventaire des données de la Yaris (2 décembre),** en lecture seule, par un lecteur FBX binaire en Python. Les résultats sont dans le contrat ; le détail est dans la note hors dépôt.

**Contradictions relevées entre la documentation et l'installation :**
- **Alias :** jusqu'à 2025 selon la doc, 2026 dans l'installation.
- **Le translucide sur Nanite :** matériau par défaut selon la doc, maillage de repli selon le code.
- ***Combine Static Meshes* et *Pivot Point at Zero*** sont documentés sous leur forme d'avant 5.8.
- **Le réimport des acteurs rattachés ailleurs** n'est pas documenté. Le code garde le nouveau parent.

### À vérifier dans l'éditeur

- **La ConceptCar d'UE 5.8, dans le projet de base :**
  - les valeurs lues dans le registre de l'asset (125 000 triangles environ, 439 × 205 × 148 cm, cinq emplacements, Nanite inactif) ;
  - la vue *Mask* rouge ;
  - le *Static Mesh Editor* qui ne marque pas l'asset comme modifié à la simple lecture.
- **L'extraction de l'archive :** le libellé français du menu de 7-Zip (*Extraire les fichiers...*) et sa place sous Windows 11 ; la durée de l'extraction.
- **L'import de la Yaris :**
  - la durée d'*Import Into Level* avec *Build Nanite*, la mémoire et la place sur le disque, comparées à la pause de midi ;
  - un seul asset pour un maillage partagé (`SM_Pneu`, `SM_Jante`) ;
  - l'asset nommé d'après le maillage et l'acteur d'après l'objet ;
  - les empties `Roue_*` créés comme acteurs ;
  - la racine `TRL01_Yaris` à la racine du niveau ;
  - `Roue_AVG` en Y = −75,8 cm.
- **La place de la Yaris :** la ConceptCar est-elle bien à l'origine, sans rotation, l'avant vers +X (axe avant du maillage à confirmer par la recette) ? La Yaris, importée sans rien taper, a-t-elle l'avant du même côté et le même centre au sol ?
- **La roue USD droite :** la racine sans rotation et les pièces à 180° sur Z tournent-elles dans le même sens que la roue gauche pour une même *Rotation* Y ?
- **Le sens de rotation :** *Rotation* Y négative pour une roue qui avance vers +X (décision 10).
- **La roue USD :** les noms créés par *USD Importer* ; la racine `Roue_USD` importée comme acteur sans géométrie, au centre de la roue ; la conversion de *upAxis* Y d'un USD exporté par Blender 5.3.
- **CTC-02 :**
  - sa hauteur sur le sol à l'import (l'origine de la pièce) ;
  - la hiérarchie produite par Datasmith pour le CATPart et pour le STEP ;
  - les nombres de triangles des trois tessellations.
- **Le réimport avec d'autres réglages :** la fenêtre d'options reprend-elle les réglages du premier import ? La position du Datasmith Scene Actor est-elle gardée ?
- **La recette Blender sur le diagnostic :** *-Y Forward*, *Z Up*, *FBX Units Scale* ; le Y-Up fautif arrive couché sans *Convert Scene*.
- ***Recompute Normals* :** la différence visible sur le rétroviseur.
- **L'outil *Normals* :** *Invert Normals* sur le rétroviseur retourné ; son emplacement dans la disposition des palettes de 5.8.
- ***Merge Actors* :** *Custom Pivot Location* en coordonnées du monde ; *Replace Source Actors* ; le parent du nouvel acteur ; les emplacements de matériaux gardés.
- ***Select All Descendants* puis `Ctrl + D` :** la copie garde la hiérarchie et se pose à la même place.
- **La *Scale* des acteurs** après *Import Into Level* et après un import Datasmith : 1 attendu partout.
- **Les valeurs de `Pipeline_StaticMeshes`,** asset binaire du modèle MFG Blank gardé dans `/Game/InterchangePipeline/` du projet de base : défauts de *Recompute Normals* et de *Build Nanite*. Le texte décrit les défauts d'Epic.
- **Le rendu réel d'une pièce Nanite à matériau translucide :** le maillage de repli pour tout le composant, comme le dit le code.
- **La valeur par défaut affichée de *Stitching Technique*** pour un STEP.
- **Les raccourcis `Alt + 2` et `Alt + 4` sur un clavier AZERTY.**
- **Un `.wire` lu avec une installation d'Alias Surface,** et non d'Alias AutoStudio : la bibliothèque `libalias_api.dll` est-elle présente ?

### À recaler

**Sur le plateau** (« La lecture du plateau » du découpage) :
- la place de la ConceptCar, que la Yaris reprend : à l'origine, sans rotation, l'avant vers +X (décision 14, v3.1). Si l'axe avant du maillage n'était pas +X, la recette tournerait la voiture pour l'y amener ; la racine de la Yaris resterait sans rotation ;
- son pivot, à environ 12 cm du milieu de sa longueur (décision 10), comparé à celui de la Yaris ;
- la surface du sol où posent les pièces du NIST.

**Sur la Yaris :** les cotes du contrat ont été mesurées sur les FBX de `_resources/yaris_data_src/`. Elles restent à recaler si le formateur livre d'autres fichiers, comme :
- les dimensions du rétroviseur gauche (texte : 24 × 32 × 21 cm) ;
- le nombre de triangles annoncé (« environ dix millions ») et sa répartition par acteur ;
- les positions des plaques ajoutées.

## Les points clés pour `course_data.dart`

| Section | Libellé court | Ancre |
|---|---|---|
| 1 | Import polygonal FBX et USD : échelles, axes, pivots, normales | `ch2_sec1_title` |
| 2 | Import CAO avec Datasmith : CATIA, STEP, tessellation, réimport | `ch2_sec2_title` |
| 3 | Nettoyage : hiérarchie, réparations et fusions | `ch2_sec3_title` |
| 4 | Nanite et pièces transparentes | `ch2_sec4_title` |

Les quatre ancres sont celles des versions précédentes. L'atelier de la Yaris est dans la section 4 du texte, comme en v2.

## Les décisions prises par délégation, et les questions ouvertes

### Réponses du formateur, quatrième tour (3 décembre)

| Sujet | Réponse | Ce que le chapitre 2 en fait |
|---|---|---|
| Les données | Un projet neuf d'UE 5.8, *CarRendering* comme référence : « une version remasterisée » | Le projet de base naît du modèle *MFG Blank* : les plugins Datasmith y sont actifs d'origine, seul *USD Importer* s'active au jour 1 ; les piles d'Interchange sont celles du modèle |
| La voiture | Mise à jour (décisions 3, 10, 14 et 25) : la ConceptCar d'UE 5.8, alignée sur X | `TRL01_Yaris` à l'origine, sans rotation ; la tournette de démonstration de 0° à 90° |
| Le mur du plateau | Un carré fermé à coins arrondis, et non un arc | Sans effet : les pièces du chapitre restent près de l'origine |
| Les vitres de la ConceptCar | Opaques, la voiture semble vide | Le texte le dit déjà en section 4 |
| L'objectif | Des rendus photoréalistes de grande qualité ; la Yaris parachève la formation | Sans changement : la Yaris livrée propre pour les chapitres suivants |
| Les cadrages, l'exposition, le carbone | Composition photographique ; exposition locale revue ; carbone en défi | Sans effet sur le chapitre 2 |
| Le Google Drive | Le lien visible dans l'application convient | Les deux blocs `resource` protégés gardent le lien |

### Réponses du formateur, troisième tour (2 décembre au soir)

| Sujet | Réponse | Ce que le chapitre 2 en fait |
|---|---|---|
| Donnée CAO parfaite | Abandonnée : la jante de concept sort du parcours | Plus de jante ; la CAO repose sur CTC-02 du NIST ; fiche E abandonnée |
| Base de la formation | Le projet *CarRendering*, simple et léger, avec une voiture d'appoint | `L_Plateau` et la ConceptCar portent les gestes ; les niveaux du jour naissent de `L_Plateau` |
| Rôle de la Yaris | Le traitement de véritables données, en démonstration et en mise en situation | L'atelier du jour, lancé avant le déjeuner |
| Support | Centré sur le projet de base ; des captures de la Yaris au cas par cas | 49 figures ; la Yaris dans les fichiers de diagnostic et l'atelier seulement |
| Projet fourni | L'exception à la règle « des fichiers plutôt que des projets » est acceptée | Plus de paquet d'entrée : `TRL01_ch1_projet.zip` |

### Réponses du formateur, second tour (2 décembre)

| Sujet | Réponse | Ce que le chapitre 2 en fait |
|---|---|---|
| Données de la Yaris | Ce sont bien celles de la formation ; `RE` signifie « remontage », son contenu peut être redondant | Le contrat ; l'étape 2 du script élimine les doublons et en fait le rapport |
| Source du script | Les FBX sources | L'extérieur de `RE/`, plus I, R, S et W ; le fichier Blender « CMFTool » n'est pas lu |
| Diffusion | Jamais sur un dépôt public ; une archive protégée est envisageable | `TRL01_ch2_yaris.7z` et `TRL01_ch3_secours_yaris.7z`, chiffrées, un mot de passe donné en séance (fiches A, H, I) |
| Emblèmes | On les garde | Emplacement `Logo` |
| Marquage du pneu | « TRL Touring » et « OUTSIDE » validés | Les textures du pneu |
| Jante de concept | Validée ; une capture demandée | Abandonnée au troisième tour (fiche E) |
| Échantillons du NIST | Validés ; une capture demandée | Fiches F et G ; idem |
| Alias | Le formateur a déjà importé des `.wire` ; la DLL seule suffirait-elle ? | Réponse en décision 13 ; une phrase dans l'encart Alias |

### Réponses du formateur (2 décembre)

| Sujet | Réponse | Ce que le chapitre 2 en fait |
|---|---|---|
| Fil rouge | La Toyota Yaris, données complètes en FBX, prétraitement Blender possible | La Yaris préparée par le script de la fiche A ; le contrat détaillé. En v3, la Yaris devient la mise en situation (troisième tour) |
| CATIA | Aucun fichier fourni ; exemples d'Internet acceptés ; sinon les données des apprenants | La pièce CTC-02 du NIST ; l'invitation à apporter ses données |
| Alias | Installation d'Alias Surface au cas par cas | Un encart à la demande, sans fichier ni quiz, avec 10 minutes de marge partagées |
| Exception CAO | Validée | Les assets de Datasmith gardent le nom de la pièce |
| Défi ★★ | La liseuse de cabine n'est pas pertinente | Les quatre pièces FTC du NIST en STEP AP242, côte à côte |
| Pièce en UV | Le pneu, avec des textures projetées comme les écritures du flanc | Les UV de `SM_Pneu` et les trois textures, produites par le script |
| Effectif | De 5 à 8, parfois 1 ou 2 | Les variantes en solo |
| Claviers | AZERTY uniquement | `Z` `Q` `S` `D` dans le texte |
| Comptes Epic, réseau | Personnels ; le réseau n'est pas un critère | Aucune remarque sur le réseau |

La session principale a tranché les deux questions de la v3 : Nanite sur la ConceptCar (décision 7 ci-dessous ; « Les points techniques ») et l'archive protégée dès la section 1 (décision 13). Les questions des versions précédentes sont tranchées et sortent de la liste : fichiers Alias et CATIA, pièces de la trottinette, exception CAO, liseuse, données et source du script, licence et diffusion, emblèmes, marquage du pneu, jante de concept, échantillons du NIST, bibliothèque d'Alias, base de la formation, rôle de la Yaris.

### Décisions prises par délégation, à confirmer par le formateur

Les décisions 1 à 21 de la v2 ont été validées par la session principale le 2 décembre. La v3 garde celles qui ne touchent pas la jante de concept, et ajoute les suivantes.

1. **Quatre sections,** aux ancres des versions précédentes ; l'atelier de la Yaris dans la section 4 du texte.
2. **La ConceptCar s'ouvre en premier :** le *Static Mesh Editor* s'apprend sur elle, en lecture seule, à 0:15. On lit sa place sur le plateau, qui servira à poser la Yaris.
3. **Les niveaux d'essai sans la ConceptCar :** `L_Essai_Import`, `L_Echantillons` et `L_Yaris` naissent de `L_Plateau`, et l'on y supprime l'acteur de la voiture (pas l'asset). Les pièces de diagnostic et la CAO se posent ainsi sur le plateau sans la traverser.
4. **La CAO sur CTC-02 seule :**
   - le CATPart pour l'import, la tessellation et le réimport ;
   - le STEP AP242 pour la comparaison ;
   - le réimport montré en changeant la tessellation (décision 16) ;
   - la position du Datasmith Scene Actor, gardée au réimport, montre ce que le réimport respecte.
5. **L'import de la Yaris lancé à 3:20,** juste avant le déjeuner, et compté dans l'atelier : l'import long tourne pendant la pause de midi. L'atelier proprement dit dure 55 minutes, de 5:55 à 6:50.
6. **La hiérarchie, les pivots et la fusion sur la roue USD :**
   - le pivot d'un ensemble ;
   - la copie droite tournée de 180° ;
   - `Select All Descendants` ;
   - *Merge Actors* avec *Pivot Type* *Custom* ;
   - la roue USD gagne pour cela une racine `Roue_USD` au centre de la roue (fiche D).

   L'atelier réinvestit ces gestes sur les quatre roues de la Yaris.
7. **Nanite sur la ConceptCar, sans la modifier :**
   - on la lit (*Mask* rouge, *Nanite Settings* décoché) ;
   - on active Nanite sur CTC-02, puis on le désactive sur les verres de la Yaris ;
   - le maillage de repli se montre sur CTC-02.

   Validé par la session principale le 2 décembre au soir : la décision 25 tient.
8. **Le translucide :** un seul emplacement translucide fait quitter Nanite à toute la pièce (lu dans le code). Le texte le dit, et montre le verre opaque de la ConceptCar.
9. **Les paquets de fin en deux :** `TRL01_ch3_secours.zip` (NIST, `L_Echantillons`) et `TRL01_ch3_secours_yaris.7z` (`Yaris/`, `L_Yaris`). Les essais du matin n'y sont pas, puisque ce sont des pièces de la Yaris qui ne servent plus.
10. **La fiche E** devient une note d'abandon ; le script de la jante reste dans le dépôt pour mémoire.
11. **La roue droite tourne par ses pièces :** la racine `Roue_USD_Droite` reste sans rotation, et ses pièces prennent 180° sur Z, comme les roues droites de la Yaris. Une racine tournée de 180° ferait tourner la roue droite à l'envers pour une même *Rotation* Y.
12. **La tournette de la ConceptCar** se montre de 0°, sa place sur le plateau (décision 10, v3.1), à 90°, puis retour à 0°.
13. **L'archive protégée dès la section 1 (validé par la session principale) :** les fichiers à diagnostiquer et la roue USD, tirés de la Yaris, servent dès la section 1. Le mot de passe est donné à l'ouverture du jour, et le texte le dit dans la section 1.
14. **La Yaris se place sans saisie (v3.1) :** la ConceptCar et la racine de la Yaris sont toutes deux à l'origine, sans rotation. L'apprenant vérifie ces valeurs au lieu de les taper, à l'import comme en atelier.

Ne s'appliquent plus : le masquage des jantes par *Visible*, le réimport avant toute copie, la fusion des écrous, le montage de la jante (v3) ; la racine de la Yaris tournée de 90° (v3.1).

Restent valables de la v2, sans changement :
- le diagnostic FBX sur la Yaris ;
- le Modeling Mode comme boîte à réparations ;
- *Pivot Actor* en défi ;
- le contrat détaillé ;
- les étriers avant ;
- le marquage « OUTSIDE » ;
- l'échelle 1 ;
- les scripts spécifiés seulement ;
- le contrôle de la gauche ;
- l'archive 7z ;
- le dédoublonnage ;
- l'emballage ;
- le palier ★★ sans assemblage.

### Questions ouvertes pour le formateur

Aucune question propre au chapitre 2. Le lien provisoire `https://drive.google.com/drive/folders/TRL01_YARIS_A_DEFINIR` reste à remplacer le jour venu, dans les deux blocs `resource` protégés du texte.
