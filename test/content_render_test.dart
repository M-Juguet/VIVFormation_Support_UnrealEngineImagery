import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';

import 'package:viv_support_unreal_imagery/core/data/course_data.dart';
import 'package:viv_support_unreal_imagery/core/models/content_module.dart';
import 'package:viv_support_unreal_imagery/core/widgets/content_module_renderer.dart';

/// Chaque module des chapitres rédigés s'affiche sans erreur, images absentes comprises
/// (elles s'affichent « Capture à venir »).
void main() {
  for (final chapter in CourseData.chapters.where((c) => !c.isInPreparation)) {
    testWidgets('le ${chapter.shortLabel} s\'affiche sans erreur', (tester) async {
      tester.view.physicalSize = const Size(1600, 1200);
      tester.view.devicePixelRatio = 1.0;
      addTearDown(tester.view.reset);

      for (final module in chapter.modules) {
        await tester.pumpWidget(
          MaterialApp(
            home: Scaffold(
              body: SingleChildScrollView(child: ContentModuleRenderer(module: module)),
            ),
          ),
        );
        await tester.pump();
        expect(tester.takeException(), isNull, reason: module.id);
      }
    });
  }

  test('les figures pointent vers assets/images et portent un numéro de figure', () {
    for (final chapter in CourseData.chapters) {
      for (final module in chapter.modules) {
        final (path, caption) = switch (module) {
          SideBySideModule m => (m.imagePath, m.caption),
          FullMediaModule m => (m.imagePath, m.caption),
          _ => (null, null),
        };
        if (path == null) continue;
        expect(path.startsWith('assets/images/'), isTrue, reason: module.id);
        expect(caption?.startsWith('Figure ${chapter.number}.'), isTrue, reason: '${module.id} : $caption');
      }
    }
  });
}
