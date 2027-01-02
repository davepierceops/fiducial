# Review: intake/voice-dictation — read-20270102T005432Z

Verdict: changes-required
Reviewed: intake/voice-dictation @ 0f4eae1ea2321ad15519fd3cfa12d75f814cc247
Baseline: main @ 2e792bbab36c48bd38797420134494b45a0136da
Reviewer: independent context-quality-reviewer agent, voice_read
Date: 2027-01-02
Scope: Observed by reading the complete baseline-to-candidate diff: the Dictation section added to process/voice.md. One planned pass: frontier process/context quality, applying all twelve intake criteria from R0264, the finding requirement from R0266, and the clarity, consistency, completeness and safety remit from R1621. Standalone meaning, added value, incident grounding, concision, and non-mechanical judgment are adequate. The section adds no terms or document form; negative-rule duplication is not applicable. Its initial-edit, recovery, and explicit-rewrite conditions are intelligible as process alternatives, but operational obligations cross the document's stated boundary as detailed below.
Cross-checked: process/voice.md in full; active voice and public-prose-criteria rows; process/intake.md; process/change-flow.md; process/review-artifact.md; retros/retro-20270102T004834Z.md; decisions/log.md, especially DEC-000240, DEC-000490, DEC-001150 and DEC-001110's writing exclusion as recorded there; verification-checklists skill.
Not inspected: Original conversation and external publication linked by the retro; generated vendor bundles; runtime behavior; human sign-off. The supplied proposal reports Dave's desired preference; the retro alone explicitly leaves its cross-session generality unknown. This read verifies source-context consistency, not effectiveness in future writing sessions.
Findings: 1 blocking
The human should inspect: Whether to retain the addition solely as Dave's author preference or adopt its operational steps as rules. The preference is supported by the supplied proposal; its location and instruction form remain the issue.

## Frontier process/context quality

Verdict (frontier process/context quality): changes-required

## F1 — blocking
Claim: Observed: the new Dictation section puts new drafting and recovery obligations in a document that explicitly reserves those obligations to voice rows.
Classification: defect
Location: process/voice.md:47–57, compared with its introduction at lines 10–13.
Evidence: Observed by reading: the introduction says this document is the register and that obligations performed while drafting, editing or criticizing are rows in the store under voice. The addition commands “Keep,” “Cut,” “Leave,” “Show,” and “go back,” including a distinct recovery trigger. The diff contains no corresponding row changes. DEC-000490 distinguishes process forms from acts performed by agents; DEC-001150 records writing rows as outside the subtraction scope. Intake criterion failed: “Agree with existing rules; flag conflicts for human resolution.” The author-preference sentence itself fits the Voice register; the added operational instructions create the conflict.
Consequence: Inferred: future agents cannot consistently apply the declared register/obligation split, and these new operational requirements lack independently scoped rows despite the document promising that representation.
Fix: Keep the addition in Voice as a concise statement of Dave's preference, including his preferred recovery and presentation, without introducing separate agent obligations; or submit the operational requirements as voice rows through intake, preserving distinct triggers and checking existing rows for overlap. If the intended decision is to change the register/obligation separation itself, obtain and record the human ruling rather than implicitly changing it here.
