import 'package:flutter_test/flutter_test.dart';

import 'package:viv_support_unreal_imagery/core/data/course_data.dart';

/// Seuls les chapitres publiés (voir `chapitresPublies`) montrent leur contenu et leurs points clés.
/// À lancer aussi avec la valeur d'une version de diffusion :
/// `flutter test --dart-define=TRL01_CHAPITRES_PUBLIES=1 test/chapitres_publies_test.dart`.
void main() {
  test('seuls les chapitres publiés ont un contenu et des points clés', () {
    for (final chapitre in CourseData.formation) {
      final publie = chapitre.number <= chapitresPublies;
      expect(chapitre.isPublished, publie, reason: chapitre.shortLabel);
      expect(chapitre.modules.isNotEmpty, publie, reason: chapitre.shortLabel);
      expect(chapitre.points.isNotEmpty, publie, reason: chapitre.shortLabel);
      expect(chapitre.isInPreparation, !publie, reason: chapitre.shortLabel);
    }
  });
}
