# Review: codex/adopter-permission-fixture — read-20270102T012136Z

Verdict: ready
Reviewed: codex/adopter-permission-fixture @ 0983ec986aa64cec473fe412429657c63c834bed
Baseline: codex/adopter-permission-fixture @ 6b52f89f664ca0be51f5671d6c6dbc60666bb42b
Reviewer: independent reviewer agent /root/permquality
Date: 2027-01-02
Scope: Observed whole three-file delta, fixture setup and snapshot helpers, root-demotion helper, plan and prior independent plan review. Observed independent baseline and candidate JSONL evidence and its fault-injection implementation under /private/tmp/adopter-permission-{baseline,candidate}.jsonl and /private/tmp/adopter-permission-independent.py. Baseline 0600 errors before apply; candidate reaches the real CLI at both 0500 and 0600 and detects protected-file mutation, unexpected success, and directory-mode mutation through assertion failures. These injections simulate bad outcomes after the real CLI; they do not establish detection of every production defect. Observed adopter module log /private/tmp/fiducial-candidate.bwcdll/adopt.log: 33 tests, OK, one skip. Independently ran the focused deletion test with PYTHONPATH=bin: one test OK; initial invocation without that path failed at import and supplies no behavioral evidence. Observed git diff --check passes. Planned passes: quality and continuity.
Cross-checked: docs/plans/adopter-permission-fixture.md; reviews/adopter-permission-fixture-plan-20270102T011905Z.md; SPEC.md sections 3, 4, 7 and 8; bin/tests/test_adopt.py snapshot, cleanup and apply helpers; verification-checklists and review-artifact skills.
Not inspected: Full suite and regenerated release assets on the eventual merged candidate (deferred to the release session before publication, as told by parent); root-run execution (deferred, unchanged demotion code inspected only); deployed or real user repositories. ACLs, immutable flags, read-only filesystems, live harness loading and browser behavior remain unverified and not-material to this isolated fixture repair. This verdict covers merge review, not release readiness or production verification. Inferred from the diff: original mode restoration is exception-safe, the restricted mode is asserted before restoration, and the complete readable file snapshot is compared afterward without weakening the previous file-content and mode comparisons. The inline permission boundary remains accurate; no production code or skip condition changes.
Findings: none
Verdict (quality): ready
Verdict (continuity): ready
