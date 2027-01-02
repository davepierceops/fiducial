# Fiducial v2027.01.02 — release candidate

**[Published and verified](https://github.com/davepierceops/fiducial/releases/tag/v2027.01.02)** on 2027-01-02 at 06:10:14 UTC. GitHub confirmed a public, non-prerelease release with all 13 assets uploaded. The fetched tag resolves to the approved SHA, and every asset name, size and SHA-256 digest matches the approved manifest. The publication gate is complete. Installation and live probes remain separate.

## Historical preparation record

Proposed UTC tag `v2027.01.02` at [c60855b](https://github.com/davepierceops/fiducial/commit/c60855be6b1337b7291a7c9e4cbdef1c9b61a718), compared with [v2026.11.10](https://github.com/davepierceops/fiducial/releases/tag/v2026.11.10). The evidence branch is separate from the candidate. No tag, publication or self-adoption is part of preparation.

## Scope and acceptance

Told. Dave requested the adopter test repair and preparation of the pending release. The human publishes under DEC-001850. The previous [gate #456](https://github.com/davepierceops/fiducial/issues/456) refers to another revision and tag.

Observed. The changes include adopter and generator fixes (#441, #443, #452), conditional production SLOs and gate fallback (#451), the new probe (#455), the voice preference (#473), release and reporting clarifications (#474), hook fixes (#475) and the test-only permission repair (#476). The roadmap, site, decisions, reviews and retros in the source history are not extra downloads. See [release notes](release-notes.md).

Inferred. This is consequential under R0534 and R0535. The probe adds a live verification surface, the gate fallback affects authorization and the Codex hook changes deny enforcement. A merge approval for any component does not authorize publication.

The acceptance basis is SPEC.md sections 3 and 7, the rule-store release and selection contract, process/named-queries.md, and the [spec close](../../../reviews/pkg-7-close-read-20261105T024910Z.md) and [amendment](../../../reviews/pkg-7-close-amendment-read-20261105T033515Z.md). Check the adopter refuses changes without partial writes, run the full suite with Git history, verify exactly twelve selected role bundles plus the candidate README, and inspect newly emitted harness files. The role bundles must identify the reviewed SHA, contain the selected prose and definitions, and exclude retired rule text as checked by bin/release.

## Evidence

Observed. The [test plan](../../plans/adopter-permission-fixture.md) addresses a failure on 6b52f89 before the CLI ran. The test now takes its snapshot before restricting the parent directory. It runs the real CLI under 0500 and 0600, verifies the restriction survived, restores the mode and compares the full snapshot. The adopter module passed 32 tests with one ownership skip. Independent temporary injections of a partial write, unexpected success and a directory mode change each triggered an assertion under both modes. These are local checks of the test itself. [Quality](../../../reviews/codex-adopter-permission-fixture-read-20270102T012136Z.md) and [skepticism](../../../reviews/codex-adopter-permission-fixture-read-20270102T012143Z.md) found no issues. The prior [hook review follow-up](../../plans/emitted-hook-fixes-results.md) is resolved by DEC-002000.

Observed. The release tool staged twelve role files and selected the candidate README. It did not publish. [Asset audit](asset-audit.json) and [hashes](SHA256SUMS) identify all 13 files. The [audit summary](audit.log) records per-role selected row and definition counts, followed by native emission checks. Selection checks reuse the repository selector. The audit also checked exact filenames, candidate SHA headers without local markers, README byte equality to Git, dictation text in all three writing roles, release authority in both applicable roles, probe reporting, and six hook files in each emitted tree against source.

## Verification boundaries and release impact

- **Deferred — live adoption.** No candidate probe report exists for Fiducial under either harness. Local emitter and adopter fixtures, synthetic hook events and real subprocesses establish the local contract only. The Chief of Staff should run a fresh probe in each trusted harness after adoption and after later changes to hooks, the adopter or emitted context. Stop rollout on failed enforcement, retain the prior pin and record the failed check. Arbitrary shell syntax, nested wrappers and real tool dispatch remain outside the tested cases.
- **Deferred — ownership and filesystems.** The root-only ownership scenario needs a privileged fixture with a separate unprivileged runner. Repeat it on a compatible runner before relying on mixed ownership. The local POSIX tests do not establish ACL or non-POSIX behavior. Use a clean branch and inspect the plan and diff before taking any upgrade. The adopter owner should stop on unexpected permission or ownership changes.
- **Deferred — remote publication.** The human publisher must recheck origin/main, absence of the intended tag and the staged hashes immediately before publication. Stop and refresh the candidate on drift. After publication the Chief of Staff must verify tag resolution, release status and all download names, sizes and digests. Stop adoption if they differ.
- **Not material — production SLOs and browser behavior.** The tagged tooling has no declared production SLOs or error budget. This release does not deploy the website. No live website or production health claim is made.

## Release readiness

Inferred. Current consumers remain pinned until they adopt another version. Recover by retaining v2026.11.10 or reverting the adoption PR and restoring its prior managed files. If a published defect requires correction, issue a new tag and preserve the old tag. Do not merge the evidence branch into main before publishing the fixed candidate.

## Additional mechanical checks

Observed. The diff whitespace check from v2026.11.10 passed. Running the store lint hook against added and modified rules, reviews and retros produced [75 checks on 43 paths](changed-path-lint.txt). Five November 11 records failed the verdict-line format check. Two are adoption reports, one adoption review has a bulleted verdict, and two intake reads lack separately formatted pass verdicts. The follow-up intake read records ready-with-findings. No changed rule failed the citation check.

Inferred. **Not material** to publication. These historical format failures do not change the emitted instructions or release downloads. Preserve the original evidence under DEC-001810. The asset audit checks selected content, without asserting that every cross-reference resolves within a single role bundle (the inherited selective-citation limitation in DEC-001780). **Deferred** to the corpus work for that separate property.

## Candidate checks

Observed. A clean full-history clone of `c60855be6b1337b7291a7c9e4cbdef1c9b61a718` on macOS with Python 3.15.2 ran `bin/tests/run -v` in 295.991 seconds. The suite exited 0 with **474 passes, one root-only ownership skip, zero failures and zero errors**. The previously failing deletion test passed. The clone remained clean. [Test summary](test-summary.txt) includes the raw log digest. The same SHA was still origin/main and the proposed tag was absent on the pre-gate check.

Inferred. The evidence is sufficient for a publication decision within the disclosed limits. The candidate is ready for explicit approval. No claim of live installation behavior or approval is implied.

Human gate — [#477](https://github.com/davepierceops/fiducial/issues/477) received Dave’s explicit “y” on January 1 Pacific time (January 2 UTC) to publish v2027.01.02 at c60855be6b1337b7291a7c9e4cbdef1c9b61a718. The live preflight confirmed the candidate, tag availability and hashes. Publication and remote asset verification remain pending.

[Independent release review](../../../reviews/release-package-readiness-20270102T012913Z.md) — ready for the human decision, with no new findings.
