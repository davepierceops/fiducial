# Emitted hook fixes — change package

## Scope and evidence

Observed. The [plan](emitted-hook-fixes.md) derives acceptance from SPEC.md sections 3 and 7. The original suite reviews are [the close](../../reviews/pkg-7-close-read-20261105T024910Z.md) and [its amendment](../../reviews/pkg-7-close-amendment-read-20261105T033515Z.md). For #453, the Codex adapter checks both the joined argument list and the script argument of simple shell wrappers against existing deny patterns. For #454, six Python hooks suppress bytecode before importing the shared helper. No installed files changed.

- Observed with Python 3.15.2. Running `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=bin python3 -m unittest tests.test_emitted_hook_regressions` with the corrected fixture on archived 6920e59 produced 48 missed policy refusals and 14 cache failures. All four tests passed with the changes. The fixture removes inherited bytecode suppression for hook subprocesses. A preliminary fixture used an out-of-lane file for two cases. The corrected fixture used an allowed test path on both revisions.
- Observed. The prose branch ran 471 tests with 469 passes. An isolated full-history clone with that prose and the reviewed hook implementation and tests (bin tree adec5c11b0086d504f5830e0e11c5163f4d1588c) ran `bin/tests/run -v` with 473 passes out of 475. Both runs skipped one ownership check requiring a root-owned file and errored once in test_adopt.py:519. The same error reproduced alone on unchanged 6920e59. The no-search fixture tries to read the inaccessible file before testing refusal.
- Observed after the separate probe amendment. The four hook tests plus `tests.test_emit_claude_code.TestClaudeCodeOverTheRealStore.test_the_real_store_emits_the_probe_skill` passed together. The revised before and after checks detected new ignored files inside existing cache directories for both harnesses in a disposable Git fixture. The updated checks appeared in both skill trees and the Chief of Staff bundle. The entire suite was not repeated after the probe amendment.

## Review and release readiness

Observed. The [plan review](../../reviews/emitted-hook-fixes-plan-read-20270102T010245Z.md) and [risk review](../../reviews/codex-emitted-hook-fixes-read-20270102T010757Z.md) were ready. The [quality and continuity read](../../reviews/codex-emitted-hook-fixes-read-20270102T010813Z.md) found one non-blocking issue. Q1 is addressed by the [reviewed probe correction](../../reviews/intake-probe-cache-check-read-20270102T010926Z.md) under DEC-002000.

Inferred. The local evidence supports merge for the reported cases. Arbitrary shell syntax and nested wrappers are outside the tested contract. The two unrelated adopter gaps remain open for release assessment. This change neither deletes old caches nor upgrades existing installations. Revert the unit and regenerate to roll back before adoption.

Unknown. No live probe report for this candidate on either harness. The payloads and approvals used in disposable fixtures were synthetic. Fresh trusted sessions after adoption must establish actual dispatch and enforcement. No browser, production SLO or error budget applies here.

Release recommendation — needs the human decision. The deny enforcement change affects security. Publication requires a new consequential gate for the final candidate. Issue #456 names an earlier SHA and does not cover this batch.
