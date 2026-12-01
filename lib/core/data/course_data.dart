import 'package:flutter/widgets.dart';
import 'package:lucide_icons_flutter/lucide_icons.dart';

import '../models/content_module.dart';
import 'chapter1_data.dart';
import 'chapter2_data.dart';
import 'chapter3_data.dart';
import 'chapter4_data.dart';
import 'chapter5_data.dart';
import 'chapter6_data.dart';

/// Section de la barre latérale à laquelle appartient un chapitre : les bases, la formation, puis
/// « Pour aller plus loin », les défis facultatifs hors programme.
enum CourseSection { bases, formation, plusLoin }

/// Point clé du programme, lien direct vers une section d'un chapitre.
class ChapterPoint {
  final String label;
  final String targetModuleId;

  const ChapterPoint({
    required this.label,
    required this.targetModuleId,
  });
}

/// Description complète d'un chapitre du support.
///
/// C'est la **seule source** des titres, objectifs, icônes, routes et contenus :
/// la navigation, le tableau de bord, le programme, la recherche et les signets
/// la lisent toutes. Ajouter ou renommer un chapitre se fait ici.
class CourseChapter {
  /// Route GoRouter du chapitre (ex. `/chapter-1`).
  final String route;

  /// Index de la branche dans le `StatefulShellRoute` (voir `app_router.dart`).
  final int branchIndex;

  final CourseSection section;

  /// Numéro affiché : 1 à 6 pour la formation ; 101, 102… pour d'éventuelles bases ; 1, 2… pour les défis.
  final int number;

  /// Libellé court de la barre latérale et de l'en-tête.
  final String navLabel;

  /// Titre complet du chapitre.
  final String title;

  /// Objectif du chapitre, à l'infinitif.
  final String objective;

  final IconData icon;

  /// Contenu du chapitre. Vide : le chapitre s'affiche « en préparation ».
  final List<ContentModule> modules;

  /// Points clés présentés sur l'écran Programme.
  final List<ChapterPoint> points;

  /// Le contenu de base manque encore, mais le chapitre a déjà des modules (un défi
  /// facultatif, par exemple) : il s'ouvre, et garde son badge « En préparation ».
  final bool baseContentPending;

  const CourseChapter({
    required this.route,
    required this.branchIndex,
    required this.section,
    required this.number,
    required this.navLabel,
    required this.title,
    required this.objective,
    required this.icon,
    required this.modules,
    this.points = const [],
    this.baseContentPending = false,
  });

  bool get isBasics => section == CourseSection.bases;

  /// Un défi de la rubrique « Pour aller plus loin » : facultatif, hors du parcours et de la progression.
  bool get isChallenge => section == CourseSection.plusLoin;

  bool get isInPreparation => modules.isEmpty;

  /// Badge « En préparation » du tableau de bord et du Programme.
  bool get showsPreparationBadge => isInPreparation || baseContentPending;

  /// « Basics 101 », « Chapitre 1 » ou « Défi 1 ».
  String get shortLabel => isBasics ? 'Basics $number' : (isChallenge ? 'Défi $number' : 'Chapitre $number');

  /// Sur-titre du chapitre (à composer en capitales).
  String get overline => isBasics
      ? 'Les bases · Basics $number'
      : (isChallenge ? 'Pour aller plus loin · Défi $number' : 'Formation · Chapitre $number');
}

/// Identité de la formation et registre ordonné de ses chapitres.
class CourseData {
  CourseData._();

  static const String reference = 'TRL01';
  static const String trainingTitle = 'Initiation à Unreal Engine pour l\'imagerie';
  static const String supportName = '[SU] $trainingTitle';
  static const String trainingSummary =
      'Maîtrisez l\'ensemble du pipeline temps réel dans Unreal Engine 5 pour transformer des données 3D '
      'polygonales ou CAO industrielles complexes en visuels photoréalistes.';

  static const int dashboardBranch = 0;
  static const int programBranch = 1;
  static const int bookmarksBranch = 2;
  static const int settingsBranch = 9;

  // Les six chapitres suivent les six blocs du programme TRL01
  // (`_resources/initiation-unreal-engine-imagerie.md`), répartis sur cinq journées complètes.
  // Les points clés reprennent les points du programme ; leurs ancres (`chN_secX_title`) seront
  // confirmées par le plan de chaque chapitre.
  static const List<CourseChapter> chapters = [
    CourseChapter(
      route: '/chapter-1',
      branchIndex: 3,
      section: CourseSection.formation,
      number: 1,
      navLabel: 'Prise en main',
      title: 'Découverte d\'Unreal Engine et prise en main',
      objective:
          'Comprendre ce qui distingue le temps réel du rendu hors ligne, naviguer dans l\'interface d\'Unreal Engine, '
          'configurer un nouveau projet et organiser ses assets dans le Content Browser.',
      icon: LucideIcons.monitorPlay,
      modules: chapter1Modules,
      points: [
        ChapterPoint(label: 'Temps réel et rendu hors ligne : Lumen, Nanite', targetModuleId: 'ch1_sec1_title'),
        ChapterPoint(label: 'Interface et navigation dans la vue 3D', targetModuleId: 'ch1_sec2_title'),
        ChapterPoint(label: 'Configuration d\'un projet : plugins, unités, couleurs', targetModuleId: 'ch1_sec3_title'),
        ChapterPoint(label: 'Content Browser : arborescence et nomenclature', targetModuleId: 'ch1_sec4_title'),
      ],
    ),
    CourseChapter(
      route: '/chapter-2',
      branchIndex: 4,
      section: CourseSection.formation,
      number: 2,
      navLabel: 'Ingestion & géométrie',
      title: 'Ingestion de données et géométrie',
      objective:
          'Importer des maillages polygonaux et des données CAO industrielles en maîtrisant échelles, axes et hiérarchies, '
          'puis exploiter Nanite pour manipuler avec fluidité des géométries très denses.',
      icon: LucideIcons.boxes,
      modules: chapter2Modules,
      points: [
        ChapterPoint(label: 'Import polygonal FBX et USD : échelles, axes, pivots, normales', targetModuleId: 'ch2_sec1_title'),
        ChapterPoint(label: 'Import CAO avec Datasmith : tessellation et hiérarchies', targetModuleId: 'ch2_sec2_title'),
        ChapterPoint(label: 'Nanite et pièces transparentes', targetModuleId: 'ch2_sec3_title'),
      ],
    ),
    CourseChapter(
      route: '/chapter-3',
      branchIndex: 5,
      section: CourseSection.formation,
      number: 3,
      navLabel: 'Matériaux PBR',
      title: 'Surfaçage PBR et création de matériaux',
      objective:
          'Développer des matériaux PBR photoréalistes : un Master Material paramétrique et ses Material Instances, '
          'des projections triplanaires sans dépliage UV, des decals et des matériaux complexes.',
      icon: LucideIcons.palette,
      modules: chapter3Modules,
      points: [
        ChapterPoint(label: 'Canaux PBR, Master Material et Material Instances', targetModuleId: 'ch3_sec1_title'),
        ChapterPoint(label: 'Projections triplanaires sans dépliage UV', targetModuleId: 'ch3_sec2_title'),
        ChapterPoint(label: 'Decals et masques d\'usure', targetModuleId: 'ch3_sec3_title'),
        ChapterPoint(label: 'Matériaux complexes : Clear Coat, composites, métaux, verre', targetModuleId: 'ch3_sec4_title'),
        ChapterPoint(label: 'Aperçu de Substrate', targetModuleId: 'ch3_sec5_title'),
      ],
    ),
    CourseChapter(
      route: '/chapter-4',
      branchIndex: 6,
      section: CourseSection.formation,
      number: 4,
      navLabel: 'Éclairage Lumen',
      title: 'Éclairage temps réel et mise en scène studio ou extérieure',
      objective:
          'Concevoir des ambiances lumineuses de studio et d\'extérieur avec Lumen : soleil et ciel, HDRI, '
          'lumières rectangulaires, profils IES et matériaux émissifs.',
      icon: LucideIcons.sun,
      modules: chapter4Modules,
      points: [
        ChapterPoint(label: 'Lumen : illumination globale et qualité de scène', targetModuleId: 'ch4_sec1_title'),
        ChapterPoint(label: 'Extérieur : Sun & Sky, Sky Atmosphere, HDRI Backdrop', targetModuleId: 'ch4_sec2_title'),
        ChapterPoint(label: 'Studio produit : Rect Lights et diffusion douce', targetModuleId: 'ch4_sec3_title'),
        ChapterPoint(label: 'Profils photométriques IES', targetModuleId: 'ch4_sec4_title'),
        ChapterPoint(label: 'Matériaux émissifs : écrans, rétroéclairages, voyants', targetModuleId: 'ch4_sec5_title'),
      ],
    ),
    CourseChapter(
      route: '/chapter-5',
      branchIndex: 7,
      section: CourseSection.formation,
      number: 5,
      navLabel: 'Caméras & image',
      title: 'Caméras cinématographiques et traitement de l\'image',
      objective:
          'Réaliser un cadrage photographique avec la Cine Camera, maîtriser l\'exposition et appliquer un étalonnage '
          'professionnel avec le Post Process Volume, les LUTs et les effets optiques.',
      icon: LucideIcons.aperture,
      modules: chapter5Modules,
      points: [
        ChapterPoint(label: 'Cine Camera Actor : objectifs, capteurs, profondeur de champ', targetModuleId: 'ch5_sec1_title'),
        ChapterPoint(label: 'Exposition : ISO, vitesse, ouverture', targetModuleId: 'ch5_sec2_title'),
        ChapterPoint(label: 'Post Process Volume : étalonnage avancé', targetModuleId: 'ch5_sec3_title'),
        ChapterPoint(label: 'LUTs et courbe de ton', targetModuleId: 'ch5_sec4_title'),
        ChapterPoint(label: 'Effets optiques : Bloom, vignettage, flares, aberration', targetModuleId: 'ch5_sec5_title'),
      ],
    ),
    CourseChapter(
      route: '/chapter-6',
      branchIndex: 8,
      section: CourseSection.formation,
      number: 6,
      navLabel: 'Animation & export',
      title: 'Animation de présentation et export haute définition',
      objective:
          'Animer caméras et éléments dans le Sequencer, puis produire des images fixes et des séquences '
          'haute définition avec la Movie Render Queue et ses passes de rendu.',
      icon: LucideIcons.clapperboard,
      modules: chapter6Modules,
      points: [
        ChapterPoint(label: 'Level Sequences et Sequencer', targetModuleId: 'ch6_sec1_title'),
        ChapterPoint(label: 'Animation de caméras et d\'éléments', targetModuleId: 'ch6_sec2_title'),
        ChapterPoint(label: 'High Resolution Screenshot pour valider les angles', targetModuleId: 'ch6_sec3_title'),
        ChapterPoint(label: 'Movie Render Queue : anti-crénelage spatial et temporel', targetModuleId: 'ch6_sec4_title'),
        ChapterPoint(label: 'Export d\'images et de séquences avec passes de rendu', targetModuleId: 'ch6_sec5_title'),
      ],
    ),
  ];

  static Iterable<CourseChapter> get basics => chapters.where((c) => c.isBasics);

  static Iterable<CourseChapter> get formation => chapters.where((c) => c.section == CourseSection.formation);

  /// Les défis de « Pour aller plus loin ».
  static Iterable<CourseChapter> get challenges => chapters.where((c) => c.isChallenge);

  /// Le parcours : les bases et la formation, sans les défis. La progression se compte sur lui.
  static Iterable<CourseChapter> get core => chapters.where((c) => !c.isChallenge);

  static CourseChapter? byRoute(String route) {
    for (final c in chapters) {
      if (c.route == route) return c;
    }
    return null;
  }

  static CourseChapter byBranch(int branchIndex) =>
      chapters.firstWhere((c) => c.branchIndex == branchIndex);

  /// Les flèches « précédent » et « suivant » restent dans le groupe du chapitre : le parcours d'un
  /// côté, les défis de l'autre. Le dernier chapitre ne mène pas aux défis.
  static List<CourseChapter> _groupOf(CourseChapter chapter) =>
      (chapter.isChallenge ? challenges : core).toList();

  static CourseChapter? previousOf(CourseChapter chapter) {
    final group = _groupOf(chapter);
    final i = group.indexOf(chapter);
    return i > 0 ? group[i - 1] : null;
  }

  static CourseChapter? nextOf(CourseChapter chapter) {
    final group = _groupOf(chapter);
    final i = group.indexOf(chapter);
    return (i >= 0 && i < group.length - 1) ? group[i + 1] : null;
  }

  /// Titres des écrans hors chapitres, par index de branche.
  static String screenTitle(int branchIndex) {
    switch (branchIndex) {
      case dashboardBranch:
        return 'Tableau de bord';
      case programBranch:
        return 'Programme';
      case bookmarksBranch:
        return 'Mes signets';
      case settingsBranch:
        return 'Paramètres';
      default:
        for (final c in chapters) {
          if (c.branchIndex == branchIndex) return c.navLabel;
        }
        return '';
    }
  }
}
