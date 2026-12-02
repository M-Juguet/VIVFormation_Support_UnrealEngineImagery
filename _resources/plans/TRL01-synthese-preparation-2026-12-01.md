# TRL01 · Synthèse de la préparation des contenus, 1er décembre 2026

Pendant votre absence, six sessions ont préparé en parallèle **le plan et le texte de chacun des six chapitres**. La session principale les a coordonnées et a tranché à votre place. Tout est à relire et à valider.

Rien n'est commité :
- aucun déroulé formateur n'a été produit ;
- Unreal Engine n'a pas été lancé ;
- aucune ressource n'a été téléchargée.

## Ce qui est livré

| Chapitre | Jour | Sections | Quiz | Figures | Plan | Texte |
|---|---|---|---|---|---|---|
| 1 · Découverte et prise en main | 1 (7 h) | 8 | 11 | 49 | [plan](TRL01-plan-chap1.md) | [texte](../TRL01-SU-26v01_chap1_decouverte_prise_en_main.md) |
| 2 · Ingestion et géométrie | 2 (7 h) | 4 | 14 | 44 | [plan](TRL01-plan-chap2.md) | [texte](../TRL01-SU-26v01_chap2_ingestion_geometrie.md) |
| 3 · Matériaux PBR | 3 (7 h) | 5 | 16 | 49 | [plan](TRL01-plan-chap3.md) | [texte](../TRL01-SU-26v01_chap3_materiaux_pbr.md) |
| 4 · Éclairage Lumen et mise en scène | 4 (7 h) | 7 | 18 | 62 | [plan](TRL01-plan-chap4.md) | [texte](../TRL01-SU-26v01_chap4_eclairage_mise_en_scene.md) |
| 5 · Caméras et traitement de l'image | 5, matin (3 h 30) | 6 | 12 | 39 | [plan](TRL01-plan-chap5.md) | [texte](../TRL01-SU-26v01_chap5_cameras_traitement_image.md) |
| 6 · Animation et export HD | 5, après-midi (3 h 30) | 5 | 13 | 28 | [plan](TRL01-plan-chap6.md) | [texte](../TRL01-SU-26v01_chap6_animation_export_hd.md) |
| **Total** | 35 h | 35 | 84 | 271 | | |

**Le cadre commun.**
- [TRL01-decoupage-formation.md](TRL01-decoupage-formation.md) : calendrier, fil rouge, frontières entre chapitres, règles et 15 décisions numérotées.
- [consignes_production.md](../../tool/production/consignes_production.md) : règles de travail des sessions.

**Chaque plan suit la forme du support Blender.** Il comprend :
- le minutage ;
- la progression, une notion à la fois ;
- les séquences ;
- les quiz et les défis ;
- l'atelier ;
- le fil rouge ;
- les fiches de construction des fichiers d'exercice ;
- les captures à faire ;
- la coordination avec les chapitres voisins ;
- les points techniques vérifiés, avec leurs sources ;
- les points clés proposés pour `course_data.dart`.

Les textes suivent `writer_guide.md`. Leurs blocs YAML ont été contrôlés par script.

**La méthode.** Chaque session a vérifié les faits techniques d'UE 5.8 dans l'installation (`C:\Program Files\Epic Games\UE_5.8`, en lecture seule) et dans la documentation d'Epic. La session principale a relayé les faits qui touchaient plusieurs chapitres.

Une relecture croisée, faite à la fin, a relevé 21 écarts entre chapitres, dont 4 sérieux : le sens du repli, le paquet de secours du chapitre 3, la copie du coloris B qui suivait la trottinette, et le cahier CMF. Tous ont été corrigés et les corrections confirmées.

## Ce qui a été décidé à votre place

Le détail est dans la section « Décisions prises par délégation » du découpage, et dans celle de chaque plan.

### Le cadre
- **Le calendrier :** un chapitre par jour du jour 1 au jour 4, puis les chapitres 5 et 6 le jour 5.
- **Le fil rouge :** une trottinette électrique de concept, avec des données produites par nous.
  - Elle compte 26 pièces CAO en STEP, 6 pièces polygonales en FBX et une sonnette en USD.
  - Ses dimensions : 110 × 48 × 110 cm.
  - Le chapitre 2 a arrêté ses pièces, ses noms, sa hiérarchie et ses repères.
- **Le projet :** un seul pour la semaine, `TRL01_Imagerie`, créé depuis le modèle *Automotive, Product Design & Manufacturing > Blank*.
  - **Les plugins :** presque tous sont déjà actifs. On n'active que *USD Importer*.
  - **Les niveaux :** ils naissent tous de `Main` par *Save Current Level As*, et prennent le préfixe `L_`.

### Les choix techniques
- **Substrate :** il reste actif. Les matériaux s'enseignent avec les entrées classiques, que UE 5.8 convertit sans rien montrer. Substrate fait l'objet d'un aperçu de 20 minutes.
- **Les matériaux :** projection triplanaire d'abord, avec la fonction fournie `MF_Triplanaire_Local`, en espace objet, pour que les textures suivent les pièces animées. Ensuite, une seule pièce en UV, le pneu, en 30 minutes.
- **L'exposition,** même convention du chapitre 3 au chapitre 6 :
  - `PPV_Global` est le volume hérité de `Main`, en *Manual* ;
  - *Apply Physical Camera Exposure* est coché ;
  - seule la compensation se règle : −5 au soleil, −3 au soleil bas, 0 en studio ;
  - au chapitre 5, les caméras rattrapent l'écart par l'ISO ou la vitesse.
- **L'import :**
  - FBX par Interchange ;
  - USD par *USD Importer* ;
  - STEP et CATIA par Datasmith, sans CATIA installé ;
  - Alias en démonstration seulement, car il exige Alias installé.
- **L'environnement :**
  - Megascans depuis Fab, avec le compte Epic de chaque apprenant, car la licence interdit de les redistribuer ;
  - la dispersion PCG à partir du modèle *Simple Forest* ;
  - les HDRI et les IES du moteur, plus des IES Pixar du domaine public ;
  - le cyclo du modèle *Photo Studio*, migré au jour 1.
- **Les caméras :**
  - `CAM_Heros` (16:9) et `CAM_Detail` (1:1) dans `L_Studio` ;
  - `CAM_Situation` (16:9) dans `L_Exterieur` ;
  - `CAM_Situation_Soleil` en défi.
- **L'export :** la *Movie Render Queue* en mode *Basic*, les passes par le *Movie Render Graph*, *High Resolution Screenshot* pour valider les angles de vue.
- **Le repli de la potence :** +100° sur *Rotation Y*, ou −100 si elle part vers l'avant, à vérifier.

### Les fichiers d'exercice
- **Les fichiers :** des fichiers à importer, nommés `TRL01_chN_<sujet>`.
- **Les paquets de secours :** `TRL01_chN_secours.zip` porte le nom du chapitre qu'il dépanne. Aucun contenu Epic ni Fab dans nos archives.
- **L'hébergement :** une release GitHub `exercices`.
- **Sur les postes :** `C:\TRL01\Projets\` et `C:\TRL01\Exercices\chN\`, hors OneDrive.

## Vos questions, regroupées

### Données et logiciels
1. **CATIA :** pouvez-vous fournir un CATProduct avec ses CATPart, si possible une pièce de la trottinette ? En quelle version de V5 ?
2. **Alias :** avez-vous un poste équipé d'Alias et un fichier `.wire` pour la démonstration ?
3. **Comptes Epic pour Fab :** comptes personnels des apprenants ou comptes de formation ? Le réseau de la salle tient-il 5 à 8 imports simultanés ?
4. **Logiciels sur les postes :**
   - un logiciel d'image pour le défi de la LUT personnelle : Photoshop, Affinity ou GIMP ?
   - une visionneuse EXR : DJV ou Blender ?

### La salle et les postes
5. **L'effectif :** de 5 à 8 apprenants, comme pour le support Blender ?
6. **Les claviers :** AZERTY ou QWERTY ? Pour l'AZERTY, une recette réaffecte la navigation.
7. **La préparation de `TRL01_PhotoStudio` :** qui la fait sur chaque poste, avant le jour 1 ?
8. **La galerie de fin de semaine :** par un partage réseau ou par une clé USB ?
9. **Le rendu pendant la pause :** il faut tester le temps de rendu des postes, 300 images à 8 échantillons.

### La pédagogie
10. **Le fil rouge :** la trottinette vous convient-elle ? Autres pistes : un vélo électrique, un drone, un objet fourni par vous.
11. **L'exception de nomenclature :** acceptez-vous que les maillages CAO restent sans `SM_`, pour le réimport ?
12. **Le défi ★★ du chapitre 2 :** gardez-vous la liseuse de cabine ?
13. **Le chapitre 3 :**
    - le pneu vous convient-il comme pièce en UV ?
    - 20 minutes suffisent-elles pour Substrate ?
    - faut-il fournir les fonctions triplanaires, ou les faire construire en séance ?
    - pour le studio d'observation, un fond HDRI ou un fond gris ?
    - faut-il montrer Fab dès ce chapitre ?
14. **Le chapitre 4 :**
    - le thème « allée de parc en ville » vous convient-il ?
    - l'atelier se fait sans export d'image : est-ce voulu ?
15. **Le chapitre 5 :**
    - faut-il passer à l'exposition physique dès le chapitre 4 ?
    - voulez-vous une quatrième vue, `CAM_Profil` ?
16. **Le chapitre 6 :**
    - quatre livrables suffisent-ils ?
    - les roues tournent pendant la tournette : faut-il plutôt les faire rouler ?
17. **Le chapitre 1 :** 8 minutes suffisent-elles pour le tour de table ?

## À vérifier dans l'éditeur UE 5.8

Chaque plan finit par sa liste : de 15 à 24 points par chapitre. Ce sont des libellés et des comportements qu'aucune source ne tranche sans l'éditeur. Les plus importants :
- **le sens du repli de la potence** : +100° sur *Rotation Y* doit l'envoyer vers l'arrière (chapitres 1, 2 et 6) ;
- **la valeur d'*Apply Physical Camera Exposure*** dans le volume hérité de `Main` (chapitres 4 et 5) ;
- **les réglages réels du pipeline Interchange** du modèle, `/Game/InterchangePipeline/`, comme *Recompute Normals* et *Build Nanite* (chapitre 2) ;
- **les fonctions triplanaires** : *WorldAlignedTexture* doit accepter une normale locale (chapitre 3) ;
- **l'emplacement de *Color Grading LUT*** : *Misc* selon la source, *Global* selon la documentation (chapitre 5) ;
- ***File > New Level*** et son modèle absent du projet (chapitre 1) ;
- **les libellés de pilotage**, du décal émissif sous Substrate, et la position du soleil vers 19 h (chapitres 4 à 6).

Le connecteur MCP d'Unreal Engine pourrait servir à faire ces vérifications : c'est à discuter avec vous.

## Ce qui n'est pas fait

- **Les captures :** les 271 figures sont des emplacements réservés (`assets/images/placeholder_<sujet>_unreal.jpg`). Chaque plan décrit les siennes.
- **Les fichiers d'exercice :** ils sont spécifiés dans les fiches de construction des plans, mais pas produits. Ce sont des scripts Blender, des STEP, des textures maison et des paquets UE 5.8.
- **L'intégration dans l'application :**
  - les points clés de `course_data.dart` sont encore les points provisoires du squelette ;
  - les plans proposent 8, 4, 5, 7, 6 et 5 points ;
  - la conversion Markdown → Dart n'est pas faite.
- **Le commit.**
- **Les notes de travail des sessions :** elles sont restées hors du dépôt. Leur essentiel est recopié dans la section « Points techniques vérifiés » de chaque plan.

## Prochaines étapes proposées

1. Votre relecture : les plans d'abord, en commençant par le découpage, puis les textes.
2. Les corrections, par chapitre, si besoin dans les sessions qui ont le contexte.
3. Le commit des plans et des textes validés.
4. La mise à jour de `course_data.dart`, puis la conversion des textes en Dart, en reprenant `md_vers_dart.py` du support Blender.
5. La production des fichiers d'exercice et des captures, avec la question du MCP Unreal Engine.
