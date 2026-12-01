import 'package:flutter/material.dart';

import '../../core/widgets/chapter_scaffold.dart';

class Chapter5Screen extends StatelessWidget {
  final String? targetModuleId;

  const Chapter5Screen({
    super.key,
    this.targetModuleId,
  });

  @override
  Widget build(BuildContext context) {
    return ChapterScaffold.forRoute('/chapter-5', targetModuleId: targetModuleId);
  }
}
