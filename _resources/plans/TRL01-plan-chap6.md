# TRL01 · Plan du chapitre 6 · Animation de présentation et export haute définition

Plan v3.1 du 3 décembre 2026, projet de base remasterisé.
Formation TRL01 « Initiation à Unreal Engine pour l'imagerie ». Unreal Engine 5.8, interface en anglais : les libellés cités ont été vérifiés dans les fichiers de l'installation d'UE 5.8, sauf ceux listés dans « Les points à vérifier dans l'éditeur ».
Jour 5, après-midi : 3 h 30, pause comprise, de 13 h 30 à 17 h 00. C'est le dernier chapitre de la formation. En présentiel, de 1 à 8 apprenants : chaque activité collective a sa variante pour un apprenant seul.
Ce plan suit le découpage v3.1 du 3 décembre 2026 (`TRL01-decoupage-formation.md` : « Le principe de la version 3 », « Les deux fils de la semaine », « Le plateau remasterisé », décisions 3, 4, 9 à 12, 14, 17, 20, 21, 24 à 26 et 28, « Les réponses du formateur, quatrième tour ») et les consignes de production, phases 3 et 3.1 (`tool/production/consignes_production.md`).

## En bref

**Objectif du chapitre** (`course_data.dart`) : animer caméras et éléments dans le Sequencer, puis produire des images fixes et des séquences haute définition avec la Movie Render Queue et ses passes de rendu.

**À la fin de l'après-midi, l'apprenant sait :**
- régler *High Resolution Screenshot* pour valider un angle de vue en quelques secondes ;
- créer une Level Sequence, y monter des caméras avec la piste *Camera Cuts* et régler sa durée ;
- animer une caméra et un objet par des clés, et choisir leur interpolation : *Auto* pour un mouvement qui démarre et s'arrête en douceur, *Linear* pour une rotation régulière ;
- faire tourner la ConceptCar sur une tournette ;
- poser les caméras d'une séquence selon les principes de composition du chapitre 5 : une caméra fixe qui garde la voiture entière pendant la tournette, une caméra en travelling ;
- préparer une image fixe comme en production : une Level Sequence d'une image par caméra, mise en file dans la Movie Render Queue ;
- produire une image fixe en 4K et une séquence courte en 1080p, en réglant le suréchantillonnage spatial et temporel, avec des temps de calcul courts ;
- enregistrer sa file de rendu pour la relancer ;
- comparer une image calculée avec Lumen et la même au *Path Tracer*, la méthode du formateur ;
- exporter une image EXR multicouche avec des passes de rendu : profondeur et identifiants d'objets (Cryptomatte) ;
- nommer et livrer ses fichiers ;
- en mise en situation : faire tourner les roues d'une voiture de production, la Yaris, par sa hiérarchie.

**Format :** 3 h 30, avec une pause de 15 minutes.
- Contenu technique : 2 h 45, ouverture, mise en situation et 5 minutes de marge comprises.
- Galerie des visuels et bilan de la formation : 30 minutes.
- Exemple : de 13 h 30 à 17 h 00, pause de 15 h 35 à 15 h 50. Le rendu de la séquence tourne pendant la pause.

**Les deux fils (décision 2, validé) :**
- **le fil principal,** qui porte tout le chapitre : le plateau `L_Plateau` du projet de base et la ConceptCar d'Epic (`/Game/ConceptCar/Car/SM_AutomotiveTP_Car`, un seul maillage, sans roues séparées), à l'origine, sans rotation, l'avant vers +X, sous le ciel de jour du plateau remasterisé, avec les images composées le matin au chapitre 5 (décision 11) : `CAM_Heros` (16:9), `CAM_Detail` (1:1) et `CAM_Profil` (16:9) dans `L_Plateau`, `CAM_Situation` (16:9) dans `L_Exterieur`. L'apprenant monte une séquence de présentation de 6 secondes, `LS_Plateau_Presentation`, avec ses propres caméras, `CAM_Tournette` et `CAM_Travelling` (décision 10), prépare ses images fixes, puis exporte quatre livrables (décision 12) :
  - l'image héros en 4K (3840 × 2160, PNG) ;
  - la vidéo de présentation en 1080p (MP4, avec sa suite de PNG) ;
  - l'image de détail en carré (JPG) ;
  - une image EXR multicouche avec ses passes ;
- **la mise en situation,** minutée, 20 minutes, annoncée comme travail de production et jamais prérequise : dans `L_Yaris`, la séquence `LS_Yaris_Presentation`, la même tournette filmée par une copie de `CAM_Tournette`, avec les quatre roues de la Yaris qui tournent (−720°), par la hiérarchie et les pivots du chapitre 2. En défi ★, la Yaris qui roule (−553° pour 3 m).

**Le mouvement (décision 10) :** la ConceptCar tourne d'un bloc sur sa tournette ; un mouvement de caméra ; aucun ouvrant animé. Les roues qui tournent passent en mise en situation, sur la Yaris : la ConceptCar n'a pas de roues séparées.

**Des rendus courts (décision 20, validé) :** une séquence de 6 secondes ; des réglages de séance qui visent 10 minutes de calcul au plus par apprenant, à mesurer sur un poste RTX. Les versions longues ou de haute qualité se calculent en intersession ou après la formation.

**Les images fixes, selon le schéma du formateur (décision 12) :** dans son projet *CarRendering*, le formateur calcule chaque image fixe par une Level Sequence d'une image, `Stillshot_Cam01` à `03`, mises en file (`RenderQueue`) avec un réglage commun (`RenderSettings`). Le chapitre reprend ce schéma sous les noms de la formation : `LS_Fixe_Heros`, `LS_Fixe_Detail`, `LS_Fixe_Profil`, et la file enregistrée `MRQ_TRL01_Livrables`. Le formateur calcule ses images au *Path Tracer* ; en séance, on garde Lumen pour tenir les temps (décision 20). Le *Path Tracer* a sa démonstration de 5 minutes et son palier ★, réglé court ; sa version 4K se calcule hors séance (décision 12).

**Le niveau de travail :** `L_Plateau` pour tout le fil principal. `L_Yaris` pour la mise en situation. `L_Studio` et `L_Exterieur` ne servent qu'aux paliers.

**Principe d'animation**, repris du support Blender : une démonstration de 10 minutes au plus, puis la pratique guidée, puis un court temps en autonomie. Les apprenants ne passent jamais plus de 15 minutes sans toucher la souris.

### La progression

Le chapitre suit la règle 5 du découpage.
- **Du connu vers le nouveau.** L'après-midi commence par un outil déjà utilisé : *High Resolution Screenshot*, pris au chapitre 4 avec ses réglages par défaut (décision 19). La section 1 en enseigne les réglages, sur les caméras du matin. Viennent ensuite le Sequencer, l'animation, puis le rendu.
- **Une notion à la fois.** L'animation se découpe en deux cycles courts sur la ConceptCar : une rotation d'objet (la tournette), puis un mouvement de caméra. La mise en situation sur la Yaris réinvestit les clés et la tournette, et y ajoute une seule chose : animer une pièce de la hiérarchie, la roue.
- **Deux interpolations, deux usages.** La tournette montre l'interpolation *Linear* : une rotation régulière, sans ralenti. La caméra garde l'interpolation *Auto* : un départ et un arrêt en douceur.
- **Une image, une séquence.** Les images fixes réinvestissent la Level Sequence de la section 2 : une séquence d'une image par caméra, comme le formateur. On voit ainsi, en production, pourquoi la file de rendu travaille sur des séquences.
- **Le rendu se fait en deux temps.** Les réglages et le lancement de la file avant la pause, la vérification après. Le rendu de la séquence occupe la pause, pas le temps de formation.
- **Pas d'atelier séparé.** La livraison (section 5) en tient lieu : elle ne réinvestit que des gestes vus, puis la galerie et le bilan ferment la formation.
- **Aucun geste avant son explication.** Chaque séquence liste ses prérequis et ce qu'elle apporte.

### Une notion nouvelle à la fois

| Moment | Notion nouvelle | Ce qu'elle réutilise |
|---|---|---|
| Section 1 | Les réglages de *High Resolution Screenshot* : *Screenshot Size Multiplier*, la zone de capture, *Open Screenshot Folder* | L'outil avec ses réglages par défaut (chapitre 4) ; la *Game View* (`G`, chapitres 1 et 4) ; piloter une caméra et l'éjecter (chapitre 5) |
| Section 2 | *Add Level Sequence*, l'interface du Sequencer, la plage de lecture, *Camera Cut Track*, *Lock Viewport to Camera Cuts* ; une caméra de séquence, composée pour garder la voiture entière pendant le mouvement | Le Content Browser et la nomenclature `LS_` (chapitre 1) ; les caméras, leurs réglages et les principes de composition (chapitre 5) ; la duplication et la saisie d'une position (chapitre 1) |
| Section 3, cycle 1 | La piste *Transform*, les clés (`S`, saisie dans la piste), l'interpolation *Auto* et *Linear* ; le pivot d'une tournette | La rotation d'un acteur et le pivot (chapitre 1), l'acteur `ConceptCar` (chapitre 3) |
| Section 3, cycle 2 | Une caméra animée : deux clés sur `CAM_Travelling` | Piloter une caméra pour vérifier un cadre (chapitre 5), les clés (cycle 1) |
| Section 3, mise en situation | Animer une pièce de la hiérarchie : une roue autour de son pivot | La hiérarchie, les pivots de roues et leur sens de rotation (chapitre 2), les cycles 1 et 2 |
| Section 4 | Une Level Sequence d'une image par caméra ; la fenêtre *Movie Render Queue*, le mode *Basic*, la résolution, le suréchantillonnage spatial et temporel, les sorties PNG, JPG et MP4, *Save Queue As*, *Render (Local)* ; *Path Traced Renderer* (démonstration) | La Level Sequence et les *Camera Cuts* (section 2), la séquence animée (section 3), le mode d'affichage *Path Tracing* (chapitre 1) |
| Section 5 | Les passes de rendu, l'EXR multicouche, *Save As Movie Render Graph Config...*, le graphe, les nœuds *Deferred Renderer* et *Object IDs* | Le mode *Basic* (section 4) |
| Livraison | Rien : nommer, copier, vérifier | Les rendus des sections 1, 4 et 5 |

### Ce que le chapitre ne refait pas

| Déjà vu | Où | Ce que le chapitre 6 en fait |
|---|---|---|
| *High Resolution Screenshot* avec ses réglages par défaut, après la *Game View* | Chapitre 4 (décision 19) | On y renvoie, puis on en enseigne les réglages. |
| Les Cine Camera Actors, leur focale, leur capteur, leur mise au point | Chapitre 5 | On les utilise tels quels pour les images fixes. Les caméras de la séquence, `CAM_Tournette` et `CAM_Travelling`, naissent d'une copie de `CAM_Heros`, dont elles gardent le capteur et l'exposition ; on tape leur place, leur focale et leur mise au point avec les gestes du chapitre 5, sans les réexpliquer. |
| Piloter une caméra et l'éjecter | Chapitre 5 | Pour la capture de validation (section 1) et pour vérifier le cadre des caméras de la séquence (sections 2 et 3). |
| L'exposition, l'étalonnage, la LUT, les effets d'optique | Chapitre 5 | Ils passent tels quels dans les captures et les rendus. Seule la caméra du palier du cyclo reprend l'exposition du studio (EV100 vers 9,9 au lieu de 14). |
| Le pivot d'un acteur ; l'acteur vide `Tournette` qui porte la voiture | Chapitre 1 (atelier, `L_MiseEnPlace`) | Le pivot de la ConceptCar sert de pivot de tournette ; `Tournette` est cité en option, sans être refait. |
| La hiérarchie de la Yaris, sa racine au sol, les pivots des roues, le sens de rotation | Chapitre 2 (décisions 10 et 14) | En mise en situation : on anime les acteurs qui portent ces pivots, sans en déplacer aucun. Le sens est rappelé, pas réexpliqué. |
| Les niveaux, le Content Browser, la nomenclature, la duplication, *Update Redirector References* | Chapitre 1 | Les séquences se rangent dans `/Game/TRL01/Cinematics/` et prennent le préfixe `LS_`. |
| L'éclairage du plateau, du cyclo et du parc, les émissifs | Chapitre 4 | Rien n'est retouché. |

### Ce que l'on survole

Ces notions restent hors séance. Certaines servent de défi ou d'exercice complémentaire.
- Le *Curve Editor* : on le montre une fois, pour voir la différence entre *Auto* et *Linear*. Le réglage des tangentes est un défi.
- Les sous-séquences, les *Shots* et la piste *Shots* : hors chapitre.
- Le mode *Legacy Preset* de la Movie Render Queue : cité en une phrase. C'est celui du réglage du formateur, et les tutoriels en ligne le montrent encore.
- *Quick Render* : une astuce, pour une image rapide d'une caméra ; le livrable passe par le schéma du formateur.
- Le *Path Tracer* : la méthode du formateur pour ses images fixes. Une démonstration de 5 minutes et un palier ★ réglé court en séance ; ses réglages fins et la version 4K restent hors séance.
- Les *Render Layers*, les modificateurs et les variables du graphe : hors chapitre.
- Le rendu en tuiles (*High Resolution Tiling*), le flou de mouvement réglé finement, l'OCIO : hors chapitre.
- La lecture des passes dans DJV ou Blender : une démonstration du formateur, sans manipulation.
- Les versions longues ou HD : un encart, et des réglages donnés pour l'intersession (décision 20).

## Le minutage

| Horaire | Durée | Séquence | Ancre | Modalité |
|---|---|---|---|---|
| 0:00 | 5 min | Ouverture : où l'on en est, la cible, le point de départ | — | Collectif |
| 0:05 | 10 min | Valider les angles : les réglages de *High Resolution Screenshot* | `ch6_sec1_title` | Démo 3 min + guidé 5 min + autonomie 2 min |
| 0:15 | 25 min | La Level Sequence et le Sequencer | `ch6_sec2_title` | Démo 8 min + guidé 13 min + autonomie 4 min |
| 0:40 | 35 min | Animer la ConceptCar : la tournette, la caméra | `ch6_sec3_title` | 2 cycles (démos 6 et 6 min ; guidés 8 et 10 min) + contrôle 5 min |
| 1:15 | 20 min | Mise en situation · les roues de la Yaris, dans `L_Yaris` | `ch6_sec3_title` | Démo 4 min + guidé 12 min + autonomie 4 min |
| 1:35 | 30 min | Les images fixes et la Movie Render Queue : l'image héros, l'image de détail, la séquence, la file enregistrée, le lancement | `ch6_sec4_title` | Démo 7 min + guidé 8 min + démo 4 min + guidé 9 min + contrôle 2 min |
| 2:05 | 15 min | Pause. Le rendu de la file tourne | | |
| 2:20 | 10 min | Vérifier les rendus ; le *Path Tracer*, la méthode du formateur | `ch6_sec4_title` | Contrôle 3 min + démo 5 min + autonomie 2 min |
| 2:30 | 25 min | Les passes de rendu et la livraison | `ch6_sec5_title` | Démo 6 min + guidé 9 min + démo de lecture 3 min + livraison 7 min |
| 2:55 | 5 min | Marge : relance d'un rendu, paliers | — | Individuel |
| 3:00 | 15 min | Galerie des visuels | `ch6_sec5_title` | Collectif, ou en solo avec le formateur |
| 3:15 | 15 min | Bilan de la formation | `ch6_sec5_title` | Collectif, ou en solo avec le formateur |
| 3:30 | | Fin | | |

Sur 3 h 30 : 52 minutes de démonstration, 74 minutes de pratique guidée, 12 minutes en autonomie, 10 minutes de contrôle, 12 minutes d'ouverture et de livraison, 5 minutes de marge, 30 minutes de galerie et de bilan, et 15 minutes de pause.

Le contenu technique compte 165 minutes (2 h 45) : 5 + 10 + 25 + 35 + 20 + 30 + 10 + 25 + 5.

**Ce qui a changé depuis la v2.** Le fil principal passe de la Yaris à la ConceptCar. La ConceptCar n'a qu'un maillage : la section 3 garde la tournette et la caméra, et les roues partent dans une mise en situation de 20 minutes sur la Yaris. Les images fixes suivent le schéma du formateur, une séquence d'une image par caméra, à la place d'une image tirée de la séquence animée et de *Quick Render*. L'image de détail part dans la même file que l'image héros et la séquence : un seul lancement, avant la pause. Le *Path Tracer* du formateur a sa démonstration de 5 minutes après la pause (décision 12).

**Ce qui change en v3.1.** Le plateau est remasterisé : la voiture est alignée sur X, et la tournette va de 0 à 180°. Le plateau est en plein jour (EV100 vers 14), sous une HDRI réelle. La séquence a ses propres caméras, posées en section 2 : `CAM_Tournette`, fixe, qui garde la voiture entière pendant tout le demi-tour, et `CAM_Travelling`, qui glisse le long du flanc. `CAM_Heros`, composée pour l'image fixe, ne sert plus à la séquence. La section 2 gagne une minute de pratique guidée pour poser `CAM_Tournette`, et en perd une en autonomie. La caméra du palier du cyclo reprend l'exposition du studio.

## Avant la journée

### Les postes des apprenants
- [ ] Les trois travaux de séance du corrigé (image héros 4K, image de détail, séquence de 6 s), puis le palier *Path Tracer*, ont été lancés, avec les réglages de séance, sur le poste du formateur, et sur les postes de l'organisme quand le formateur les prépare. Sur un poste que l'apprenant prépare lui-même, la mesure n'est pas possible avant le jour 1 : elle se fait en séance, au premier rendu. L'ensemble doit tenir en 10 minutes au plus (décision 20). Au-delà, prévoyez les réglages de repli (voir « En cas de retard »).
- [ ] Les paquets de secours sont copiés sur chaque poste dans `C:\TRL01\Exercices\ch6\`, sans être décompressés : `TRL01_ch6_secours.zip` (public) et `TRL01_ch6_secours_yaris.7z` (protégé). 7-Zip est installé (consigne de préparation). Le mot de passe de la semaine est prêt à être donné en séance.
- [ ] Le dossier de la galerie, `Galerie_TRL01`, est sur un partage réseau accessible en écriture depuis tous les postes. Sinon, une clé USB circule (décision 21).
- [ ] Une visionneuse lit les fichiers MP4 sur chaque poste (le lecteur de Windows suffit).

### En fin de matinée (chapitre 5)
- [ ] Chaque apprenant a ses caméras du plateau, nommées et réglées dans `L_Plateau`. Sinon, il installe le paquet de secours pendant le déjeuner, éditeur fermé (voir « Le point de départ »).
- [ ] Pour la mise en situation : `L_Yaris` est à l'état de fin du chapitre 5. Sinon, le paquet `TRL01_ch6_secours_yaris.7z` l'apporte. La copie de `CAM_Tournette` dans `L_Yaris` se fait en séance.

### Votre poste de démonstration
- UE 5.8, le projet `TRL01_Imagerie` à l'état de fin du chapitre 5, avec l'interface agrandie pour le vidéoprojecteur.
- Les corrigés `TRL01_ch6_corrige.zip`, puis `TRL01_ch6_corrige_yaris.7z`, sont copiés dans `Content/`, pour montrer `L_Plateau_Presentation_Corrige`, ses séquences et sa file, et `L_Yaris_Presentation_Corrige`.
- Les images du corrigé (`TRL01_ch6_images_corrige.zip`) sont ouvertes dans une visionneuse : l'image héros 4K, la vidéo MP4, l'EXR multicouche, et l'image héros au *Path Tracer*, en secours de la démonstration de 2:20.
- Le travail *Path Tracer* de la file du corrigé est prêt à lancer, avec son temps de calcul mesuré.
- DJV ou Blender, pour lire les couches et le Cryptomatte de l'EXR (logiciels d'appoint validés). Ils ne servent qu'à la démonstration de lecture de la section 5.
- La planche `TRL01_ch6_recapitulatif.png` est prête pour le bilan.
- Le diaporama de la galerie est prêt à lire le dossier `Galerie_TRL01`.

## Le point de départ

| Situation de l'apprenant | Point de départ | Geste |
|---|---|---|
| Chapitre 5 terminé : caméras nommées et réglées | Son projet `TRL01_Imagerie`, niveau `L_Plateau` | Aucun |
| Caméras absentes, incomplètes ou mal nommées | `TRL01_ch6_secours.zip` | Extraire l'archive (clic droit > *Extraire tout*) ; éditeur fermé, copier le dossier `TRL01/` extrait dans `Content/`, en remplaçant les fichiers, puis rouvrir le projet et `L_Plateau`. Le texte en fait une recette |
| Mise en situation : `L_Yaris` absent ou inexploitable | `TRL01_ch6_secours_yaris.7z`, **après** le paquet principal s'il a servi | Extraire avec 7-Zip (clic droit > *7-Zip* > *Extraire les fichiers...*, sous Windows 11 dans *Afficher d'autres options*, puis le mot de passe donné en séance) ; éditeur fermé, copier le dossier `TRL01/` extrait dans `Content/` |

Les paquets remplacent les fichiers de l'apprenant qui portent le même nom. Ils ne servent donc que si le projet n'est pas exploitable. Faites la copie pendant le déjeuner : une fois la séance lancée, la bascule coûte 5 minutes.

Les paquets ne contiennent ni contenu Epic ni Megascans. La ConceptCar et le cyclo, s'ils manquent, se copient ou se migrent de nouveau depuis `TRL01_PhotoStudio` (consigne de préparation, recette du chapitre 1). Le chapitre 6 n'a besoin que de `L_Plateau`, et de `L_Yaris` pour la mise en situation.

## Les sections

### 0:00 · Ouverture (5 min)

**Prérequis déjà vus :** ouvrir un niveau (chapitre 1) ; les caméras du chapitre 5.
**Nouveau :** rien.

- **Où l'on en est.** Le plateau du projet de base, ouvert au jour 1 ; la ConceptCar habillée au jour 3, éclairée au jour 4, cadrée ce matin par quatre images composées, sous le ciel de jour du plateau. En parallèle, la Yaris, importée, habillée et éclairée en mise en situation. Cet après-midi, on anime et on livre les visuels.
- **La cible.** Les visuels du corrigé : l'image héros en 4K, la vidéo de 6 secondes, l'EXR et ses passes (figure 6.1). Les livrables de 17 heures sont annoncés (voir « La livraison »).
- **Le point de départ.** Chacun ouvre `L_Plateau`. Point de contrôle : `CAM_Heros`, `CAM_Detail` et `CAM_Profil` sont dans l'Outliner.

### Section 1 · Valider les angles : High Resolution Screenshot (`ch6_sec1_title`) · 0:05 (10 min)

**Prérequis déjà vus :** *High Resolution Screenshot* avec ses réglages par défaut, après la *Game View* (chapitre 4) ; la *Game View* (`G`, chapitre 1) ; piloter une caméra (*Pilot*, `Ctrl + Maj + P`) et l'éjecter (chapitre 5) ; les caméras `CAM_Heros`, `CAM_Detail`, `CAM_Profil` (chapitre 5).
**Nouveau :** *Screenshot Size Multiplier* ; la zone de capture ; *Open Screenshot Folder* et le dossier des captures ; les limites de l'outil.

**Notions**
- **Le besoin.** Avant de lancer un rendu de plusieurs minutes, on valide l'angle : une capture de la vue en quelques secondes, à montrer à un collègue ou à un client.
- **Où le trouver.** Dans la barre de la vue 3D, le menu de la caméra (libellé *Perspective*, ou le nom de la caméra pilotée), rubrique des options : *High Resolution Screenshot...*. La commande console `HighResShot 2` fait la même chose.
- **Les réglages :**
  - *Screenshot Size Multiplier* multiplie la taille de la vue, de 1 à 10. Au-delà de 3, l'éditeur avertit que le pilote graphique peut planter ;
  - une zone de capture se règle à la souris ;
  - *Capture* enregistre un PNG ; *Open Screenshot Folder* ouvre le dossier `Saved/Screenshots/WindowsEditor/` du projet.
- **Les limites.** C'est la vue telle qu'elle s'affiche : pas de suréchantillonnage, pas de chauffe de Lumen. La taille dépend de celle de la vue. L'image finale passe par la Movie Render Queue (section 4).
- **Une vue propre.** La *Game View* (`G`), déjà vue, masque les icônes et les aides de l'éditeur avant la capture.

**Vous montrez · démo (3 min)**
1. « Vous l'avez utilisé au chapitre 4. » Piloter `CAM_Heros`, sans naviguer. `G`.
2. *High Resolution Screenshot...* : le multiplicateur à 2, la zone de capture, *Capture*.
3. *Open Screenshot Folder* : le PNG et sa taille.

**Ils font · guidé (5 min)**
1. Dans `L_Plateau`, piloter `CAM_Heros`, sans naviguer, puis `G`.
2. *Screenshot Size Multiplier* à 2, *Capture*.
3. Même geste avec `CAM_Detail`.

**Seuls (2 min) :** `CAM_Profil`, puis éjecter la caméra et vérifier les trois PNG.

**Points de contrôle**
- Trois PNG dans `Saved/Screenshots/WindowsEditor/`, un par caméra du plateau.
- Aucune icône de l'éditeur dans les captures.

**Points d'observation**
- Des bandes noires dans la capture de `CAM_Detail` : la vue garde le rapport 1:1 de la caméra. Régler la zone de capture sur l'image utile, ou accepter les bandes pour une simple validation. À vérifier à l'écran.
- Une capture floue ou bruitée sur les reflets de la carrosserie : c'est la limite de l'outil, pas une erreur. La section 4 y répond.
- Une capture qui ne correspond pas au cadre de la caméra : la caméra n'était pas pilotée, ou elle a bougé pendant le pilotage.

**Quiz prévus (2)**
1. « Vous voulez montrer un angle de vue à un collègue dans la minute. Quel outil choisissez-vous ? » Réponse : *High Resolution Screenshot*. Distracteurs : la Movie Render Queue, une capture d'écran de Windows, *Quick Render* sur une séquence.
2. « Pourquoi l'image finale ne passe-t-elle pas par *High Resolution Screenshot* ? » Réponse : la capture reprend la vue telle quelle, sans suréchantillonnage ni chauffe de Lumen.

**Défis**
- ★ `CAM_Situation`, capturée dans `L_Exterieur`.
- ★★ Une capture à fond transparent avec *Use custom depth as mask*. Il demande d'activer *Render CustomDepth Pass* sur l'acteur `ConceptCar` : une notion hors programme.

### Section 2 · La Level Sequence et le Sequencer (`ch6_sec2_title`) · 0:15 (25 min)

**Prérequis déjà vus :** le Content Browser, la nomenclature (`LS_`) et le dossier `Cinematics/` (chapitre 1) ; dupliquer et renommer un acteur, taper une position dans le panneau *Details* (chapitre 1) ; les caméras, leur focale, leur mise au point et les principes de composition (chapitre 5).
**Nouveau :** *Cinematics > Add Level Sequence* ; l'interface du Sequencer ; la cadence et la plage de lecture ; *+ Track > Actor To Sequencer* ; *Camera Cut Track* ; *Lock Viewport to Camera Cuts* ; une caméra de séquence, composée pour garder la voiture entière pendant le mouvement.

**Notions**
- **La Level Sequence.** Un asset qui décrit ce qui se passe dans le temps, dans un niveau : quelles caméras, quels mouvements. *Cinematics > Add Level Sequence*, dans la barre d'outils, crée l'asset et place un acteur de séquence dans le niveau. Elle se range dans `/Game/TRL01/Cinematics/` et s'appelle `LS_Plateau_Presentation`.
- **Le Sequencer.** Sa fenêtre : la barre d'outils, la liste des pistes à gauche, la ligne de temps à droite, la tête de lecture, et les repères vert (début) et rouge (fin) de la plage de lecture. Le temps s'affiche en images.
- **La cadence et la durée.** Une nouvelle séquence dure 5 secondes à 30 images par seconde, de l'image 0 à l'image 150. On la passe à 6 secondes : tête de lecture sur 180, puis `]` (*Set End Playback Range*). En option, 25 images par seconde pour une diffusion européenne.
- **Les pistes.** *+ Track > Actor To Sequencer* ajoute un acteur du niveau : la séquence l'anime sans le copier. La piste *Camera Cuts* (*+ Track > Camera Cut Track*) dit quelle caméra filme à chaque instant. Une section par plan.
- **Voir le film.** *Lock Viewport to Camera Cuts*, l'icône de caméra sur la piste *Camera Cuts* : la vue montre ce que filment les caméras. Espace lance et arrête la lecture.
- **Les caméras de la séquence (décision 10, v3.1).** `CAM_Heros` est composée pour l'image fixe : la voiture sur un tiers, de près, à 50 mm, avec une légère rotation sur l'axe de vue (*Roll*, décision du formateur du 3 décembre). Pendant le demi-tour, la voiture en sortirait. La séquence a donc ses propres caméras : `CAM_Tournette`, fixe, qui garde la voiture entière pendant tout le mouvement, et `CAM_Travelling`, qui glisse le long du flanc (section 3). Elles naissent d'une copie de `CAM_Heros`, pour garder son capteur 16:9 et son exposition de plein jour ; on tape ensuite leur place, leur rotation, leur focale et leur mise au point, avec les gestes du chapitre 5. La rotation tapée met leur *Roll* à 0 : elles perdent l'inclinaison de `CAM_Heros`, qui ne convient pas à une tournette.
- **La composition de `CAM_Tournette`,** selon les principes du chapitre 5 (valeurs à recaler) :
  - sur la diagonale avant gauche du plateau, où le mur laisse le plus de recul : à la place de `CAM_Heros`, (813 ; −813) cm, à 11,5 m du pivot, *Rotation* (0 ; −2 ; 135)°, *Roll* à 0, tournée vers le pivot (conseil du chapitre 5). Ce sont ses propres valeurs, au même point que `CAM_Heros` mais plus haut : elle ne se recale pas sur `CAM_Heros`, seulement sur le mur relevé par la recette ;
  - à 110 cm du sol, plus haut que `CAM_Heros` (55 cm) : on voit le volume de la voiture, toit compris, pendant qu'elle tourne ; presque de niveau (−2°) : les verticales restent droites ;
  - 50 mm : à 11,5 m, le cadre couvre environ 8,3 m de large ; le cercle que balaie la voiture, 5,07 m de diamètre, en occupe environ 61 % (86 % à 70 mm, trop juste) ;
  - la voiture au centre, puisqu'elle tourne ; le sommet du mur près de la ligne des tiers du haut, le ciel au-dessus ;
  - mise au point manuelle sur le pivot, *Manual Focus Distance* 1 150 cm ; à f/8, toute la voiture reste nette ;
  - l'exposition de `CAM_Heros`, héritée par la copie : *Exposure Compensation* à 0 dans sa propre rubrique *Post Process* (règle de la décision 9), et les réglages de plein jour (f/8, 1/250 s, ISO 100, EV100 vers 14).
- **`CAM_Travelling`,** une copie de `CAM_Tournette`, parallèle au flanc gauche de départ, à 5,5 m de lui (conseil du chapitre 5) : en (−75 ; −650 ; 80) cm, *Rotation* (0 ; 0 ; 83)°, 35 mm (le cadre couvre environ 6,7 m à 6,5 m), *Manual Focus Distance* 650 cm. Elle glisse de l'arrière vers l'avant, selon X, jusqu'à (75 ; −650 ; 80) cm, *Rotation* *Z* 97°. Elle reste à 3,5 m de la face intérieure du mur.

**La séquence de présentation (le fil principal de l'après-midi)**

| Plan | Images | Caméra | Ce qui bouge (section 3) |
|---|---|---|---|
| 1 · La tournette | 0 à 90 (3 s) | `CAM_Tournette`, fixe | La ConceptCar tourne sur elle-même |
| 2 · Le travelling | 90 à 180 (3 s) | `CAM_Travelling`, en mouvement | La caméra, à 80 cm du sol, glisse de 1,5 m le long du flanc gauche de départ, vers l'avant ; la voiture continue de tourner |

La tournette couvre toute la séquence : un demi-tour en 6 secondes, de 0 à 180° en *Z* (décision 10). Vue par `CAM_Tournette`, la voiture passe du trois quarts avant gauche au profil gauche, puis au trois quarts arrière gauche au plan 1 ; vue par `CAM_Travelling`, elle montre l'arrière, le trois quarts arrière droit, puis le profil droit au plan 2. Le sens est à vérifier à l'écran, et la place des caméras à recaler.

**Vous montrez · démo (8 min)**
1. « La séquence a ses propres caméras. » Dupliquer `CAM_Heros`, renommer la copie `CAM_Tournette`. Taper sa *Location*, sa *Rotation*, *Current Focal Length* 50 mm et *Manual Focus Distance*.
2. La piloter, puis `G` : la composition (la diagonale, la caméra à 110 cm, presque de niveau, la voiture au centre, le sommet du mur vers le tiers haut). Tourner la ConceptCar à la main, *Rotation* *Z* à 20, puis 70, les deux moments où sa diagonale s'étale le plus : elle reste entière. Revenir à 0. Éjecter.
3. *Cinematics > Add Level Sequence* : `LS_Plateau_Presentation`, dans `/Game/TRL01/Cinematics/`. Le Sequencer s'ouvre.
4. La fenêtre du Sequencer : pistes, ligne de temps, repères, affichage en images, cadence (30 i/s). Tête de lecture sur 180, puis `]`.
5. *+ Track > Actor To Sequencer* : `CAM_Tournette`. *+ Track > Camera Cut Track*, puis `CAM_Tournette` sur la piste. *Lock Viewport to Camera Cuts*. Espace.

**Ils font · guidé (13 min)**
1. Dupliquer `CAM_Heros`, renommer la copie `CAM_Tournette`, taper ses valeurs.
2. Vérifier son cadre en pilotage, la voiture tournée à la main à 20° puis 70°, puis remise à 0.
3. Créer `LS_Plateau_Presentation`, au bon endroit, et passer la durée à 180 images.
4. Ajouter `CAM_Tournette`, créer la piste *Camera Cuts* et lui donner `CAM_Tournette`.
5. Verrouiller la vue sur les *Camera Cuts*, lire la séquence. *Save All*.

**Seuls (4 min) :** le plan 2.
1. Dupliquer `CAM_Tournette`, renommer la copie `CAM_Travelling`, taper ses valeurs.
2. L'ajouter à la séquence.
3. Tête de lecture sur 90 : ajouter `CAM_Travelling` à la piste *Camera Cuts*. La section de `CAM_Tournette` s'arrête à 90.

**Points de contrôle**
- `LS_Plateau_Presentation` est dans `/Game/TRL01/Cinematics/`, et son acteur est dans l'Outliner.
- `CAM_Tournette` et `CAM_Travelling` sont dans l'Outliner, à leurs places. La ConceptCar est revenue à 0°.
- La plage de lecture va de 0 à 180. La piste *Camera Cuts* montre `CAM_Tournette` de 0 à 90, puis `CAM_Travelling` de 90 à 180.

**Points d'observation**
- La vue ne suit pas les caméras pendant la lecture : *Lock Viewport to Camera Cuts* n'est pas actif.
- La piste *Camera Cuts* existe déjà après l'ajout de la caméra : selon le geste, le Sequencer peut la créer seul. Passer alors l'étape. À vérifier à l'écran.
- La séquence a été créée hors de `Cinematics/` : la déplacer dans le Content Browser, puis *Update Redirector References* (chapitre 1).
- La voiture sort du cadre quand on la tourne à la main : une valeur mal tapée, la focale ou la position. Relire les valeurs.
- La ConceptCar est restée tournée : la remettre à 0 avant la section 3.
- `CAM_Tournette` montre le cadre de `CAM_Heros` : les valeurs ont été tapées sur l'original. Les retaper, et rendre à `CAM_Heros` ses valeurs (*Ctrl + Z*).

**Quiz prévus (2)**
1. « Dans une Level Sequence, quelle piste dit quelle caméra filme à chaque instant ? » Réponse : *Camera Cuts*. Distracteurs : *Transform*, la piste de la caméra elle-même, la plage de lecture.
2. « Pourquoi la séquence a-t-elle sa propre caméra fixe, `CAM_Tournette`, au lieu de `CAM_Heros` ? » Réponse : `CAM_Heros` est composée pour l'image fixe, de près ; pendant le demi-tour, la voiture en sortirait. `CAM_Tournette` la garde entière. Distracteurs : `CAM_Heros` ne peut pas entrer dans une séquence ; une séquence demande une caméra neuve ; `CAM_Heros` n'est pas en 16:9.

**Défi :** ★★ une deuxième séquence, `LS_Exterieur_Situation`, dans `L_Exterieur`, avec `CAM_Situation`.

### Section 3 · Animer caméras et éléments (`ch6_sec3_title`) · 0:40 (35 min), puis mise en situation 1:15 (20 min)

**Prérequis déjà vus :** la rotation d'un acteur, ses valeurs dans le panneau *Details*, le pivot (chapitre 1) ; l'acteur `ConceptCar` (chapitre 3) ; piloter une caméra (chapitre 5) ; la séquence, ses deux plans et ses deux caméras (section 2). Pour la mise en situation : la hiérarchie de la Yaris, les pivots de ses roues et leur sens de rotation (chapitre 2) ; copier un acteur d'un niveau à l'autre (`Ctrl + C`, `Ctrl + V`, chapitre 5).
**Nouveau :** la piste *Transform* et ses canaux ; les clés (`S`, *Add Transform Key*, et la saisie d'une valeur dans la piste) ; l'interpolation *Auto* et *Linear* (`4`) ; le *Curve Editor*, montré une fois ; le pivot d'une tournette. En mise en situation : animer une pièce de la hiérarchie. Le sens de rotation des roues, enseigné au chapitre 2, n'est qu'un rappel.

**Notions**
- **Une clé.** Une valeur fixée à une image. Entre deux clés, le Sequencer calcule les valeurs : c'est l'interpolation.
- **Poser une clé :**
  - `S` (*Add Transform Key*) pose une clé de position, de rotation et d'échelle sur l'acteur sélectionné, à la tête de lecture, avec ses valeurs actuelles. Au clavier AZERTY, `S` sert aussi à reculer dans la vue, mais seulement bouton droit de la souris enfoncé : sans lui, `S` pose la clé ;
  - taper une valeur dans un canal de la piste *Transform* pose une clé sur ce seul canal.
- **L'interpolation.** Par défaut, *Auto* : le mouvement démarre et s'arrête en douceur. Pour une rotation régulière, *Linear* : clic droit sur les clés, ou `4` sur les clés sélectionnées. *Constant* tient la valeur jusqu'à la clé suivante. Le *Curve Editor* montre la courbe : en S pour *Auto*, droite pour *Linear*.
- **La tournette (décision 10).** La ConceptCar, posée sans rotation, l'avant vers +X, n'a qu'un maillage : elle tourne d'un bloc, d'un demi-tour, en *Rotation* *Z*, de 0 à 180°, de l'image 0 à l'image 180, en *Linear*.
  - **Le pivot sert de pivot de tournette :** il est au sol, centré en largeur, à environ 12 cm du milieu en longueur. L'écart ne se voit pas : on anime l'acteur `ConceptCar` directement. À confirmer par la recette.
  - **En option,** l'acteur vide `Tournette` au centre exact, qui porte la voiture : c'est le geste de l'atelier du chapitre 1, dans `L_MiseEnPlace`. Le texte y renvoie dans un encart (« vous l'avez construit au chapitre 1 »), sans le refaire en séance ; `L_Plateau` n'en a pas.
- **Le rayon libre :** 3 m autour du pivot, sans lumière ni bord de décor ; le coin de la ConceptCar passe à environ 2,53 m de l'axe. Le mur, un carré fermé à coins arrondis, est à environ 10 m sur les axes (décision 10).
- **La caméra animée.** `CAM_Travelling` est déjà à sa place de départ (section 2). À l'image 90, `S` ; à l'image 180, on tape dans sa piste *Location* *X* `75` et *Rotation* *Z* `97` : elle a glissé de 1,5 m vers l'avant de la voiture de départ, parallèlement au flanc, en restant tournée vers le pivot. En *Auto*, le travelling démarre et s'arrête en douceur. Le pilotage sert ensuite à vérifier le cadre, et à l'ajuster si besoin (distance à recaler).
- **Un vrai pivot.** Le Sequencer tourne un acteur autour de son origine. Un pivot déplacé seulement pour l'éditeur (*Pivot Offset*, pivot temporaire) n'est pas pris en compte.
- **L'habillage suit.** Les finitions triplanaires et l'usure sont en espace objet (décision 8), et le décal de signature est rattaché à l'acteur `ConceptCar` (chapitre 3) : ils suivent la tournette sans glisser. Une phrase, sans réexplication.
- **En option, la composition.** La disposition *Cinematic Viewport* de la vue 3D ajoute des *Composition Overlays*, dont *Grid (3x3)*. On la cite pendant le travelling, en une phrase.

**Vous montrez · démo A (6 min) : la tournette**
1. `ConceptCar` sélectionnée : son pivot, au sol, presque au centre. Il sert de pivot de tournette. En une phrase : sinon, l'acteur vide `Tournette` de l'atelier du chapitre 1.
2. `ConceptCar` dans la séquence (*+ Track > Actor To Sequencer*). La piste *Transform* et ses canaux ; *Rotation* *Z* vaut 0.
3. Tête de lecture sur 0, `S`. Tête de lecture sur 180, *Rotation* *Z* à `180` dans la piste.
4. Lecture : la voiture ralentit aux extrémités. Les deux clés, `4` (*Linear*). Lecture : la rotation est régulière. Un coup d'œil au *Curve Editor*.

**Ils font · guidé A (8 min)**
1. Ajouter `ConceptCar` à la séquence.
2. Clé par `S` à l'image 0, puis *Rotation* *Z* à 180 à l'image 180.
3. Passer les clés en *Linear*, lire la séquence.

**Vous montrez · démo B (6 min) : la caméra**
1. Tête de lecture sur 90. `CAM_Travelling` sélectionnée, `S`.
2. Tête de lecture sur 180. Dans sa piste : *Location* *X* à `75`, *Rotation* *Z* à `97`.
3. Lecture du plan 2. Le cadre vérifié en pilotage, à l'image 135 puis 180 : la voiture entière, le sommet du mur au-dessus d'elle. En une phrase : la *Cinematic Viewport* et sa grille des tiers.

**Ils font · guidé B (10 min)**
1. Clé par `S` sur `CAM_Travelling`, à l'image 90.
2. À l'image 180, *Location* *X* `75` et *Rotation* *Z* `97` dans la piste.
3. Lire. Vérifier le cadre en pilotage ; au besoin, l'ajuster et reposer la clé par `S`. Le mouvement reste lent : 1,5 m en 3 secondes.

**Contrôle (5 min) :** tour des postes, lecture de la séquence de chacun ; le quiz de la section dans l'application. *Save All*.

**Mise en situation · Les roues de la Yaris (1:15, 20 min).** Annoncée comme un travail de production : la même mise en scène sur des données réelles. Elle n'est prérequise pour rien : un apprenant qui la saute suit la section 4 sans manque. Un apprenant qui n'a pas `L_Yaris` installe `TRL01_ch6_secours_yaris.7z` au déjeuner, ou suit sur l'écran du formateur.
- **Vous montrez · démo (4 min).** Ouvrir `L_Yaris`. L'Outliner : `TRL01_Yaris`, à l'origine, sans rotation, la racine au sol, au centre de l'empattement ; les quatre pivots `Roue_AVG`, `Roue_AVD`, `Roue_ARG`, `Roue_ARD`, au centre des moyeux, sans rotation propre, l'essieu selon *Y* ; le pneu, la jante et le frein attachés à chaque roue, les étriers fixes dans `Garnitures` (décision 14). Le rappel du chapitre 2 : −360° par tour pour avancer, la même valeur pour les quatre roues. La copie de `CAM_Tournette` : la Yaris est plus courte que la ConceptCar (coin à 2,26 m contre 2,53 m), le même cadre la garde entière.
- **Ils font · guidé (12 min).**
  1. Dans `L_Plateau`, `CAM_Tournette`, `Ctrl + C` ; ouvrir `L_Yaris`, `Ctrl + V`.
  2. *Cinematics > Add Level Sequence* : `LS_Yaris_Presentation`, dans `/Game/TRL01/Cinematics/`, durée 180 images.
  3. `CAM_Tournette` sur la piste *Camera Cuts*, un seul plan.
  4. `TRL01_Yaris` : *Rotation* *Z* de 0 à 180, en *Linear* (le geste du cycle 1).
  5. `Roue_AVG` : *Rotation* *Y* de 0 à `-720`, en *Linear*.
- **Seuls (4 min).** Les trois autres roues, même geste, même valeur ; lecture ; *Save All*. Puis retour à `L_Plateau` pour la section 4.

**Points de contrôle**
- À 0:54, la tournette de la ConceptCar tourne régulièrement chez chacun.
- À 1:15, `LS_Plateau_Presentation` se lit en entier : la tournette sur toute la durée, le plan fixe puis le travelling. Elle est enregistrée.
- À 1:35, chez ceux qui ont fait la mise en situation, les quatre roues de la Yaris tournent ensemble pendant la tournette, et chacun est revenu dans `L_Plateau`.

**Points d'observation**
- La voiture tourne autour d'un point extérieur : l'acteur animé n'est pas `ConceptCar`, ou son origine a été déplacée. Vérifier dans le panneau *Details* ; au besoin, le geste de `Tournette` du chapitre 1.
- La voiture sort du cadre pendant la tournette : `CAM_Tournette` est mal placée. Relire ses valeurs (section 2).
- La valeur de 180° ne fait rien : elle a été saisie dans le panneau *Details*. La saisir dans le canal de la piste. À vérifier à l'écran.
- Un acteur déplacé hors du Sequencer reprend sa place à la lecture : la séquence commande les acteurs qu'elle contient. Poser une clé.
- La caméra bouge dès l'image 0 : la clé de l'image 90 a été posée à l'image 0. Les clés se déplacent à la souris.
- La caméra tourne le dos à la voiture à l'image 180 : la *Rotation* *Z* a été tapée dans un autre canal. Relire la piste.
- **Mise en situation :** une roue tourne autour d'un mauvais axe (canal *X* ou *Z*) ; une roue tourne à l'envers des autres (signe différent) ; le pneu tourne sans la jante ou sans le frein (l'acteur animé est un enfant, `Pneu_AVG`, `Jante_AVG` ou `Frein_AVG`, au lieu du pivot `Roue_AVG`). Les étriers restent fixes : c'est voulu. L'ouverture de `L_Yaris` prend une minute environ : c'est un modèle de production.

**Quiz prévus (3, plus 1 en mise en situation)**
1. « Votre tournette ralentit au début et à la fin. Que changez-vous ? » Réponse : l'interpolation des clés, en *Linear*. Distracteurs : la cadence de la séquence, la durée, la vitesse de lecture.
2. « La ConceptCar tourne autour d'un point situé hors d'elle. Pourquoi ? » Réponse : l'acteur animé n'a pas son origine au centre de la voiture ; on anime `ConceptCar`, dont le pivot est au centre, ou un acteur vide posé au centre, qui la porte. Distracteurs : l'interpolation *Linear*, le canal *X* au lieu de *Z*, la caméra trop loin.
3. « Pour un travelling qui démarre et s'arrête en douceur, quelle interpolation gardez-vous ? » Réponse : *Auto*, la valeur par défaut.
4. Mise en situation : « La Yaris avance vers l'avant. Quel signe donnez-vous à la rotation de ses roues ? » Réponse : négatif, −360° par tour, rappel du chapitre 2.

**Défis et exercices complémentaires**
- ★ **La Yaris roule** (niveau 2 de la décision 10), dans `L_Yaris`. Une séquence `LS_Yaris_Roulage` : `TRL01_Yaris` avance de 3 m vers l'avant en 3 secondes, *Location* *X* de 0 à `300` cm, en *Linear*. Les quatre roues tournent de −360 × d ÷ (π × D) = −360 × 3 ÷ (π × 0,622) ≈ −553°, en *Linear*. Pas de tournette dans cette séquence. On la filme avec une copie de `CAM_Profil` (déjà copiée dans `L_Yaris` par le chapitre 5) passée à 35 mm et avancée de 150 cm en *X*, pour cadrer le milieu du trajet (à recaler sur la place de `CAM_Profil`).
- ★ **Le travelling de la Yaris :** dans `LS_Yaris_Presentation`, un plan 2 avec une copie de `CAM_Travelling` et ses deux clés, comme sur le plateau.
- ★★ Dans le *Curve Editor*, passer les clés de la voiture et des roues de `LS_Yaris_Roulage` en *Auto* : la voiture démarre et freine en douceur, et les roues restent synchronisées, car elles suivent la même courbe.
- ★★ Les tangentes du *Curve Editor* sur la tournette : un départ lent et un arrêt net.

### Section 4 · Les images fixes et la Movie Render Queue (`ch6_sec4_title`) · 1:35 (30 min), puis 2:20 (10 min)

**Prérequis déjà vus :** la Level Sequence, la plage de lecture et les *Camera Cuts* (section 2) ; la séquence `LS_Plateau_Presentation` (sections 2 et 3) ; les captures de validation (section 1) ; dupliquer un asset dans le Content Browser (chapitre 1) ; le mode d'affichage *Path Tracing* (chapitre 1).
**Nouveau :** une Level Sequence d'une image par caméra, le schéma de production du formateur ; *Window > Cinematics > Movie Render Queue* ; un travail (*job*) et ses trois modes, *Basic*, *Movie Render Graph* et *Legacy Preset* ; les réglages du mode *Basic* ; le suréchantillonnage spatial et temporel ; *Anti Aliasing Method* ; les sorties *PNG*, *JPG* et *MP4* ; *Save Queue As* ; *Render (Local)* ; *Path Traced Renderer*, en démonstration.

**Notions**
- **Une image, une séquence (décision 12).** Le formateur calcule chacune de ses images fixes par une Level Sequence d'une seule image, avec une caméra sur la piste *Camera Cuts* : `Stillshot_Cam01` à `03` dans son projet. Toutes passent ensuite dans une même file, enregistrée. Avantages : chaque image a son cadre, sa résolution et son format ; la file se relance en un clic après une retouche ; l'animation de `LS_Plateau_Presentation` n'y touche pas. Le chapitre reprend ce schéma :
  - `LS_Fixe_Heros` (`CAM_Heros`), `LS_Fixe_Detail` (`CAM_Detail`), et en palier `LS_Fixe_Profil` (`CAM_Profil`), `LS_Fixe_Situation` (`CAM_Situation`, dans `L_Exterieur`) et `LS_Fixe_Studio` (`CAM_Studio`, une copie de `CAM_Heros` posée sur le signet héros de `L_Studio`) ;
  - une plage de lecture d'une image : tête de lecture sur 1, puis `]`, pour une plage de 0 à 1 ;
  - les suivantes naissent par duplication de `LS_Fixe_Heros` dans le Content Browser, puis on change la caméra du plan.
- **La Movie Render Queue.** *Window > Cinematics > Movie Render Queue*. Une file de travaux : chaque travail rend une séquence, avec ses réglages. *Add* ajoute un travail. Chaque travail a sa case : décochée, il ne se calcule pas.
- **Trois modes par travail.** En 5.8, un nouveau travail s'ouvre en mode ***Basic*** : quelques réglages simples. *Movie Render Graph* sert aux réglages avancés (section 5). *Legacy Preset* est l'ancienne présentation de la file : le réglage du formateur l'emploie, et les tutoriels la montrent encore ; on ne l'utilise pas.
- **Les réglages du mode *Basic* :**
  - *Output* : *Output Directory* (par défaut `{project_dir}/Saved/MovieRenders/`), *File Name Format*, *Output Resolution* (préréglages *720p (HD)*, *1080p (FHD)*, *1440p (QHD)*, *2160p (4K UHD)*, ou *Custom*), les types de sortie (*PNG*, *EXR*, *JPG*, *MP4*), *Custom Start Frame* et *Custom End Frame* ;
  - *Rendering* : *Spatial Sample Count*, *Anti Aliasing Method*, *Temporal Sample Count*, *Num Warm Up Frames* (64 par défaut : le temps que Lumen se stabilise) ;
  - un réglage commun à tous les nouveaux travaux s'enregistre par *Save Basic Config As Default* : c'est l'équivalent du réglage partagé du formateur (`RenderSettings`). Montré en une phrase, en option.
- **Le suréchantillonnage.**
  - Spatial : plusieurs rendus du même instant, légèrement décalés, puis moyennés. Les arêtes et les reflets se lissent, le bruit baisse.
  - Temporel : plusieurs instants pris dans la durée d'ouverture de l'obturateur, puis moyennés. En plus du lissage, ils donnent un flou de mouvement naturel pendant la tournette.
  - Epic conseille de placer les échantillons dans le temporel pour une séquence. À partir de 8 échantillons au total, *Anti Aliasing Method* passe à *None*.
- **La règle de l'après-midi, pour des rendus courts (décision 20) :**
  - image fixe : 8 échantillons spatiaux, *Anti Aliasing Method* sur *None*. Une seule image : quelques secondes de calcul ;
  - séquence en séance : 1080p, 4 échantillons temporels, 1 spatial, *Anti Aliasing Method* laissé par défaut (TSR). Le calcul reste court ;
  - palier *Path Tracer* en séance : l'image héros en 1920 × 1080, *Spatial Sample Count* 64, *Denoiser* *Spatial* (à mesurer sur un poste RTX ; si le calcul dépasse, 32 échantillons) ;
  - version longue ou HD, hors séance : 4K, 8 échantillons temporels ou plus, *None* ; ou l'image héros au *Path Tracer* en 4K, 512 échantillons ou plus.
- **La résolution suit la caméra.** Le rapport de la résolution de sortie doit être celui du capteur de la caméra, sinon l'image est recadrée ou prend des bandes noires. 3840 × 2160 et 1920 × 1080 sont en 16:9, comme `CAM_Heros`, `CAM_Profil`, `CAM_Tournette` et `CAM_Travelling` ; `CAM_Detail` demande un carré, 2160 × 2160.
- **Les sorties.** *PNG* : une image par fichier, 8 bits, pour une diapositive ou un montage. *JPG* : plus léger, pour l'image de détail, sans transparence (validé). *MP4* : une vidéo H.264, pour une revue ; UE 5.8 l'encode sans logiciel externe.
- **La file enregistrée.** *Save Queue As* range la file dans le Content Browser : `MRQ_TRL01_Livrables`, dans `/Game/TRL01/Cinematics/`, comme la `RenderQueue` du formateur. Le préfixe `MRQ_` est une convention de la formation, présentée en une phrase.
- **Lancer.** *Render (Local)* rend toute la file dans l'éditeur, qui reste bloqué pendant le rendu. *Render (Remote)* rend dans un processus séparé : on le cite.
- **Le *Path Tracer*, la méthode du formateur (décision 12).** Dans le mode *Basic*, *Path Traced Renderer* remplace *Deferred Renderer*. Deux réglages : *Spatial Sample Count*, le nombre d'échantillons par pixel (1 par défaut), et *Denoiser* (*Spatial* ou *Temporal*), actif seulement si sa case est cochée. L'image sert de référence physique : lumière indirecte, reflets et ombres calculés sans les raccourcis du temps réel. Le prix : un calcul bien plus long. Le `PPV_Global` du plateau règle le *Path Tracing* à 1 024 échantillons et 16 rebonds : la *Spatial Sample Count* du travail remplace ses échantillons, les rebonds restent. Le texte le dit. On compare l'image héros calculée avec Lumen et la même au *Path Tracer*, en renvoyant au mode d'affichage *Path Tracing* du chapitre 1.
- **Les versions longues ou HD (encart, décision 20).** Une séquence de 10 à 20 secondes, en 4K, à 8 échantillons temporels ou plus, ou au *Path Tracer*, demande de quelques dizaines de minutes à plusieurs heures. Elle se calcule en intersession, le soir, ou après la formation, avec les mêmes gestes. Ceux qui le veulent déposent ensuite leur fichier par le lien de dépôt Google Drive que le formateur communique ; le texte l'écrit ainsi, sans lien, car il change d'une session à l'autre.
- **En astuce : *Quick Render*.** Le bouton de la barre d'outils principale rend en un clic une image de la caméra sélectionnée (*Selected Cameras (Still)*), sans séquence. Utile pour un essai ; les livrables passent par la file.

**L'estimation du temps de calcul (à mesurer sur un poste RTX avant la session)**
- L'image fixe en 4K à 8 échantillons spatiaux : une seule image, de l'ordre de la minute au plus, chauffe comprise.
- L'image de détail en 2160 × 2160 à 8 échantillons spatiaux : moins encore.
- La séquence de 180 images en 1080p à 4 échantillons temporels : 720 rendus et 64 images de chauffe, soit quelques minutes sur une carte RTX récente. La ConceptCar et le plateau sont légers : le calcul devrait être plus court qu'avec la Yaris.
- Le palier *Path Tracer*, une image en 1080p à 64 échantillons débruités : de l'ordre d'une à deux minutes, à mesurer.
- L'objectif de la décision 20, 10 minutes au plus pour la file de séance, palier compris, est à confirmer par la mesure. Si le poste dépasse, les réglages de repli s'appliquent (voir « En cas de retard »).

**Vous montrez · démo A (7 min) : une image, une séquence**
1. Le schéma du formateur, en une phrase et une capture de sa file.
2. *Cinematics > Add Level Sequence* : `LS_Fixe_Heros`. Tête de lecture sur 1, `]`. `CAM_Heros` sur la piste *Camera Cuts*.
3. *Window > Cinematics > Movie Render Queue*, *Add*, `LS_Fixe_Heros`. Le mode *Basic*, la liste des trois modes.
4. *Output Resolution* : *2160p (4K UHD)*, en 16:9 comme le capteur de `CAM_Heros`. *File Name Format* : `conceptcar_heros_<initiales>_v001`. *PNG* seul. *Spatial Sample Count* 8, *Anti Aliasing Method* *None*. La règle des échantillons.

**Ils font · guidé A (8 min)**
1. Créer `LS_Fixe_Heros`, d'une image, avec `CAM_Heros`.
2. L'ajouter à la file et régler son travail : 4K, nom, *PNG*, 8 échantillons spatiaux, *None*.

**Vous montrez · démo B (4 min) : l'image de détail, la séquence et la file**
1. Dans le Content Browser, dupliquer `LS_Fixe_Heros` : `LS_Fixe_Detail`. L'ouvrir ; sur la piste *Camera Cuts*, supprimer la section et ajouter `CAM_Detail`. Dans la file, *Add*, `LS_Fixe_Detail` : *Custom*, 2160 × 2160 ; *JPG* ; `conceptcar_detail_<initiales>_v001` ; 8 échantillons spatiaux, *None*.
2. Un troisième travail, `LS_Plateau_Presentation`. *1080p (FHD)*, *File Name Format* `conceptcar_presentation_<initiales>_v001.{frame_number}`, *PNG* et *MP4*. *Temporal Sample Count* 4, *Spatial Sample Count* 1, *Anti Aliasing Method* laissé par défaut. Le flou de mouvement. L'encart des versions longues.
3. La section `CAM_Tournette` de la piste *Camera Cuts* de `LS_Plateau_Presentation` étirée de quelques images avant 0.
4. *Save Queue As* : `MRQ_TRL01_Livrables`. *Render (Local)* : la fenêtre de progression, le temps restant.

**Ils font · guidé B (9 min)**
1. Créer `LS_Fixe_Detail` par duplication, changer sa caméra, ajouter et régler son travail.
2. Ajouter et régler le travail de la séquence.
3. Étirer la première section des *Camera Cuts* de la séquence avant l'image 0.
4. *Save Queue As* : `MRQ_TRL01_Livrables`. Vérifier la qualité de `PPV_Global` (une ligne de contrôle). *Save All*, puis *Render (Local)* : les trois travaux partent l'un après l'autre.

**Contrôle (2 min) :** juste avant le lancement, `PPV_Global` de `L_Plateau` a retrouvé ses valeurs de qualité (*Final Gather Quality* et *Lumen Reflections* > *Quality*, valeurs de la recette, à recaler : 2 dans le texte), baissées pour travailler au chapitre 4. Sinon, les livrables partiraient en basse qualité sans que l'apprenant s'en aperçoive. Puis la fenêtre de progression est ouverte sur chaque poste. Le rendu tourne pendant la pause.

**Après la pause · contrôle (3 min) :** ouvrir `Saved/MovieRenders/`. Le PNG 4K : zoomer sur une jante ou sur le bord d'une aile, et comparer avec la capture de la section 1. Le JPG de détail : carré, sans bandes. La vidéo MP4 : la lire.

**Vous montrez · démo C (5 min) : le *Path Tracer*, la méthode du formateur**
1. « Le formateur calcule ses images fixes au *Path Tracer*. » Le mode d'affichage *Path Tracing* du chapitre 1, en une phrase.
2. Dans la file, dupliquer le travail de `LS_Fixe_Heros`. *1080p (FHD)* ; décocher *Deferred Renderer*, cocher *Path Traced Renderer* ; *Spatial Sample Count* 64 ; cocher *Denoiser*, *Spatial* ; nom `conceptcar_heros_pt_<initiales>_v001`. Décocher les autres travaux, *Render (Local)* : le temps de calcul s'affiche.
3. Pendant le calcul, ou avec l'image du corrigé : l'image Lumen et l'image au *Path Tracer* côte à côte. La lumière indirecte sous la voiture, les reflets de la carrosserie et des vitres (opaques sur la ConceptCar, décision du chapitre 3). Le prix : le temps de calcul. Les 1 024 échantillons du `PPV_Global` ne comptent pas : ceux du travail les remplacent. La version 4K, à 512 échantillons ou plus, se calcule hors séance.

**Seuls (2 min) :** ceux qui avancent lancent le palier ★ *Path Tracer* ; les autres finissent de vérifier leurs fichiers.

**Points de contrôle**
- À 2:05, les trois travaux sont lancés sur chaque poste, et `MRQ_TRL01_Livrables` est dans `/Game/TRL01/Cinematics/`.
- À 2:23, chacun a dans `Saved/MovieRenders/` : `conceptcar_heros_<initiales>_v001.png` (3840 × 2160), `conceptcar_detail_<initiales>_v001.jpg` (2160 × 2160), la suite de 180 PNG et la vidéo MP4 de la séquence.

**Points d'observation**
- L'image héros sort recadrée ou avec des bandes noires : la résolution n'a pas le rapport de la caméra.
- La file rend deux images pour `LS_Fixe_Heros` : la plage va jusqu'à 2. Tête de lecture sur 1, puis `]`.
- La première image de la séquence est noire ou montre la vue de l'éditeur : la section des *Camera Cuts* commence pile à 0 alors que les échantillons temporels lisent un peu avant. L'étirer avant 0. À vérifier à l'écran.
- La file signale un avertissement d'anticrénelage : le total des échantillons dépasse 8 avec *TSR*, ou il est inférieur à 8 avec *None*. Appliquer la règle des échantillons.
- `LS_Fixe_Detail` montre encore le cadre héros : la caméra du plan n'a pas été changée.
- La file recalcule tout à chaque lancement : les travaux déjà faits n'ont pas été décochés.
- L'image au *Path Tracer* est bruitée : le *Denoiser* n'est pas coché, ou les échantillons sont trop peu nombreux. Elle est noire : le *Path Tracer* n'est pas disponible sur ce poste (carte sans ray tracing matériel). À vérifier à l'écran.
- Le rendu de la séquence dépasse le temps prévu : passer en repli (voir « En cas de retard »).
- Un apprenant a fermé la fenêtre de progression : le rendu s'arrête. Le relancer.

**Quiz prévus (4)**
1. « Comme le formateur, vous calculez chaque image fixe par une Level Sequence. Combien d'images contient-elle ? » Réponse : une seule, avec une caméra sur la piste *Camera Cuts*.
2. « Pour une image fixe, comment réglez-vous l'échantillonnage ? » Réponse : en spatial (*Spatial Sample Count* 8), *Anti Aliasing Method* sur *None*.
3. « Quel réglage donne un flou de mouvement naturel pendant la tournette ? » Réponse : *Temporal Sample Count*.
4. « Votre caméra est en 1:1. Quelle résolution de sortie choisissez-vous ? » Réponse : un carré, par exemple 2160 × 2160.

**Défis et exercices complémentaires**
- ★ `LS_Fixe_Profil`, avec `CAM_Profil`, en 3840 × 2160 : un livrable en plus.
- ★ `LS_Fixe_Situation`, avec `CAM_Situation`, dans `L_Exterieur` (le travail se crée niveau ouvert).
- ★ **La méthode du formateur : le *Path Tracer*,** en séance (décision 12). Le travail de la démonstration C : `LS_Fixe_Heros`, 1920 × 1080, *Path Traced Renderer*, 64 échantillons, *Denoiser* *Spatial* : `conceptcar_heros_pt_<initiales>_v001.png`. Comparer avec l'image Lumen.
- Hors séance : l'image héros au *Path Tracer* en 4K, 512 échantillons ou plus ; la version HD de la vidéo (4K, 8 échantillons temporels, *None*), ou une version longue.

### Section 5 · Passes de rendu et livraison (`ch6_sec5_title`) · 2:30 (25 min)

**Prérequis déjà vus :** le travail de l'image héros en mode *Basic* (section 4) ; *Render (Local)* et la file enregistrée (section 4) ; le Content Browser et le dossier `Cinematics/` (chapitre 1).
**Nouveau :** une passe de rendu ; l'EXR multicouche ; *Save As Movie Render Graph Config...* ; le graphe et ses nœuds ; *Additional Post Process Materials* du nœud *Deferred Renderer* ; le nœud *Object IDs* (Cryptomatte) ; le préfixe `MRG_`, convention de la formation.

**Notions**
- **Une passe.** Une image de plus, calculée en même temps que l'image principale, qui porte une information : la distance à la caméra (profondeur), l'identité de chaque objet (Cryptomatte). Elle sert à la retouche et au compositing : détourer la voiture, changer le fond, ajouter un brouillard selon la profondeur.
- **L'EXR multicouche.** Un seul fichier par image, en 16 bits flottants, qui range l'image principale et ses passes dans des couches. DJV ou Blender lisent toutes les couches ; un logiciel de retouche, comme Affinity, GIMP ou Photoshop, n'en lit pas toujours plus d'une.
- **Pourquoi un graphe.** Le mode *Basic* ne fait pas de passes. *Save As Movie Render Graph Config...* convertit le travail en graphe, rangé en asset : on l'ouvre et on y ajoute des nœuds.
- **Les préfixes.** `MRG_` pour une configuration Movie Render Graph, `MRQ_` pour une file de rendu enregistrée (vu à la section 4) : des conventions de la formation.
- **Les trois réglages du graphe :**
  - le nœud de sortie *.exr Sequence (Multilayer)*, déjà présent si l'on a coché *EXR* avant la conversion ;
  - le nœud *Deferred Renderer*, rubrique *Post Process Materials* : cocher *Additional Post Process Materials*, puis *Enabled* sur la profondeur (`MovieRenderQueue_WorldDepth`) ;
  - un nœud *Object IDs*, apporté par le plugin *Movie Render Queue Additional Render Passes*, en bêta. Le projet de base l'active (décision 4) ; on le vérifie dans *Edit > Plugins*, et s'il manque, on l'active avec la recette du chapitre 1, puis on redémarre. Un plugin ne voyage pas dans un paquet de secours : les réglages du projet sont hors du dossier `TRL01/`.
- **Ce que montrent les identifiants :** la ConceptCar n'a qu'un maillage et un acteur. Le Cryptomatte isole la voiture du mur et du sol, pas ses pièces entre elles : c'est assez pour détourer. Le plafond de cette passe se voit sur la Yaris, qui a un acteur par groupe de pièces (une phrase).
- **La livraison.** Une convention de nom, une vérification, un dossier partagé.

**Vous montrez · démo (6 min)**
1. Dupliquer le travail de `LS_Fixe_Heros`. *1080p (FHD)*, *EXR* au lieu de *PNG*, nom `conceptcar_passes_<initiales>_v001`.
2. *Save As Movie Render Graph Config...* : `MRG_TRL01_Passes`, dans `/Game/TRL01/Cinematics/`. Le travail passe en mode *Movie Render Graph*.
3. Ouvrir le graphe. *Deferred Renderer* : cocher *Additional Post Process Materials* pour le modifier, puis *Enabled* sur la profondeur. Ajouter *Object IDs*.
4. Décocher les autres travaux, *Render (Local)* : une seule image, quelques secondes. *Save Queue*.

**Ils font · guidé (9 min)**
1. Dupliquer et régler le travail.
2. Le convertir en graphe, l'ouvrir, cocher la profondeur, ajouter *Object IDs*, enregistrer.
3. Rendre, puis enregistrer la file.

**Vous montrez · lecture (3 min) :** sur le poste de démonstration, l'EXR du corrigé dans DJV ou Blender. Les couches : l'image, la profondeur, les identifiants. Un clic sur la carrosserie, dans la couche Cryptomatte, isole la voiture.

**Livraison (7 min) :** voir « La livraison » ci-dessous.

**Points de contrôle**
- `MRG_TRL01_Passes` est dans `/Game/TRL01/Cinematics/`, et la file `MRQ_TRL01_Livrables` compte quatre travaux.
- Un fichier `conceptcar_passes_<initiales>_v001` en EXR est dans `Saved/MovieRenders/`, nettement plus lourd qu'un PNG.
- À 2:55, les livrables de chacun sont dans `Galerie_TRL01`.

**Points d'observation**
- Le nœud *Object IDs* n'apparaît pas : le plugin *Movie Render Queue Additional Render Passes* n'est pas actif. On le vérifie dans *Edit > Plugins* ; s'il manque, on l'active avec la recette du chapitre 1, puis on redémarre.
- La profondeur sort toute blanche dans la visionneuse : c'est normal, elle est en centimètres, bien au-delà de 1. Réglez l'exposition de la visionneuse.
- Le rendu sort en PNG malgré le graphe : le nœud de sortie *PNG* est resté dans le graphe. Remplacer par *.exr Sequence (Multilayer)*.
- Le graphe a été modifié sans être enregistré : le rendu reprend l'ancien graphe. *Save*.

**Quiz prévus (2, plus 1 récapitulatif)**
1. « Le mode *Basic* de la Movie Render Queue peut-il produire des passes de rendu ? » Réponse : non ; on convertit le travail en graphe (*Save As Movie Render Graph Config...*).
2. « Quel format range l'image et ses passes dans un seul fichier ? » Réponse : l'EXR multicouche. Distracteurs : PNG, JPG, MP4.
3. Récapitulatif, plusieurs bonnes réponses : « Avant de livrer, que vérifiez-vous ? » Le nom de chaque fichier, la résolution et le rapport de chaque image, la lecture de la vidéo, la présence des passes dans l'EXR. Distracteur : « le multiplicateur de *High Resolution Screenshot* à 10 ».

**Défis et exercices complémentaires**
- ★★ Isoler la voiture par le Cryptomatte dans le compositeur de Blender, et la poser sur un autre fond.
- ★★ Les normales (`MovieRenderQueue_WorldNormal`) et l'occlusion ambiante (`MovieRenderQueue_AmbientOcclusion`) en passes de plus.

## La livraison

### La situation
« Revue de projet demain matin. Vous présentez la voiture au client : une image héros, une vidéo de présentation, un détail, et un fichier pour la retouche. »

Le cadre se transpose hors de l'automobile : la présentation d'un siège de train, d'un module de cabine d'avion ou d'un petit appareil électroménager se prépare de la même façon.

### Les livrables (validé, décision 12)

| Livrable | Source | Format | Nom du fichier |
|---|---|---|---|
| L'image héros | `LS_Fixe_Heros`, file `MRQ_TRL01_Livrables` | 3840 × 2160 (16:9), PNG 8 bits | `conceptcar_heros_<initiales>_v001.png` |
| La vidéo de présentation | `LS_Plateau_Presentation`, même file | 1920 × 1080, 30 i/s, 6 s, MP4 H.264 | `conceptcar_presentation_<initiales>_v001.mp4` |
| L'image de détail | `LS_Fixe_Detail`, même file | 2160 × 2160 (1:1), JPG | `conceptcar_detail_<initiales>_v001.jpg` |
| L'image pour la retouche | Graphe `MRG_TRL01_Passes`, même file | 1920 × 1080, EXR multicouche : image, profondeur, identifiants | `conceptcar_passes_<initiales>_v001.exr` |

S'y ajoutent, sans les copier dans la galerie : la suite de PNG de la séquence, les trois captures de validation de la section 1, la file `MRQ_TRL01_Livrables` et le projet enregistré.

**Convention de nommage :** `<objet>_<vue>_<initiales>_v<version>.<extension>`, en minuscules, sans accent ni espace ; les initiales en majuscules. Exemple : `conceptcar_heros_MJ_v001.png`. Les noms se règlent dans *File Name Format* ; si l'éditeur ajoute un numéro d'image à une image fixe, on le retire en renommant le fichier.

### La livraison, pas à pas (7 min)
1. Ouvrir `Saved/MovieRenders/`.
2. Vérifier chaque fichier : nom, taille de l'image, lecture de la vidéo.
3. Retirer, si besoin, le numéro d'image ajouté au nom d'une image fixe.
4. Copier les quatre livrables dans `Galerie_TRL01`, sur le partage réseau, ou sur la clé USB qui circule.

**Pour un apprenant seul :** il dépose ses fichiers dans le dossier de la galerie sur le poste du formateur, ou directement sur la clé.

### Les paliers : les livrables en plus (validé)
- **★** Le profil : `LS_Fixe_Profil`, 3840 × 2160, JPG : `conceptcar_profil_<initiales>_v001.jpg`.
- **★** La situation : `LS_Fixe_Situation`, dans `L_Exterieur`, 3840 × 2160, JPG : `conceptcar_situation_<initiales>_v001.jpg`.
- **★** Les caméras en plus du chapitre 5 (`CAM_Dessus`, zénithale, en 1:1, `CAM_Arriere`, `CAM_Heros_Cinema`, en 2,39:1, et `CAM_Heros_Suivi` dans `L_Plateau` ; `CAM_Situation_Soleil` dans `L_Exterieur`), par le même schéma : une séquence d'une image, un travail. La résolution suit le capteur : 2160 × 2160 pour `CAM_Dessus`, 3840 × 1608 pour `CAM_Heros_Cinema`.
- **★** L'image héros au *Path Tracer* (section 4) : `conceptcar_heros_pt_<initiales>_v001.png`, en 1920 × 1080, à montrer à côté de l'image Lumen.
- **★★** L'image héros dans le cyclo (décision 26), qui remplace le palier du studio d'observation. La place de `CAM_Heros` verrait le bord du cyclo, qui ne descend qu'à environ 7 m de la voiture du côté ouvert (arbitrage de la session principale) : la caméra du palier se pose sur le signet 1 du studio, la vue héros du chapitre 4 (trois quarts avant gauche, environ 8 m, 120 cm du sol). Geste : coller une copie de `CAM_Heros` dans `L_Studio` (capteur et focale gardés), la renommer `CAM_Studio`, `1`, puis clic droit > *Move Object to Camera* ; vérifier le cadre en pilotage. Puis `LS_Fixe_Studio`, un travail, 3840 × 2160, PNG : `conceptcar_heros_studio_<initiales>_v001.png`. Son exposition passe à celle du studio : `CAM_Heros` est réglée pour le plein jour du plateau (EV100 vers 14), le cyclo est éclairé pour l'appareil d'usine, EV100 vers 9,9 (chapitre 4). On garde l'ouverture et l'on règle la vitesse et l'ISO : à f/8, 1/60 s et ISO 400 (gestes du chapitre 5). L'étalonnage du chapitre 5 reste dans le volume de `L_Plateau` : le cyclo garde son propre `PPV_Global`, neutre. Cadre **à recaler** sur le signet du chapitre 4.
- **★★** La vidéo de la Yaris : `LS_Yaris_Presentation` (mise en situation de la section 3), un travail ajouté niveau `L_Yaris` ouvert, avec les réglages de séance : `yaris_presentation_<initiales>_v001.mp4`. Le calcul est plus long que celui de la ConceptCar : à lancer pendant la marge ou hors séance.

## La galerie et le bilan

### 2:55 · Marge (5 min)
Relancer un rendu échoué, finir un palier, ou copier ses livrables. Si tout est prêt, la galerie commence plus tôt.

### 3:00 · Galerie des visuels (15 min)

**Nouveau :** rien.
- **Diaporama (3 min)** des images héros 4K, sans commentaire.
- **Les vidéos (4 min)** à la suite : 6 secondes chacune, puis celles de la Yaris s'il y en a.
- **Restitution (6 min).** Trois ou quatre volontaires commentent un choix : le cadrage du travelling, la vitesse de la tournette, un réglage de rendu. Le groupe pose une question au plus.
- **Coup de cœur (2 min).** Chacun désigne le visuel d'un autre.

**Pour un apprenant seul (ou deux) :** l'apprenant projette ses visuels à côté de ceux du corrigé et commente ses choix ; le formateur pose les questions que le groupe aurait posées. Le coup de cœur devient « le visuel dont vous êtes le plus content, et pourquoi ».

Les retours portent sur quatre points, sans grille :
- les livrables sont conformes : formats, rapports et noms ;
- le mouvement se lit : tournette régulière, travelling lent ;
- l'image est propre : pas de crénelage, pas de bandes noires, pas d'icône de l'éditeur ;
- les passes sont présentes dans l'EXR.

**Les versions longues.** Ceux qui calculent une version longue ou HD en intersession, ou après la formation, la déposent par le lien de dépôt Google Drive que le formateur communique (réponse du formateur). Le texte ne donne pas le lien : il change d'une session à l'autre.

### 3:15 · Bilan de la formation (15 min)

**Nouveau :** rien. Le bilan est un échange oral et le quiz de l'application. Il n'y a pas de grille d'autoévaluation : la satisfaction est recueillie par VIV Formation, hors du support.

- **Les cinq journées (6 min).** La planche `TRL01_ch6_recapitulatif.png` montre une vignette par journée. Pour chacune, le groupe nomme un geste clé :
  1. jour 1 : le projet de base ouvert, équipé pour recevoir des données, rangé, avec le cyclo migré et la ConceptCar sur le plateau ;
  2. jour 2 : les gestes d'import (FBX, USD, CAO du NIST), Nanite, puis la Yaris importée avec sa hiérarchie ;
  3. jour 3 : la ConceptCar habillée de ses propres matériaux, triplanaire et peinture multicouche ; la bibliothèque sur la Yaris ;
  4. jour 4 : trois éclairages, le plateau, le cyclo et le parc ;
  5. jour 5 : les quatre caméras du matin, puis un visuel de la galerie.
  Ce parcours se relie aux sept objectifs du programme, de l'interface aux rendus haute définition.
- **Pour continuer (4 min) :**
  - l'application support : les chapitres, les quiz, les défis et exercices complémentaires, et ses mises à jour ;
  - le projet de base, à réutiliser comme plateau de rendu pour vos propres modèles ;
  - les paquets de secours et les corrigés de chaque chapitre, à rouvrir pour revoir un geste ;
  - la documentation d'Epic, en anglais, avec les mêmes libellés que l'interface ;
  - Fab, pour les assets et les surfaces Megascans ; Poly Haven, pour des HDRI et des textures sous licence CC0 ;
  - Affinity ou GIMP pour retoucher une image, DJV ou Blender pour lire un EXR.
- **Questions et tour de table (5 min).** Les questions du groupe, puis chacun dit en une phrase ce qu'il appliquera dès la semaine prochaine. Les apprenants qui n'ont pas fini les quiz de l'application les terminent à ce moment ou après la formation.

**Pour un apprenant seul :** le tour de table devient un échange avec le formateur ; la planche se commente à deux.

## Les deux fils, du début à la fin du chapitre

| Moment | Le fil principal | La mise en situation |
|---|---|---|
| Début du chapitre (fin du chapitre 5) | `L_Plateau` tel que réglé au chapitre 4, la ConceptCar habillée (chapitre 3), `CAM_Heros`, `CAM_Detail` et `CAM_Profil` dans `L_Plateau`, `CAM_Situation` dans `L_Exterieur`, avec l'étalonnage. `L_Studio` et `L_Exterieur` existent. Aucune Level Sequence | `L_Yaris` : la Yaris habillée, ses émissifs, sa hiérarchie (`TRL01_Yaris`, les quatre `Roue_*`), et les caméras du plateau copiées par le chapitre 5 |
| Fin du chapitre | Dans `/Game/TRL01/Cinematics/` : `LS_Plateau_Presentation`, `LS_Fixe_Heros`, `LS_Fixe_Detail`, `MRG_TRL01_Passes` et la file `MRQ_TRL01_Livrables`. `CAM_Tournette` et `CAM_Travelling` dans `L_Plateau`. Les rendus dans `Saved/MovieRenders/`, les livrables dans `Galerie_TRL01` | `LS_Yaris_Presentation`, filmée par une copie de `CAM_Tournette`, les roues qui tournent pendant la tournette |

## Les fichiers d'exercice

### Le tableau récapitulatif

| Exercice | Moment du minutage | Fichier de travail | Où se trouve le corrigé |
|---|---|---|---|
| Point de départ du fil principal, si le chapitre 5 n'est pas exploitable | Avant 0:00, au déjeuner | `TRL01_ch6_secours.zip` | C'est l'état de fin du chapitre 5, fil principal |
| Point de départ de la mise en situation | Avant 0:00, au déjeuner | `TRL01_ch6_secours_yaris.7z`, après le précédent s'il a servi | C'est l'état de fin du chapitre 5, mise en situation |
| Section 1 · Les captures de validation | 0:05 à 0:15 | `L_Plateau` du projet | Images séparées dans `TRL01_ch6_images_corrige.zip` : trois PNG. Raison : ce sont des captures, pas des assets |
| Section 2 · La séquence et les *Camera Cuts* | 0:15 à 0:40 | `L_Plateau` | `L_Plateau_Presentation_Corrige` et `LS_Plateau_Presentation_Corrige`, dans `TRL01_ch6_corrige.zip` |
| Section 3 · L'animation de la ConceptCar | 0:40 à 1:15 | `L_Plateau`, `LS_Plateau_Presentation` | Même corrigé ; les valeurs des clés sont dans la fiche ci-dessous |
| Section 3 · Mise en situation, les roues de la Yaris | 1:15 à 1:35 | `L_Yaris`, `LS_Yaris_Presentation` | `L_Yaris_Presentation_Corrige`, `LS_Yaris_Presentation_Corrige` et le défi `LS_Yaris_Roulage_Corrige`, dans `TRL01_ch6_corrige_yaris.7z` |
| Section 4 · Les images fixes et la file | 1:35 à 2:05, puis 2:20 à 2:30 | `LS_Fixe_Heros`, `LS_Fixe_Detail`, `MRQ_TRL01_Livrables` | `LS_Fixe_Heros_Corrige`, `LS_Fixe_Detail_Corrige`, `LS_Fixe_Profil_Corrige` et la file `MRQ_TRL01_Livrables_Corrige`, dans `TRL01_ch6_corrige.zip`. Images séparées dans `TRL01_ch6_images_corrige.zip` : PNG 4K, MP4, JPG de détail |
| Section 5 · Les passes et la livraison | 2:30 à 2:55 | `MRG_TRL01_Passes` | `MRG_TRL01_Passes_Corrige` dans `TRL01_ch6_corrige.zip` ; l'EXR multicouche dans `TRL01_ch6_images_corrige.zip` |
| Bilan | 3:15 à 3:30 | — | `TRL01_ch6_recapitulatif.png` (poste du formateur, et figure de l'application) |

Le chapitre 6 est le dernier : ses paquets de fin ne servent de secours à aucun chapitre. Ce sont ses corrigés, `TRL01_ch6_corrige.zip` et `TRL01_ch6_corrige_yaris.7z` (découpage, « Les fichiers d'exercice »).

### Règles communes
- **Version :** UE 5.8.4, projet de base `TRL01_Imagerie` (décision 3).
- **Forme :** des dossiers `TRL01/` d'UE 5.8, à copier dans `Content/`, éditeur fermé. **Deux séries, une par fil** (décision 6) : le fil principal en `.zip` public, la mise en situation en `.7z` protégé, à copier **après** le `.zip` du même chapitre, dont il utilise les matériaux.
- **Sur le poste :** les archives se téléchargent dans `C:\TRL01\Exercices\ch6\`, hors OneDrive ; le projet est dans `C:\TRL01\Projets\`.
- **Hébergement (découpage, « L'hébergement ») :**
  - **public,** dans la release GitHub `exercices` (lien type `https://github.com/M-Juguet/VIVFormation_Support_UnrealEngineImagery/releases/download/exercices/<fichier>`) : `TRL01_ch6_secours.zip`, `TRL01_ch6_corrige.zip`, `TRL01_ch6_images_corrige.zip` et la planche du bilan. Ils ne contiennent ni la Yaris, ni la ConceptCar, ni aucun contenu Fab ;
  - **protégé,** dans le dossier `01_Archives_protegees/` du Google Drive de la formation, lien provisoire `https://drive.google.com/drive/folders/TRL01_YARIS_A_DEFINIR` : `TRL01_ch6_secours_yaris.7z` et `TRL01_ch6_corrige_yaris.7z`. Archives 7z chiffrées en AES-256, noms de fichiers compris ; un seul mot de passe pour la semaine, donné en séance, jamais écrit ; extraction avec 7-Zip, clic droit > *7-Zip* > *Extraire les fichiers...* (sous Windows 11, dans *Afficher d'autres options*). La description de chaque ressource le dit : « Archive protégée : le formateur vous donne le mot de passe en séance. » ;
  - **les images calculées restent publiques** (découpage), celles de la ConceptCar comme celles de la Yaris : ce sont des rendus, pas les données.
- **Noms uniques :** les assets et acteurs des corrigés portent le suffixe `_Corrige`. Les apprenants peuvent ainsi copier un corrigé sans écraser leur travail.
- **Aucun contenu Epic ni Fab dans les archives :** la ConceptCar et le cyclo, s'ils manquent, se copient ou se migrent de nouveau depuis `TRL01_PhotoStudio`.
- **Production :** par scripts rejouables (Python dans l'éditeur, ou MCP Unreal Engine si le formateur le valide). Aucun fichier n'est produit dans cette phase.

### `TRL01_ch6_secours.zip` · le paquet de secours du fil principal (public)

- **Contenu :** le dossier `TRL01/` à l'état de fin du chapitre 5, sans `TRL01/Yaris/` ni les niveaux `L_Yaris…` : `L_Plateau` avec ses caméras réglées, `L_Studio`, `L_Exterieur` (avec son décor de repli CC0), les matériaux, le volume d'étalonnage, et les niveaux corrigés du chapitre 5. Aucune Level Sequence.
- **Production :** c'est le paquet de fin du chapitre 5, fil principal, construit avec son corrigé (« un paquet porte le nom du chapitre qu'il dépanne »).
- **Exigences du chapitre 6 sur ce paquet :** `CAM_Heros`, `CAM_Detail` et `CAM_Profil` dans `L_Plateau`, `CAM_Situation` dans `L_Exterieur` ; le rayon libre de 3 m autour de la ConceptCar ; l'acteur `ConceptCar` au nom attendu, à sa place d'origine : à l'origine, sans rotation, l'avant vers +X.
- **Taille :** à mesurer (taille à venir).

### `TRL01_ch6_secours_yaris.7z` · le paquet de secours de la mise en situation (protégé)

- **Contenu :** `TRL01/Yaris/` et les niveaux `L_Yaris…` à la fin du chapitre 5 : la Yaris habillée, ses émissifs, sa hiérarchie (décision 14), et `CAM_Heros`, `CAM_Detail` et `CAM_Profil` copiées dans `L_Yaris`.
- **Exigences du chapitre 6 :** `TRL01_Yaris` à l'origine, sans rotation, l'avant vers +X, au sol, au centre de l'empattement ; les quatre `Roue_*` au centre des moyeux, sans rotation propre, essieu selon *Y* ; côté droit, enfants tournés de 180° autour de *Z*, jamais d'échelle négative.
- **Taille :** à mesurer (taille à venir).

### `TRL01_ch6_corrige.zip` · le corrigé du fil principal (public)

- **Contenu :** le dossier `TRL01/` complet à l'état de fin du chapitre 6, fil principal, plus :
  - `Maps/L_Plateau_Presentation_Corrige` : une copie de `L_Plateau` avec `CAM_Tournette_Corrige`, `CAM_Travelling_Corrige` et les acteurs des séquences corrigées ;
  - `Cinematics/LS_Plateau_Presentation_Corrige` : 30 i/s, de 0 à 180 ;
  - `Cinematics/LS_Fixe_Heros_Corrige`, `LS_Fixe_Detail_Corrige`, `LS_Fixe_Profil_Corrige` : une image chacune ;
  - `Cinematics/MRG_TRL01_Passes_Corrige` ;
  - `Cinematics/MRQ_TRL01_Livrables_Corrige` : la file enregistrée, avec ses travaux (image héros, séquence de séance, image de détail, passes, profil, repli rapide, version HD hors séance).
- **La référence :** la file et les séquences d'une image du formateur, `RenderQueue` et `Stillshot_Cam01` à `03`, restent dans son projet d'origine ; le corrigé en reprend le schéma (recette du projet de base).
- **Valeurs de `LS_Plateau_Presentation_Corrige` :**

| Piste | Clés | Interpolation |
|---|---|---|
| *Camera Cuts* | `CAM_Tournette_Corrige` de −5 à 90, `CAM_Travelling_Corrige` de 90 à 180 | — |
| `ConceptCar`, *Rotation* *Z* | 0° à l'image 0, 180° à l'image 180 | *Linear* |
| `CAM_Tournette_Corrige` (fixe, sans piste *Transform*) | (813 ; −813 ; 110) cm, *Rotation* (0 ; −2 ; 135)°, 50 mm, *Manual Focus Distance* 1 150 cm ; capteur et exposition de `CAM_Heros` (compensation à 0, f/8, 1/250 s, ISO 100). **À recaler** sur le mur relevé | — |
| `CAM_Travelling_Corrige`, *Transform* | Image 90 : (−75 ; −650 ; 80) cm, *Rotation* *Z* 83° ; image 180 : (75 ; −650 ; 80) cm, *Rotation* *Z* 97°. 35 mm, *Manual Focus Distance* 650 cm. **À recaler** | *Auto* |

- **Valeurs de la file `MRQ_TRL01_Livrables_Corrige` :**

| Travail | Mode | Résolution | Plage | Échantillons | Sortie | Nom |
|---|---|---|---|---|---|---|
| Image héros | *Basic* | 3840 × 2160 | 0 à 1 (`LS_Fixe_Heros_Corrige`) | *Spatial* 8, *Temporal* 1, *None* | PNG | `conceptcar_heros_Corrige_v001` |
| Séquence de séance | *Basic* | 1920 × 1080 | 0 à 180 | *Spatial* 1, *Temporal* 4, *TSR* | PNG et MP4 | `conceptcar_presentation_Corrige_v001.{frame_number}` |
| Image de détail | *Basic* | 2160 × 2160 | 0 à 1 (`LS_Fixe_Detail_Corrige`) | *Spatial* 8, *None* | JPG | `conceptcar_detail_Corrige_v001` |
| Passes | *Movie Render Graph* (`MRG_TRL01_Passes_Corrige`) | 1920 × 1080 | 0 à 1 (`LS_Fixe_Heros_Corrige`) | *Spatial* 8, *None* | EXR multicouche, profondeur, *Object IDs* | `conceptcar_passes_Corrige_v001` |
| Profil (palier) | *Basic* | 3840 × 2160 | 0 à 1 (`LS_Fixe_Profil_Corrige`) | *Spatial* 8, *None* | JPG | `conceptcar_profil_Corrige_v001` |
| *Path Tracer* (démonstration et palier) | *Basic*, *Path Traced Renderer* | 1920 × 1080 | 0 à 1 (`LS_Fixe_Heros_Corrige`) | *Spatial* 64, *Denoiser* *Spatial* | PNG | `conceptcar_heros_pt_Corrige_v001` |
| *Path Tracer* 4K, hors séance | *Basic*, *Path Traced Renderer* | 3840 × 2160 | 0 à 1 (`LS_Fixe_Heros_Corrige`) | *Spatial* 512, *Denoiser* *Spatial* | PNG | `conceptcar_heros_pt_HD_Corrige_v001` |
| Repli rapide | *Basic* | 1280 × 720 | 0 à 180 | *Spatial* 1, *Temporal* 2, *TSR* | MP4 | `conceptcar_presentation_brouillon_v001` |
| Version HD, hors séance | *Basic* | 3840 × 2160 | 0 à 180 | *Spatial* 1, *Temporal* 8, *None* | PNG et MP4 | `conceptcar_presentation_HD_Corrige_v001.{frame_number}` |

- **Taille :** à mesurer (taille à venir).

### `TRL01_ch6_corrige_yaris.7z` · le corrigé de la mise en situation (protégé)

- **Contenu :** à copier **après** `TRL01_ch6_corrige.zip` :
  - `Maps/L_Yaris_Presentation_Corrige` : une copie de `L_Yaris` avec les acteurs des séquences corrigées ;
  - `Cinematics/LS_Yaris_Presentation_Corrige` : 30 i/s, de 0 à 180, `CAM_Tournette_Yaris_Corrige` (copie de `CAM_Tournette`) en un plan ; `TRL01_Yaris`, *Rotation* *Z* de 0 à 180°, *Linear* ; les quatre `Roue_*`, *Rotation* *Y* de 0 à −720°, *Linear* ;
  - `Cinematics/LS_Yaris_Roulage_Corrige` (défi ★) : 30 i/s, de 0 à 90 ; `TRL01_Yaris`, *Location* *X* de 0 à 300 cm, *Linear* ; les quatre roues de 0 à −553°, *Linear* ; une caméra fixe de profil, `CAM_Profil_Roulage_Corrige`, copie de `CAM_Profil` passée à 35 mm et avancée de 150 cm en *X* pour voir les 3 m.
- **Pourquoi des séquences à part :** les assets `LS_` qui animent la Yaris contiennent ses liaisons ; ils restent avec elle, dans l'archive protégée, avec leurs niveaux.
- **Taille :** à mesurer (taille à venir).

### `TRL01_ch6_images_corrige.zip` · les images du corrigé (public)

- **Contenu :** les trois captures de validation (PNG, multiplicateur 2) ; l'image héros 4K (PNG) ; la vidéo de présentation (MP4) ; l'image de détail 2160 × 2160 (JPG) ; l'image héros au *Path Tracer* (palier ★) ; l'EXR multicouche des passes ; l'image héros dans le cyclo (palier ★★) ; la vidéo de la Yaris (palier ★★), avec les temps de calcul de chaque travail.
- **Rôle :** cible montrée à l'ouverture, secours de la démonstration du *Path Tracer*, référence du formateur pour la galerie, source des figures 6.1, 6.4, 6.13, 6.20, 6.21, 6.24 et 6.28 de l'application.
- **Production :** rendu du corrigé avec la file `MRQ_TRL01_Livrables_Corrige` sur un poste RTX. Les temps de calcul, notés dans le LISEZ-MOI de l'archive, valident l'objectif de 10 minutes (décision 20).
- **Taille :** à mesurer (taille à venir). La suite de PNG n'est pas incluse.

### `TRL01_ch6_recapitulatif.png` · la planche du bilan

- **Contenu :** cinq vignettes en 16:9, une par journée, avec un titre court : le projet de base ouvert sur le plateau (jour 1), l'import et Nanite (jour 2), la ConceptCar habillée (jour 3), le plateau, le cyclo et le parc (jour 4), l'image héros et une image de la vidéo (jour 5).
- **Format :** PNG 1920 × 1080, charte VIV Formation.
- **Production :** à partir des corrigés de chaque chapitre.

### Les sources et les licences
- Aucune texture, HDRI ni asset nouveau : le chapitre ne réutilise que le contenu du projet de base et des chapitres 1 à 5.
- La ConceptCar et le cyclo sont du contenu d'Epic, jamais dans nos archives (décisions 25 et 26).
- La Yaris : données du constructeur, seulement dans les archives protégées.
- Les matériaux de passes (`MovieRenderQueue_WorldDepth` et les autres) sont livrés avec le plugin Movie Render Queue d'UE 5.8.
- DJV et Blender, pour la lecture des EXR, sont des logiciels libres, validés comme logiciels d'appoint.

### Les valeurs à recaler (« Le plateau remasterisé »)

Le texte donne pour ces valeurs une valeur plausible, sans réserve. Le plan les tient pour provisoires jusqu'à la recette du projet de base remasterisé, déroulée par la session principale, qui relève les valeurs définitives :
- **la place et le pivot de la ConceptCar :** à l'origine, sans rotation, l'avant vers +X, le flanc gauche vers −Y ; pivot au sol, centré en largeur, à environ 12 cm du milieu en longueur (lecture de la référence). Le texte anime l'acteur directement, de 0 à 180° ; `Tournette` n'est qu'une option ;
- **le sens de la tournette :** les aspects vus par `CAM_Tournette` avec une rotation *Z* croissante (profil gauche, puis arrière) ;
- **le rayon libre de 3 m** autour du pivot (coin de la voiture à environ 2,53 m, décision 10) ;
- **le mur :** un carré fermé à coins arrondis, face intérieure à environ 10 m sur les axes et 12 à 13 m sur les diagonales ; il décide de la marge de `CAM_Tournette`, à la place de `CAM_Heros` (11,5 m sur la diagonale), et de `CAM_Travelling` (3,5 m) ;
- **`CAM_Tournette` :** (813 ; −813 ; 110) cm, *Rotation* (0 ; −2 ; 135)°, 50 mm, mise au point à 1 150 cm ; la voiture entière pendant tout le demi-tour (61 % de la largeur) ; sa marge au coin arrondi du mur, comme celle de `CAM_Heros` ;
- **`CAM_Travelling` :** de (−75 ; −650 ; 80) à (75 ; −650 ; 80) cm, *Rotation* *Z* de 83 à 97°, 35 mm, mise au point à 650 cm ; la voiture entière au plan 2 (environ 76 % de la largeur au pire moment) ;
- **l'exposition du plateau :** physique, de plein jour, EV100 effectif vers 14 (compensation de `PPV_Global` vers −4, HDRI `ostrich_road_4k`) ; les caméras de la séquence l'héritent de `CAM_Heros` (*Exposure Compensation* à 0 dans leur propre *Post Process*, f/8, 1/250 s, ISO 100) ;
- **la qualité de `PPV_Global` avant le rendu :** *Final Gather Quality* et *Lumen Reflections* > *Quality* à leurs valeurs de la recette (2 dans le texte), après la baisse de travail du chapitre 4 ;
- **le cadre de `CAM_Studio`,** posée sur le signet 1 de `L_Studio` (chapitre 4), pour le palier du cyclo, et son exposition de studio (EV100 vers 9,9 : f/8, 1/60 s, ISO 400) ;
- **le cadre de la copie de `CAM_Profil`** pour le défi ★ du roulage de la Yaris (*Location* *X* croissante), selon la place que lui donne le chapitre 5.

Pour la mise en situation, les cotes de la Yaris sont mesurées (décision 14) : roues de 622 mm de diamètre, qui fixent −553° pour 3 m au palier ★ (−360 × 3 ÷ (π × 0,622)) ; centres de roues en X = ±1 278 mm, Y = ∓758 mm à l'avant et ∓754 mm à l'arrière, Z = 311 mm ; la gauche en Y négatif ; coin avant à environ 2,26 m de l'axe de la tournette.

## Les captures Unreal à prévoir

Chaque emplacement suit le modèle `assets/images/placeholder_<sujet>_unreal.jpg`. Toutes montrent le plateau et la ConceptCar, sauf les figures 6.14 et 6.15, propres à la mise en situation (la hiérarchie des roues de la Yaris).

### Section 1 · Valider les angles

| Figure | Emplacement | Ce qu'elle montre | Mise en page |
|---|---|---|---|
| 6.1 | `placeholder_conceptcar_visuels_cible_unreal.jpg` | Les livrables du corrigé : l'image héros de la ConceptCar sur le plateau, trois images de la vidéo, l'EXR et ses couches | Pleine largeur |
| 6.2 | `placeholder_menu_camera_high_resolution_screenshot_unreal.jpg` | Le menu de la caméra de la vue ouvert pendant le pilotage de `CAM_Heros` : *High Resolution Screenshot...* | Côte à côte |
| 6.3 | `placeholder_fenetre_high_resolution_screenshot_unreal.jpg` | La fenêtre : *Screenshot Size Multiplier* à 2, les cases, *Capture* et *Open Screenshot Folder* | Côte à côte |
| 6.4 | `placeholder_planche_validation_angles_unreal.jpg` | Les trois captures de validation côte à côte : héros, détail, profil de la ConceptCar rouge cerise, avec le décal de signature du chapitre 3 sur le flanc gauche | Pleine largeur |

### Section 2 · La Level Sequence et le Sequencer

| Figure | Emplacement | Ce qu'elle montre | Mise en page |
|---|---|---|---|
| 6.5 | `placeholder_cinematics_add_level_sequence_unreal.jpg` | Le menu *Cinematics* de la barre d'outils, *Add Level Sequence* en évidence | Côte à côte |
| 6.6 | `placeholder_sequencer_interface_unreal.jpg` | Le Sequencer annoté : barre d'outils, pistes, ligne de temps, tête de lecture, repères vert et rouge, cadence | Pleine largeur |
| 6.7 | `placeholder_sequencer_menu_track_unreal.jpg` | Le menu *+ Track* : *Actor To Sequencer*, *Camera Cut Track* | Côte à côte |
| 6.8 | `placeholder_sequencer_camera_cuts_unreal.jpg` | La piste *Camera Cuts* à deux sections, `CAM_Tournette` de 0 à 90 puis `CAM_Travelling` de 90 à 180, l'icône *Lock Viewport to Camera Cuts* | Pleine largeur |
| 6.9 | `placeholder_cam_tournette_cadre_unreal.jpg` | La vue pilotée de `CAM_Tournette` sur la grille des tiers : la ConceptCar au centre, de l'air de chaque côté, le sommet du mur près du tiers haut, le ciel au-dessus ; en médaillon, le panneau *Details* avec *Location*, *Rotation*, *Current Focal Length* et *Manual Focus Distance* | Côte à côte |

### Section 3 · Animer

| Figure | Emplacement | Ce qu'elle montre | Mise en page |
|---|---|---|---|
| 6.10 | `placeholder_sequencer_piste_transform_unreal.jpg` | La piste *Transform* de `ConceptCar` dépliée : *Location*, *Rotation*, *Scale*, les canaux et leurs valeurs, deux clés | Côte à côte |
| 6.11 | `placeholder_sequencer_interpolation_cles_unreal.jpg` | Le clic droit sur des clés : la liste des interpolations, *Linear* en évidence | Côte à côte |
| 6.12 | `placeholder_curve_editor_auto_linear_unreal.jpg` | Le *Curve Editor* : la même rotation de 0 à 180° en *Auto* (courbe en S) puis en *Linear* (droite) | Pleine largeur |
| 6.13 | `placeholder_sequence_presentation_plans_unreal.jpg` | Six images de la séquence de la ConceptCar sur le plateau : la tournette vue par `CAM_Tournette` aux images 0, 45 et 85 (trois quarts avant gauche, profil gauche, trois quarts arrière gauche), puis le travelling de `CAM_Travelling` aux images 95, 135 et 175 (arrière, trois quarts arrière droit, profil droit) | Pleine largeur |
| 6.14 | `placeholder_outliner_hierarchie_yaris_unreal.jpg` | Mise en situation : l'Outliner de `L_Yaris`, `TRL01_Yaris` dépliée, les quatre `Roue_*` et leurs enfants (pneu, jante, frein) | Côte à côte |
| 6.15 | `placeholder_yaris_pivot_roue_unreal.jpg` | Mise en situation : `Roue_AVG` sélectionnée, le gizmo de rotation au centre du moyeu, l'axe *Y* le long de l'essieu | Côte à côte |

### Section 4 · Les images fixes et la Movie Render Queue

| Figure | Emplacement | Ce qu'elle montre | Mise en page |
|---|---|---|---|
| 6.16 | `placeholder_sequence_image_fixe_unreal.jpg` | `LS_Fixe_Heros` dans le Sequencer : une plage de lecture de 0 à 1, `CAM_Heros` seule sur la piste *Camera Cuts* | Côte à côte |
| 6.17 | `placeholder_menu_window_movie_render_queue_unreal.jpg` | *Window > Cinematics > Movie Render Queue* | Côte à côte |
| 6.18 | `placeholder_mrq_fenetre_modes_unreal.jpg` | La fenêtre de la file : les travaux `LS_Fixe_Heros` et `LS_Plateau_Presentation`, le menu des modes *Basic*, *Movie Render Graph*, *Legacy Preset* | Pleine largeur |
| 6.19 | `placeholder_mrq_basic_reglages_unreal.jpg` | Les réglages du mode *Basic* du travail de l'image héros : *Output* et *Rendering* | Pleine largeur |
| 6.20 | `placeholder_mrq_comparatif_echantillons_unreal.jpg` | La jante avant gauche et le bord de l'aile de la ConceptCar en gros plan : capture de validation, puis rendu à 8 échantillons spatiaux | Pleine largeur |
| 6.21 | `placeholder_mrq_flou_temporel_unreal.jpg` | Une jante de la ConceptCar pendant la tournette : 1 échantillon temporel, puis 4 | Pleine largeur |
| 6.22 | `placeholder_mrq_rendu_en_cours_unreal.jpg` | La fenêtre de progression de *Render (Local)* | Côte à côte |
| 6.23 | `placeholder_mrq_file_enregistree_unreal.jpg` | Le menu de la file ouvert sur *Save Queue As*, et `MRQ_TRL01_Livrables` dans le Content Browser, avec ses travaux | Côte à côte |
| 6.24 | `placeholder_conceptcar_lumen_path_tracer_unreal.jpg` | L'image héros de la ConceptCar calculée avec Lumen, puis au *Path Tracer* : la lumière sous la voiture, les reflets de la carrosserie et des vitres fumées (opaques) | Pleine largeur |

### Section 5 · Passes, livraison, galerie et bilan

| Figure | Emplacement | Ce qu'elle montre | Mise en page |
|---|---|---|---|
| 6.25 | `placeholder_mrq_save_as_graph_unreal.jpg` | Le menu du travail : *Save As Movie Render Graph Config...* | Côte à côte |
| 6.26 | `placeholder_mrg_graphe_passes_unreal.jpg` | Le graphe `MRG_TRL01_Passes` : *Deferred Renderer*, *Object IDs*, *.exr Sequence (Multilayer)* | Pleine largeur |
| 6.27 | `placeholder_mrg_deferred_ppm_unreal.jpg` | Le nœud *Deferred Renderer* sélectionné : *Additional Post Process Materials*, la profondeur cochée | Côte à côte |
| 6.28 | `placeholder_exr_couches_passes_unreal.jpg` | L'EXR du corrigé dans DJV : l'image, la profondeur, les identifiants, le masque de la ConceptCar | Pleine largeur |
| 6.29 | `placeholder_galerie_dossier_livraison_unreal.jpg` | Le dossier `Galerie_TRL01` d'un apprenant : les quatre livrables `conceptcar_*` bien nommés | Côte à côte |
| 6.30 | `placeholder_recapitulatif_semaine_unreal.jpg` | La planche du bilan : une vignette par journée | Pleine largeur |

## En cas de retard, et pour ceux qui avancent vite

### En cas de retard
- **Section 1 :** la capture de `CAM_Profil` (autonomie) peut sauter : gain de 2 minutes.
- **Section 3, mise en situation :** elle peut sauter en entier (gain de 20 minutes) : elle n'est prérequise pour rien. Le formateur la montre alors sur `L_Yaris_Presentation_Corrige`, en 3 minutes.
- **Section 3, un apprenant bloqué :** ouvrir `L_Plateau_Presentation_Corrige` et rendre `LS_Plateau_Presentation_Corrige` à la section 4.
- **Section 4, un poste lent :** le travail de la séquence passe en repli : 1280 × 720, *Temporal Sample Count* 2, sortie *MP4* seule. Le livrable vidéo reste valable pour la galerie ; la version 1080p se calcule en intersession.
- **Section 4, l'image de détail :** si le temps manque, `LS_Fixe_Detail_Corrige` est ajoutée à la file telle quelle ; ou l'image de détail devient la capture de validation de la section 1.
- **Section 4, le *Path Tracer* :** la démonstration se réduit à l'image du corrigé, comparée à l'image Lumen, sans calcul en direct : gain de 3 minutes.
- **Section 5 :** si le temps manque, le formateur fait la conversion en graphe en démonstration seulement, et la lecture de l'EXR sur le corrigé. Les apprenants livrent trois fichiers au lieu de quatre.
- **Un échec de rendu pendant la pause :** relancer le travail de la séquence en repli à 2:20, ou pendant la marge de 2:55.

### Pour ceux qui avancent vite
Les défis ★ et ★★ de chaque section servent aussi d'exercices complémentaires, en séance ou après la formation :
- ★ `CAM_Situation` capturée dans `L_Exterieur` ;
- ★★ une capture à fond transparent (*Use custom depth as mask*) ;
- ★★ une deuxième séquence dans `L_Exterieur`, avec `CAM_Situation` ;
- ★ la Yaris qui roule, roues synchronisées sur la distance ; ★ son travelling ;
- ★★ les tangentes du *Curve Editor* ;
- ★ `LS_Fixe_Profil`, `LS_Fixe_Situation` et les caméras en plus du chapitre 5 ;
- ★ le *Path Tracer*, la méthode du formateur, réglé court en séance ; sa version 4K hors séance ;
- ★★ l'image héros dans le cyclo ; la vidéo de la Yaris ;
- ★★ le Cryptomatte dans le compositeur de Blender ;
- ★★ d'autres passes : normales, occlusion ambiante.

## La coordination avec les chapitres voisins

### Ce que le chapitre 6 reçoit

**Du chapitre 1 :** la nomenclature (`L_`, `LS_`), *Update Redirector References*, la *Game View* (`G`), la navigation AZERTY en `Z` `Q` `S` `D`, le dossier `C:\TRL01\`, le pivot d'un acteur ; l'acteur vide `Tournette` de l'atelier, dans `L_MiseEnPlace`, cité en option ; le mode d'affichage *Path Tracing*, auquel renvoie la démonstration du *Path Tracer* ; la recette d'activation d'un plugin, si la passe de masques manque.

**Du chapitre 2 (décisions 10 et 14) :** pour la mise en situation, `L_Yaris` ; `TRL01_Yaris`, racine au sol au centre de l'empattement ; `Roue_AVG`, `Roue_AVD`, `Roue_ARG`, `Roue_ARD`, pivots au centre des moyeux, sans rotation propre, essieu selon *Y*, avec pneu, jante et frein attachés ; les étriers fixes dans `Garnitures` ; le sens de rotation, enseigné à tous : −360° par tour pour avancer, la même valeur pour les quatre. Pour le fil principal : rien, la ConceptCar n'est pas modifiée.

**Du chapitre 3 (décisions 8 et 25) :** l'acteur `ConceptCar` et ses matériaux affectés sur l'acteur ; les finitions triplanaires en espace objet, qui suivent la tournette.

**Du chapitre 4 (décisions 19, 24 et 26) :** `L_Plateau` réglé, `L_Studio` (le cyclo) et `L_Exterieur` (le parc) nés de `L_Plateau`, la ConceptCar à la même place ; *High Resolution Screenshot* déjà utilisé avec ses réglages par défaut ; dans `L_Studio`, le signet 1, la vue héros (trois quarts avant gauche, environ 8 m, 120 cm du sol), sur lequel se pose `CAM_Studio` au palier du cyclo. `L_Yaris` reste intact (le défi des phares est dans `L_Yaris_Soir`). Le studio d'observation et `L_Heros_Observation` disparaissent : le palier « image héros dans le cyclo » les remplace.

**Du chapitre 5 (décision 11) :**
- les images composées de la décision 11 v3.1 (choix du chapitre 5, relayés le 3 décembre) : `CAM_Heros` (16:9, 50 mm depuis la décision du formateur du 3 décembre, en (813 ; −813 ; 55) cm sur la diagonale avant gauche, à 11,5 m, rotation (*Roll* ; *Pitch* ; *Yaw*) = (−4 ; 1 ; 128,5)°, la voiture sur un tiers, mise au point vers 980 cm, f/8, 1/250 s, ISO 100, compensation à 0), `CAM_Detail` (1:1, 100 mm, la roue avant gauche) et `CAM_Profil` (16:9, 40 mm, en (100 ; −950 ; 72) cm) dans `L_Plateau` ; `CAM_Situation` (16:9, 35 mm) dans `L_Exterieur`, au parc. Positions à recaler ; toutes à l'intérieur du mur ;
- leur exposition (règle de la décision 9) : *Exposure Compensation* à 0 dans la rubrique *Post Process* de chaque caméra, sinon la compensation de −4 de `PPV_Global` s'y ajoute ; puis les réglages de plein jour, EV100 vers 14 (par exemple f/8, 1/250 s, ISO 100). `CAM_Tournette` et `CAM_Travelling` l'héritent par la copie de `CAM_Heros`, qui doit donc avoir un capteur 16:9 ; la copie de `CAM_Tournette` dans `L_Yaris` aussi, puisque `L_Yaris` hérite de la compensation du plateau ;
- le conseil du chapitre 5 pour les caméras de séquence, repris : `CAM_Tournette` sur la diagonale avant gauche, à 11,5 m, à 50 mm, à 1 à 1,2 m du sol, la voiture centrée ; `CAM_Travelling` parallèle au flanc gauche, à 5 ou 6 m de lui, de 35 à 50 mm, vers 80 cm, de l'arrière vers l'avant selon X ;
- les images fixes ne dépendent plus de la tournette : le chapitre 6 n'exige plus rien du cadre de `CAM_Heros` pendant le mouvement ;
- les caméras en plus (`CAM_Dessus`, qui remplace `CAM_Plongee`, `CAM_Arriere`, `CAM_Heros_Cinema`, `CAM_Situation_Soleil`), en paliers d'images fixes, avec `CAM_Heros_Suivi`. `CAM_Heros_Cinema` et `CAM_Heros_Suivi` gardent la focale et le *Roll* de `CAM_Heros` : `CAM_Heros_Cinema` en (−4 ; 2 ; 128,5)°, relevée d'un degré pour garder le ciel en 2,39:1 ; `CAM_Heros_Suivi` aux valeurs de `CAM_Heros`, exposée au plein jour. La version à 70 mm est un défi du chapitre 5 (« la même place, deux images ») : le chapitre 6 ne la rend pas. Le défi de la roue nette, qui mettait `CAM_Heros_Suivi` au plan 1 de la séquence, n'est plus repris : le plan 1 est filmé par `CAM_Tournette` (décision 11) ;
- en mise en situation : `CAM_Heros`, `CAM_Detail` et `CAM_Profil` copiées dans `L_Yaris` ; le chapitre 6 y ajoute une copie de `CAM_Tournette` ;
- aucune Level Sequence créée le matin ; aucune capture ni export.

**De la recette du projet de base :** le plugin *Movie Render Queue Additional Render Passes* actif (nom confirmé par ce chapitre) ; la lecture du pivot de la ConceptCar, du rayon libre et du mur ; la file `RenderQueue` et les séquences `Stillshot_Cam01` à `03` du formateur, retirées du paquet et gardées comme référence du corrigé.

### Ce que le chapitre 6 laisse
- Au chapitre 5 : les réglages de caméra et d'image. Le chapitre 6 ne règle ni étalonnage ni effets d'optique. Il tape seulement la place, la focale et la mise au point de ses deux caméras de séquence, et l'exposition de la caméra du cyclo, avec les gestes du chapitre 5.
- Au chapitre 2 : le placement des pivots de la Yaris et le contrat de données.
- Au chapitre 4 : la première utilisation de *High Resolution Screenshot*, avec ses réglages par défaut ; le chapitre 6 en garde les réglages.

### Les écarts avec le découpage
- **Aucun écart à ce jour.** La mise en situation en un seul plan, filmée par une copie de `CAM_Tournette`, avec le travelling de la Yaris en défi ★, est reprise par la décision 10 v3.1.
- **Une précision sur le cyclo.** `CAM_Studio` copie `CAM_Heros`, réglée pour le plein jour du plateau : son exposition passe à celle du studio (EV100 vers 9,9), signalée à la session principale.
- **Une précision sur le réglage du formateur.** Son `RenderSettings` est un préréglage *Legacy Preset* (au *Path Tracer*, en JPG). Le chapitre garde le mode *Basic* et Lumen pour les livrables de séance, et donne au *Path Tracer* une démonstration et un palier ★ (décision 12). L'équivalent en *Basic* du réglage partagé, *Save Basic Config As Default*, est cité en option.

## Le contrôle face aux critères du découpage

| Critère | Comment le plan le respecte |
|---|---|
| 1 · Durée | 3 h 30, pause comprise ; 2 h 45 de contenu technique, mise en situation et marge comprises ; 30 minutes de galerie et de bilan |
| 2 · Périmètre | Les cinq points du sixième bloc du programme ; le mouvement de la décision 10 ; aucun ouvrant animé |
| 3 · Pas de redite | *High Resolution Screenshot* renvoie au chapitre 4 ; caméras, exposition et étalonnage (chapitre 5), pivots et hiérarchie (chapitres 1 et 2), éclairage (chapitre 4) sont réutilisés, jamais réenseignés |
| 4 · Continuité | Départ de l'état de fin du chapitre 5, un paquet de secours par fil |
| 5 · Progression | Une notion à la fois, trois temps par geste, jamais plus de 15 minutes sans la souris (la plus longue démonstration dure 8 minutes) ; aucune notion d'un chapitre ultérieur |
| 6 · Vérification des acquis | 15 quiz dans l'application, au moins deux par section ; pas de grille d'autoévaluation |
| 7 · Rédaction | Vouvoiement, libellés d'UE 5.8 en anglais et en italique, unités sur toutes les valeurs |
| 8 · Captures | 30 emplacements réservés, tous sur le plateau et la ConceptCar, sauf deux pour un geste propre à la Yaris |
| 9 · Défis | Des paliers ★ et ★★ dans chaque section, qui servent aussi d'exercices complémentaires |
| 10 · Petits groupes | La galerie, la restitution, le coup de cœur et le tour de table ont leur variante pour un apprenant seul |
| 11 · Les deux fils | Tout le support porte sur le plateau et la ConceptCar ; la mise en situation sur la Yaris est minutée (20 min), annoncée, et jamais prérequise |

## Les points techniques vérifiés dans UE 5.8

Sources : fichiers de l'installation `C:\Program Files\Epic Games\UE_5.8` (l'installation livre les sources `.h` et `.cpp` de l'éditeur et des plugins), lus le 1er décembre 2026 ; le projet *CarRendering* du formateur, lu en lecture seule le 2 décembre. Détail dans la note de la session : `ch6-faits-mrq-mrg-passes-screenshot-ue58.md` (dossier des notes partagées).

| Point | Constat | Source |
|---|---|---|
| Le plugin Movie Render Queue | *Movie Render Queue*, version 1.3, ni bêta ni expérimental | `Engine/Plugins/MovieScene/MovieRenderPipeline/MovieRenderPipeline.uplugin` |
| Le plugin de la passe de masques | Nom affiché *Movie Render Queue Additional Render Passes* ; nom interne `MoviePipelineMaskRenderPass` ; bêta ; dépend de *Movie Render Queue* et d'*ActorLayerUtilities* ; apporte *Object IDs* (Cryptomatte) | `Engine/Plugins/MovieScene/MoviePipelineMaskRenderPass/MoviePipelineMaskRenderPass.uplugin` |
| La fenêtre | *Window > Cinematics > Movie Render Queue* ; boutons *Add*, *Render (Local)*, *Render (Remote)* ; *Save Queue*, *Save Queue As* | `MovieRenderPipelineEditorModule.cpp`, `SMoviePipelineQueuePanel.cpp` |
| Les modes d'un travail | *Basic*, *Movie Render Graph*, *Legacy Preset* ; *Basic* par défaut | `SMoviePipelineQueueEditor.cpp`, `MovieRenderGraphEditorSettings.h` (`DefaultConfigType = Basic`) |
| Les réglages du mode *Basic* | *Output Directory*, *File Name Format*, *Output Resolution*, types de sortie, *Custom Start Frame*, *Custom End Frame*, *Deferred Renderer* (*Spatial Sample Count* 1, *Anti Aliasing Method* TSR), *Path Traced Renderer*, *Num Warm Up Frames* 64, *Temporal Sample Count* 1 ; sortie PNG par défaut ; *Save Basic Config As Default* | `MoviePipelineBasicConfig.h` et `.cpp`, `JobCustomization.cpp` |
| *Path Traced Renderer* en mode *Basic* | Sa case remplace *Deferred Renderer* ; *Spatial Sample Count* (1 par défaut) ; *Denoiser*, *Spatial* ou *Temporal*, actif seulement si sa case est cochée | `MoviePipelineBasicConfig.h` (`EMoviePipelineBasicDenoiserType`) et `.cpp` |
| Les types de sortie du mode *Basic* | Boutons *EXR* (multicouche), *JPG*, *MP4*, *PNG*, et *ProRes* si son plugin est actif | `MovieRenderGraphEditorSettings.cpp`, `MovieGraphImageSequenceOutputNode.h`, `MovieGraphMP4EncoderNode.cpp` |
| Les résolutions nommées | *720p (HD)*, *1080p (FHD)*, *1440p (QHD)*, *2160p (4K UHD)*, et *Custom* | `MovieGraphProjectSettings.cpp`, `MovieGraphNamedResolution.h` |
| La conversion en graphe | *Save As Movie Render Graph Config...* | `JobCustomization.cpp` |
| La sortie MP4 native | Module `MovieRenderPipelineMP4Encoder` : « H.264 MP4 [8bit] » | `MoviePipelineMP4EncoderOutput.h` |
| Le Movie Render Graph | « Production-Ready » en 5.8 ; la MRQ n'est ni dépréciée ni annoncée comme retirée | Annonce de la 5.8 (forums.unrealengine.com/t/2729274) ; documentation Epic *Movie Render Pipeline* |
| Les échantillons | Les échantillons temporels donnent le flou de mouvement ; Epic conseille de les préférer aux spatiaux ; à partir de 8 échantillons, *Anti Aliasing Method* sur *None* ; avec TSR, un total au-delà de 8 ou un nombre pair d'échantillons spatiaux déclenche un avertissement | Documentation Epic *Image Settings* (pages 5.9) ; `MoviePipelineAntiAliasingSetting.cpp` |
| La durée d'ouverture et le flou | Les échantillons temporels se répartissent sur la durée d'ouverture tirée du *Motion Blur Amount* des volumes et de la caméra ; 0,5 si rien ne le règle | `MovieGraphCoreTimeStep.cpp` |
| Les passes en graphe | *Deferred Renderer* > *Additional Post Process Materials* (profondeur et vecteurs de mouvement prêts) ; nœud *Object IDs* ; sortie *.exr Sequence (Multilayer)* | `MovieGraphDeferredPassNode.h`, `MovieGraphImagePassBaseNode.cpp`, `MovieGraphObjectIdNode.cpp`, `MovieGraphImageSequenceOutputNode.h` |
| Substrate et les passes | Aucune limite trouvée : les sources de rendu ne citent Substrate qu'une fois, pour le mode de visualisation de la vue | `MovieGraphApplyViewportLookNode.cpp` |
| Les images fixes d'Epic | Un utilitaire d'Epic crée, pour une caméra, une séquence d'une image (plage de 0 à 1, section de la caméra étirée depuis −1) : le même schéma que celui du formateur | `MovieRenderPipeline/Content/Python/mrq_stills.py`, `Content/Editor/Stills/` |
| Le schéma du formateur | `RenderSettings` : préréglage *Legacy Preset* (`MoviePipelinePrimaryConfig`) avec *Anti-aliasing*, une variable de console (`r.Shadow.Virtual.ResolutionLodBiasLocal`), *Game Overrides*, la passe *Path Tracer* et une sortie JPG. `RenderQueue` : trois travaux, un par `Stillshot_Cam01` à `03`, issus de ce préréglage. Ses séquences sont à 25 i/s sur 5 s, sans animation (lecture du chapitre 5) ; les nôtres restent à 30 i/s (décision 10) | `CarRendering/Content/_MyFolder/RenderSettings.uasset` et `RenderQueue.uasset`, lus en lecture seule |
| Les échantillons du *Path Tracer* | La passe *Path Tracer* de la file impose ses échantillons par pixel, à la place de ceux du *Post Process Volume* ou de la caméra | `MovieGraphPathTracerPass.cpp` (`PathTracingSamplesPerPixel`) |
| Les réglages d'une Cine Camera | *Current Focal Length*, *Current Aperture*, *Focus Method* (*Manual*), *Manual Focus Distance* en centimètres | `CineCameraComponent.h`, `CineCameraSettings.h` |
| *Move Object to Camera* | Menu contextuel d'un acteur : place l'acteur sélectionné à la position et à l'orientation de la vue | `LevelEditorActions.cpp` (`SnapObjectToCamera`), `LevelEditorContextMenu.cpp` |
| *Quick Render* | Bouton de la barre d'outils principale ; modes *Current Sequence*, *Use Viewport Camera in Sequence*, *Current Viewport (Still)*, *Selected Cameras (Still)* ; *Quick Render Settings* ; graphe par défaut en JPG | `MoviePipelineQuickRenderMenu.cpp`, `MovieGraphQuickRenderSettings.h`, `DefaultQuickRenderGraph.uasset` |
| *High Resolution Screenshot* | Menu de la caméra de la vue, rubrique des options ; multiplicateur de 1 à 10, alerte au-delà de 3 ; PNG dans `Saved/Screenshots/WindowsEditor/` | `LevelEditorSubmenus.cpp`, `HighResScreenshotUI.cpp`, `HighResScreenshot.cpp`, `Paths.cpp` |
| Une nouvelle séquence | 5 s, 30 i/s, temps en images | `MovieSceneToolsProjectSettings.cpp`, `LevelSequenceProjectSettings.cpp`, `BaseEditorPerProjectUserSettings.ini` |
| Les commandes du Sequencer | *Add Level Sequence* ; `S` *Add Transform Key* ; `Entrée` *Set Key* ; `4` *Set Key Linear* ; `[` et `]` ; *Camera Cut Track* ; *Lock Viewport to Camera Cuts* ; *Create Camera* | `LevelSequenceEditorCommands.cpp`, `SequencerCommands.cpp`, `CameraCutTrackEditor.cpp` |
| L'interpolation par défaut | *Auto* | `SequencerSettings.cpp` |
| La mobilité des acteurs animés | Le Sequencer passe le composant animé en *Movable*, avec ses enfants, le temps de l'animation | `MovieSceneComponentMobilitySystem.cpp`, `SceneComponent.cpp` |
| La vue cinématique | Disposition *Cinematic Viewport* ; *Composition Overlays* : *Grid (3x3)*, *Rabatment*, *Crosshair*, *Letterbox Mask*, *Action Safe*, *Title Safe* | `LevelSequenceEditorCommands.cpp`, `CinematicViewport/FilmOverlays.cpp` |

### Les points à vérifier dans l'éditeur
1. L'emplacement exact de *High Resolution Screenshot...* dans la nouvelle barre de la vue (menu de la caméra), et la présence de bandes noires dans la capture d'une caméra 1:1.
2. La saisie d'une rotation de 180° ou de −720° dans un canal de la piste *Transform*, sans retour à une valeur normalisée.
3. La création automatique de la piste *Camera Cuts* à l'ajout d'une caméra, et le découpage d'une section quand on ajoute une deuxième caméra à la tête de lecture.
4. Le libellé du menu des modes d'un travail, et l'emplacement de *Save As Movie Render Graph Config...*.
5. Une séquence d'une image : la plage de 0 à 1 donne bien une seule image dans la file.
6. Le nom de fichier d'une image fixe sans `{frame_number}` : accepté tel quel, ou numéro ajouté.
7. Le recadrage ou les bandes noires quand la résolution de sortie n'a pas le rapport du capteur de la caméra.
8. La première image d'une séquence rendue avec plusieurs échantillons temporels quand la section des *Camera Cuts* commence à 0.
9. Le flou de mouvement de la tournette avec 4 échantillons temporels, alors que le projet désactive le flou de mouvement par défaut.
10. **Les temps de calcul** de la file de séance sur un poste RTX (image héros 4K, image de détail, séquence de 6 s) et du palier *Path Tracer* (1080p, 64 échantillons débruités) : 10 minutes au plus en tout (décision 20) ; et celui de la vidéo de la Yaris, en palier.
11. La position des nœuds dans le graphe généré : où placer *Object IDs*, et que la sortie *.exr Sequence (Multilayer)* est bien présente quand *EXR* est coché avant la conversion.
12. Le changement de caméra dans une séquence dupliquée : supprimer la section des *Camera Cuts* et ajouter la nouvelle caméra, ou un menu de la section qui change la caméra.
13. Le bouton de rendu de la barre du Sequencer (*Render Movie*) : ouvre-t-il la Movie Render Queue en 5.8 ?
14. Les libellés des canaux de rotation dans la piste *Transform* : *X*, *Y*, *Z*, ou *Roll*, *Pitch*, *Yaw*. Le texte parle des canaux *Z* (tournette) et *Y* (roues).
15. Le pilotage d'une caméra pendant que la vue est verrouillée sur les *Camera Cuts* : faut-il désactiver le verrou pour placer `CAM_Travelling` ?
16. La duplication d'un travail dans la Movie Render Queue (clic droit, *Duplicate*), et la case qui décoche un travail.
17. *Save Queue As*, *Save Basic Config As Default* : leurs libellés, leur place dans la fenêtre et ce qu'ils enregistrent (un asset pour la file, un réglage local pour la configuration *Basic*) ; le rechargement d'une file enregistrée depuis le même menu.
18. Les cases d'activation des réglages : *Custom Start Frame*, *Custom End Frame* et *Anti Aliasing Method* en mode *Basic* (constaté dans `MoviePipelineBasicConfig.h` : champs conditionnés), *Additional Post Process Materials* dans le graphe.
19. **Le sens des roues de la Yaris :** −720° fait-il avancer la voiture, et la même valeur fait-elle tourner les quatre roues dans le même sens (décision 10) ?
20. Le chemin de la disposition *Cinematic Viewport* dans la barre de la vue 3D d'UE 5.8, et ses *Composition Overlays*.
21. L'ajout d'un travail pour une séquence d'un autre niveau (`LS_Fixe_Situation` dans `L_Exterieur`, `LS_Yaris_Presentation` dans `L_Yaris`) : la file prend-elle le niveau ouvert au moment de l'ajout ?
22. AZERTY : `S` pose bien une clé (*Add Transform Key*) après la réaffectation de la navigation en `Z` `Q` `S` `D` du chapitre 1, bouton droit relâché.
23. Le Cryptomatte de la ConceptCar : un seul identifiant pour toute la voiture (un maillage, un acteur), qui la sépare du mur et du sol.
24. La tournette autour du pivot de la ConceptCar, à 12 cm du milieu : l'écart reste invisible dans le cadre de `CAM_Tournette`.
25. Les aspects de la voiture vus par les caméras pendant la tournette, avec une rotation *Z* de 0 à 180° et la place réelle de `CAM_Tournette`.
26. Le cadre de `CAM_Travelling` sur tout le plan 2 : la voiture entière, de l'air de chaque côté, le sommet du mur au-dessus d'elle.
27. Le dépôt des versions longues par le lien Google Drive du formateur : déposer un fichier dans un dossier partagé demande-t-il un compte Google ?
28. Les libellés du menu contextuel de 7-Zip en français (*7-Zip* > *Extraire les fichiers...*, sous Windows 11 dans *Afficher d'autres options*), et la demande du mot de passe à l'extraction d'une archive chiffrée, noms de fichiers compris.
29. Un travail du mode *Basic* où *Deferred Renderer* et *Path Traced Renderer* sont cochés ensemble : deux images, ou une erreur ? Et l'image au *Path Tracer* sur un poste sans ray tracing matériel.
30. **Le sens d'avance de la Yaris** dans `L_Yaris` : *Location* *X* croissante, et des roues à −553° qui roulent sans glisser ; le cadre de la copie de `CAM_Profil` à 35 mm.
31. Le cadre de `CAM_Studio` posée sur le signet 1 de `L_Studio` : la voiture entière à 50 mm, *Roll* à 0 (la rotation de la vue), et le bord du cyclo hors du cadre ; son exposition de studio (f/8, 1/60 s, ISO 400) ; *Move Object to Camera* depuis le clic droit dans l'Outliner.
32. Le décal de signature du chapitre 3 sur le flanc gauche : il tourne avec la voiture pendant la tournette, et il est lisible dans le profil (figure 6.4).
33. **Le cadre de `CAM_Tournette`** pendant tout le demi-tour, au pire moment (vers 20° et 70° de rotation) : la voiture entière ; sa marge au coin arrondi du mur à 11,5 m, relevé par la recette ; et celui de `CAM_Travelling` à 35 mm, plus juste (environ 76 %).
35. Les valeurs de qualité de `PPV_Global` posées par la recette (*Final Gather Quality*, *Lumen Reflections* > *Quality*) et leurs libellés dans le panneau.
36. La case *Exposure Compensation* de la rubrique *Post Process* d'une Cine Camera, et son héritage par une copie.
34. La copie d'une caméra de `L_Plateau` dans `L_Yaris` par `Ctrl + C`, `Ctrl + V` : elle garde sa place et ses réglages.

## Les points clés pour `course_data.dart`

| Section | Libellé court | Ancre |
|---|---|---|
| 1 | Valider les angles : High Resolution Screenshot | `ch6_sec1_title` |
| 2 | Level Sequence, Sequencer et Camera Cuts | `ch6_sec2_title` |
| 3 | Animer : la tournette, la caméra, les roues de la Yaris | `ch6_sec3_title` |
| 4 | Images fixes et Movie Render Queue : une image, une séquence | `ch6_sec4_title` |
| 5 | Passes de rendu, livraison, galerie et bilan | `ch6_sec5_title` |

## Les décisions, les réponses du formateur et les questions ouvertes

### Réponses du formateur (2 décembre)

| Sujet | Réponse | Ce que le chapitre 6 en fait |
|---|---|---|
| Roues | Niveau 1 : les roues tournent pendant la tournette. Niveau 2, en défi : la voiture roule avec des roues cohérentes | En v3, en mise en situation sur la Yaris : niveau 1 pour tous ceux qui la font, niveau 2 en défi ★ |
| Ouvrants | Aucun ouvrant animé | Seules la tournette, la caméra et, sur la Yaris, les roues bougent |
| Rendus d'animation | Courts en séance ; les rendus longs en intersession ou après la formation | Séquence de 6 s ; réglages de séance ; encart des versions longues ; travail HD du corrigé marqué « hors séance » |
| Livrables | Quatre suffisent, plus en défi | Quatre livrables `conceptcar_*` ; paliers : profil, situation, cyclo, vidéo de la Yaris |
| Quatrième caméra | `CAM_Profil` | Capture de validation (section 1) et palier ★ en image fixe |
| Export au chapitre 4 | Une capture de scène, sans aller plus loin | La section 1 y renvoie et rend 5 minutes |
| Galerie | Partage réseau, sinon clé USB | Livraison et galerie ; variante pour un apprenant seul |
| Lecture des EXR | DJV ou Blender | Démonstration de lecture de la section 5 |
| Effectif | 5 à 8 au plus, parfois 1 ou 2 | Variantes en solo pour la galerie et le bilan |
| Claviers | AZERTY uniquement | Navigation en `Z` `Q` `S` `D` ; note sur `S` dans le Sequencer |
| Image de détail | JPG, sans transparence | Le livrable de détail est un JPG |
| Partage des versions longues | Un lien de dépôt Google Drive | L'encart des versions longues et la galerie le disent, sans lien écrit |
| Fichiers qui contiennent la Yaris | Jamais sur un dépôt public | `TRL01_ch6_secours_yaris.7z` et `TRL01_ch6_corrige_yaris.7z`, protégés ; les images calculées restent publiques |

### Réponses du formateur, troisième tour (2 décembre au soir)

| Sujet | Réponse | Ce que le chapitre 6 en fait |
|---|---|---|
| Base de la formation | Le projet *CarRendering*, simple et léger, avec une voiture d'appoint, suffit pour apprendre toutes les bases | Tout le chapitre porte sur `L_Plateau` et la ConceptCar : séquence, images fixes, livrables, captures, quiz |
| Rôle de la Yaris | Le traitement de véritables données, en démonstration et en mise en situation | Une mise en situation de 20 minutes : les roues qui tournent pendant la tournette ; la voiture qui roule en défi |
| Support | Des visuels et des explications centrés sur le projet de base ; des captures de la Yaris au cas par cas | 26 figures sur le plateau et la ConceptCar, 2 sur la hiérarchie des roues de la Yaris |
| Cyclo | À garder, studio à éclairage artificiel, avec les IES | Palier ★★ : une image héros dans le cyclo, à la place du studio d'observation |
| Livrables du chapitre 6 | Sur la ConceptCar ; les roues qui tournent passent en mise en situation sur la Yaris | Livrables `conceptcar_*` ; `yaris_presentation_…` en palier |
| Projet fourni | L'exception à la règle « des fichiers plutôt que des projets » est acceptée | Le chapitre part du projet de base, sans le recréer |

### Réponses du formateur, quatrième tour (3 décembre)

| Sujet | Réponse | Ce que le chapitre 6 en fait |
|---|---|---|
| Les données | Des données à jour d'UE 5.8 : un projet neuf, avec *CarRendering* comme référence ; « une version remasterisée » | La voiture alignée sur X : la tournette va de 0 à 180°, la Yaris roule vers +X ; plus aucun *Yaw* de 90° |
| Le mur du plateau | Un carré fermé à coins arrondis, pas un arc | `CAM_Tournette` trouve son recul sur la diagonale avant gauche ; les caméras restent dedans ; plus de « bord du mur » à surveiller, seulement son sommet |
| Les cadrages | Des angles à la composition bien pensée, de qualité photographique | Les images fixes utilisent les images composées du chapitre 5 ; la séquence a ses propres caméras, composées selon les mêmes principes (hauteur, focale, place dans le cadre) |
| L'objectif | Des rendus photoréalistes de grande qualité ; la Yaris parachève la formation | Livrables sous le ciel de jour du plateau ; le *Path Tracer* en démonstration et en palier ; la Yaris en mise en situation |
| L'exposition locale | Voulue, à revoir si besoin | Rien à faire au chapitre 6 : elle passe telle quelle dans les rendus |
| Les vitres de la ConceptCar | Opaques, la voiture semble vide (à confirmer) | Les figures et la démonstration du *Path Tracer* parlent des reflets des vitres, jamais de lumière à travers |
| Le Google Drive | Le lien visible dans l'application ; pas de compte Google pour le dépôt | Les ressources protégées gardent le lien du Drive ; le dépôt des versions longues se fait sans compte |

### Les décisions par délégation, à confirmer par le formateur
1. **L'ordre des sections :** *High Resolution Screenshot* ouvre l'après-midi, en 10 minutes, sur les trois caméras du plateau.
2. **La séquence principale et ses caméras (v3.1) :** `LS_Plateau_Presentation`, 6 secondes à 30 images par seconde, deux plans de 3 secondes ; un demi-tour de tournette (de 0 à 180°) sur toute la durée, sur le pivot de la ConceptCar. `CAM_Tournette`, à la place de `CAM_Heros` sur la diagonale avant gauche (11,5 m), à 110 cm du sol, 50 mm ; `CAM_Travelling`, parallèle au flanc gauche, à 6,5 m de l'axe, 80 cm du sol, 35 mm, qui glisse de 1,5 m vers l'avant. Les deux naissent d'une copie de `CAM_Heros` (capteur et exposition, compensation à 0), et leurs valeurs se tapent (à recaler). Le conseil du chapitre 5 est suivi, à une hauteur de 110 cm. L'acteur vide `Tournette` du chapitre 1 est cité en option.
3. **Les images fixes selon le schéma du formateur :** une Level Sequence d'une image par caméra, `LS_Fixe_Heros`, `LS_Fixe_Detail`, `LS_Fixe_Profil`, `LS_Fixe_Situation`, `LS_Fixe_Studio`, et la file enregistrée `MRQ_TRL01_Livrables`. *Quick Render* reste une astuce.
4. **Lumen pour les livrables, le *Path Tracer* en démonstration et en palier** (décisions 12 et 20, arbitrage de la session principale du 2 décembre au soir) : une démonstration de 5 minutes à 2:20, sur l'image héros en 1080p à 64 échantillons débruités, comparée à l'image Lumen ; le même travail en palier ★ ; la version 4K hors séance. L'équivalent en *Basic* du réglage partagé du formateur, *Save Basic Config As Default*, est cité en option.
5. **La règle des échantillons, pour des rendus courts :** 8 spatiaux et *None* pour une image fixe ; 4 temporels et TSR en 1080p pour la séquence en séance ; 8 temporels et *None* en 4K pour la version HD, hors séance.
6. **La mise en situation sur la Yaris :** 20 minutes, après l'animation de la ConceptCar ; `LS_Yaris_Presentation` en un seul plan (une copie de `CAM_Tournette`), tournette de 0 à 180° et roues à −720° ; son travelling et `LS_Yaris_Roulage` (vers +X, −553°) en défis ★.
7. **Un seul lancement avant la pause :** l'image héros, l'image de détail et la séquence partent dans la même file, et se calculent pendant la pause ; 5 minutes de marge avant la galerie.
8. **Les paquets :** `TRL01_ch6_secours.zip` et `TRL01_ch6_secours_yaris.7z` ; les corrigés `TRL01_ch6_corrige.zip` et `TRL01_ch6_corrige_yaris.7z` ; les séquences qui animent la Yaris restent dans l'archive protégée, avec leurs niveaux.
9. **La lecture des passes** est une démonstration du formateur, dans DJV ou Blender. Les apprenants n'installent rien.
10. **Pas d'atelier séparé :** la livraison en tient lieu.
11. **Les images du corrigé restent publiques,** celles de la ConceptCar comme celles de la Yaris : ce sont des rendus, pas les données (découpage, « L'hébergement »).
12. **L'exposition de `CAM_Studio` (v3.1) :** la copie de `CAM_Heros` posée dans le cyclo passe de l'EV100 de plein jour (vers 14) à celui du studio (vers 9,9) : f/8, 1/60 s, ISO 400.
13. **Le défi de la roue nette avec `CAM_Heros_Suivi` est retiré (v3.1) :** le plan 1 est filmé par `CAM_Tournette`, à 11,5 m, où la profondeur de champ ne détache plus la roue. `CAM_Heros_Suivi` reste un palier d'image fixe du chapitre 5.
14. **Le contrôle de la qualité de `PPV_Global` avant le lancement de la file** (demande de la session principale) : une ligne de contrôle dans la recette du lancement.

### Les questions ouvertes pour le formateur
Aucune pour le chapitre 6 à ce jour. Le choix entre Lumen et le *Path Tracer* pour les images fixes a été tranché par la décision 12 : il reste à confirmer par la mesure des temps de calcul.
