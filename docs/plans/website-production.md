# Landing page implementation

## Scope and acceptance

Dave approved the second page study through section edits and selected illustration C with “Humans”. The [identity guide](website-typography.md) records the design. SPEC.md §6 covers the underlying rule store, not this surface. Preserve its documented roles and keep the public description consistent with the [build process](../../process/build.md).

- Preserve the approved four sections, diagram and repository links, including PR 207 and proposal 470. Keep the two review roles distinct.
- Use the monochrome wordmark and favicon, #12674F bands and white rules, Lato 400/700 and IBM Plex Mono 400. Support light and dark schemes, keyboard navigation, readable diagram text and narrow screens without horizontal overflow.
- Deliver a static page without runtime JavaScript, tracking or third-party font requests. Preserve canonical and sharing metadata. Include font licenses.

## Architecture and checks

Replace the old story and toggle in site/index.html. Serve local Latin WOFF2 fonts and SVG artwork. Extend the Pages workflow’s explicit list to include just the required assets and licenses. Preserve its permissions, file checks, trigger and deployment steps. No changes to agent behavior or data handling. Merging to main publishes automatically.

Test the original page for the missing content and assets, then the candidate. Rehearse staging locally, compare rendered copy with the approved preview, check local link targets, font loading and keyboard focus, inspect desktop and mobile screenshots in both schemes and test for overflow. Inspect the publication list for accidental inclusions. Missing fonts can change wrapping and a lost arrow can change meaning. Independently review quality and risk. Live Pages delivery and actual reader behavior remain outside local checks. Roll back by reverting the page and workflow together.

## Publication boundary

The [plan review](../../reviews/website-production-plan-20270102T000256Z.md) asks who checks the live site. Upon an authorized deployment, the publisher checks the Pages workflow result and rendered production URL, including nested assets, navigation, both schemes and narrow-screen layout. Until then delivery and cache behavior are unverified. Missing assets or a broken reading path require repair or rollback. Repeat after each publication.

## Editorial dispositions

The [editorial review](../../reviews/preview-editorial-20270101T234353Z.md) covered the earlier study. Dave accepted first-person ownership of the decision to stop the ninth review and the example of testing the tests. He kept the coding-speed wording for narrative flow. The selected diagram C labels the three agent roles above the boundary and humans below it. The single bidirectional connector replaces the path that lost an arrowhead. See [the August 24 retro](../../retros/retro-20260824T160000.md) and [the follow-up test](https://github.com/davepierceops/fiducial/pull/207). Avoid the conflicting suite-wide pass count in the retro and implementation record.

## Local evidence

Observed for index.html SHA-256 `b6af9b491205db59c89b19dec9482de4e9ec4cc314727a3220954508736f8d3a` on January 2, 2027 UTC.

- The test designer reported failures against the old story, diagram, JavaScript, link and asset behavior. All seven [website tests](../../bin/tests/test_website.py) passed on the candidate.
- Ran the workflow staging block against a local copy containing an extra probe file. Exactly eight intended files staged byte for byte. The probe stayed out. Repository file links resolved against the checkout.
- Served the staged output at the /fiducial/ path on loopback. Headless Chromium loaded both Lato weights and IBM Plex Mono. The approved preview and page matched on headings, paragraphs, figure caption, navigation and resource text. The three local WOFF2 files from Fontsource v5 total 61,268 bytes. Both licenses ship alongside them.
- Tested 1180 and 390 CSS pixels in both themes, 768 in light and 320 in dark. Each run confirmed no horizontal page overflow, successful image and font loads, 19 links reachable with visible keyboard focus and zero axe-core 4.10.3 violations under the WCAG 2.0/2.1 A/AA tags. Reviewed desktop and phone screenshots. The final rerun asserted the copy, font and axe results.
- These are local checks. They do not establish assistive technology compatibility, full accessibility conformance, other browser behavior, external link availability or deployed Pages delivery.

## Review and suite result

Observed [quality and continuity](../../reviews/codex-fiducial-visual-identity-read-20270102T000646Z.md) and [skepticism](../../reviews/codex-fiducial-visual-identity-read-20270102T000743Z.md) verdicts were ready. Reviewers could not independently bind the local browser server. The coordinator ran the browser checks above.

The repository suite ran 471 tests under Python 3.15.2. 469 passed, one skipped and one errored. The same error reproduced on a clean archive of e12d0eb in isolation. In [the adopter test](../../bin/tests/test_adopt.py#L508-L519), the no-search case removes directory traversal permission before the test helper attempts to read a file beneath it. The helper raises PermissionError before the assertion. This leaves that adopter case unverified and is separate from the seven passing website tests. No change to the adopter or its tests is included.
