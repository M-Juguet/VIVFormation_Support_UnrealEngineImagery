# TRL01 · Synthèse de la révision v2, 2 décembre 2026

> [!IMPORTANT]
> **Version 3, le 2 décembre au soir : cette synthèse est en partie dépassée.** Vous avez recentré la formation sur votre projet *CarRendering* et la ConceptCar d'Epic ; la Yaris passe en mise en situation, la jante de concept et la Julietta sont écartées. Le [découpage](TRL01-decoupage-formation.md) est réécrit en version 3 (voir « Le principe de la version 3 » et les décisions 2 à 28), la recette du projet de base est dans `tool/production/recette_projet_base.md`, et les six chapitres sont révisés : **voir la [synthèse de la version 3](TRL01-synthese-revision-v3-2026-12-02.md).** Ce qui suit décrit l'état v2 ; ce qui concerne la jante de concept, le studio d'observation, le gabarit du jour 1 et les paquets de secours n'est plus à jour.

Vous avez répondu le 2 décembre aux 17 questions de la [première synthèse](TRL01-synthese-preparation-2026-12-01.md). Les six sessions de chapitre ont ensuite révisé leur plan et leur texte. La session principale a réécrit le cadre commun, relayé les faits partagés et tranché les points nouveaux. Une relecture croisée a relevé 25 écarts entre chapitres, tous arbitrés et renvoyés aux chapitres.

Tout reste à relire et à valider.
- Rien n'est commité.
- Aucun déroulé formateur n'a été produit.
- Unreal Engine n'a pas été lancé.
- Aucune ressource n'a été téléchargée pour la formation.

## Ce qui est livré

| Chapitre | Jour | Sections | Quiz | Figures | Plan | Texte |
|---|---|---|---|---|---|---|
| 1 · Découverte et prise en main | 1 (7 h) | 8 | 11 | 51 | [plan](TRL01-plan-chap1.md) | [texte](../TRL01-SU-26v01_chap1_decouverte_prise_en_main.md) |
| 2 · Ingestion et géométrie | 2 (7 h) | 4 | 14 | 50 | [plan](TRL01-plan-chap2.md) | [texte](../TRL01-SU-26v01_chap2_ingestion_geometrie.md) |
| 3 · Matériaux PBR | 3 (7 h) | 5 | 16 | 50 | [plan](TRL01-plan-chap3.md) | [texte](../TRL01-SU-26v01_chap3_materiaux_pbr.md) |
| 4 · Éclairage Lumen et mise en scène | 4 (7 h) | 7 | 18 | 63 | [plan](TRL01-plan-chap4.md) | [texte](../TRL01-SU-26v01_chap4_eclairage_mise_en_scene.md) |
| 5 · Caméras et traitement de l'image | 5, matin (3 h 30) | 6 | 13 | 40 | [plan](TRL01-plan-chap5.md) | [texte](../TRL01-SU-26v01_chap5_cameras_traitement_image.md) |
| 6 · Animation et export HD | 5, après-midi (3 h 30) | 5 | 13 | 28 | [plan](TRL01-plan-chap6.md) | [texte](../TRL01-SU-26v01_chap6_animation_export_hd.md) |
| **Total** | 35 h | 35 | 85 | 282 | | |

S'y ajoutent :
- **[la consigne de préparation du poste](../TRL01-preparation-poste.md),** nouvelle. Elle sert au formateur qui prépare des postes de l'organisme, et à l'apprenant qui prépare le sien ;
- **[le découpage v2](TRL01-decoupage-formation.md),** le cadre commun. Il porte 24 décisions numérotées et la liste de vos réponses.

## Ce qui change avec vos réponses

### La Yaris remplace la trottinette
- **Vos données sont sur le poste,** dans `_resources/yaris_data_src/`. La session du chapitre 2 les a inventoriées en lecture seule :
  - des FBX de Maya 2022, en centimètres, avec l'axe vertical en Y ;
  - 10,6 millions de triangles, dont 3,5 pour un intérieur complet ;
  - environ 1 590 pièces et 150 matériaux, nommés par les codes du constructeur ;
  - aucune UV exploitable, et tous les pivots à l'origine.
- **Ces données sont protégées.**
  - Le dossier est ajouté au `.gitignore`, car le dépôt est public et plusieurs fichiers dépassent la limite de GitHub. Le dossier de sortie des futurs scripts y est aussi.
  - Les numéros de pièce et les codes de matériaux n'apparaissent dans aucun contenu.
- **Un script Blender les préparera,** spécifié dans le plan du chapitre 2 mais pas encore écrit. Il produira :
  - un acteur et un maillage par grande pièce : carrosserie, garnitures, vitrages, phares, feux, intérieur ;
  - quatre roues avec leur pivot au centre, et les freins qui tournent avec elles ;
  - des emplacements de matériaux aux noms de la formation ;
  - des UV et des textures sur le seul pneu ;
  - des fichiers « à diagnostiquer » et une roue en USD.

  Ce contrat est la décision 14 du découpage.
- **Les cotes sont mesurées,** et non plus supposées : 3 942 × 1 745 × 1 483 mm, des roues de 622 mm. La voiture n'est pas centrée sur l'origine : l'avant dépasse davantage que l'arrière.
- **Le marquage du pneu :** une marque inventée, « TRL Touring », et la mention « OUTSIDE » à la place d'une flèche de rotation. Le même pneu, tourné de 180° du côté droit, aurait montré une flèche à l'envers.

### Les données CAO
- **STEP :** une jante de concept, dessinée pour la formation par un script build123d, aux cotes du pneu de la Yaris.
  - Elle est importée, retessellée, puis réimportée en version 2 au chapitre 2.
  - Elle est montée ensuite sur les quatre roues, et reste sur la voiture toute la semaine.
  - Au chapitre 3, elle sert d'exemple type du matériau triplanaire sur une pièce sans UV.
- **CATIA :** la pièce d'essai CTC-02 du NIST, en CATIA V5-6R2019, avec son STEP. La page du NIST les déclare utilisables sans restriction, et demande à être cité. Datasmith d'UE 5.8 lit CATIA V5 jusqu'à R2024.
- **Le défi ★★ du chapitre 2 :** l'assemblage FTC-07 à 10 du NIST, en STEP, à la place de la liseuse.
- **Alias :** un créneau de 10 minutes « à la demande » au chapitre 2. Sinon, ce temps sert aux données des apprenants ou au défi.

### Les conditions de la salle
- **Un apprenant seul :** chaque activité collective a sa variante, qu'il s'agisse du tour de table, d'une revue ou de la galerie.
- **L'AZERTY :** la réaffectation de la navigation en `Z` `Q` `S` `D` est une recette pour tous, au jour 1.
- **Les comptes Epic sont personnels,** et Fab se teste avant le jour 1.
- **Les logiciels d'appoint :** Affinity (gratuit, avec un compte Canva) ou GIMP, et DJV ou Blender pour les EXR.
- **Les rendus en séance sont courts :** une séquence de 6 secondes, réglée pour 10 minutes de calcul au plus. Les versions longues se calculent le soir ou après la formation.

### Les chapitres, en bref
- **Chapitre 1 :** le gabarit d'encombrement de la Yaris, aux cotes mesurées.
- **Chapitre 2 :** l'import de la Yaris tourne pendant la pause du matin. Le nettoyage passe par le *Modeling Mode* : pivot, normales, transformations.
- **Chapitre 3 :**
  - **les fonctions triplanaires** sont fournies, construites « à découvert », avec une lecture guidée de 10 minutes ;
  - **les matériaux de la voiture :** un rouge cerise en peinture multicouche, de l'usure en bas de caisse, de la poussière de frein, du carbone sur le cache-moyeu, et des marquages fictifs en décal ;
  - **le pneu en UV** garde ses 30 minutes, et Substrate ses 20.
- **Chapitre 4 :**
  - **le studio :** une grande source de lumière au-dessus et deux bandes pour les reflets ;
  - **l'extérieur :** la Yaris garée au bord d'un parc, avec un décor Megascans et des arbres dispersés par PCG ;
  - **les émissifs :** un groupe « 7 Emission » ajouté au master du chapitre 3 ;
  - **en fin d'atelier,** une capture de 5 minutes, sans export.
- **Chapitre 5 :**
  - **quatre caméras :** héros, détail sur la jante de concept, profil, situation ;
  - **la caméra héros** est cadrée par le calcul pour garder la voiture entière pendant le quart de tour du chapitre 6.
- **Chapitre 6 :**
  - **la séquence :** la voiture fait un demi-tour, les roues tournent, puis un travelling suit ;
  - **le niveau 2,** en défi : la voiture roule, avec des roues synchronisées ;
  - **quatre livrables,** et d'autres en paliers, dont une image héros dans le studio d'observation.

## Mes avis sur les points que vous m'avez laissés

- **Le fond du studio d'observation : un cyclo gris neutre,** éclairé par une HDRI de studio de Poly Haven (CC0) et par une grande boîte à lumière. Après votre second tour, l'HDRI retenue est *white_home_studio*, au plafond clair. Une carrosserie se lit par ses reflets, que seule une HDRI de studio donne ; un fond neutre ne fausse ni les couleurs ni le contraste. Une case « qualité haute » le règle pour le rendu final.
- **Pas de Fab au chapitre 3.** La journée est déjà dense, et nos textures CC0 suffisent. Fab arrive au chapitre 4, où le décor en a besoin.
- **Pas d'exposition physique au chapitre 4.** Pour juger une lumière, il faut une exposition qui ne bouge pas. Le chapitre 4 éclaire déjà en unités physiques, donc le chapitre 5 n'a rien à rééclairer : il remplace la compensation par les réglages de l'appareil.
- **La capture du chapitre 4,** comme vous le suggériez : 5 minutes en fin d'atelier, avec *High Resolution Screenshot* réglé par défaut. Ses réglages restent au chapitre 6.

## Votre second tour de réponses, et ce qu'il a changé

Vos réponses sont dans le découpage, section « Les réponses du formateur, second tour ». Les six chapitres les ont appliquées.

- **Les données de la Yaris : confirmées.**
  - Le script part des FBX sources, et non du fichier « CMFTool ».
  - `RE` signifie « remontage » : le script élimine les doublons entre `RE/` et les fichiers isolés, et produit un rapport hors du dépôt.
- **La diffusion de la Yaris : jamais sur un dépôt public.** Les fichiers qui la contiennent deviennent des archives 7z chiffrées en AES-256, noms de fichiers compris :
  - au chapitre 2, une seule archive, `TRL01_ch2_yaris.7z`, avec le FBX, les fichiers à diagnostiquer et la roue USD ;
  - les paquets de secours des chapitres 3 à 6, et le corrigé final.

  Le mot de passe est unique pour la semaine, donné en séance, et écrit nulle part. Les textes donnent la recette d'extraction avec 7-Zip, que la consigne de préparation fait installer. Les images calculées du corrigé restent publiques : ce sont des rendus, pas les données.
- **Les choix validés :**
  - les emblèmes ;
  - « TRL Touring » et « OUTSIDE » ;
  - la jante de concept et les pièces du NIST ;
  - le rouge cerise et le carbone sur le seul cache-moyeu ;
  - les arbres Megascans, avec les arbres PCG en repli ;
  - les phares IES en défi ;
  - l'image de détail en JPG ;
  - le partage des versions longues par Google Drive.
- **L'HDRI du studio d'observation : *white_home_studio*,** avec *white_studio_05* en repli. Vous vouliez un environnement clair. J'ai comparé les aperçus de Poly Haven : les deux *studio_small* ont un plafond sombre, qui se refléterait sur le toit et le capot. *white_home_studio* a un plafond blanc, une grande boîte à lumière, et un rideau sombre qui donne du contraste aux flancs.
- **La DLL d'Alias** (lu dans le code de Datasmith d'UE 5.8) :
  - Datasmith ne charge que `libalias_api.dll` et ses dépendances, dans le même dossier ;
  - il la cherche dans le dossier de la variable de console `WireTranslator.Binary.Directory`, sinon dans le `PATH` ;
  - il accepte les versions d'Alias 2022.2 à 2026.0 ;
  - se passer d'installer Alias est donc techniquement possible. Mais cette DLL est un logiciel d'Autodesk, couvert par la licence d'Alias, et la copier hors d'une installation sous licence demande l'accord d'Autodesk. La voie sans Alias reste l'export STEP.
- **Le libellé de 7-Zip** est le même dans les six chapitres : clic droit > *7-Zip* > *Extraire les fichiers...*, sous *Afficher d'autres options* dans Windows 11.

### Le dossier Google Drive de la formation (validé, organisation proposée)
Vous créez un dossier Google Drive pour la formation, avec les archives protégées d'un côté et le dépôt des apprenants de l'autre. Ma proposition est dans le découpage, « L'hébergement » :
- **un dossier racine,** `TRL01_Formation_Unreal_Imagerie/`, privé ;
- **`01_Archives_protegees/`,** partagé par lien en lecture. Son lien, le même d'une session à l'autre, remplacera le lien provisoire des textes ;
- **`02_Depots_apprenants/`,** privé, avec un sous-dossier par session (`AAAA-MM_<lieu ou client>/`). Son lien, en modification, est donné en séance et fermé après les dépôts.

Les noms sont sans accent ni espace. Reste à vérifier : le dépôt demande sans doute un compte Google à l'apprenant.

### Les captures de la jante et des pièces du NIST (faites)
Elles sont dans [`apercus/`](apercus/) : des rendus Blender des fichiers réels, pas encore dans Unreal Engine.
- **La jante de concept, redessinée** sur votre modèle Toyota, pour un rendu « top qualité ».
  - Le dessin : cinq branches torsadées et fourchues, en bi-ton (corps noir brillant, faces usinées, facettes noires creusées), cinq écrous, un cache-moyeu, réinterprétée en 15 pouces.
  - La v2 ouvre davantage les fourches, creuse les facettes, et ajoute un anneau d'accent sur le rebord.
  - Le script `tool/exercices_ch2/jante_concept.py` produit les deux STEP, valides. Les pièces sont `Voile` (noir), `Voile_Usine` (faces usinées), `Ecrous` (cinq), `Cache_Moyeu`, `Valve`, et `Anneau` en v2.
  - Il tourne dans un environnement à part, `C:\Workspace\tools\py313-cad`, créé à partir du Python 3.13 de Blender, car build123d ne s'installe pas sur le Python 3.15 du poste.
  - Comme le dessin vient d'un modèle Toyota, ses STEP rejoignent l'archive protégée du chapitre 2 (par délégation).
  - Restent à faire : écrire le STEP en AP242, vérifier l'import dans Unreal Engine, et vérifier le nombre de goujons de la Yaris (la jante a cinq écrous, comme le modèle).
- **Les pièces du NIST :** CTC-02 est un carter usiné d'environ 68 × 86 × 40 cm. Les FTC-07 à 10 sont conçues pour s'assembler, mais chaque fichier a son propre repère : elles arrivent séparées à l'import, et le défi ★★ du chapitre 2 ne demande plus de les assembler.

## À vérifier dans l'éditeur UE 5.8

Chaque plan finit par sa liste, de 15 à 26 points. Les plus importants :
- **l'import de la Yaris :** sa durée et la mémoire qu'il demande, pour 10 millions de triangles avec Nanite (chapitre 2) ;
- **le signe des axes :** la roue avant gauche tombe-t-elle en Y négatif, depuis Blender comme depuis le STEP de la jante ? (chapitre 2) ;
- **le sens des roues :** −360° par tour fait-il bien avancer la voiture ? (chapitres 1, 2 et 6) ;
- ***Apply Physical Camera Exposure*** dans le volume hérité de `Main` (chapitres 3 à 5) ;
- ***Emissive Color*** sur un master en *Clear Coat* sous Substrate (chapitre 4) ;
- **l'ordre des volumes** dans *Quick Render* et la Movie Render Queue, pour le studio d'observation (chapitre 6) ;
- **les temps de rendu :** 10 minutes au plus par apprenant, sur un poste RTX (chapitre 6) ;
- **le côté ouvert du cyclo,** et le recul réel des caméras (chapitres 4 et 5).

Le connecteur MCP d'Unreal Engine pourrait servir à ces vérifications : c'est à discuter avec vous.

## Ce qui n'est pas fait

- **Les captures :** les 282 figures sont des emplacements réservés. Chaque plan décrit les siennes.
- **Les fichiers d'exercice :**
  - les scripts de préparation de la Yaris et de la jante sont spécifiés, mais pas écrits ;
  - les paquets ne sont pas produits ;
  - les archives protégées de la Yaris attendent votre dossier Google Drive, et le mot de passe de la semaine reste à choisir.
- **L'intégration dans l'application :** les points clés de `course_data.dart` et la conversion des textes en Dart.
- **Le commit.**

## Prochaines étapes proposées

1. **Votre relecture :** le découpage d'abord, puis les plans et les textes.
2. **Vos réponses aux questions qui restent :** l'hébergement Google Drive et les captures.
3. **Les corrections,** par chapitre, dans les sessions qui ont le contexte.
4. **Le commit** des plans, des textes, de la consigne et du `.gitignore`.
5. **La production :**
   - écrire et lancer les scripts de préparation de la Yaris et de la jante ;
   - faire les vérifications dans l'éditeur ;
   - faire les captures ;
   - avec la question du MCP d'Unreal Engine.
6. **L'intégration dans l'application :** les points clés de `course_data.dart`, puis la conversion en Dart.
