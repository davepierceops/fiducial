# Review: codex/emitted-hook-fixes — read-20270102T010813Z

Verdict: ready-with-findings
Verdict (quality): ready
Verdict (continuity): ready-with-findings
Reviewed: codex/emitted-hook-fixes @ 2377750
Baseline: codex/emitted-hook-fixes @ 6920e59
Reviewer: reviewer-agent, independent quality and continuity reader /root/quality
Date: 2027-01-02
Scope: Observed by reading the complete delta: six hook entrypoints suppress bytecode before shared imports; the Codex adapter retains existing command matching and adds the command argument from simple shell-wrapped argv; regression tests exercise real emitters, the published adopter, subprocesses and disposable git repositories. Observed mechanical evidence: git diff --check passed; /private/tmp/emitted-hook-regressions-corrected-baseline.txt reports four tests with 62 behavioral subtest failures (cache paths and missing policy refusal); /private/tmp/emitted-hook-regressions-green.txt reports four tests passing. These logs were inspected, not rerun in this read. Inferred from code and logs: acceptance items 1 and 2 have meaningful local coverage, including allowed controls, malformed command values, caller bytecode suppression removal, both harness trees and Codex forwarding. No implementation defect found in the reported simple-wrapper scope. No spec delta requires R1104's spec-close pass; the R1105 continuity pass checks the plan's boundary against the standing spec and probe procedure.
Cross-checked: docs/plans/emitted-hook-fixes.md; SPEC.md sections 3, 6, 7 and 8; rules/R1048.md, R1104.md and R1105.md; bin/rulestore/emit/__init__.py; bin/tests/helpers.py base_env; bin/tests/test_adopt.py published-adopter fixture and tree_bytes; bin/tests/test_emit_codex.py existing deny coverage; process/probe.md; reviews/emitted-hook-fixes-plan-read-20270102T010245Z.md; reviews/probe-skill-read-2-20261124T215340Z.md O3/N2; decisions/log.md probe approval context; review-artifact and verification-checklists skills.
Not inspected: Full-suite results for this revision are pending separately and must be assessed before closure; the parent reports a baseline test_adopt.py:519 PermissionError, which this read did not independently reproduce. No live harness session, trust configuration, actual tool dispatch, adoption into a maintained repository, deployment or production health was tested. Actual harness enforcement remains deferred to the plan's fresh-session post-adoption probes; browser/PWA and SLO/error-budget checks are not-material to these local tests. Synthetic review/approval records authorize only disposable fixture operations and establish no human approval. General shell parsing, nested wrappers and shell options taking separate arguments are outside the demonstrated normalization boundary. This is local implementation review readiness, not publication approval.
Findings: 1 non-blocking

## Q1 — non-blocking
Claim: Observed: the standing probe still treats newly created hook bytecode as an expected byproduct after this delta prevents that byproduct.
Classification: defect
Location: process/probe.md:28-30 and 92-94
Evidence: Observed by reading: step 1 exempts existing hook cache directories and step 7 explicitly exempts new hook cache directories from failure. The new test at bin/tests/test_emitted_hook_regressions.py:154 requires no cache directories after each hook invocation, and the green log passes. The old exemption originated in the N2 behavior now addressed by #454.
Consequence: Inferred: a future fresh-session probe could report an unchanged tree despite a regression that creates new hook bytecode. Release impact is deferred for this unit, which excludes publication and directly tests the invariant locally; reconcile before using the post-adoption probe as verification of the fixed version.
Fix: Update the standing probe to distinguish pre-existing caches left by older installed hooks from newly created caches after adoption of this fix; count new caches as a failed clean-tree check. Keep historical reviews unchanged.
