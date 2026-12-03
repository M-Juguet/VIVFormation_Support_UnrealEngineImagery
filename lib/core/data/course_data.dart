import 'package:flutter/widgets.dart';
import 'package:lucide_icons_flutter/lucide_icons.dart';

import '../models/content_module.dart';
import 'chapter1_data.dart';
import 'chapter2_data.dart';
import 'chapter3_data.dart';
import 'chapter4_data.dart';
import 'chapter5_data.dart';
import 'chapter6_data.dart';

/// Nombre de chapitres de la formation publiés dans l'application : les suivants s'affichent
/// « En préparation », sans contenu ni points clés. Tous par défaut (développement, tests) ;
/// une version de diffusion le fixe à la compilation, par exemple
/// `--dart-define=TRL01_CHAPITRES_PUBLIES=1` (voir `tool/build_release.ps1`).
const int chapitresPublies = int.fromEnvironment('TRL01_CHAPITRES_PUBLIES', defaultValue: 99);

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

  /// Contenu rédigé du chapitre, publié ou non.
  final List<ContentModule> _modules;

  /// Points clés rédigés, publiés ou non.
  final List<ChapterPoint> _points;

  /// Le chapitre est-il publié dans cette version de l'application (voir [chapitresPublies]) ?
  bool get isPublished => section != CourseSection.formation || number <= chapitresPublies;

  /// Contenu du chapitre. Vide : le chapitre s'affiche « en préparation ».
  List<ContentModule> get modules => isPublished ? _modules : const [];

  /// Points clés présentés sur l'écran Programme.
  List<ChapterPoint> get points => isPublished ? _points : const [];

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
    required List<ContentModule> modules,
    List<ChapterPoint> points = const [],
    this.baseContentPending = false,
  })  : _modules = modules,
        _points = points;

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
  // Les points clés sont les sections de chaque chapitre (ancres `chN_secX_title`), dans l'ordre du texte :
  // `tool/convertir_chapitres.py` les affiche à chaque conversion.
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
        ChapterPoint(label: 'Du lanceur au projet de la semaine', targetModuleId: 'ch1_sec1_title'),
        ChapterPoint(label: 'Le temps réel au service de l\'image', targetModuleId: 'ch1_sec2_title'),
        ChapterPoint(label: 'L\'interface de l\'éditeur', targetModuleId: 'ch1_sec3_title'),
        ChapterPoint(label: 'Naviguer dans la vue 3D', targetModuleId: 'ch1_sec4_title'),
        ChapterPoint(label: 'Configurer le projet pour l\'imagerie', targetModuleId: 'ch1_sec5_title'),
        ChapterPoint(label: 'Ranger le projet : Content Browser, niveaux et nomenclature', targetModuleId: 'ch1_sec6_title'),
        ChapterPoint(label: 'Placer et manipuler des objets', targetModuleId: 'ch1_sec7_title'),
        ChapterPoint(label: 'Atelier : la mise en place sur le plateau', targetModuleId: 'ch1_sec8_title'),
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
        ChapterPoint(label: 'Import polygonal : FBX et USD', targetModuleId: 'ch2_sec1_title'),
        ChapterPoint(label: 'Import CAO avec Datasmith', targetModuleId: 'ch2_sec2_title'),
        ChapterPoint(label: 'Nettoyage : hiérarchie, réparations et fusions', targetModuleId: 'ch2_sec3_title'),
        ChapterPoint(label: 'Nanite et pièces transparentes', targetModuleId: 'ch2_sec4_title'),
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
        ChapterPoint(label: 'Canaux PBR, master material et Material Instances', targetModuleId: 'ch3_sec1_title'),
        ChapterPoint(label: 'Finitions en projection triplanaire', targetModuleId: 'ch3_sec2_title'),
        ChapterPoint(label: 'Décals et masques d\'usure', targetModuleId: 'ch3_sec3_title'),
        ChapterPoint(label: 'Matériaux complexes : peinture multicouche, métal brossé, verre', targetModuleId: 'ch3_sec4_title'),
        ChapterPoint(label: 'Aperçu de Substrate', targetModuleId: 'ch3_sec5_title'),
        ChapterPoint(label: 'Mise en situation : la Yaris habillée', targetModuleId: 'ch3_sec6_title'),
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
        ChapterPoint(label: 'Le plateau : Lumen, l\'exposition et l\'éclairage par image', targetModuleId: 'ch4_sec1_title'),
        ChapterPoint(label: 'Le soleil : Sun & Sky au bord du parc', targetModuleId: 'ch4_sec2_title'),
        ChapterPoint(label: 'Le décor du parc : Fab, Megascans et dispersion PCG', targetModuleId: 'ch4_sec3_title'),
        ChapterPoint(label: 'Le studio : le cyclo et les Rect Lights', targetModuleId: 'ch4_sec4_title'),
        ChapterPoint(label: 'Les profils IES : des halos sur le fond courbe', targetModuleId: 'ch4_sec5_title'),
        ChapterPoint(label: 'Un émissif de studio, puis votre studio', targetModuleId: 'ch4_sec6_title'),
        ChapterPoint(label: 'Mise en situation : les émissifs de la Yaris', targetModuleId: 'ch4_sec7_title'),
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
        ChapterPoint(label: 'Cine Camera : objectifs, capteurs, profondeur de champ', targetModuleId: 'ch5_sec1_title'),
        ChapterPoint(label: 'Composer une image', targetModuleId: 'ch5_sec2_title'),
        ChapterPoint(label: 'Exposition : ISO, vitesse, ouverture', targetModuleId: 'ch5_sec3_title'),
        ChapterPoint(label: 'Étalonnage dans le Post Process Volume', targetModuleId: 'ch5_sec4_title'),
        ChapterPoint(label: 'Courbe de ton et LUT', targetModuleId: 'ch5_sec5_title'),
        ChapterPoint(label: 'Effets d\'optique', targetModuleId: 'ch5_sec6_title'),
        ChapterPoint(label: 'Atelier : quatre images prêtes à calculer', targetModuleId: 'ch5_sec7_title'),
        ChapterPoint(label: 'Mise en situation : les caméras sur la Yaris', targetModuleId: 'ch5_sec8_title'),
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
        ChapterPoint(label: 'Valider les angles : High Resolution Screenshot', targetModuleId: 'ch6_sec1_title'),
        ChapterPoint(label: 'La Level Sequence et le Sequencer', targetModuleId: 'ch6_sec2_title'),
        ChapterPoint(label: 'Animer caméras et éléments', targetModuleId: 'ch6_sec3_title'),
        ChapterPoint(label: 'Movie Render Queue : images fixes et séquences HD', targetModuleId: 'ch6_sec4_title'),
        ChapterPoint(label: 'Passes de rendu, livraison, galerie et bilan', targetModuleId: 'ch6_sec5_title'),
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
