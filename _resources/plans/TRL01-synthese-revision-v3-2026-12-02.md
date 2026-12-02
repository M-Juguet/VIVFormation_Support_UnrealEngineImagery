# TRL01 · Synthèse de la version 3.1, 3 décembre 2026

**Ce que vous avez décidé :**
- **le 2 décembre au soir (version 3) :** recentrer la formation sur votre projet *CarRendering* et la ConceptCar d'Epic. La Yaris passe en mise en situation ; la jante de concept et la Julietta sont écartées ;
- **le 3 décembre (version 3.1) :**
  - un projet de base **remasterisé**, reconstruit à neuf avec les données d'UE 5.8 ;
  - des **cadrages de qualité photographique** ;
  - l'objectif de rendus photoréalistes de très grande qualité. La Yaris parachève la formation sur une donnée de production réelle.

**Ce qui a été fait :**
- la session principale a réécrit le [découpage](TRL01-decoupage-formation.md) et la recette du projet de base, `tool/production/recette_projet_base.md` ;
- les six sessions de chapitre ont révisé leur plan et leur texte ;
- les faits découverts en route ont été arbitrés et relayés au fil de l'eau ;
- la cohérence entre chapitres a été vérifiée : les anciens termes, les paquets de secours, les noms partagés, le décompte des figures.

**Tout reste à relire et à valider :**
- rien n'est commité ;
- aucun déroulé formateur n'a été produit ;
- Unreal Engine n'a pas été lancé, et votre projet n'a été lu qu'en lecture seule ;
- la recette du projet de base n'est pas encore déroulée.

## Ce qui est livré

| Chapitre | Sections | Quiz | Figures | Figures de la Yaris | Mise en situation sur la Yaris |
|---|---|---|---|---|---|
| 1 · Découverte et prise en main | 8 | 11 | 50 | 0 | Aucune |
| 2 · Ingestion et géométrie | 4 | 14 | 49 | 6 | Les fichiers à diagnostiquer, puis l'atelier d'import (65 min) |
| 3 · Matériaux PBR | 6 | 18 | 52 | 4 | La bibliothèque, les plaques, la jante usinée et le pneu en UV (90 min) |
| 4 · Éclairage et mise en scène | 7 | 18 | 67 | 3 | Les émissifs (30 min) ; en défi, les faisceaux IES des phares |
| 5 · Caméras et traitement de l'image | 8 | 16 | 48 | 1 | Les caméras posées sur la Yaris (12 min) |
| 6 · Animation et export | 5 | 15 | 30 | 1 | Les roues qui tournent (20 min) ; en défi, la voiture qui roule |
| **Total** | **38** | **92** | **296** | **15** | |

Chaque journée tient dans sa durée : 6 h 30 de contenu, et 3 h 30 pour chacun des chapitres 5 et 6. Les plans portent l'en-tête « Plan v3.1 du 3 décembre 2026, projet de base remasterisé ». Les figures sont des emplacements réservés, identiques entre plan et texte.

## Le projet de base remasterisé

| | La référence, *CarRendering* (UE 5.3) | Le projet de base, `TRL01_Imagerie` (UE 5.8) |
|---|---|---|
| Origine | Projet du formateur, créé sous UE 5.3 | Construit à neuf depuis *Automotive > Blank* (*MFG Blank*), le modèle d'Epic pour l'automobile |
| Réglages | Lumen, Substrate désactivé | Ceux d'Epic pour l'automobile : réflexions calculées par impact, verres de qualité, Substrate, Path Tracing |
| Voiture | Une copie plus ancienne de la ConceptCar (UE 5.3, 3,67 m, quatre emplacements), tournée de 90° | La ConceptCar d'UE 5.8 (4,39 m, cinq emplacements, sans Nanite, vitres opaques), **sans rotation**, l'avant vers +X, comme la Yaris |
| Mur | Le vôtre : un carré fermé à coins arrondis | Le même, repris |
| Ciel | Le ciel clair de l'éditeur, en basse définition, sans exposition physique | Une HDRI de jour : `ostrich_road_4k`, livrée avec le moteur, à valider à l'écran |
| Exposition | Manuelle, non physique, *Middle Grey Bias* à 10 | Physique, de plein jour (compensation vers −4) ; exposition locale neutre, ajustée sans effet « HDR » |
| Textures | Megascans (Fab, non redistribuables) | CC0, à choisir ensemble |
| Plugins au jour 1 | — | Seul *USD Importer* s'active : les plugins Datasmith sont déjà là |

**Le paquet :** `TRL01_ch1_projet.zip`, une dizaine de mégaoctets, sans contenu d'Epic ni de Fab. Chaque apprenant y copie la ConceptCar depuis son projet *Photo Studio* avant le jour 1.

## Les images de la semaine

Le chapitre 5 a conçu des images composées, chacune avec son intention, et enseigne la composition dans une nouvelle section, « Composer une image ».

| Image | L'intention | Focale |
|---|---|---|
| Héros (16:9) | Trois quarts avant gauche, caméra basse (55 cm), depuis la diagonale du plateau, à 11,5 m. La voiture remplit les trois quarts du cadre, décalée à droite, l'avant ouvert sur l'espace libre ; les deux pans du mur filent vers le coin derrière elle ; le ciel occupe le quart haut | 70 mm |
| Détail (1:1) | La roue avant gauche au premier plan, la ligne du flanc qui file, floue, vers l'arrière | 100 mm à f/2,8 |
| Profil (16:9) | Le flanc gauche, à hauteur de caisse, un tiers d'air devant la voiture, le sommet du mur comme horizon | 40 mm (le recul est limité à 8,5 m) |
| Situation (16:9) | Au parc, depuis le signet du chapitre 4 | 35 mm |
| Défis | Une vue zénithale (la voiture inscrite dans le carré du mur), un trois quarts arrière en contre-jour, votre format 2,39:1, le suivi de mise au point | — |

Les autres choix liés à ces images :
- **le soleil de l'HDRI :** devant la voiture, un peu sur sa droite, à 30 à 35° de hauteur. La face avant, le capot et le toit sont au soleil ; le flanc gauche, côté caméra, est dans une ombre douce ;
- **l'exposition :** chaque caméra est un vrai appareil en plein jour, par exemple f/8, 1/250 s, ISO 100 ;
- **la séquence animée** a ses propres caméras, au chapitre 6 : la caméra de tournette en 50 mm, qui garde la voiture entière, et un travelling le long du flanc.

## Les décisions prises par délégation, à confirmer

1. **La voiture alignée sur X,** et non tournée de 90° comme dans votre projet : dans un projet neuf, c'est plus simple pour tous. Votre mur étant carré, la composition ne change pas.
2. **L'exposition de plein jour** sur le plateau (compensation vers −4). Chaque caméra met sa propre compensation à 0 et prend des réglages d'appareil réels.
3. **L'HDRI livrée avec le moteur,** pour un paquet léger. La hauteur de son soleil compte dans le choix.
4. **Le changement d'HDRI** du chapitre 4 se fait dans une copie du plateau.
5. **Des garde-fous :** la qualité de rendu, baissée pour travailler, est remise avant la fin du jour 4 et vérifiée avant chaque rendu.
6. **Le Path Tracer,** votre méthode pour les images fixes : une démonstration et un défi en séance (1080p), et la 4K hors séance.
7. **La séquence de la Yaris** tient en un plan, avec ses roues qui tournent ; le travelling devient un défi.
8. **L'archive protégée** s'ouvre dès le matin du jour 2 : les fichiers de diagnostic viennent de la Yaris.

## Vos questions

1. **Le soleil de l'image héros,** devant la voiture et un peu sur sa droite, haut de 30 à 35° : vous convient-il ? On le confirmera à l'écran pendant la recette.
2. **L'image héros à 70 mm,** qui remplit le cadre, ou à 50 mm, avec la voiture sur un tiers ? Le chapitre 5 propose 70 mm, et garde 50 mm en défi. Je recommande 70 mm : la focale longue flatte les proportions, et c'est le choix d'un photographe automobile.
3. **Pendant la recette,** deux choix restent à faire ensemble à l'écran : l'HDRI et les textures du décor.

## À vérifier dans l'éditeur

Chaque plan en liste entre 20 et 36. Les principaux :
- **la voiture et le mur :**
  - l'axe avant de la ConceptCar (vers +X ?), sa teinte réelle (la vignette est dorée, mais la couleur réglée est un bleu) et l'absence d'habitacle ;
  - le mur : le rayon de ses coins, et le recul sur la diagonale (11,5 m sont prévus) ;
- **le ciel :** l'HDRI, la hauteur de son soleil et son intensité de jour ;
- **les repères de composition** de la vue cinématique : leur libellé exact ;
- **les temps de rendu** sur un poste RTX : la file de séance et le défi au Path Tracer, 10 minutes au plus.

## Ce qui n'est pas fait

- **Le projet de base :** la recette n'est pas déroulée, par le MCP Unreal avec vous, donc `TRL01_ch1_projet.zip` n'existe pas encore.
- **Les données et les paquets :** les scripts de production (préparation de la Yaris, emballage des paquets) ne sont pas écrits, et 7-Zip n'est pas installé sur ce poste.
- **Les captures :** les 296 figures sont des emplacements réservés.
- **L'application :** l'intégration dans `course_data` n'est pas faite. Les ancres changent au chapitre 3 (une 6ᵉ section) et au chapitre 5 (8 sections, renumérotées).
- **Hors de cette phase :** aucun commit et aucun déroulé formateur, comme convenu.

## Prochaines étapes proposées

1. **Vos réponses** aux deux questions ci-dessus.
2. **La recette du projet de base,** déroulée par le MCP Unreal. Elle comprend la validation à l'écran du plateau, du ciel et des textures. Les valeurs relevées seront reportées dans le découpage et dans les chapitres.
3. **La relecture des textes,** puis le commit, à votre demande.
4. **La production :** les scripts, les paquets, les captures et l'intégration dans l'application.
