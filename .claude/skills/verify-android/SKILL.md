---
name: verify-android
description: Verify AndroidStarter changes before handoff or pull request, including application, UI and documentation changes.
---

Inspect git status, the staged and unstaged diff, and relevant new files. For branch review, include committed changes since the merge base with the target branch.

Apply the Validation section of AGENTS.md to the changed behavior. For application changes, run the documented Gradle checks from the repository root. For UI changes include the applicable device checks. For documentation changes verify affected links, paths and examples.

Read changes to tests alongside implementation. Identify removed assertions, skipped cases or new mocks that hide the behavior under review. Report the commands actually run, their outcomes, and any missing coverage or environment blockers.
