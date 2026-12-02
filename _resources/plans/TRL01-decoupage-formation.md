# TRL01 · Découpage de la formation en 5 journées

Le cadrage a été établi le 1er décembre 2026 par la session principale, par délégation du formateur pendant son absence. Il a été révisé le 2 décembre 2026 avec les réponses du formateur (v2 : le fil rouge devient une voiture, la Toyota Yaris).

**Version 3, 2 décembre 2026 au soir (validé).** La formation tourne désormais autour d'un **projet de base simple et léger**, conçu par le formateur, avec une **voiture d'appoint**, la ConceptCar d'Epic. Les notions s'apprennent de bout en bout sur ce projet. **La Yaris** sert au traitement de véritables données : import, préparation, application de matériaux sur un projet complet, en démonstration et en exercices de mise en situation. Voir « Le principe de la version 3 ».

**Version 3.1, 3 décembre 2026 (validé) : le projet de base remasterisé.** Le formateur demande de travailler sur des données à jour d'UE 5.8. Le projet de base est **reconstruit à neuf** dans UE 5.8, depuis le modèle *Automotive Product Design & Manufacturing > Blank*, avec *CarRendering* comme référence d'objectif et d'esthétique. Le modèle de voiture, les réglages et les teintes sont mis à jour. L'objectif reste **des rendus photoréalistes de grande qualité**, et la Yaris vient parachever la formation sur une donnée de production réelle. Les cadrages visent une **composition de qualité photographique**, et pas seulement des vues simples d'avant, de trois quarts ou de côté. Voir « Le plateau remasterisé » et les décisions 3, 4, 9, 10, 11, 24 et 28.

Les plans de chapitre, les textes du support et les fichiers d'exercice doivent le respecter.
- Une décision marquée **« validé »** vient du formateur.
- Une décision marquée **« par délégation »** a été prise par la session principale et reste à confirmer.
- Une valeur marquée **« à recaler »** attend une mesure dans le projet de base (voir « Le plateau remasterisé »).

## Ce que vise la formation

La formation fait parcourir Unreal Engine d'un point A à un point B. À la fin, l'apprenant prépare seul, dans Unreal Engine, des images à calculer. Le parcours suit le travail réel d'un imageur :
1. **comprendre l'éditeur.** L'interface se limite à ce qui sert l'imagerie : ni gameplay, ni logique de Blueprint, ni modélisation dans Unreal Engine ;
2. **importer des données de plusieurs sources.**
   - **Polygonales :** depuis Blender, en FBX et en USD. C'est le format de la Yaris, données réelles d'un constructeur.
   - **Surfaciques, issues du design ou de la CAO :** STEP, et Alias à la demande.
   - **CATIA :** le formateur ne fournit aucun fichier. On montre des échantillons publics du NIST (`.CATPart` et STEP), et l'on invite les apprenants concernés à apporter leurs propres données d'essai.
3. **créer et appliquer des matériaux.**
   - D'abord en **projection triplanaire**, l'approche principale.
   - Ensuite, en **projection UV**, simple et rapide. Elle n'est pas l'essentiel et elle a tendance à perdre les apprenants : on la traite en peu de temps, sans théorie du dépliage.
4. **éclairer la scène et la mettre en situation.**
   - Par image : le plateau du projet de base, éclairé par une HDRI.
   - Studio, avec des éclairages construits : le cyclo.
   - Extérieur, avec des environnements montés depuis des bibliothèques d'assets (Megascans, via Fab), de façon rapide, voire procédurale. Aucun modèle maison pour le décor.
5. **placer des points de vue et des cinématiques ;**
6. **calculer et extraire des images** fixes et des séquences.

## Le principe de la version 3 (validé)

- **Un projet simple, de bout en bout.** Chaque notion s'apprend sur le projet de base `TRL01_Imagerie`, léger et maîtrisé : un plateau de prise de vue (un mur courbe, un sol, un éclairage par HDRI) et une voiture d'appoint, la ConceptCar d'Epic. Le formateur a conçu ce projet lui-même, à l'origine comme un exercice de mise en application de fin de formation.
- **Des données réelles, en mise en situation.** Les données 3D complexes servent aux démonstrations et aux exercices qui montrent le travail « en typologie de production » :
  - la Yaris, données de production d'un constructeur : import, préparation, matériaux sur un modèle complet, émissifs, roues animées ;
  - les pièces CAO du NIST : import CATIA et STEP, tessellation, réimport.
- **Le support est centré sur le projet de base.** Les textes, les captures et les quiz s'appuient sur le plateau et la ConceptCar. Une capture de la Yaris s'ajoute au cas par cas, seulement pour un geste propre aux données réelles.
- **Ce que la version 3 abandonne :**
  - la jante de concept en STEP, dessinée par script : elle n'atteignait pas la qualité de production exigée (validé) ;
  - la Julietta (produit Superhive) : sa licence *Editorial* réserve le modèle à un usage personnel, et le formateur n'a pas de licence commerciale (validé, décision 27) ;
  - le gabarit d'encombrement du jour 1, `L_Gabarit` : la ConceptCar est là dès l'ouverture ;
  - la création du projet de la semaine depuis le modèle *MFG Blank*, et son niveau `Main` : on part du projet de base ;
  - le studio d'observation `BP_Observation` et son HDRI : le plateau en tient lieu (décision 17) ;
  - la variante `L_Exterieur_HDRI` : le plateau enseigne déjà l'*HDRI Backdrop*.

## Le public et les conditions

- **Durée et rythme :** 35 heures, en **5 journées complètes**. La formation ne se découpe pas en demi-journées : on raisonne par journée.
- **Public :** débutants dans Unreal Engine. Ce sont des designers, des infographistes 3D et des modeleurs 3D ou CAO.
- **Effectif (validé) :** en présentiel, de 5 à 8 apprenants au plus, et parfois 1 ou 2 seulement.
  - Toute activité collective doit fonctionner avec un seul apprenant : tour de table, revue, galerie, comparaison entre voisins.
  - Prévoir pour chacune une variante « en solo », en une phrase.
- **Logiciel :** Unreal Engine 5.8, interface en anglais. Chaque poste a une carte graphique compatible ray tracing (NVIDIA RTX conseillée).
- **Claviers (validé) :** AZERTY uniquement. La réaffectation de la navigation (`Z` `Q` `S` `D`) est la règle pour tous, au jour 1, et non plus une option.
- **Comptes Epic (validé) :** personnels uniquement. Chaque apprenant se connecte au lanceur et à Fab avec son propre compte.
- **Réseau (validé) :** il varie selon le lieu. La conception n'en dépend pas, et les plans ne prévoient aucune mesure de débit.
- **Préparation des postes (validé).** Ce qui doit être prêt avant le jour 1 est préparé de deux façons :
  - **sur des postes fournis par l'organisme,** le formateur le prépare lui-même ;
  - **sinon,** les éléments sont envoyés aux apprenants avec une consigne d'installation précise.

  Cette consigne est un document unique, `_resources/TRL01-preparation-poste.md`, qui sert dans les deux cas. Le chapitre 1 l'écrit (voir « Les frontières entre chapitres »).
- **Logiciels d'appoint (validé).**
  - Pour retoucher une image : Affinity (gratuit) ou GIMP, Photoshop seulement s'il est présent.
  - Pour lire un EXR : DJV, ou Blender.
- **Une journée dure 7 h,** de 9 h 00 à 12 h 30 et de 13 h 30 à 17 h 00. Elle compte une pause de 15 minutes le matin et une l'après-midi, soit environ 6 h 30 de contenu.
  - Le minutage d'un plan couvre la journée entière, de 0:00 à 7:00. Le déjeuner n'est pas compté.
  - Le déjeuner tombe à 3:30. C'est une coupure naturelle, pas une frontière de chapitre, sauf le jour 5.

## Le calendrier

| Journée | Chapitre | Ce que l'apprenant produit |
|---|---|---|
| Jour 1 | Chapitre 1 · Découverte et prise en main | Son projet `TRL01_Imagerie` ouvert, équipé pour l'USD (le seul plugin à activer), rangé selon la nomenclature, avec le cyclo migré, et la ConceptCar en place sur le plateau |
| Jour 2 | Chapitre 2 · Ingestion et géométrie | Les gestes d'import sur des données simples (FBX à diagnostiquer, USD, pièces du NIST), la ConceptCar lue dans le *Static Mesh Editor*, Nanite activé sur la pièce CTC-02 ; puis, en atelier, la Yaris importée, propre, en Nanite, avec sa hiérarchie et ses pivots de roues, dans `L_Yaris` |
| Jour 3 | Chapitre 3 · Matériaux PBR | La ConceptCar habillée de ses propres matériaux : un master et ses instances, des finitions triplanaires, un décal, de l'usure, une peinture multicouche, du verre ; puis la bibliothèque appliquée à la Yaris complète, avec le pneu en UV et son marquage |
| Jour 4 | Chapitre 4 · Éclairage Lumen et mise en scène | Trois éclairages : par image sur le plateau, artificiel dans le cyclo (Rect Lights, IES, émissifs), naturel au bord d'un parc (Sun & Sky, décor Megascans, dispersion procédurale) ; puis les émissifs de la Yaris |
| Jour 5, matin (3 h 30) | Chapitre 5 · Caméras et traitement de l'image | Quatre points de vue de la ConceptCar (héros 16:9, détail 1:1, profil 16:9, situation 16:9), avec l'exposition, l'étalonnage, une LUT et des effets d'optique ; puis le même jeu posé sur la Yaris |
| Jour 5, après-midi (3 h 30) | Chapitre 6 · Animation et export | La séquence de présentation de la ConceptCar (tournette, mouvement de caméra), les images fixes et la séquence par la Movie Render Queue, les quatre livrables ; les roues de la Yaris qui tournent ; puis 30 minutes de galerie et de bilan |

Pourquoi ce calendrier (par délégation) :
- les quatre premiers blocs du programme sont les plus denses pour un débutant, et chacun tient en une journée ;
- les caméras et l'export sont plus procéduraux. Ils tiennent chacun en une demi-journée, à condition que le chapitre 6 ne garde qu'environ 2 h 45 de contenu technique.

## Les deux fils de la semaine

| Chapitre | Le fil principal : le plateau et la ConceptCar | La mise en situation : la Yaris et le NIST |
|---|---|---|
| 1 | Ouvrir et parcourir le projet de base, faire le constat de ses plugins et activer l'USD, le ranger ; migrer le cyclo. La création d'un projet depuis un modèle est montrée en démonstration | Aucune. L'ouverture du jour 1 montre les images visées en fin de semaine |
| 2 | Les gestes d'import sur des données simples : les FBX à diagnostiquer, l'USD, la CAO du NIST ; le *Static Mesh Editor* sur la ConceptCar, une voiture légère sans Nanite ; l'activation de Nanite sur CTC-02 | La Yaris complète : import, nettoyage, hiérarchie et pivots de roues, Nanite. **C'est l'atelier du chapitre**, puisque l'import est le sujet du jour |
| 3 | Le master et ses instances sur les cinq emplacements de la ConceptCar ; triplanaire, décal, usure, peinture multicouche, verre ; l'aperçu de Substrate | La bibliothèque appliquée à la Yaris complète, une vingtaine d'emplacements ; le pneu en UV avec son marquage de flanc |
| 4 | Trois éclairages : par image sur le plateau, artificiel dans le cyclo (avec les IES), naturel au bord d'un parc | Les émissifs : feux de jour, feux arrière, écran ; en défi, les faisceaux IES des phares |
| 5 | Les quatre caméras, l'exposition physique, l'étalonnage, la LUT, les effets d'optique | Le même jeu de caméras posé sur la Yaris |
| 6 | La tournette, le mouvement de caméra, une séquence par image fixe, la *Movie Render Queue*, les quatre livrables | Les roues qui tournent pendant la tournette ; en défi, la voiture qui roule |

### Le fil principal : le projet de base et la ConceptCar (validé)

**En version 3.1, le projet de base est reconstruit à neuf** (décision 3) : `TRL01_Imagerie`, créé depuis *Automotive Product Design & Manufacturing > Blank* d'UE 5.8, avec la ConceptCar d'UE 5.8, le mur du formateur, des textures CC0 et une HDRI livrée avec le moteur. *CarRendering* n'est plus copié : il sert de référence. Ce qui suit décrit cette référence.

**Le projet d'origine,** *CarRendering_final*, créé sous UE 5.3, a été inspecté le 2 décembre en lecture seule par la session principale. Il est dans `Documents\Unreal Projects\CarRendering\` sur le poste du formateur.
- **Le moteur :** UE 5.8. Lumen en ray tracing matériel, Nanite, *Auto Exposure*, *Motion Blur* et *Lens Flare* désactivés par défaut, lumières en unités physiques, *Working Color Space* en sRGB. **Substrate est désactivé** : la recette l'active (décision 5).
- **Les plugins activés :** *Modeling Tools Editor Mode*, *Movie Render Queue*, *HDRI Backdrop*. Ni Datasmith, ni USD.
- **Le niveau `RenderMap`,** le niveau de démarrage :
  - un *HDRI Backdrop*, avec le ciel clair du moteur (`/Engine/EditorMaterials/AssetViewer/T_ClearSky`) et sa *Sky Light* ;
  - un *Post Process Volume*, qui surcharge l'exposition et l'exposition locale ;
  - un mur courbe, `SM_CarRendering_Wall` : **un carré fermé à coins arrondis**, d'environ 21 × 21 m hors tout et 3 m de haut, au sommet arrondi, qui entoure la voiture (capture du formateur, 3 décembre). Ce n'est ni un arc, ni un anneau circulaire ;
  - un sol, le plan du moteur (`/Engine/BasicShapes/Plane`) à l'échelle 30, soit 30 × 30 m ;
  - la ConceptCar ;
  - aucune lumière artificielle.
- **Les caméras et le rendu :** trois caméras cinéma dans trois Level Sequences d'une image, `Stillshot_Cam01` à `03`, une file `RenderQueue` et un réglage `RenderSettings` de la *Movie Render Queue*. C'est le schéma de production du formateur : une séquence par image fixe, mises en file. D'après la lecture de la session du chapitre 6 :
  - `RenderSettings` est un préréglage *Legacy* : anticrénelage (*Spatial Sample Count*), une variable de console, *Game Overrides*, **la passe Path Tracer** et une sortie JPG ;
  - `RenderQueue` contient trois travaux, un par `Stillshot_Cam`, avec ce préréglage ;
  - le Path Tracing est actif dans le projet (`r.PathTracing=True`). Le formateur calcule donc ses images fixes au Path Tracer.
- **Le décor :** `MI_Wall` et `MI_Ground` sont deux instances de `M_Master_noReapeat`. `M_Master` semble inutilisé : la recette le vérifie.
- **Le poids :** 294 Mo, dont environ 280 Mo pour deux jeux de textures Megascans en 4K (couleur, normale, ORD), que la *Fab Standard License* interdit de redistribuer. La recette les remplace par des textures CC0 (décision 28).

**La ConceptCar.** `SM_AutomotiveTP_Car`, un seul maillage. Voici ce qu'en disent les étiquettes de l'asset du modèle d'UE 5.8, lues par les sessions des chapitres 2 et 4 et vérifiées par la session principale :
- **ses dimensions :** environ 439 × 205 × 148 cm ; environ 125 000 triangles, un seul LOD, un canal d'UV (de qualité inconnue) ;
- **pas de Nanite** (`NaniteEnabled False`) : c'est une voiture légère, qui s'en passe. On ne l'active pas, puisqu'on ne modifie pas l'asset d'Epic (décision 25) ;
- **cinq emplacements de matériau,** avec leurs matériaux d'Epic :

  | Emplacement | Ce qu'il porte | Matériau d'Epic |
  |---|---|---|
  | `CarPaint` | La carrosserie peinte | `MI_CarPaint` |
  | `Plastic_Black_FullGloss` | Les vitrages | `M_Glass`, **opaque** (*Blend Mode Opaque*) |
  | `Plastic_Black_Matte` | Les plastiques noirs mats | `M_TireRubber` |
  | `Metal` | Les pièces métalliques | `M_Metal` |
  | `TireRubber` | Les pneus | `M_TireRubber` |

- **Ce qu'elle n'a pas :** ni roues séparées, ni hiérarchie, ni phares, ni feux, **ni vitres transparentes**. Les gestes qui en ont besoin passent par la Yaris.
- **Ses vitres restent opaques** (décidé avec la session du chapitre 3) : Epic les fait en verre noir brillant, opaque, sans doute parce qu'il n'y a pas d'habitacle derrière (à vérifier à l'écran). On ne lui pose jamais de matériau translucide. Le verre translucide se construit sur un témoin, puis sert pour de vrai sur la Yaris.
- **La copie du formateur est une autre version :** enregistrée par UE 5.3, elle mesure environ 367 × 172 × 124 cm, compte environ 140 000 triangles et n'a que quatre emplacements (`CarPaint`, `Glass`, `Metal`, `TireRubber`). La voiture d'UE 5.8 est donc environ 20 % plus grande : la recette vérifie sa place sur le plateau, et les cadrages du formateur sont à reprendre.
- **D'où elle vient :** c'est le paquet de contenu partagé `ConceptCar` des modèles *Photo Studio* et *Collab Viewer* d'UE 5.8 (`Templates/TemplateResources/Standard/ConceptCar`). Un projet créé depuis le modèle *Photo Studio* la range dans `/Game/ConceptCar/Car/`.
- **Le projet du formateur** en contenait une copie enregistrée par UE 5.3, dans `/Game/_MyFolder/Car/`. La recette la remplace par celle du modèle d'UE 5.8, au chemin du modèle (décision 25).

### Le fil de mise en situation : la Yaris (validé)

- **Les données :** le formateur fournit le modèle complet. Il est déjà sur le poste, dans `_resources/yaris_data_src/`, **exclu du dépôt par le `.gitignore`**. La session du chapitre 2 l'a inventorié le 2 décembre, en lecture seule :
  - des FBX de Maya 2022, datés de 2021, en centimètres, en Y-Up ;
  - environ 10,6 millions de triangles : 6,0 pour l'extérieur, 3,5 pour l'intérieur complet, 1,1 pour les roues ;
  - environ 1 590 maillages, nommés par les numéros de pièce du constructeur, et environ 150 matériaux, nommés par des codes de couleur et de grain ;
  - aucune UV exploitable, tous les pivots à l'origine, des symétries cuites sans échelle négative, une conduite à gauche ;
  - à côté : un fichier Maya `.mb` et un fichier Blender « CMFTool ».
- **Ce sont des données de production du constructeur.** Les numéros de pièce et les codes de matériaux ne figurent ni dans les plans, ni dans les textes, ni dans les fichiers d'exercice. Ces données ne sont jamais commitées.
- **Le formateur a confirmé** que ce sont bien les données complètes de la formation. `RE` signifie « remontage » : le contenu de `RE/` peut être redondant avec les fichiers isolés I, O, R, S et W.
- **La préparation (validé) :** un script Blender rejouable les met aux normes de la formation (décision 14).
  - Il part des FBX sources, et non du fichier Blender « CMFTool » : l'extérieur de `RE/`, plus les fichiers I, R, S et W.
  - Il élimine les doublons entre `RE/` et les fichiers isolés.
- **La diffusion (validé) :** ce sont des données du constructeur. Elles ne vont jamais sur un dépôt public ; elles circulent en archives protégées par mot de passe (voir « L'hébergement »).

**Les règles de la mise en situation (par délégation) :**
- **Un niveau à part.** Elle se fait dans `L_Yaris`, né de `L_Plateau` au chapitre 2 : la Yaris prend la place de la ConceptCar sur le même plateau. `L_Plateau` reste ainsi léger.
- **Minutée et annoncée.** Chaque activité sur la Yaris est présentée comme un travail de production, avec sa durée.
- **Jamais un prérequis du fil principal.** Un apprenant qui saute une mise en situation suit le reste de la semaine sans manque. Seule exception : **le chapitre 2, dont les données de la Yaris sont le sujet** (« des exercices d'import et de traitement de données », selon le formateur). Les fichiers à diagnostiquer et la roue USD, tirés de la Yaris, y servent dès la section 1, et l'import complet est l'atelier du jour, avec son paquet de secours. L'archive protégée `TRL01_ch2_yaris.7z` est donc ouverte dès le début du jour 2 (par délégation, à la question de la session du chapitre 2).
- **Ses propres paquets de secours,** protégés (voir « Les fichiers d'exercice »).
- **Les captures :** au cas par cas, pour un geste propre aux données réelles (import, hiérarchie, pneu en UV, émissifs, roues).

### Les pièces CAO du NIST (validé)

La donnée CAO de démonstration repose sur des échantillons publics du NIST. La jante de concept dessinée par script est abandonnée : elle n'atteignait pas la qualité de production exigée par le formateur.
- **La pièce principale :** CTC-02 (*Combined Test Case*), en `.CATPart` CATIA V5-6R2019, avec son STEP AP242. Elle mesure environ 680 × 860 × 400 mm.
- **Le défi ★★ :** les pièces FTC-07 à 10, en STEP AP242 (décision 22).
- **Le réimport** se montre en changeant la tessellation de CTC-02 (décision 16).
- Les aperçus des pièces sont dans `_resources/plans/apercus/` (`nist_ctc02.png`, `nist_ftc07-10.png`).

### Les données sources

| Source | Contenu | Production |
|---|---|---|
| Projet de base | `TRL01_ch1_projet.zip` : le projet `TRL01_Imagerie`, sans la ConceptCar ni aucun contenu Fab, une dizaine de mégaoctets | Reconstruit à neuf dans UE 5.8 par la recette `tool/production/recette_projet_base.md`, déroulée par la session principale avec le MCP Unreal Engine (décision 3) |
| Voiture d'appoint | La ConceptCar d'Epic | Copiée avant le jour 1 depuis le projet `TRL01_PhotoStudio` de l'apprenant (décision 25). Jamais dans nos archives |
| FBX, depuis Blender | La Yaris complète, `TRL01_ch2_yaris.fbx`. C'est le format pivot de la mise en situation | Données de production fournies par le formateur, préparées par un script Blender rejouable (décision 14) |
| FBX « à diagnostiquer » | Cinq FBX `TRL01_ch2_diag_…`, dans l'archive protégée `TRL01_ch2_yaris.7z` : le rétroviseur gauche, sain puis avec des défauts volontaires (échelle, Y-Up, normales inversées), et la roue avant gauche avec son pivot à l'origine de la voiture | Le même script Blender |
| USD | `TRL01_ch2_roue.usd`, dans l'archive protégée `TRL01_ch2_yaris.7z` : la roue avant gauche complète, en Y-Up, pour montrer l'import USD et les axes | Le même script Blender |
| CATIA V5 (`.CATPart`) et STEP du NIST | `TRL01_ch2_nist_catia.zip` : la pièce CTC-02 en CATIA V5-6R2019, avec son STEP AP242. `TRL01_ch2_nist_step.zip` : les pièces FTC-07 à 10 en AP242, pour le défi ★★. Elles sont conçues pour s'assembler, mais chaque fichier a son propre repère : à l'import, elles ne s'assemblent pas d'elles-mêmes. Datasmith d'UE 5.8 lit CATIA V5 jusqu'à V5-6 R2024 | Téléchargées sur le site du NIST. D'après la page du NIST, elles s'utilisent « sans aucune restriction » ; le NIST apprécie d'être cité et interdit l'usage de son logo. On les cite dans le texte |
| Données des apprenants | CATIA, Alias ou autre, non confidentielles | Apportées par les apprenants concernés, à l'invitation de la consigne de préparation |
| Alias (`.wire`) | Démonstration à la demande seulement | Le formateur installe Alias Surface au cas par cas, si des apprenants le demandent. Le contenu est prêt dans le texte, en encart optionnel |
| Textures du plateau | Un béton peint pour le mur, un béton de sol, en 2K | Bibliothèques CC0 (Poly Haven, ambientCG), à la place des Megascans du projet d'origine (décision 28) |
| Textures PBR | Lots de textures | Bibliothèques CC0 (Poly Haven, ambientCG). Pas de Fab au chapitre 3 |
| Texture du flanc de pneu | Marquage fictif : marque inventée, dimension, mention « OUTSIDE » | Maison, produite avec le script Blender, aucune marque réelle |
| HDRI | Images d'environnement | Les 5 HDRI 4K, sous licence CC0, livrées avec le plugin *HDRI Backdrop* : sur le plateau, `ostrich_road_4k` d'abord, à valider à l'écran avec le formateur (décision 28) ; les autres pour changer d'ambiance au chapitre 4. En repli, une HDRI CC0 de ciel clair de Poly Haven, importée sous `HDR_Plateau` |
| IES | Profils photométriques | Les 6 profils livrés avec le moteur, dans `/Engine/EngineLightProfiles/`. En complément, une sélection des profils Pixar RenderMan, dans le domaine public (CC PDM 1.0), dans `TRL01_ch4_ies.zip`, à télécharger à la production avec l'accord du formateur. Aucun jeu d'IES sous licence CC0 n'existe, et ieslibrary.com n'accorde aucune licence (constats du chapitre 4) |
| Fond de studio | Cyclo `SM_HalfDome` | Migré au jour 1, dans l'exercice *Migrate*, depuis le projet `TRL01_PhotoStudio` du modèle *Photo Studio*, préparé avant le jour 1. Il est rangé dans `TRL01/Environment/HalfDome/` et sert au studio à éclairage artificiel du chapitre 4 (décision 26). Contenu d'Epic, aucun modèle maison. Il mesure environ 21,9 × 17,9 × 6,1 m à l'échelle 1 : une voiture y tient avec du recul, **sans mise à l'échelle** |
| Décor extérieur | Assets 3D et surfaces | Megascans, gratuits sur Fab depuis le 5 novembre 2026, sous la *Fab Standard License*, qui interdit de les redistribuer seuls. Chaque apprenant les importe avec son propre compte Epic. Aucun contenu Fab dans nos archives ni dans nos corrigés. Repli : Poly Haven ou ambientCG (CC0) |

### L'état des deux fils d'un chapitre à l'autre

| Fin du jour | Le fil principal | La mise en situation |
|---|---|---|
| 1 | Le projet est équipé (*USD Importer*, unités) et rangé. Le cyclo est migré dans `TRL01/Environment/HalfDome/`. `L_Plateau` est tel que livré | Pas encore de Yaris |
| 2 | La ConceptCar a été lue dans le *Static Mesh Editor*, sans modification. Les pièces du NIST sont importées dans `TRL01/Echantillons/`, dans le niveau `L_Echantillons` | La Yaris est importée et rangée dans `/Game/TRL01/Yaris/`, dans `L_Yaris`, né de `L_Plateau`. Nanite est actif sur les pièces opaques, pas sur les pièces transparentes. La hiérarchie et les pivots des roues sont en place |
| 3 | La ConceptCar porte ses propres matériaux, affectés sur l'acteur. La bibliothèque est dans `/Game/TRL01/Materials/` | La Yaris est habillée avec la même bibliothèque. Ses pièces émissives gardent un matériau neutre provisoire |
| 4 | Le plateau est réglé. `L_Studio` (le cyclo, à éclairage artificiel) et `L_Exterieur` (le parc) sont nés de `L_Plateau` par *Save Current Level As* | Les émissifs de la Yaris sont en place |
| 5, midi | Les caméras sont posées et réglées dans `L_Plateau`, et `CAM_Situation` dans `L_Exterieur`, avec l'étalonnage | Les caméras du plateau sont copiées dans `L_Yaris` |
| 5, soir | `LS_Plateau_Presentation` est montée, les rendus sont exportés et les quatre livrables sont dans la galerie | Les roues de la Yaris tournent dans `LS_Yaris_Presentation` |

Chaque chapitre a ses **paquets de secours**, un par fil : l'état de fin du chapitre précédent. Un apprenant absent, en retard ou qui a perdu son travail peut ainsi démarrer avec les autres (voir « Les fichiers d'exercice »).

## Le projet des apprenants

**Le projet de base (validé).** Chaque apprenant reçoit le projet `TRL01_Imagerie` avant le jour 1, dans `TRL01_ch1_projet.zip`. Il ne le crée pas. Le chapitre 1 montre la création d'un projet depuis un modèle en démonstration : *Automotive Product Design & Manufacturing > Blank*, le modèle le plus proche du métier, **et celui dont le projet de base est né** (version 3.1).

**Avant le jour 1** (consigne de préparation) :
1. créer un projet `TRL01_PhotoStudio` depuis le modèle *Photo Studio*, dans `C:\TRL01\Projets\` ;
2. extraire `TRL01_ch1_projet.zip` dans `C:\TRL01\Projets\` ;
3. éditeur fermé, copier le dossier `TRL01_PhotoStudio\Content\ConceptCar\` dans `TRL01_Imagerie\Content\` ;
4. ouvrir `TRL01_Imagerie` une première fois et attendre la fin de la compilation des shaders, plus longue avec Substrate.

**Les réglages du projet de base, ceux du modèle *MFG Blank* d'UE 5.8** (décisions 4 et 5, version 3.1) :
- **Plugins actifs** (lus dans `TP_MFG_BlankBP.uproject` d'UE 5.8.4) : Datasmith Importer, Datasmith CAD Importer, Datasmith C4D Importer, Interchange, Dataprep, Variant Manager, Sun Position, HDRI Backdrop, Python, Modeling Tools, *Movie Render Queue* et le plugin de sa passe de masques (*Movie Render Queue Additional Render Passes*), AxF. S'y ajoutent ceux qu'UE 5.8 active dans tout projet : Fab, PCG, Bridge et Light Mixer. Le modèle désactive explicitement *Sequencer Scripting* ; aucun chapitre n'en a besoin.
- **Plugin activé par les apprenants au jour 1 :** *USD Importer* (bêta), avec un redémarrage. C'est le seul.
- **Réglages de rendu :** ray tracing matériel actif ; Lumen avec l'éclairage par impact pour les réflexions (`r.Lumen.HardwareRayTracing.LightingMode=1`), et les réflexions des translucides au premier plan ; Nanite ; Path Tracing ; *Auto Exposure* et *Motion Blur* désactivés par défaut ; **Substrate actif** (`r.Substrate=True`). Ce sont les réglages qu'Epic a choisis pour l'automobile.
- **Contenu du modèle :** `/Game/InterchangePipeline/` est gardé ; le niveau `/Game/Main` est supprimé par la recette.
- **Niveau de démarrage :** `L_Plateau`.

**Ce que la session du chapitre 1 a constaté dans UE 5.8.4,** et qui reste valable :
- **Les unités :** on coche *Display Units on Component Transforms* (*Project Settings > Editor > Appearance > Units*). L'affichage reste en centimètres, et la règle de la semaine est de taper l'unité dans le champ (`25mm`).
- **L'espace de couleurs :** le *Working Color Space* est montré, et gardé en *sRGB / Rec709*.
- **Le Starter Content :** il n'existe plus. Les exercices utilisent `/Engine/BasicShapes`.
- **Créer un niveau :** *File > New Level* pointe vers un modèle qui n'est pas copié dans le projet. La méthode de la semaine : ouvrir `L_Plateau`, puis *File > Save Current Level As*. Le nouveau niveau garde ainsi le plateau, son éclairage et `PPV_Global`.

**Un seul projet pour la semaine.** Il s'appelle `TRL01_Imagerie`, et chaque apprenant le garde du lundi au vendredi.

**L'arborescence.** Le projet de base la commence ; le chapitre 1 la complète, et tous les chapitres la suivent :

```text
Content/
  ConceptCar/      la voiture d'appoint d'Epic, au chemin du modèle Photo Studio ; on n'y touche pas
  InterchangePipeline/  les piles d'import du modèle MFG Blank, laissées telles quelles
  TRL01/
    Maps/          L_Plateau (projet de base), L_Decouverte et L_MiseEnPlace (essais du chapitre 1), L_Echantillons, L_Yaris, L_Yaris_Soir, L_Plateau_HDRI (essai du chapitre 4), L_Studio, L_Exterieur
    Environment/   Plateau/ (projet de base), HalfDome/ (chapitre 1), décor et graphes PCG (chapitre 4)
    Yaris/         Polygonal/ : la géométrie de la Yaris, en FBX et en USD    (chapitre 2)
    Echantillons/  données d'essai : NIST, données des apprenants             (chapitre 2)
    Materials/     Master/, Instances/, Functions/, Demo/                     (chapitre 3)
    Textures/      dont LUT/ (chapitre 5)                                      (chapitre 3)
    Decals/                                                                    (chapitre 3)
    Lighting/      IES/, HDRI/                                                 (chapitre 4)
    Cinematics/    Level Sequences, caméras                                    (chapitres 5 et 6)
  Fab/             contenus Fab ou Megascans, dans le dossier créé par le plugin, laissé tel quel
```

**`TRL01/Yaris/` et les niveaux `L_Yaris…` sont les seuls endroits qui contiennent la Yaris.** Les instances de matériaux qui lui sont propres restent dans `TRL01/Materials/` : ce ne sont pas des données du constructeur.

**La nomenclature.** Elle suit la page d'Epic *Recommended Asset Naming Conventions*, vérifiée par la session du chapitre 1 pour UE 5.8. Le chapitre 1 l'enseigne, et les autres chapitres l'appliquent.

Certains préfixes sont des conventions de la formation, ajoutées à celles d'Epic, et présentées comme telles :
- `L_`, `MF_`, `PCG_`, `MRG_` et `MRQ_` ;
- les suffixes de textures.

Le chapitre 1 enseigne les préfixes de base : `SM_`, `M_`, `MI_`, `MF_`, `T_`, `L_`, `LS_`, `BP_`, `HDR_`. Chaque préfixe spécialisé est présenté par le chapitre qui crée l'asset concerné : `PCG_` au chapitre 4, `MRG_` et `MRQ_` au chapitre 6.

**Le contenu d'Epic garde ses noms.** La ConceptCar (`SM_AutomotiveTP_Car`, `MI_CarPaint`…) et le cyclo (`SM_HalfDome`) ne sont pas renommés : on les reconnaît à leur dossier.

**L'exception CAO (validé).** Les maillages issus de la CAO (échantillons NIST) gardent le nom de la pièce, sans `SM_`, pour que le réimport Datasmith reste possible. Les maillages de la Yaris, polygonaux, prennent `SM_`. Les acteurs portent le nom de la pièce, sans préfixe.

| Préfixe | Type d'asset |
|---|---|
| `SM_` | Static Mesh |
| `M_` | Material |
| `MI_` | Material Instance |
| `MF_` | Material Function |
| `T_` | Texture, avec un suffixe : `_BC`, `_N`, `_ORM`, `_R`, `_M`, `_AO`, `_H`, `_E`, `_Mask`. Le décor du plateau garde le paquetage de ses textures d'origine : `_ORD` (occlusion, rugosité, déplacement) |
| `L_` | Niveau. La page d'Epic n'en donne aucun ; `L_` est l'usage d'Epic dans Lyra |
| `LS_` | Level Sequence |
| `HDR_` | Image HDRI |
| `MRG_` | Configuration Movie Render Graph |
| `MRQ_` | File de rendu enregistrée |
| `BP_` | Blueprint |
| `PCG_` | Graphe PCG |

## Les frontières entre chapitres

Chaque notion a **un seul chapitre propriétaire**. Ailleurs, elle est seulement réutilisée, ou annoncée en une phrase. Les chapitres tournent en parallèle : ces frontières évitent les redites et les trous.

**Chapitre 1 · Découverte et prise en main (jour 1)**
- **Il traite :**
  - le temps réel face au précalculé : Lumen, Nanite, l'architecture du moteur ;
  - le lanceur ; la création d'un projet depuis un modèle, **en démonstration** ; l'ouverture du projet de base `TRL01_Imagerie` ;
  - la configuration initiale :
    - les plugins : constat de ce que le projet active (ceux du modèle *MFG Blank*), et activation d'*USD Importer*, le seul qui manque, avec un redémarrage (décision 4) ;
    - les unités d'affichage ;
    - l'espace de couleurs de travail du projet, sans l'étalonnage ;
    - le ray tracing matériel et la qualité de la vue ; Substrate, cité en une phrase ;
    - **la navigation en AZERTY,** réaffectée par tous ;
  - l'interface, sur `L_Plateau` : vue 3D, Outliner, Details, Content Browser, *Place Actors*, modes, barre d'outils ;
  - la navigation, les raccourcis, la manipulation (transformations, aimantation, pivot), sur la ConceptCar et le plateau ;
  - les niveaux : ouvrir, enregistrer, créer par *Save Current Level As* ;
  - le Content Browser : dossiers, nomenclature, renommer, déplacer, *Update Redirector References* (l'ancien *Fix Up Redirectors*), *Migrate* (le cyclo, depuis `TRL01_PhotoStudio`) ;
  - l'enregistrement.
- **Il écrit aussi la consigne de préparation du poste,** `_resources/TRL01-preparation-poste.md`. Elle rassemble ce que les chapitres 1 à 6 demandent avant le jour 1, pour le formateur comme pour un apprenant qui prépare son propre poste, dont la mise en place du projet de base et de la ConceptCar.
- **Il ne traite pas :**
  - l'import : un glisser-déposer peut être montré, mais les réglages appartiennent au chapitre 2 ;
  - la création de matériaux ;
  - l'éclairage : le plateau est déjà éclairé ; une phrase annonce que le chapitre 4 explique comment.
  Il travaille avec le projet de base, des formes simples et du contenu du moteur.

**Chapitre 2 · Ingestion et géométrie (jour 2)**
- **Il traite :**
  - Interchange et Datasmith ;
  - l'import polygonal FBX et USD, sur les fichiers à diagnostiquer et la roue USD : échelles, axes (Y-Up ou Z-Up), pivots, normales. Les réglages d'export côté Blender sont donnés sous forme de recette ;
  - l'import CAO, sur les pièces du NIST :
    - CATIA et STEP (la pièce CTC-02), et Alias en encart optionnel, à la demande ;
    - la tessellation (*Chord Tolerance*, *Max Edge Length*, *Normal Tolerance*) ;
    - la hiérarchie d'assemblage, la Datasmith Scene et le réimport ;
  - le *Static Mesh Editor*, sur la ConceptCar, lue sans être modifiée : dimensions, triangles, emplacements ; en visualisation Nanite, elle apparaît comme une voiture légère qui s'en passe ;
  - Nanite : activation, visualisation, maillage de repli, limites, pratiqués sur nos assets, la pièce CTC-02 du NIST puis la Yaris ;
  - le nettoyage : pivots, fusions, organisation ;
  - les pièces transparentes ;
  - **l'atelier : la Yaris complète,** importée, nettoyée, rangée, avec sa hiérarchie et ses pivots de roues, dans `L_Yaris`.
- **Il ne traite pas** les matériaux. Les matériaux importés restent des matériaux provisoires.
- **Il est propriétaire du contrat de données de la Yaris** (décision 14). Toute modification d'un nom, d'une pièce ou d'un emplacement de matériau passe par la session principale, qui la relaie.

**Chapitre 3 · Matériaux PBR (jour 3)**
- **Il traite, sur la ConceptCar :**
  - le Material Editor et la logique des canaux PBR ;
  - un master material paramétrique et ses Material Instances, affectées sur l'acteur `ConceptCar`, aux cinq emplacements (`CarPaint`, `Plastic_Black_FullGloss` pour les vitrages, `Plastic_Black_Matte`, `Metal`, `TireRubber`). Les assets d'Epic ne sont jamais modifiés ; ses matériaux d'origine servent de référence de comparaison ;
  - la **projection triplanaire d'abord**, avec les fonctions fournies et une lecture guidée de leurs zones utiles ;
  - les décals : une signature « ÉDITION CONCEPT · TRL01 » sur les deux flancs, des décals rattachés à l'acteur `ConceptCar`, qui suivent donc la tournette ;
  - les masques d'usure : bas de caisse (30 cm), poussière de frein (70 cm), voile clair sur les pneus. La fonction fournie `MF_Degrade_Hauteur` lit la **position locale**, comme la triplanaire (décision 8) : la salissure suit la voiture, même posée sur un podium, et tourne avec une roue. Pour une pièce dont l'origine n'est pas au sol, comme les roues de la Yaris, centrées sur leur axe, `Hauteur_Usure` reste à 10 000, sans limite ;
  - les matériaux complexes : Clear Coat multicouche (`MI_Peinture`, le rouge cerise validé), aluminium brossé en triplanaire sur `Metal` (`MI_Alu_Brosse`, avec deux textures maison, `T_Brosse_R` et `T_Brosse_N`), plastique grainé en triplanaire sur `Plastic_Black_Matte` (`MI_Plastique_Noir`, réutilisé ensuite sur la Yaris), verre fumé opaque sur `Plastic_Black_FullGloss` (`MI_Verre_Fume`) ;
  - le verre translucide, clair et teinté, construit et jugé sur un témoin (une vitre faite d'un cube du moteur), puis supprimé ;
  - les paliers : le coloris B (★), une seconde instance de peinture ; un coloris C « carbone nu » (★★), posés à l'essai sur `CarPaint` puis retirés ;
  - l'aperçu de Substrate, en 20 minutes (validé).
  - **`L_Plateau` reste propre :** les essais du jour (cube, témoin de verre, grille de sphères `BP_Grille_PBR`) sont supprimés avant la fin du chapitre.
- **Il traite, en mise en situation sur la Yaris :**
  - la bibliothèque appliquée au modèle complet, une instance par emplacement du contrat (décision 14), avec les plastiques grainés, les chromes, les optiques, le vrai verre translucide, les plaques et leurs numéros en décal, et l'usinage concentrique de la jante d'origine (`MI_Jante`, centré par l'origine de `SM_Jante`) ;
  - **une pièce en projection UV, le pneu, en 30 minutes au plus,** sans dépliage, avec la texture du flanc.
- **Ce qu'il ne traite pas, et comment il juge les matériaux :**
  - **pas d'émissifs,** qui appartiennent au chapitre 4 ;
  - **pas de Fab,** annoncé en une phrase pour le chapitre 4 ;
  - **pour juger les matériaux,** il travaille sur `L_Plateau` tel que livré, avec son éclairage et son exposition, présentés sans cours d'éclairage (décision 17).

**Chapitre 4 · Éclairage Lumen et mise en scène (jour 4)**
- **Il traite :**
  - les principes de Lumen et ses réglages de qualité, dans le Post Process Volume, pour la seule partie lumière, dont ce que le modèle *MFG Blank* règle déjà pour l'automobile (l'éclairage par impact des réflexions) ;
  - une exposition fixe et simple, pour juger la lumière : la seule *Exposure Compensation* (décision 9) ;
  - **l'éclairage par image, sur le plateau :** l'*HDRI Backdrop* et sa *Sky Light*, leurs réglages, une HDRI réglée en luminance de jour, la rotation du soleil de l'HDRI pour sculpter la carrosserie, le changement d'HDRI dans `L_Plateau_HDRI`. La scène est déjà montée : cette partie est courte ;
  - **l'éclairage artificiel, dans le cyclo** (`L_Studio`, décision 26) : Rect Lights, diffusion douce, longues bandes de reflet sur la carrosserie, unités physiques, **les spots IES qui dessinent leurs halos sur le fond courbe**, et un émissif de studio ;
  - **l'éclairage naturel, au bord d'un parc** (`L_Exterieur`) : Sun & Sky et Sky Atmosphere ; le décor monté depuis Fab ou Megascans, et dispersé de façon procédurale avec PCG, de façon simple ;
  - **en mise en situation sur la Yaris :** les émissifs (feux de jour, feux arrière, écran) ; en défi, les faisceaux IES des phares.
- **Il ne traite pas** les caméras cinéma. Les vues de travail passent par les signets de la vue 3D.
- **Il n'exporte pas d'image.** L'atelier finit par un geste de « trace » de 5 minutes au plus : la vue en *Game View*, puis *High Resolution Screenshot* avec ses réglages par défaut (décision 19). Les réglages de cet outil restent au chapitre 6.

**Chapitre 5 · Caméras et traitement de l'image (jour 5, matin)**
- **Il traite :**
  - le Cine Camera Actor : focale, capteur, profondeur de champ, mise au point ;
  - **la composition photographique** (version 3.1, demande du formateur) : la règle des tiers et les repères de composition de la vue, les lignes directrices, l'espace devant la voiture, la hauteur de la caméra, la focale et la perspective, la profondeur de champ comme outil de lecture ;
  - le cadrage, avec des images composées sur la ConceptCar, et non de simples vues d'avant, de trois quarts ou de côté (décision 11) ;
  - l'exposition physique : ISO, vitesse, ouverture, réglées comme un photographe en plein jour sur le plateau ;
  - l'étalonnage dans le Post Process Volume ;
  - les LUT, la courbe de ton ;
  - les effets d'optique : bloom, vignettage, lens flares, aberration chromatique ;
  - **en mise en situation :** le jeu de caméras du plateau copié dans `L_Yaris`, avec la mise au point reprise sur la Yaris.
- **Il ne traite pas** la capture ni l'export, qui appartiennent au chapitre 6.

**Chapitre 6 · Animation et export (jour 5, après-midi)**
- **Il traite :**
  - la Level Sequence et le Sequencer, les Camera Cuts ;
  - l'animation des caméras et des objets : la tournette de la ConceptCar et un mouvement de caméra, avec ses propres caméras de séquence (décision 10) ;
  - les images fixes par une Level Sequence d'une image par caméra, le schéma du projet du formateur ;
  - *High Resolution Screenshot*, ses réglages et la validation des angles de vue ;
  - la Movie Render Queue : anticrénelage spatial et temporel, formats, passes de rendu ;
  - l'export d'images fixes et de séquences, avec des temps de rendu courts en séance (décision 20) ;
  - **en mise en situation :** les roues de la Yaris qui tournent pendant la tournette, par la hiérarchie et les pivots du chapitre 2 ; en défi, la voiture qui roule ;
  - la galerie et le bilan.

## Les règles pédagogiques

Ce sont celles du support Blender, adaptées à la journée.

1. **Durée.** Un chapitre d'une journée tient en 7 h, pauses comprises, déjeuner non compté. Les chapitres 5 et 6 tiennent chacun en 3 h 30, et le 6 garde environ 30 minutes de galerie et de bilan.
2. **Périmètre.** Le plan couvre les points du programme qui lui reviennent, sans empiéter sur un autre chapitre (voir « Les frontières entre chapitres »).
3. **Pas de redite.** Une notion se voit une fois, dans son chapitre propriétaire, puis elle se réutilise.
4. **Continuité.**
   - L'état de chaque fil au début d'un chapitre est celui de la fin du chapitre précédent.
   - Un paquet de secours par fil permet de commencer sans le travail de la veille.
5. **Progression.**
   - Une notion nouvelle à la fois : démonstration de 10 minutes au plus, puis pratique guidée, puis pratique autonome.
   - Jamais plus de 15 minutes sans toucher la souris.
   - L'atelier de fin de chapitre réinvestit les notions, sans en introduire de nouvelles.
   - Aucun chapitre n'exige une notion qui n'est expliquée que plus tard.
   - Chaque chapitre rappelle en ouverture où l'on en est et ce que l'on va construire.
6. **Vérification des acquis.** Elle passe uniquement par les quiz de l'application, au moins un par section. Le support ne contient aucune grille d'autoévaluation : la satisfaction est gérée en externe par VIV Formation.
7. **Rédaction.**
   - Vouvoiement, phrases simples, pas d'emoji.
   - Les réglages sont présentés comme des options, jamais comme des prérequis.
   - Toute valeur à saisir porte son unité.
   - Les libellés d'Unreal Engine 5.8 sont donnés en anglais, en italique, tels qu'ils apparaissent dans l'éditeur.
8. **Captures avant tout.** C'est une formation à un logiciel : chaque menu, bouton ou panneau cité a sa capture.
   - Les captures montrent le plateau et la ConceptCar. Une capture de la Yaris n'apparaît que pour un geste propre aux données réelles.
   - Dans cette phase, les captures sont des emplacements réservés (`assets/images/placeholder_<sujet>_unreal.jpg`). Le plan en donne la liste et la description.
9. **Pour ceux qui avancent vite (validé).** Les défis restent dans le chapitre, en paliers ★ et ★★. Ils servent aussi d'exercices complémentaires : une caméra de plus, un livrable de plus, un niveau de difficulté de plus. La rubrique *Pour aller plus loin* et les défis séparés ne sont pas prévus pour l'instant.
10. **Les petits groupes (validé).** Une activité collective a toujours sa variante pour un apprenant seul (règle « Effectif » ci-dessus).
11. **Les deux fils (validé).** Les notions s'apprennent sur le fil principal. Une activité sur la Yaris est une mise en situation, minutée, annoncée comme telle, et jamais un prérequis du fil principal (voir « Les règles de la mise en situation »).

## Les fichiers d'exercice

**Leur forme.**
- On fournit des **fichiers à importer** : FBX, USD, STEP, CATIA, textures, HDRI, IES, LUT.
- **Une exception (validé) : le projet de base,** `TRL01_ch1_projet.zip`, une dizaine de mégaoctets. La règle venait du volume des projets, qui ne pose pas de problème ici. Il ne contient ni la ConceptCar ni aucun contenu Fab.

**Les noms.** Ils suivent le modèle `TRL01_chN_<sujet>.<ext>`.

**Les dossiers sur le poste.** Tout est hors OneDrive, sous `C:\TRL01\` :
- `C:\TRL01\Projets\` reçoit les projets : `TRL01_Imagerie` et `TRL01_PhotoStudio` ;
- `C:\TRL01\Exercices\chN\` reçoit les fichiers d'exercice téléchargés.

Ces fichiers ne bougent plus de la semaine, car le réimport Datasmith retrouve sa source par son chemin.

**Les paquets de secours et les corrigés (par délégation).**
- **Deux séries, une par fil.** Ce sont des dossiers `TRL01/` d'UE 5.8, à copier dans `Content/`, éditeur fermé.
  - **Le fil principal :** `TRL01_chN_secours.zip`, de N = 3 à 6, **public**. C'est le dossier `TRL01/` à la fin du chapitre N−1, sans `TRL01/Yaris/` ni les niveaux `L_Yaris…`.
  - **La mise en situation :** `TRL01_chN_secours_yaris.7z`, de N = 3 à 6, **protégé**. Il ne contient que `TRL01/Yaris/` et les niveaux `L_Yaris…` à la fin du chapitre N−1. Il se copie **après** le paquet principal du même chapitre, dont il utilise les matériaux.
- **Le chapitre 2 n'a pas de paquet de secours :** on repart de `TRL01_ch1_projet.zip`, plus la recette du jour 1 (*USD Importer*, le cyclo).
- **Le corrigé** d'un chapitre est un niveau à part, `L_<sujet>_Corrige`, dans le paquet de fin de chapitre. Ce même paquet sert de secours au chapitre suivant.
- **Un paquet porte le nom du chapitre qu'il dépanne.** Le chapitre 6, le dernier, a en plus ses propres corrigés : `TRL01_ch6_corrige.zip` (public) et `TRL01_ch6_corrige_yaris.7z` (protégé).
- **Aucun contenu Epic ni Fab dans nos archives.** S'il manque, une recette le remplace : la ConceptCar et le cyclo se copient ou se migrent de nouveau depuis `TRL01_PhotoStudio` ; les Megascans du parc se réimportent depuis Fab.
- C'est l'équivalent Unreal de la collection masquée « Corrigé » du support Blender.

**L'hébergement** (par délégation). Les fichiers publics sont hébergés comme fichiers joints d'une release GitHub dédiée, `exercices`, publiée sans être marquée *latest*, pour ne pas perturber les mises à jour de l'application.
- Lien type : `https://github.com/M-Juguet/VIVFormation_Support_UnrealEngineImagery/releases/download/exercices/<fichier>`.
- **Dans la release publique :** `TRL01_ch1_projet.zip`, les échantillons du NIST, les textures, les outils du chapitre 3, les IES, les LUT, le décor de repli, les paquets de secours `TRL01_ch3_secours.zip` à `TRL01_ch6_secours.zip`, le corrigé `TRL01_ch6_corrige.zip` et les images calculées du corrigé.
- **Les fichiers qui contiennent la Yaris** ne vont jamais sur le dépôt public (validé). Ce sont des données du constructeur.
  - **Lesquels :**
    - `TRL01_ch2_yaris.7z`, qui réunit `TRL01_ch2_yaris.fbx`, les fichiers à diagnostiquer et `TRL01_ch2_roue.usd` ;
    - les paquets de secours `TRL01_ch3_secours_yaris.7z` à `TRL01_ch6_secours_yaris.7z` ;
    - le corrigé `TRL01_ch6_corrige_yaris.7z`.
  - **La protection (par délégation, à la suggestion du formateur) :**
    - des archives 7z chiffrées en AES-256, avec les noms de fichiers chiffrés ;
    - un seul mot de passe pour la semaine, donné par le formateur en séance. Il n'est écrit ni dans l'application ni dans le dépôt ;
    - l'extraction se fait avec 7-Zip, gratuit, que la consigne de préparation fait installer : clic droit > *7-Zip* > *Extraire les fichiers...* (sous Windows 11, dans *Afficher d'autres options*), puis le mot de passe.
  - **L'hébergement (validé : un dossier Google Drive de la formation).** Le formateur crée un dossier Google Drive pour la formation, avec les archives protégées d'un côté et le dépôt des apprenants de l'autre. Les noms et les chemins restent à décider ; voici la proposition de la session principale. Les noms sont sans accent ni espace, pour des liens et des synchronisations sans surprise :

    ```text
    TRL01_Formation_Unreal_Imagerie/          racine, privée
    ├─ 01_Archives_protegees/                 partagé par lien en lecture : c'est le lien de l'application
    │  ├─ TRL01_ch2_yaris.7z
    │  ├─ TRL01_ch3_secours_yaris.7z … TRL01_ch6_secours_yaris.7z
    │  └─ TRL01_ch6_corrige_yaris.7z
    └─ 02_Depots_apprenants/                  privé
       └─ AAAA-MM_<lieu ou client>/           un sous-dossier par session de formation,
                                              partagé par lien en modification, donné en séance,
                                              fermé après les dépôts
    ```

    - Le lien de `01_Archives_protegees/` ne change pas d'une session à l'autre : c'est lui qui remplacera le lien provisoire des textes, `https://drive.google.com/drive/folders/TRL01_YARIS_A_DEFINIR`. Il sera visible dans l'application, mais les archives restent illisibles sans le mot de passe.
    - Le lien de dépôt change à chaque session : les textes ne l'écrivent pas (« le lien Google Drive que le formateur vous communique »).
    - Le formateur l'a confirmé le 3 décembre : le lien visible dans l'application convient, et le dépôt ne demande pas de compte Google aux apprenants.
  - **Dans les textes,** la description d'une ressource protégée le dit en une phrase : « Archive protégée : le formateur vous donne le mot de passe en séance. »
- **Les images calculées** restent publiques (par délégation), celles de la ConceptCar comme celles de la Yaris : ce sont des rendus, pas les données.

**Dans cette phase, les plans spécifient seulement les fichiers :** contenu, format, unités, rôle dans le minutage, emplacement du corrigé. La production viendra ensuite, avec des scripts rejouables et la recette du projet de base. L'usage du MCP Unreal Engine sera discuté avec le formateur.

## Le plateau remasterisé

Plusieurs valeurs dépendent de la géométrie du plateau : la place et le pivot de la ConceptCar, la distance du mur, l'exposition. Elles sont marquées « à recaler » jusqu'à la recette du projet de base, déroulée par la session principale avec le MCP Unreal Engine (validé), qui relève les valeurs définitives. La session principale les reporte ici et les relaie aux chapitres.

**Le plateau remasterisé (version 3.1, validé dans son principe ; décisions 3, 9, 10, 11, 24 et 28) :**
- **Le projet :** neuf, créé depuis *Automotive Product Design & Manufacturing > Blank* d'UE 5.8, avec ses réglages pour l'automobile. `L_Plateau` est un niveau neuf.
- **La voiture :** la ConceptCar d'UE 5.8, **à l'origine, sans rotation**, l'avant vers +X, le flanc gauche vers −Y, comme la Yaris (décision 14). Le *Yaw* de 90° de la référence n'est pas repris : dans un projet neuf, une voiture alignée sur X simplifie tout (la tournette de 0° à 180°, la racine de la Yaris sans rotation, les implantations en axes du monde). Le mur étant un carré, la composition ne change pas. L'axe avant du maillage est à confirmer par la recette.
- **Le mur :** celui du formateur, `SM_Plateau_Mur`, un carré fermé à coins arrondis d'environ 21 × 21 m hors tout et 3 m de haut, centré sur l'origine. Sa face intérieure est à environ 10 m de l'origine sur les axes, et plus loin sur les diagonales, vers les coins arrondis (environ 12 à 13 m, selon leur rayon ; à relever). **C'est sur les diagonales qu'une longue focale trouve son recul.** Si sa qualité ne suffit pas aux vues rapprochées, la recette le refait sur la même emprise.
- **Le sol :** un plan d'au moins 40 × 40 m.
- **Le ciel :** l'*HDRI Backdrop*, avec `ostrich_road_4k` (CC0, livrée avec le plugin) à valider à l'écran avec le formateur, tournée pour que son soleil sculpte la voiture. **Le soleil voulu par le chapitre 5 pour l'image héros :** un azimut d'environ +30° (devant la voiture, un peu sur sa droite, entre +X et +Y), une hauteur de 30 à 35°. La face avant, le capot et le toit sont au soleil, le flanc gauche, côté caméra, dans une ombre douce lue par les reflets du ciel. La rotation de l'HDRI règle l'azimut, mais pas la hauteur, propre à chaque HDRI : elle compte dans le choix de l'HDRI. En dessous de 20°, l'ombre du mur de 3 m atteindrait la voiture.
- **L'exposition :** physique, comme en plein jour (décision 9) : l'intensité de l'HDRI donne une luminance de ciel de jour, et la compensation de `PPV_Global` est attendue vers −4, soit un EV100 effectif vers 14 (à relever). C'est le repère d'exposition des caméras du plateau.
- **L'exposition locale :** voulue par le formateur, qui accepte qu'elle soit revue. Elle repart de valeurs neutres (*Middle Grey Bias* à 0 : la valeur de 10 de la référence compensait son exposition non physique), puis s'ajuste sans effet « HDR ».
- **La qualité :** les réglages Lumen du modèle, plus ceux de `PPV_Global` pour les images fixes ; le Path Tracing à 16 rebonds ; un bloom léger, un vignettage de 0,4 au plus, aucun étalonnage.
- **Aucune caméra** dans le niveau : le chapitre 5 les pose.

**Ce qu'a donné la lecture du projet de référence par le chapitre 5** (2 décembre au soir, fichiers décodés par script, sans ouvrir l'éditeur ; une propriété non enregistrée garde la valeur par défaut de sa classe) :
- **Le niveau :** pas de World Partition ; aucune lumière, hors de la *Sky Light* de l'*HDRI Backdrop*.
- **La voiture :** à l'origine, **tournée de 90° en *Yaw***, échelle 1. Son pivot est au sol, centré en largeur, à environ 10 cm du milieu en longueur (12 cm à l'échelle de la voiture d'UE 5.8). Son avant serait vers **+Y** dans le monde, et son flanc gauche vers **+X** (à confirmer à l'écran).
- **Le mur :** `SM_CarRendering_Wall`, centré sur l'origine, 3 m de haut, d'un rayon d'environ 10,5 m s'il est circulaire. Son étendue (arc ou anneau complet) n'est pas lue.
- **Le sol :** le plan du moteur à l'échelle 30, soit 30 × 30 m, à l'origine.
- **L'*HDRI Backdrop* :** `T_ClearSky`, *Size* 10 000, racine en (0 ; 0 ; −10) cm, tournée de 135° en *Yaw*, *Sky Light* en 1024. L'intensité, le centre de projection et la distance d'éclairage gardent les valeurs par défaut du plugin, à relever à l'écran.
- **Le *Post Process Volume*** (*Unbound*) :
  - exposition en *Manual*, **avec *Apply Physical Camera Exposure* décochée** et une compensation de 1,0 ;
  - exposition locale : *Shadow Contrast* 0,9, *Detail Strength* 1,2, *Blurred Luminance Blend* 0,2, *Middle Grey Bias* 10,0 (valeur inhabituelle, à confirmer à l'écran) ;
  - bloom *Convolution*, avec le *Dirt Mask* `T_ScreenDirt02_w` à 30 ; *Lens Flares* à 0,2, que le volume rallume alors que le projet les coupe ; vignettage 0,8 ; *Sharpen* 1,0 ;
  - Lumen : seulement les vitesses de mise à jour, à 2 ; aucun réglage de qualité, de réflexions ni de translucidité ;
  - Path Tracing : 16 rebonds, 1 024 échantillons ;
  - aucun étalonnage, aucune balance des blancs, aucune courbe de ton.
- **Les caméras du formateur :** trois *CineCameraActor* verrouillés dans le niveau, capteur 36 × 20,25 mm, recadrage 2,39:1, sans profondeur de champ. Elles sont toutes **à l'intérieur du mur** :
  - `Stillshot_Cam01` : le profil, depuis −X, à 10 m, 50 mm ;
  - `Stillshot_Cam02` : une plongée haute en trois quarts, 85 mm ;
  - `Stillshot_Cam03` : un trois quarts avant bas, à 8,8 m, 50 mm.
- **La peinture :** les deux copies de `MI_CarPaint` portent le même bleu. Le formateur n'a pas changé la teinte.
- **Nanite :** désactivé dans les deux copies de la voiture.

Cette lecture reste la référence de l'intention du formateur. En version 3, la session principale en avait tiré une voiture tournée de 90° et une exposition corrigée par un facteur d'environ 1 900 sur l'HDRI ; la version 3.1, reconstruite à neuf, remplace ces deux choix (voir ci-dessus).

## Décisions

Les décisions 1 à 15 ont été prises le 1er décembre 2026 et mises à jour le 2 décembre. Les décisions 16 à 24 datent du 2 décembre. La version 3, le 2 décembre au soir, a révisé les décisions concernées et ajouté les décisions 25 à 28. La mention « validé » ou « par délégation » est donnée pour chacune.

1. **Le calendrier (par délégation) :** un chapitre par jour du jour 1 au jour 4, puis les chapitres 5 et 6 le jour 5.
2. **Les deux fils (validé, v3) :**
   - **le fil principal :** le projet de base `TRL01_Imagerie` et la ConceptCar. Tout le support s'y appuie ;
   - **la mise en situation :** la Yaris, fournie en FBX par le formateur et préparée par un script Blender, et les pièces CAO du NIST.
3. **Le projet de base (validé, v3.1 : remasterisé).** `TRL01_Imagerie`, **reconstruit à neuf dans UE 5.8** depuis *Automotive Product Design & Manufacturing > Blank*, avec le projet *CarRendering* du formateur comme référence d'objectif et d'esthétique, par la recette `tool/production/recette_projet_base.md`. Il est distribué dans `TRL01_ch1_projet.zip`. Un seul projet pour la semaine.
   - Ce qui est repris de la référence : le plateau (le mur du formateur, un sol, un grand ciel), la voiture au centre, l'objectif de rendus photoréalistes. Ce qui est mis à jour : le modèle de voiture (UE 5.8), les réglages (ceux d'Epic pour l'automobile), le ciel, les textures, les teintes.
   - La création d'un projet depuis ce même modèle est montrée en démonstration au chapitre 1 : c'est ainsi que le projet de base est né. Les apprenants ne créent que `TRL01_PhotoStudio`, avant le jour 1.
   - **La recette est déroulée par la session principale avec le MCP Unreal Engine (validé).** Les gestes impossibles par le MCP, comme la création du projet dans le lanceur, sont faits à la main par le formateur. Le formateur valide le rendu à l'écran.
4. **Les plugins (par délégation, v3.1).**
   - **Actifs dans le projet de base : ceux du modèle *MFG Blank*,** dont Datasmith Importer, Datasmith CAD Importer, Interchange, Sun Position, HDRI Backdrop, Modeling Tools, *Movie Render Queue* et le plugin de sa passe de masques, *Movie Render Queue Additional Render Passes* (nom interne `MoviePipelineMaskRenderPass`, en bêta : il apporte le nœud *Object IDs*), plus ceux qu'UE 5.8 active dans tout projet. Le Path Tracing est actif (vérifié par la recette).
   - **Activé au jour 1 par les apprenants :** *USD Importer* (bêta), le seul qui manque, avec un redémarrage. C'est le moment de montrer la fenêtre des plugins.
5. **Substrate (validé, v3) :** il est actif dans le projet de base (`r.Substrate=True`), comme dans le modèle *MFG Blank* dont il est né ; le formateur l'a demandé. La session du chapitre 3 a vérifié ce que cela change dans UE 5.8.4 :
   - un nouveau matériau garde le nœud de sortie classique (*Base Color*, *Metallic*, *Roughness*, *Clear Coat*…) ;
   - la conversion en Substrate se fait sans rien montrer. Elle s'applique aussi aux matériaux d'Epic de la ConceptCar ; la recette en contrôle le rendu, le verre et la peinture surtout.

   Ce que chaque chapitre en fait :
   - **le chapitre 1** le cite en une phrase ;
   - **le chapitre 3** enseigne le PBR avec les entrées classiques, puis montre Substrate en fin de journée, en 20 minutes.
6. **Les secours et les corrigés (par délégation, v3) :** deux séries de paquets `TRL01/`, une par fil ; le corrigé est un niveau `_Corrige`. Le fil principal est public, dans la release `exercices` ; la mise en situation est protégée, sur le Google Drive de la formation (voir « Les fichiers d'exercice »).
7. **Pas de rubrique** *Les bases* ni *Pour aller plus loin* pour l'instant (par délégation) : le chapitre 1 joue le rôle d'initiation.
8. **La projection triplanaire est en espace objet (validé : les fonctions sont fournies).** Elle passe par les fonctions `MF_Triplanaire_Local` et `MF_Triplanaire_Local_Normale`, fournies dans le paquet du chapitre 3 (`/Game/TRL01/Materials/Functions/`). On ne les construit pas en séance.
   - **Leur principe :** elles sont **construites à découvert**. Le graphe montre les trois projections planes, sur la position locale divisée par une taille en centimètres, puis leur mélange selon la normale locale. Elles n'appellent pas *WorldAlignedTexture*, qui cache ce mélange.
   - **Ce que l'apprenant en voit :** une lecture guidée et courte de leurs quatre zones commentées : la position locale, la taille en centimètres, le mélange des trois projections selon la normale, la sortie. Il comprend ce qui se passe dans les grandes lignes, sans en refaire le câblage.
   - **Pourquoi pas *LocalAlignedTexture* :** cette fonction n'a pas de réglage de taille, et elle cache elle aussi son mélange.
   - **Ce que cela permet :** les textures suivent les pièces animées au chapitre 6 : la ConceptCar sur sa tournette, et les roues de la Yaris.
   - **Ce que cela exige du chapitre 2 :** des pièces de la Yaris à l'échelle 1, sans échelle non uniforme ni négative sur les acteurs, et des pivots propres (axes des roues).
   - **Les normales :** les textures CC0 viennent de Poly Haven ou d'ambientCG, en version DirectX (`nor_dx`), celle que lit Unreal Engine.
9. **La convention d'exposition, commune aux chapitres 3 à 6 (par délégation, révisée en v3).** Elle a été établie par la session du chapitre 5, dans les sources d'UE 5.8.4.
   - **Le problème :** le projet de base désactive l'*Auto Exposure* par défaut. Sans réglage, l'exposition reste figée, ce qui ne convient pas à des lumières physiques.
   - **La convention :** chaque niveau éclairé contient un `PPV_Global`, réglé ainsi :
     - *Infinite Extent (Unbound)* coché ;
     - *Metering Mode* sur *Manual* ;
     - *Apply Physical Camera Exposure* coché ;
     - l'exposition réglée par la seule *Exposure Compensation*, avec l'ISO, la vitesse et l'ouverture d'usine (ISO 100, 1/60, f/4, soit EV100 ≈ 9,9). Valeurs de départ : environ −5 en plein soleil, **vers −4 sur le plateau (ciel de jour)**, −3 pour le soleil bas de `L_Exterieur`, autour de 0 en studio, +3 à l'heure bleue ;
     - dans la vue 3D, *Game Settings* coché sous *Exposure*.
   - **Sur le plateau (version 3.1) :** le plateau est reconstruit à neuf, réglé physiquement dès le départ. L'intensité de l'*HDRI Backdrop* donne une luminance de ciel de jour (plusieurs milliers de cd/m²), et la compensation de `PPV_Global` est attendue vers −4, soit un EV100 effectif vers 14 : un réglage de plein jour. Les valeurs exactes sont relevées par la recette. `L_Plateau` s'affiche donc correctement dès le jour 1, et les niveaux qui en naissent par *Save Current Level As* héritent de `PPV_Global` ; le chapitre 4 y règle ensuite la compensation de chaque niveau (autour de 0 dans le cyclo). Le chapitre 4 en tire une leçon : avec une exposition physique, une HDRI se règle en luminance physique. Le facteur d'environ 1 900 de la version 3, qui corrigeait le réglage non physique de la référence, disparaît.
   - **Les caméras du plateau** prennent l'EV100 effectif du plateau (vers 14 : par exemple f/8, 1/250 s, ISO 100), comme un photographe en plein jour, et non plus 9,9 (chapitre 5). **Leur mise en œuvre (chapitre 5, par délégation) :** chaque caméra coche *Exposure Compensation* à 0 dans sa propre rubrique *Post Process* (*Lens > Exposure*), puis prend les réglages du plein jour. La vue de travail garde son appareil d'usine corrigé de −4 ; les caméras sont de vrais appareils, sans compensation. Sinon, la compensation de −4 de `PPV_Global` s'ajouterait aux réglages de la caméra, et l'image serait de 4 crans trop sombre. La règle vaut pour toutes les caméras de la semaine, y compris celles du chapitre 6 : chacune prend les réglages de son niveau (vers 14 sur le plateau et dans `L_Yaris`, vers 12,9 au parc, vers 9,9 dans le cyclo).
   - **Ce qu'en fait chaque chapitre :**
     - le chapitre 3 la reçoit toute réglée sur le plateau ;
     - le chapitre 4 l'explique et la pose dans ses niveaux, avec des intensités de lumière physiques (lux, candelas, lumens) ;
     - le chapitre 5 prend la suite avec l'exposition physique de la Cine Camera, sans saut d'exposition.
   - **Pas d'exposition physique au chapitre 4 (par délégation, avis demandé par le formateur).** Le triangle ISO, vitesse, ouverture reste au chapitre 5, où le programme le place. Les raisons :
     - une notion à la fois : le chapitre 4 est déjà le plus dense de la semaine ;
     - pour juger une lumière, il faut une exposition qui ne bouge pas ; un seul bouton, la compensation, suffit ;
     - le chapitre 4 éclaire déjà en unités physiques. Le chapitre 5 n'a donc rien à rééclairer : il remplace la compensation par les réglages de l'appareil.

     Le chapitre 4 l'annonce en une phrase : « la compensation de −5 correspond à un réglage d'appareil photo en plein soleil ; vous le réglerez comme un photographe au chapitre 5 ».
   - **Les réglages d'image de `PPV_Global`** (exposition locale neutre ajustée, bloom léger, vignettage de 0,4 au plus) sont posés par la recette. Le chapitre 5 les explique et y ajoute l'étalonnage.
10. **Le mouvement des voitures,** exigé par le chapitre 6 (révisé en v3.1).
    - **La ConceptCar** n'a qu'un maillage : elle tourne d'un bloc sur sa tournette (*Rotation Z* de 0° à 180°, puisqu'elle est posée sans rotation, l'avant vers +X). Son pivot est au sol, centré en largeur, à environ 12 cm du milieu en longueur (à confirmer par la recette) : il sert de pivot de tournette. Le chapitre 6 peut ajouter un acteur vide `Tournette` au centre exact s'il le juge utile : c'est le geste de l'atelier du chapitre 1, dans `L_MiseEnPlace` (un acteur vide `Tournette` au sol, qui porte un podium et la voiture), auquel il peut renvoyer. Son coin le plus éloigné passe à environ 2,53 m de l'axe.
    - **La Yaris** a sa hiérarchie, livrée par le chapitre 2 :
      - **la racine** `TRL01_Yaris` est posée au sol, au centre de l'empattement : c'est le pivot de la tournette ;
      - **chaque roue** `Roue_AVG`, `Roue_AVD`, `Roue_ARG`, `Roue_ARD` est un acteur pivot, au centre du moyeu, **sans rotation propre**, l'essieu selon Y. Le pneu, la jante et le frein y sont attachés. Côté droit, les maillages enfants sont tournés de 180° autour de Z, **jamais en échelle négative**, pour que le marquage du flanc reste lisible des deux côtés. Ainsi, une même valeur de *Rotation Y* fait tourner les quatre roues dans le même sens ;
      - **le sens de rotation :** un *Pitch* positif bascule +Z vers −X. Une roue qui avance vers +X tourne donc en négatif : −360° par tour. Le sens reste à vérifier dans l'éditeur.
    - **Les deux niveaux de la roue (validé, placés en mise en situation en v3) :**
      - **niveau 1 :** la tournette de la Yaris, et ses roues qui tournent en même temps, de façon simple ;
      - **niveau 2, en défi :** la voiture avance, et les roues tournent en accord avec la distance. Angle en degrés = −360 × distance ÷ (π × diamètre de la roue). Par exemple, 3 m avec des roues de 0,622 m de diamètre donnent environ −553°.
    - **Les séquences :**
      - **`LS_Plateau_Presentation`,** le fil principal, dans `L_Plateau` : 6 s à 30 i/s (180 images), en deux plans de 3 s. La ConceptCar fait un demi-tour (*Rotation Z* de 0° à 180°). **La séquence a ses propres caméras (version 3.1),** posées par le chapitre 6 : le plan 1 est filmé par `CAM_Tournette`, fixe, qui garde la voiture entière pendant tout le mouvement ; le plan 2 par `CAM_Travelling`, qui glisse le long du flanc. Elles suivent les principes de composition du chapitre 5, qui conseille : `CAM_Tournette` sur la diagonale avant gauche, vers 11,5 m, à 50 mm, à 1 à 1,2 m de haut, la voiture centrée (sa diagonale de 5,07 m occupe environ 61 % du cadre ; 86 % à 70 mm, trop juste) ; `CAM_Travelling` parallèle au flanc gauche, à 5 ou 6 m de lui, à 35 à 50 mm, vers 80 cm de haut, de l'arrière vers l'avant selon X. **Ce qu'a retenu le chapitre 6, en suivant ce conseil** (à recaler) : `CAM_Tournette` en (813 ; −813 ; 110) cm, rotation (0 ; −2 ; 135)°, 50 mm, mise au point à 1 150 cm, sur la diagonale avant gauche à 11,5 m : la voiture entière pendant tout le demi-tour, à 61 % de la largeur ; `CAM_Travelling`, à 5,5 m du flanc gauche, de (−75 ; −650 ; 80) à (75 ; −650 ; 80) cm, *Yaw* de 83° à 97°, 35 mm, mise au point à 650 cm, de l'arrière vers l'avant (environ 76 % du cadre au pire moment, à vérifier). Toutes deux sont nées d'une copie de `CAM_Heros` : capteur 16:9, compensation à 0, exposition de plein jour.
      - **`LS_Yaris_Presentation`,** la mise en situation, dans `L_Yaris`, en 20 minutes : un seul plan, filmé par une copie de `CAM_Tournette` ; la voiture fait le même demi-tour, et les roues font −720°. Le second plan, au travelling, est un défi ★ (choix du chapitre 6, pour tenir la durée).
      - **`LS_Yaris_Roulage`,** le défi ★ de la voiture qui roule : elle avance de 300 cm vers l'avant (+X), les roues font −553°, filmée par une copie de `CAM_Profil`, à une focale plus courte.
    - **Ce que cela exige des niveaux : un rayon libre d'au moins 3 m** autour du pivot de la tournette, sans lumière ni bord de décor (le coin de la ConceptCar passe à 2,53 m ; celui de la Yaris à environ 2,26 m). Sur le plateau, le mur est à environ 10 m : la condition tient largement.
    - **Les images fixes ne dépendent plus de la tournette (version 3.1).** `CAM_Heros` et les autres caméras du chapitre 5 sont composées librement, pour la meilleure image ; seule `CAM_Tournette` doit garder la voiture entière pendant le mouvement.
    - **Les noms :** les acteurs portent le nom de la pièce, sans préfixe. Les assets polygonaux gardent `SM_`.
    - **Pas d'ouvrant animé** (portes, capot, hayon) : le formateur veut limiter la complexité.
11. **Les caméras : des images composées (validé pour la quatrième vue ; révisé en v3.1, demande du formateur).** Le formateur veut des angles de vue dont la composition est bien pensée et de qualité photographique, et non de simples vues d'avant, de trois quarts ou de côté. Les caméras du chapitre 5 sont donc des **images composées**, chacune avec une intention, conçues par la session du chapitre 5 sur ces principes :
    - **la composition :** la règle des tiers et les repères de composition de la vue, les lignes directrices (la courbe du mur, son sommet, les lignes de la carrosserie), l'espace laissé devant la voiture, l'horizon placé avec intention ;
    - **la hauteur de la caméra :** basse pour donner de la présence, à hauteur de caisse pour un profil pur, haute pour une vue graphique ;
    - **la focale et la perspective :** une focale longue tasse la perspective et flatte les proportions ; elle demande du recul, que le plateau offre surtout sur ses **diagonales**, vers les coins arrondis du mur (environ 12 à 13 m, à relever) ;
    - **la profondeur de champ** comme outil de lecture, sur les détails surtout ;
    - **la lumière :** le soleil de l'HDRI, tourné pour sculpter la carrosserie ;
    - **les caméras restent à l'intérieur du mur,** qui est fermé : au-delà, elles en verraient le dos.

    **Les images arrêtées par la session du chapitre 5** (par délégation, toutes à recaler ; la voiture à l'origine, sans rotation, ses bornes de X −206,8 à +231,8 cm, Y ±102,4 cm, Z de 0 à 148 cm) :

    | Caméra | Format | L'intention | Position (cm) et rotation (Pitch ; Yaw) | Focale | Exposition |
    |---|---|---|---|---|---|
    | `CAM_Heros` | 16:9 | **Validé par le formateur (3 décembre) : 50 mm, la voiture sur un tiers,** avec une légère rotation de la caméra sur son axe de vue (*Roll*) pour dynamiser le plan. Trois quarts avant gauche bas, depuis la diagonale avant gauche, à 11,5 m. La voiture sur le tiers droit (environ la moitié de la largeur), 35 % d'air devant elle, son pied sur le tiers bas ; le coin du mur se cale sur le tiers droit, au-dessus du toit. Le *Roll* de −4° rend le pan droit du mur horizontal et fait monter le pan gauche, le bas de caisse et la ligne d'épaule vers l'avant : la voiture prend son élan vers l'espace libre | (813 ; −813 ; 55) ; rotation (*Roll* ; *Pitch* ; *Yaw*) = (−4 ; 1 ; 128,5), visée vers (191 ; −31 ; 72) | 50 mm | f/8, 1/250 s, ISO 100 ; mise au point sur la roue avant gauche, vers 980 cm (net de 6 à 26 m) |
    | `CAM_Detail` | 1:1 | La roue avant gauche au premier plan, la ligne de flanc qui file, floue, vers l'arrière ; la profondeur de champ (environ ±27 cm) guide la lecture | (718 ; −425 ; 45), visée (155 ; −100 ; 40) ; (−0,4 ; 150) | 100 mm, capteur 24 × 24 mm | f/2,8, 1/2000 s, ISO 100 ; mise au point vers 650 cm |
    | `CAM_Profil` | 16:9 | Profil gauche pur, à hauteur de caisse ; la caméra est décalée de 90 cm vers l'avant sans être tournée, la voiture glisse à droite avec un tiers d'air devant elle ; le sommet du mur près du tiers supérieur. Le recul est limité à 8,5 m du flanc : c'est lui qui fait la perspective, la focale ne fait que cadrer | (100 ; −950 ; 72) ; (0 ; 90) | 40 mm | f/8, 1/250 s, ISO 100 |
    | `CAM_Situation` | 16:9 | Au parc, depuis le signet 1 du chapitre 4 | Signet 1 | 35 mm | f/5,6, 1/250 s, ISO 100 (EV vers 12,9, soleil bas) |

    Les paliers (★) :
    - `CAM_Dessus` (elle remplace `CAM_Plongee`) : une vue zénithale en 1:1 (capteur 24 × 24 mm), 24 mm, en (12 ; 0 ; 2 200), rotation (0 ; −90 ; 90), f/8, 1/250 s, ISO 100 : la voiture au centre, inscrite dans le carré du mur, avec son ombre ;
    - `CAM_Arriere` : contre-jour, en (−813 ; −813 ; 60), 70 mm, f/8, 1/125 s, ISO 100 (un cran de plus pour le contre-jour) ; le soleil à environ 15° de son axe, hors cadre ;
    - `CAM_Situation_Soleil` : au parc, sur le signet 2 du chapitre 4 ;
    - `CAM_Heros_Cinema` : une copie de `CAM_Heros`, recadrée en 2,39:1 par *Crop Settings*, relevée d'un degré, rotation (−4 ; 2 ; 128,5), pour garder le ciel dans le format ;
    - la version à 70 mm, qui remplit le cadre, devient le défi ★ « la même place, deux images » (même place, *Yaw* vers 132,6°) ;
    - `CAM_Heros_Suivi` : le défi de suivi de la mise au point, posé au chapitre 5. Le chapitre 6 ne l'utilise plus dans sa séquence, filmée par `CAM_Tournette`, trop loin pour que la profondeur de champ détache la roue ; il le garde comme palier d'image fixe.

    **Les repères de composition de l'éditeur** (lus par le chapitre 5 dans les sources d'UE 5.8) : menu de la caméra de la vue > *Viewport Type* > *Cinematic Viewport* ; on y trouve les *Composition Overlays* (*Grid (3x3)*, *Grid (2x2)*, *Crosshair*, *Rabatment*) et les cadres (*Action Safe*, *Title Safe*, *Custom Safe*, *Letterbox Mask*). Le chapitre 5 leur consacre une section nouvelle, « Composer une image » (30 minutes).
    - **L'exposition :** chaque caméra prend l'EV100 effectif de son niveau, comme un photographe : vers 14 sur le plateau en plein jour (par exemple f/8, 1/250 s, ISO 100), à recaler. Ce que l'ouverture retire, l'ISO ou la vitesse le rend.
    - **Les positions sont à recaler** sur la géométrie relevée par la recette (la voiture à l'origine, sans rotation, l'avant vers +X, le flanc gauche vers −Y). Les caméras du formateur (`Stillshot_Cam01` à `03`) servent de référence d'intention. Les positions de la version 3, écrites pour une voiture tournée de 90° et à 50 et 60 mm, sont abandonnées.
    - **Les images fixes ne dépendent pas de la tournette** (décision 10) : `CAM_Tournette` et `CAM_Travelling` appartiennent au chapitre 6. Le défi ★ de mise au point par suivi se fait sur une copie, `CAM_Heros_Suivi` : la ConceptCar n'a pas d'acteur de roue, la caméra suit donc l'acteur `ConceptCar` avec un *Relative Offset* au centre de la roue avant gauche, environ (155 ; −87 ; 38) cm dans le repère de la voiture (à recaler). Aucune Level Sequence n'est créée le matin.
    - **En mise en situation :** `CAM_Heros`, `CAM_Detail` et `CAM_Profil` sont copiées dans `L_Yaris`. Puisque la Yaris prend la place de la ConceptCar, les cadrages se transposent ; la mise au point est reprise sur `Roue_AVG`, et `CAM_Detail` recadre un détail de la Yaris.
12. **L'export du chapitre 6 (par délégation).** Dans UE 5.8, la fenêtre *Movie Render Queue* propose trois modes :
    - *Basic*, le mode par défaut ;
    - *Movie Render Graph* ;
    - *Legacy Preset*.

    Le chapitre 6 les emploie ainsi :
    - **les images fixes et la séquence :** en mode *Basic*, avec Lumen. Les images fixes passent par une Level Sequence d'une image par caméra, comme dans le projet du formateur : `LS_Fixe_Heros`, `LS_Fixe_Detail`, `LS_Fixe_Profil` (`LS_Fixe_Situation` en palier), mises dans la file enregistrée `MRQ_TRL01_Livrables`. *Quick Render* reste une astuce ;
    - **le Path Tracer, la méthode du formateur pour ses images fixes :** une démonstration de 5 minutes au plus (la même image héros au Path Tracer, comparée à l'image Lumen, avec renvoi au chapitre 1), puis un palier ★ en séance, réglé pour tenir dans les 10 minutes de la décision 20. La version 4K au Path Tracer se calcule hors séance ;
    - **les passes :** démonstration du passage en *Movie Render Graph*, puis une pratique guidée courte, un EXR multicouche avec la profondeur et les *Object IDs* (Cryptomatte, plugin bêta) ;
    - **le mode *Legacy Preset* :** cité en une phrase ;
    - ***High Resolution Screenshot* :** il sert à valider les angles de vue.

    **Les livrables (validé) :** quatre, sur la ConceptCar : l'image héros, la vidéo de présentation, l'image de détail et l'image pour la retouche. Les noms de fichiers suivent `conceptcar_<vue>_<initiales>_v<version>.<extension>`. Les livrables en plus sont des paliers : le profil, la situation, une image héros dans le cyclo (`CAM_Studio`, une copie de `CAM_Heros` posée sur le signet héros de `L_Studio`, qui garde son ouverture mais prend l'exposition du studio, 1/60 s et ISO 400 à f/8, soit un EV100 vers 9,9 ; et `LS_Fixe_Studio`), l'image au Path Tracer, et la vidéo de la Yaris (`yaris_presentation_…`).

    **Le Path Tracer en mode *Basic*** (vérifié par le chapitre 6 dans les sources d'UE 5.8) : la case *Path Traced Renderer* remplace *Deferred Renderer*, avec *Spatial Sample Count* et un *Denoiser*. Les échantillons du travail remplacent ceux de `PPV_Global` (1 024 sur le plateau) ; les 16 rebonds restent. En séance : 1080p, 64 échantillons, 32 si le calcul dépasse 10 minutes. Hors séance : 4K, 512 échantillons.
13. **L'import des données.**
    - **FBX :** par Interchange, son chemin par défaut.
    - **USD :** par le plugin *USD Importer* (bêta), activé au jour 1. C'est la seule activation de plugin de la semaine : les plugins Datasmith sont déjà actifs dans le projet de base, né du modèle *MFG Blank*.
    - **STEP et CATIA :** par Datasmith CAD Importer.
    - **Alias (validé) :** contenu prêt, montré seulement si des apprenants le demandent. Le formateur installe alors Alias Surface sur son poste ; il a déjà importé des `.wire` par le passé. Le texte le présente dans un encart optionnel, sans exercice ni fichier dans nos paquets.
      - **Ce que Datasmith demande vraiment** (lu dans `DatasmithWireTranslator.cpp` d'UE 5.8) : seulement la bibliothèque `libalias_api.dll` d'Alias, et ses dépendances dans le même dossier. Il la cherche dans le dossier donné par la variable de console `WireTranslator.Binary.Directory`, sinon dans le `PATH`. Il prend les versions d'Alias 2022.2 à 2026.0.
      - **Peut-on se passer d'installer Alias ?** Techniquement, oui. Mais cette bibliothèque est un logiciel d'Autodesk, couvert par la licence d'Alias : la copier hors d'une installation sous licence demande l'accord d'Autodesk. On ne le prévoit donc pas. La voie sans Alias reste l'export STEP depuis Alias.
14. **Le contrat de données de la Yaris (par délégation, propriétaire : chapitre 2, révisé en v3).** Le script Blender de préparation met les FBX reçus aux normes ci-dessous. Les autres chapitres s'y réfèrent sans le modifier.
    - **Le repère :** origine au sol, au milieu de l'empattement ; X vers l'avant, Y vers la droite, Z vers le haut ; échelle 1. Le script convertit les sources, qui sont en Y-Up.
    - **La place dans `L_Yaris` (v3.1) :** la racine `TRL01_Yaris` prend la place de la ConceptCar sur le plateau : à l'origine, **sans rotation**, l'avant vers +X. Le repère propre de la Yaris et celui du monde coïncident.
    - **Les cotes, mesurées sur les sources par le chapitre 2 :**
      - longueur 3 942 mm : l'avant est à X = +2 083 mm, l'arrière à −1 859 mm. La voiture n'est donc pas centrée en X sur l'origine : son milieu est à X = +112 mm ;
      - largeur 1 745 mm hors rétroviseurs, 2 017 mm avec ; hauteur 1 483 mm ;
      - empattement 2 556 mm ; voies de 1 516 mm à l'avant et de 1 508 mm à l'arrière (la valeur que donnent les centres arrondis à ±754 mm) ;
      - roues de 622 mm de diamètre (pneu de type 185/65 R15, diamètre intérieur 418 mm) ;
      - centres de roues, en millimètres. Unreal Engine a Y vers la droite : la gauche de la voiture est en Y négatif.

        | Roue | X | Y | Z |
        |---|---|---|---|
        | `Roue_AVG` | 1 278 | −758 | 311 |
        | `Roue_AVD` | 1 278 | 758 | 311 |
        | `Roue_ARG` | −1 278 | −754 | 311 |
        | `Roue_ARD` | −1 278 | 754 | 311 |

    - **Les acteurs,** sans préfixe. Chaque acteur porte **un seul Static Mesh**, fusionné par le script :

      | Acteur | Maillage | Contenu | Nanite |
      |---|---|---|---|
      | `TRL01_Yaris` | — | La racine, au sol, au milieu de l'empattement | — |
      | `Carrosserie` | `SM_Carrosserie` | Les panneaux peints | Oui |
      | `Garnitures` | `SM_Garnitures` | Plastiques, chromes, joints, rétroviseurs, poignées, essuie-glaces, emblèmes, les deux plaques et **les deux étriers avant**, qui ne tournent pas. L'arrière a des tambours, dans `SM_Frein_Arriere` | Oui |
      | `Vitrages` | `SM_Vitrages` | Pare-brise, vitres, lunette, et tous les verres extérieurs restants | **Non**, transparent |
      | `Phares` | `SM_Phares` | Boîtiers, réflecteurs, feux de jour | Oui |
      | `Glaces_Phares` | `SM_Glaces_Phares` | Les glaces des phares | **Non**, transparent |
      | `Feux_Arriere` | `SM_Feux_Arriere` | Les blocs des feux arrière | Oui |
      | `Glaces_Feux_Arriere` | `SM_Glaces_Feux_Arriere` | Les glaces des feux arrière | **Non**, transparent |
      | `Interieur` | `SM_Interieur` | L'habitacle, allégé par le script si l'import dépasse 15 minutes, la durée de la pause pendant laquelle il tourne. Ses verres (combiné, écran, plafonniers) prennent un emplacement opaque | Oui |
      | `Roue_AVG`, `Roue_AVD`, `Roue_ARG`, `Roue_ARD` | — | Pivots des roues, sans rotation, au centre de la roue | — |
      | `Pneu_AVG`… | `SM_Pneu` | Le pneu, enfant de sa roue. Un seul maillage, pris sur la roue avant gauche | Oui |
      | `Jante_AVG`… | `SM_Jante` | La jante d'origine, enfant de sa roue, **visible** (v3). Un seul maillage | Oui |
      | `Frein_AVG`… | `SM_Frein_Avant`, `SM_Frein_Arriere` | Le disque à l'avant, le tambour à l'arrière, enfants de leur roue : ils tournent avec elle | Oui |

    - **Côté droit,** les maillages enfants sont tournés de 180° autour de Z, jamais en échelle négative.
    - **Aucun emplacement transparent dans une pièce Nanite.** Les verres restés dans l'extérieur rejoignent les acteurs transparents ; ceux de l'intérieur deviennent opaques.
    - **L'origine des pièces qui tournent :** `SM_Pneu`, `SM_Jante`, `SM_Frein_Avant` et `SM_Frein_Arriere` ont leur origine au centre de la roue (sur l'axe, dans le plan médian du pneu), avec l'axe de rotation selon Y. **Leur face extérieure est tournée vers −Y** dans leur repère, comme la roue avant gauche dont elles viennent. Les textures projetées dans le repère de la pièce en dépendent.
    - **Les emplacements de matériaux,** aux noms imposés par le script. Les quelque 150 matériaux d'origine y sont regroupés. Le chapitre 3 crée une instance pour chacun :
      - **peinture et garnitures :** `Peinture`, `Plastique_Noir`, `Chrome`, `Joint_Caoutchouc` ;
      - **verres et optiques :** `Verre_Clair`, `Verre_Teinte`, `Glace_Optique`, `Reflecteur`, `Feu_Rouge` ;
      - **roues et freins :** `Pneu`, `Jante`, `Disque_Frein` (disques et tambours), `Etrier` (sur `Garnitures`) ;
      - **intérieur et marquages :** `Interieur`, `Plaque`, `Logo` ;
      - **émissifs, neutres jusqu'au chapitre 4 :** `Emissif_Feux_Jour`, `Emissif_Feux_Arriere`, `Emissif_Ecran` (sur `Interieur`).
    - **Les plaques :** les sources n'en ont pas. Le script en ajoute deux, vierges, de 520 × 110 mm, dans `Garnitures`, emplacement `Plaque`. Les numéros passent par un décal (chapitre 3).
    - **Les emblèmes (validé) :** les emblèmes réels du constructeur sont en géométrie, emplacement `Logo`. On les garde tels quels, dans les captures comme dans les rendus.
    - **Les UV :** les sources n'en ont aucune d'exploitable. Le script en crée seulement sur `SM_Pneu`, pour la texture du flanc. Tout le reste passe par la projection triplanaire.
    - **Les textures du pneu,** produites par le même script, sur ces UV : `T_Pneu_BC`, `T_Pneu_N`, `T_Pneu_ORM`. Elles portent le marquage du flanc et la bande de roulement : la marque inventée « TRL Touring », la dimension et la mention « OUTSIDE », comme sur un pneu asymétrique non directionnel. Pas de flèche de rotation : le même pneu, tourné de 180° du côté droit, la montrerait dans le mauvais sens, alors que « OUTSIDE » reste juste des deux côtés. Aucune marque réelle. Elles sont distribuées par le chapitre 3, dans le dossier `pneu_uv\` de `TRL01_ch3_textures.zip` : ce sont des textures maison, pas des données du constructeur.
    - **Le script de préparation :** `tool/exercices_ch2/preparer_yaris.py`, Blender en ligne de commande. Il produit aussi les cinq FBX à diagnostiquer et `TRL01_ch2_roue.usd`, puis les emballe avec `TRL01_ch2_yaris.fbx` dans `TRL01_ch2_yaris.7z` (7-Zip, `-t7z -mhe=on`, mot de passe lu dans la variable d'environnement `TRL01_ARCHIVE_MDP`, jamais écrit). Il élimine d'abord les doublons entre `RE/` et les fichiers isolés, avec un rapport hors dépôt. Il n'est pas écrit dans cette phase : le plan du chapitre 2 le spécifie.
    - **Ce que la v3 retire du contrat :** la jante de concept et ses acteurs `Jante_Concept_…`, le dossier `Yaris/CAO/`, et la copie `Yaris_ColorisB` du chapitre 3 (le coloris B se fait sur la ConceptCar).
    - **Toute modification** de ce contrat passe par la session principale, qui la relaie aux chapitres concernés.
15. **Le décor extérieur, au chapitre 4 (validé pour le thème).**
    - **Le thème :** la ConceptCar garée au bord d'un parc, en ville : une chaussée, un trottoir et sa bordure, une pelouse, des arbres, du mobilier urbain si Megascans en offre.
    - **Les assets :** les Megascans sont importés depuis Fab par chaque apprenant, avec son compte personnel. La collection d'arbres Megascans est dans le parcours principal, pour apprendre à la récupérer (validé).
    - **La dispersion procédurale :** elle part du modèle de graphe PCG livré avec le moteur, *Simple Forest* (`TPL_Showcase_SimpleForest`). On le pose sur un *PCG Volume* et un sol ordinaire, puis on change ses maillages et sa densité. Il n'a besoin ni de Landscape ni de plugin bêta.
    - **En défi :** le mode d'édition PCG, encore expérimental en 5.8.
    - **En repli :** les arbres du plugin PCG (validé), ou l'outil *Foliage*.
16. **Les données CAO et CATIA (validé en v3 : le NIST seul).**
    - **CATIA et STEP :** la pièce CTC-02 (*Combined Test Case*) du NIST, en `.CATPart` CATIA V5-6R2019, avec son STEP AP242, importée par Datasmith. D'après la page d'Epic *Datasmith Supported Software and File Types*, Datasmith CAD Importer d'UE 5.8 lit CATIA V5 jusqu'à V5-6 R2024 (constat du chapitre 2).
      - Source : la page *Download free CAD models* du projet *MBE PMI Validation and Conformance Testing* du NIST.
      - On la reconditionne dans `TRL01_ch2_nist_catia.zip`, avec un fichier qui cite le NIST.
    - **Le réimport :** on change les réglages de tessellation de CTC-02, puis on réimporte la Datasmith Scene. Le cas d'une source modifiée est expliqué en une phrase, et montré sur les données d'un apprenant s'il y en a.
    - **La jante de concept est abandonnée** (validé). Son script, `tool/exercices_ch2/jante_concept.py`, et ses aperçus restent dans le dépôt de travail pour mémoire, hors du parcours.
    - **Les données des apprenants :** la consigne de préparation invite ceux qui travaillent avec CATIA ou Alias à apporter un fichier d'essai non confidentiel.
17. **Le plateau remplace le studio d'observation (par délégation, v3).** Le formateur voulait un studio qui permette des rendus photoréalistes de la meilleure qualité possible. Le plateau de son projet est fait pour cela : c'est son propre décor de rendu automobile, éclairé par une HDRI, avec ses réglages de qualité.
    - **Au chapitre 3,** on juge les matériaux sur `L_Plateau` tel que livré, avec `PPV_Global` à la convention de la décision 9, sans cours d'éclairage.
    - **La meilleure qualité de rendu** se calcule sur le plateau (les livrables du chapitre 6) et, en palier, dans le cyclo.
    - **Disparaissent :** `BP_Observation`, ses témoins et ses réglages (`Rotation_Environnement`, `Qualite_Haute`), `HDR_White_Home_Studio`, le dossier `Lighting/Observation/` et le niveau `L_Heros_Observation`.
18. **Fab au chapitre 3 (par délégation, sur demande du formateur) : non.** Les textures du chapitre 3 viennent de notre paquet, en CC0. Fab arrive au chapitre 4, où le décor en a besoin. Le chapitre 3 l'annonce en une phrase.
19. **La trace de l'atelier du chapitre 4 (par délégation, à la suggestion du formateur).** Pas d'export d'image au chapitre 4. L'atelier finit par un geste de 5 minutes au plus : passer en *Game View*, puis *High Resolution Screenshot* avec ses réglages par défaut, pour garder une image du studio et de l'extérieur. Le chapitre 6 y renvoie (« vous l'avez utilisée au chapitre 4 ») et en enseigne les réglages.
20. **Les temps de rendu en séance (validé).**
    - Les animations sont courtes : de 5 à 6 secondes.
    - Les réglages de séance visent un calcul de 10 minutes au plus par apprenant, à mesurer sur un poste RTX.
    - Les versions longues ou de haute qualité se calculent en intersession, le soir, ou après la formation. Les apprenants qui le veulent partagent ensuite leurs résultats.
21. **La galerie de fin de semaine (validé) :** par un partage réseau, ou par une clé USB s'il ne fonctionne pas.
22. **Le défi ★★ du chapitre 2 (par délégation).** Un exercice sur des données publiques du NIST : un assemblage de pièces mécaniques en STEP AP242, à importer, à tessellier et à ranger. Le paquet `TRL01_ch2_nist_step.zip` contient les pièces FTC-07 à 10. Chaque fichier a son propre repère : elles arrivent séparées, et le défi ne demande pas de les assembler.
23. **Les émissifs passent par le master du chapitre 3 (par délégation).** Au chapitre 4, on rouvre `M_Master` et l'on y ajoute un groupe « 7 Emission » :
    - `Couleur_Emission`, un vecteur, blanc par défaut ;
    - `Intensite_Emission`, un scalaire, 0 par défaut.

    Avec une intensité nulle par défaut, aucune instance existante ne change. Le geste réinvestit le chapitre 3 : on modifie le parent, et toutes les instances en héritent. Il n'y a pas de second master émissif.
    - **Dans le cyclo :** un émissif de studio, au choix du chapitre 4 (par exemple un bandeau lumineux en forme simple).
    - **Sur la Yaris :** les instances émissives remplacent `MI_Neutre_Provisoire` sur les trois emplacements émissifs. L'écran reçoit une couleur unie, sans texture.
24. **Les implantations, que les chapitres 4 à 6 reprennent (révisé en v3).**
    - **`L_Plateau`,** livré par le projet de base remasterisé : le mur courbe (un carré fermé à coins arrondis, face intérieure à environ 10 m sur les axes, 3 m de haut), un sol d'au moins 40 × 40 m, l'*HDRI Backdrop*, `PPV_Global` et la ConceptCar à l'origine, **sans rotation**, l'avant vers +X, le flanc gauche vers −Y (« Le plateau remasterisé »).
    - **La règle des implantations (v3.1) :** la voiture étant alignée sur X, les coordonnées se donnent en axes du monde, comme en v2 ; on les décrit aussi par rapport à la voiture (son avant, son flanc gauche). Les coordonnées de la version 3, calculées pour une voiture tournée de 90°, sont à tourner en retour de −90° autour de Z.
    - **`L_Yaris`,** né de `L_Plateau` au chapitre 2 : la ConceptCar est supprimée, la Yaris prend sa place.
    - **`L_Studio`,** né de `L_Plateau` au chapitre 4 :
      - le mur, le sol et l'*HDRI Backdrop* sont supprimés ; `PPV_Global` et la ConceptCar restent ;
      - le cyclo `SM_HalfDome`, à l'échelle 1, est posé autour de la ConceptCar, son fond courbe parallèle à l'axe de la voiture ;
      - le côté ouvert du cyclo face au flanc gauche de la voiture : les caméras regardent ce flanc, vers le fond. À l'échelle 1 et sans rotation, le dôme va de −1 093 à +1 093 cm en X, de −700 à +1 093 cm en Y et de −12 à +600 cm en Z (lecture de l'asset par la session du chapitre 5) ; il se tourne avec la voiture ;
      - les lumières : `RL_Plafond` (500 × 250 cm, à Z = 450 cm), `RL_Bande_Gauche` et `RL_Bande_Droite` (600 × 60 cm, à 400 cm de part et d'autre de l'axe de la voiture, Z = 220 cm), **plus des spots IES qui dessinent leurs halos sur le fond courbe : c'est le cœur de l'exercice** ;
      - tout reste hors du rayon libre de 3 m autour de la voiture ;
      - l'orientation exacte du côté ouvert reste à vérifier à l'écran.
    - **`L_Exterieur`,** né de `L_Plateau` au chapitre 4 :
      - le mur, le sol et l'*HDRI Backdrop* sont supprimés ; Sun & Sky les remplace ;
      - la ConceptCar garée le long du trottoir, le parc derrière le trottoir, du côté de son flanc droit ; on la voit côté chaussée, par son flanc gauche ;
      - le signet 1 (vue de situation) côté chaussée, à 160 cm du sol, à environ 8 à 9 m, tourné vers le parc ;
      - le signet 2 (contre-jour), pour `CAM_Situation_Soleil` ;
      - le soleil bas : 15 septembre, Paris, heure solaire vers 18 h 30, environ 15° de hauteur, compensation −3.
    - **Le défi ★ des phares de la Yaris,** dans `L_Yaris_Soir`, une copie de `L_Yaris` faite par *Save Current Level As* : le plateau à l'heure bleue (HDRI assombrie, compensation vers +3), avec les spots IES des phares attachés à `Phares`. `L_Yaris` reste intact pour les caméras du chapitre 5 et `LS_Yaris_Presentation`. Le corrigé `L_Yaris_Soir_Corrige` va dans `TRL01_ch5_secours_yaris.7z`. `L_Exterieur_Soir` est abandonné : sans phares sur la ConceptCar, l'heure bleue au parc n'apporte rien de plus.
    - **Les choix de la session du chapitre 4 :**
      - **pas de *Sky Light* dans `L_Studio` :** le cyclo blanc renvoie déjà la lumière des Rect Lights par Lumen ; une *Sky Light* déboucherait tout et noierait les bandes de reflet et les halos IES. On part du noir ;
      - **dans `L_Exterieur`,** le mur et l'*HDRI Backdrop* sont supprimés tout de suite ; le `Sol` reste jusqu'à la section du décor, qui le remplace par la chaussée ;
      - **l'émissif de studio :** `Bandeau_Lumineux`, un cube aplati de 600 × 10 × 5 cm au pied du fond courbe, avec `MI_Emissif_Bandeau` à 3 000 cd/m² ; les instances émissives de la Yaris s'appellent `MI_Emissif_…`. Elles sont dans `TRL01/Materials/`, donc dans les paquets publics ;
      - **le changement d'HDRI** se fait dans une copie, `L_Plateau_HDRI`, née de `L_Plateau` (par délégation, session principale) : un oubli de retour à l'HDRI et à l'intensité du plateau laisserait `L_Plateau` faux pour les chapitres 5 et 6 ;
      - **le cyclo garde les noms d'Epic,** textures comprises, comme au chapitre 1 ;
      - **le minutage :** ouverture et plateau 1 h 15, parc 2 h (Sun & Sky 40 min, Fab 45 min, PCG 35 min), cyclo 2 h 25 (Rect Lights 60 min, IES 40 min, émissif de studio et atelier autonome « votre studio » 45 min), Yaris 30 min, trace et clôture 20 min.
25. **La voiture d'appoint (par délégation, v3).** C'est la ConceptCar du paquet de contenu partagé des modèles *Photo Studio* et *Collab Viewer* d'UE 5.8.
    - **Son chemin :** `/Game/ConceptCar/Car/`, celui du modèle. Ainsi, un dossier copié ou migré depuis `TRL01_PhotoStudio` retrouve toutes ses références.
    - **Sa mise en place :** copiée avant le jour 1 depuis `TRL01_PhotoStudio` (consigne de préparation). Si elle manque, la même copie la rétablit.
    - **On n'y touche pas :** ni renommage, ni modification de ses assets. Le chapitre 3 affecte ses propres matériaux sur l'acteur `ConceptCar`, et les matériaux d'Epic restent une référence de comparaison.
    - **Jamais dans nos archives :** c'est du contenu d'Epic. Le projet de base remasterisé reçoit la copie du modèle d'UE 5.8, et non celle du formateur, enregistrée par UE 5.3 : les captures montrent ainsi exactement ce que l'apprenant a sous les yeux.
    - **Ses vitres restent opaques (validé, 3 décembre) :** le formateur pense la voiture vide ; la recette le confirme à l'écran. Ses vitrages sont le seul élément qui pourrait logiquement recevoir un matériau transparent.
26. **Le cyclo, studio à éclairage artificiel (validé, v3).** Le formateur a demandé de le garder s'il est de qualité et utile, avec les IES appliqués à l'éclairage du studio.
    - **Sa qualité :** c'est le `SM_HalfDome` du modèle *Photo Studio* d'Epic, un fond continu à l'échelle d'une voiture.
    - **Son rôle :** le plateau enseigne l'éclairage par image et n'a aucune lumière artificielle. Les Rect Lights, les spots, les unités physiques, les IES et les émissifs se pratiquent dans le cyclo : c'est l'atelier principal du chapitre 4, et non un simple défi.
    - **Les IES :** un spot IES dessine son motif sur le fond courbe ; on voit tout de suite ce que change un profil. Les faisceaux des phares de la Yaris restent un défi ★.
    - **Au chapitre 6,** une image héros dans le cyclo est un palier.
27. **La Julietta est écartée (validé).** Ce modèle d'un cours Superhive (*3D Cars: Inside and Out*) est sous licence *Editorial* : usage personnel seulement ; l'enseigner à d'autres demande une licence commerciale ou entreprise, et le redistribuer, l'accord de l'auteur. Le formateur n'a pas de licence commerciale. Ses fichiers restent hors du dépôt (`.gitignore`).
28. **Les textures et le ciel du plateau (par délégation, v3.1).**
    - **Les textures :** les deux jeux Megascans de la référence (mur en béton peint, sol de parking) sont remplacés par deux jeux CC0 de Poly Haven ou d'ambientCG, en 2K, choisis à la production avec l'accord du formateur. Ils sont paquetés comme les originaux (R occlusion, G rugosité, B déplacement) et rangés dans `TRL01/Environment/Plateau/`. Les teintes suivent l'esthétique de la référence : un mur clair, un sol de béton gris. Le projet de base ne contient ainsi aucun contenu Fab.
    - **Le ciel :** le ciel clair de l'éditeur de la référence (`T_ClearSky`), de basse définition, est remplacé par une HDRI de qualité. On essaie d'abord `ostrich_road_4k`, l'une des cinq HDRI CC0 livrées avec le plugin *HDRI Backdrop* : elle ne pèse rien dans notre paquet, et chaque poste l'a déjà. Elle est validée à l'écran avec le formateur ; en repli, une HDRI CC0 de ciel clair de Poly Haven, importée sous `/Game/TRL01/Lighting/HDRI/HDR_Plateau`.

## Les réponses du formateur, 2 décembre 2026

| Sujet | Réponse |
|---|---|
| CATIA | Aucun fichier fourni. Le formateur peut fournir du FBX ou tout format qui sort de Blender (USD). Il accepte des exemples trouvés sur Internet ; sinon, on compte sur les données des apprenants |
| Alias | Installation d'Alias Surface au cas par cas, seulement si des apprenants le demandent. Contenu à prévoir |
| Comptes Epic | Comptes personnels uniquement. Le réseau de la salle n'est pas un critère |
| Logiciels d'appoint | Affinity (gratuit) ou GIMP ; Photoshop moins sûr. DJV ou Blender pour les EXR |
| Effectif | 5 à 8 au plus, parfois 1 ou 2 |
| Claviers | AZERTY uniquement |
| Préparation des postes | Par le formateur sur des postes de l'organisme, sinon par les apprenants avec une consigne précise |
| Galerie | Partage réseau, sinon clé USB |
| Rendus d'animation | Courts en séance ; les rendus longs en intersession ou après la formation |
| Fil rouge | Une voiture : la Toyota Yaris, données complètes en FBX, prétraitement Blender possible (remplacé en v3 : voir le troisième tour) |
| Exception CAO | Validée |
| Défi ★★ du chapitre 2 | La liseuse de cabine n'est pas pertinente |
| Pièce en UV | Le pneu convient, avec des textures à projeter, comme les écritures du flanc |
| Substrate | 20 minutes conviennent |
| Fonctions triplanaires | Fournies, avec une explication rapide de leurs zones utiles |
| Studio d'observation | Il doit permettre les rendus photoréalistes de la meilleure qualité possible (en v3, le plateau en tient lieu) |
| Fab au chapitre 3 | Laissé au jugement de la session principale |
| Thème extérieur | Le parc en ville convient, décor et éclairage pour des rendus |
| Export au chapitre 4 | Pas nécessaire ; une capture de scène en préambule, sans aller plus loin |
| Exposition physique au chapitre 4 | Laissé à l'avis de la session principale |
| Quatrième caméra | Oui, `CAM_Profil` ; d'autres caméras en défi ou en exercice complémentaire |
| Livrables du chapitre 6 | Quatre suffisent, plus en défi |
| Roues | Niveau 1 : les roues tournent pendant la tournette. Niveau 2, en défi : la voiture roule avec des roues cohérentes |
| Tour de table | 8 minutes suffisent |

## Les réponses du formateur, second tour (2 décembre 2026)

| Sujet | Réponse |
|---|---|
| Données de la Yaris | Ce sont bien celles de la formation. `RE` signifie « remontage » : son contenu peut être redondant avec les fichiers isolés |
| Diffusion | Jamais sur un dépôt public. Une archive protégée par mot de passe est envisageable |
| Source du script | Les FBX sources |
| Emblèmes | On les garde |
| Marquage du pneu | « TRL Touring » et « OUTSIDE » validés |
| Jante de concept | Validée, puis abandonnée au troisième tour |
| Échantillons du NIST | Validés. Le formateur veut en voir une capture |
| Alias | Le formateur a déjà importé des `.wire`. Il demande si la DLL seule suffirait (réponse dans la décision 13) |
| HDRI du studio | Un environnement clair, que le plafond sombre de *studio_small_08* pourrait gêner (sans objet en v3 : le studio d'observation disparaît) |
| Coloris A | Le rouge cerise est validé |
| Carbone | Le cache-moyeu suffit (en v3, le cache-moyeu de la jante de concept disparaît : le carbone devient un palier ★★, un coloris « carbone nu » posé à l'essai sur la carrosserie de la ConceptCar) |
| Arbres | La collection Megascans dans le parcours principal, pour apprendre à la récupérer ; les arbres du plugin PCG en repli |
| Faisceaux des phares | En défi |
| Image de détail | JPG, puisqu'il n'y a pas de transparence |
| Partage des versions longues | Un lien de dépôt Google Drive |

## Les réponses du formateur, troisième tour (2 décembre 2026 au soir)

| Sujet | Réponse |
|---|---|
| Donnée CAO parfaite | Abandonnée : la jante de concept sort du parcours |
| Base de la formation | Le projet *CarRendering*, simple et léger, avec une voiture d'appoint, suffit pour apprendre toutes les bases. Il est entièrement conçu par le formateur, à l'origine comme exercice de mise en application de fin de formation. Il peut être ajusté aux réglages prévus, Substrate par exemple |
| Rôle de la Yaris | Le traitement de véritables données : import, préparation, matériaux sur un projet complet, en démonstration et en mise en situation |
| Support | Des visuels et des explications centrés sur le projet de base et la ConceptCar ; des captures de la Yaris au cas par cas |
| Julietta | Écartée : pas de licence commerciale |
| Cyclo | À garder s'il est de qualité et cohérent : un studio d'intérieur à éclairage artificiel, avec les IES appliqués à l'éclairage du studio |
| Livrables du chapitre 6 | Sur la ConceptCar ; les roues qui tournent passent en mise en situation sur la Yaris |
| Projet fourni | L'exception à la règle « des fichiers plutôt que des projets » est acceptée |

## Les réponses du formateur, quatrième tour (3 décembre 2026)

| Sujet | Réponse |
|---|---|
| Le mur du plateau | Ce n'est pas un simple arc : un carré fermé à coins arrondis (capture de la vue d'ensemble). Pas d'anneau circulaire |
| Les cadrages | Des angles de vue à la composition bien pensée, de qualité photographique ; pas seulement des vues simples d'avant, de trois quarts ou de côté |
| Les données | Travailler avec des données à jour d'UE 5.8 : recréer un projet neuf, avec *CarRendering* comme référence. On garde l'objectif et l'esthétique ; on peut mettre à jour le modèle, les réglages, les teintes. « Une version remasterisée » |
| L'objectif | Des rendus photoréalistes de grande qualité. La Yaris parachève la formation, sur une donnée de production réelle |
| L'exposition locale | Voulue, mais elle peut être revue sur l'avis de la session principale, pour un rendu photoréaliste de qualité extrême |
| Les vitres de la ConceptCar | Opaques : la voiture semble vide, à confirmer ; ce sont les seules pièces qui pourraient logiquement être transparentes |
| Le carbone | En défi, cela convient |
| La recette du projet de base | Déroulée par la session principale avec le MCP ; le formateur fait à la main ce que le MCP ne peut pas faire |
| Le Google Drive | Le lien visible dans l'application convient. Pas besoin de compte Google pour le dépôt des apprenants |
| L'image héros (3 décembre, plus tard) | Plutôt 50 mm, la voiture sur un tiers ; éventuellement une légère rotation de la caméra sur son axe de vue pour dynamiser le plan |
| Le soleil de l'image héros | D'accord pour un soleil un peu sur la droite de la voiture, à 30 à 35° de hauteur ; la composition et l'ambiance lui semblent très bien, à confirmer sur un visuel |

## Questions ouvertes pour le formateur

- **Le soleil et l'image héros :** validés dans leur principe ; à confirmer sur un visuel pendant la recette.
- **Le ciel du plateau :** `ostrich_road_4k`, livrée avec le moteur, à valider à l'écran pendant la recette, ou une HDRI de Poly Haven si elle ne convient pas (la hauteur de son soleil compte).
- **Les textures CC0 du plateau :** à choisir ensemble pendant la recette.
