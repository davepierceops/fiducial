# Emitted hook fixes for #453 and #454

Dave approved both fixes before the next release. This unit covers the generated hooks delivered to adopters under SPEC.md sections 3 and 7. Existing deny policy and installation ownership stay unchanged.

## Acceptance and plan

1. Exercise the emitted Codex PreToolUse adapter with synthetic inputs only. For supported shell tool names and command fields, equivalent string, direct argv and shell-wrapped argv forms of the reported denied commands must yield the same policy refusal. Include ordinary allowed commands, malformed inputs and unrelated tool controls. Keep existing string semantics. No general shell parser or additional deny policies.
2. In disposable adopted fixtures without cache ignore rules or bytecode suppression from the caller, exercise the emitted Python hooks for both harnesses, including Codex forwarding. No new hook bytecode or dirty paths should appear. Preserve the existing hook outcomes and adopter-owned files. Prevent cache writes at source before importing shared helpers.
3. Independent test design first. Demonstrate failures on the baseline, implement in the smallest shared source or emitter paths, rerun focused regressions and the full suite. Inspect actual generated files. Do not edit installed copies.
4. Independent code and risk reviews before merge. Synthetic checks establish local contracts only. Actual tool payloads, dispatch and enforcement await post-adoption probes in fresh sessions. No deployment or publication in this unit. A policy regression blocks landing. Restore prior emitted behavior by reverting the unit and regenerating before adoption.
