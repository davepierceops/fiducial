# Adopter deletion permission regression

Dave requested a fix for the no-search error before release. SPEC.md sections 3 and 7 and #412 require safe adoption. On 6b52f89 an unprivileged run of the deletion test fails reading the snapshot after the directory loses search permission. The adopter never runs for that case.

1. Independently reproduce the baseline error and verify the test can detect a partial write and an unexpected success using temporary fault injection. Keep the fault injection outside shipping code.
2. Change only the test fixture. Capture the complete state before restricting the directory. Exercise the real apply CLI while each restriction is in effect (0500 and 0600), retain root demotion, restore the original mode safely after the attempt, and compare the full state including the protected file. Keep the refusal and no-traceback assertions. Do not mask a change in the restricted mode during apply. No added skips, production changes or weaker comparisons.
3. Run the focused case and adopter module, then the full suite on the candidate. Report root-only gaps separately. Independent quality and skepticism reads precede merge. Rerun generation and verify release assets against the fetched main SHA. Publication and actual adoption remain separate.
