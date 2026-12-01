import 'package:flutter/material.dart';

import '../../core/widgets/chapter_scaffold.dart';

class Chapter6Screen extends StatelessWidget {
  final String? targetModuleId;

  const Chapter6Screen({
    super.key,
    this.targetModuleId,
  });

  @override
  Widget build(BuildContext context) {
    return ChapterScaffold.forRoute('/chapter-6', targetModuleId: targetModuleId);
  }
}
