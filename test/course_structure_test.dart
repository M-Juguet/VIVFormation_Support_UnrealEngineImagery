import 'package:flutter_test/flutter_test.dart';

import 'package:viv_support_unreal_imagery/core/data/course_data.dart';
import 'package:viv_support_unreal_imagery/core/models/content_module.dart';

/// Structure du support : les rubriques de la barre latérale, les branches du routeur, les points
/// du Programme et la navigation entre chapitres.
void main() {
  final chapters = CourseData.chapters;

  test('la formation compte les six blocs du programme, sans bases ni défis', () {
    expect(CourseData.formation.map((c) => c.number), [1, 2, 3, 4, 5, 6]);
    expect(CourseData.formation.map((c) => c.route),
        ['/chapter-1', '/chapter-2', '/chapter-3', '/chapter-4', '/chapter-5', '/chapter-6']);
    expect(CourseData.basics, isEmpty);
    expect(CourseData.challenges, isEmpty);
    expect(CourseData.core.length, 6);
  });

  test('chaque branche est unique, hors des écrans fixes, dans l\'ordre du routeur', () {
    final branches = chapters.map((c) => c.branchIndex).toList();
    expect(branches.toSet().length, branches.length);
    for (final fixed in [
      CourseData.dashboardBranch,
      CourseData.programBranch,
      CourseData.bookmarksBranch,
      CourseData.settingsBranch,
    ]) {
      expect(branches.contains(fixed), isFalse);
    }
    expect(branches, [3, 4, 5, 6, 7, 8]);
    expect(CourseData.settingsBranch, 9);
  });

  test('les identifiants de modules sont uniques dans tout le support', () {
    final ids = [for (final c in chapters) for (final m in c.modules) m.id];
    expect(ids.toSet().length, ids.length);
  });

  test('chaque page rédigée s\'ouvre sur son titre', () {
    for (final c in chapters.where((c) => c.modules.isNotEmpty)) {
      expect(c.modules.first, isA<TitleModule>(), reason: c.route);
    }
  });

  test('chaque chapitre publié annonce ses points clés, avec des ancres de son chapitre', () {
    for (final c in chapters.where((c) => c.isPublished)) {
      expect(c.points, isNotEmpty, reason: c.route);
      for (final p in c.points) {
        expect(p.targetModuleId.startsWith('ch${c.number}_'), isTrue, reason: '${c.route} : ${p.targetModuleId}');
      }
    }
  });

  test('chaque point du Programme vise un module de son chapitre, une fois le chapitre rédigé', () {
    for (final c in chapters.where((c) => !c.isInPreparation)) {
      final ids = c.modules.map((m) => m.id).toSet();
      for (final p in c.points) {
        expect(ids.contains(p.targetModuleId), isTrue, reason: '${c.route} : ${p.targetModuleId}');
      }
    }
  });

  test('la navigation suit le parcours', () {
    final first = CourseData.byRoute('/chapter-1')!;
    final last = CourseData.byRoute('/chapter-6')!;
    expect(CourseData.previousOf(first), isNull);
    expect(CourseData.nextOf(first)?.route, '/chapter-2');
    expect(CourseData.previousOf(last)?.route, '/chapter-5');
    expect(CourseData.nextOf(last), isNull);
  });

  test('les libellés', () {
    final ch4 = CourseData.byRoute('/chapter-4')!;
    expect(ch4.shortLabel, 'Chapitre 4');
    expect(ch4.overline, 'Formation · Chapitre 4');
    expect(CourseData.screenTitle(ch4.branchIndex), 'Éclairage Lumen');
    expect(CourseData.screenTitle(CourseData.settingsBranch), 'Paramètres');
    expect(CourseData.reference, 'TRL01');
  });
}
