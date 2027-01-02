# Fiducial adoption

Evidence class: contract-verified. Claude Code /context and Codex hook trust: not live-verified by this procedure.

Changed paths:

- `.agents/skills/adopt/SKILL.md`
- `.agents/skills/build/SKILL.md`
- `.agents/skills/gate/SKILL.md`
- `.agents/skills/intake/SKILL.md`
- `.agents/skills/probe/SKILL.md`
- `.agents/skills/release/SKILL.md`
- `.agents/skills/spec-template/SKILL.md`
- `.agents/skills/verification-checklists/SKILL.md`
- `.agents/skills/voice/SKILL.md`
- `.claude/agents/architect-agent.md`
- `.claude/agents/coder-agent.md`
- `.claude/agents/release-manager-agent.md`
- `.claude/agents/reviewer-agent.md`
- `.claude/agents/skeptic-risk-agent.md`
- `.claude/agents/spec-reviewer-agent.md`
- `.claude/agents/test-designer-agent.md`
- `.claude/fiducial-ownership.json`
- `.claude/hooks/decision-log-append-only`
- `.claude/hooks/intake-branch-guard`
- `.claude/hooks/lane-guard`
- `.claude/hooks/push-readback`
- `.claude/hooks/review-artifact-immutable`
- `.claude/hooks/store-lint`
- `.claude/skills/adopt/SKILL.md`
- `.claude/skills/build/SKILL.md`
- `.claude/skills/gate/SKILL.md`
- `.claude/skills/intake/SKILL.md`
- `.claude/skills/probe/SKILL.md`
- `.claude/skills/release/SKILL.md`
- `.claude/skills/spec-template/SKILL.md`
- `.claude/skills/verification-checklists/SKILL.md`
- `.claude/skills/voice/SKILL.md`
- `.codex/agents/architect-agent.toml`
- `.codex/agents/coder-agent.toml`
- `.codex/agents/release-manager-agent.toml`
- `.codex/agents/reviewer-agent.toml`
- `.codex/agents/skeptic-risk-agent.toml`
- `.codex/agents/spec-reviewer-agent.toml`
- `.codex/agents/test-designer-agent.toml`
- `.codex/hooks/codex-hook`
- `.codex/hooks/decision-log-append-only`
- `.codex/hooks/intake-branch-guard`
- `.codex/hooks/lane-guard`
- `.codex/hooks/push-readback`
- `.codex/hooks/review-artifact-immutable`
- `.codex/hooks/store-lint`
- `AGENTS.md`
- `CLAUDE.md`

## Inventory

```json
{
  ".agents/skills/adopt/SKILL.md": {
    "mode": 420,
    "sha256": "2e0f890a2298f41a369abc5c41c9e44921643087c58df1d81a707a0136c45b65"
  },
  ".agents/skills/build/SKILL.md": {
    "mode": 420,
    "sha256": "cedeea8c2dc99394d050b786cb4280426f43440e897d03e5ddd140ac1e2bdc7e"
  },
  ".agents/skills/change-flow/SKILL.md": {
    "mode": 420,
    "sha256": "eeaf7a3f117f3846edf125bde5c05221a491876e67483db7a0f101bcef551e8e"
  },
  ".agents/skills/command-blocks/SKILL.md": {
    "mode": 420,
    "sha256": "0424b894762d2a8842ddbd7ec4e402c798f13d3d214ad15db96070395b252e9b"
  },
  ".agents/skills/decision-log/SKILL.md": {
    "mode": 420,
    "sha256": "c8a168fa4c31cabd1deb85a8c0d488ca318a8dc373a2e50af91929193d307b82"
  },
  ".agents/skills/gate/SKILL.md": {
    "mode": 420,
    "sha256": "2a7094546f7125abf132a5c59bb1b847c5d224354dbb329151ddb23de481e601"
  },
  ".agents/skills/intake/SKILL.md": {
    "mode": 420,
    "sha256": "66ea28e7551c666e26e00282547aac3ab952523abec3406a451520a15199acb7"
  },
  ".agents/skills/outline/SKILL.md": {
    "mode": 420,
    "sha256": "3bdd968474327c7aa5d2cda7fac596fc934442fca03bcfe3a8b52c7a65356702"
  },
  ".agents/skills/project-status/SKILL.md": {
    "mode": 420,
    "sha256": "4c40334ae71fddd067f9000bf2abab7da1c5cd1f0b309f47e8a24ea1dd8b0870"
  },
  ".agents/skills/release/SKILL.md": {
    "mode": 420,
    "sha256": "84559b0536e2e602d18a92446167c9cf17d9e6a11045473b905ca56e0c4d6b9b"
  },
  ".agents/skills/retro/SKILL.md": {
    "mode": 420,
    "sha256": "ce5f042ab3649ed0f6cc9703afab5013730c438a1040a7df65db786068ac6845"
  },
  ".agents/skills/review-artifact/SKILL.md": {
    "mode": 420,
    "sha256": "2e394ddbe97607a13cc782c800068b60b0c595fcd19f19c1b6864cd29fba0318"
  },
  ".agents/skills/spec-template/SKILL.md": {
    "mode": 420,
    "sha256": "bc3a71f20547c46aeb8d9b29d280187f57390aedcad45cbf7f670f720684a743"
  },
  ".agents/skills/verification-checklists/SKILL.md": {
    "mode": 420,
    "sha256": "f9156f44a9b8d689de1b4f2c435096348f8e9a8e51d0655004c04c40be1dae03"
  },
  ".agents/skills/voice/SKILL.md": {
    "mode": 420,
    "sha256": "4838263bcf65bd56841ecebe380e87f3a3c292e6985f155e4a71ecf774026ce4"
  },
  ".claude/agents/architect-agent.md": {
    "mode": 420,
    "sha256": "d12d78bfdd4aedfc1ffdee9df78da3eebe25b7a7bb7186a5d6d1749d1f9ca215"
  },
  ".claude/agents/coder-agent.md": {
    "mode": 420,
    "sha256": "cef59afca2e0d8acc029633835d66e7562f2a81f603a8db638ec9aca449e15f1"
  },
  ".claude/agents/context-quality-reviewer.md": {
    "mode": 420,
    "sha256": "7a8625a68d2b3086593f9dfdf3a92bf551c63314ef05672585c291e9dc35916c"
  },
  ".claude/agents/release-manager-agent.md": {
    "mode": 420,
    "sha256": "468cf1026c7e79e089aa7a9de37d5d56a376366ef4bf7e492e68b90057c63b6b"
  },
  ".claude/agents/reviewer-agent.md": {
    "mode": 420,
    "sha256": "c0bcff2e5d617bf3a28d358fda1d0a143cb548d78ef1601df9abdb9e04e93457"
  },
  ".claude/agents/skeptic-risk-agent.md": {
    "mode": 420,
    "sha256": "f75dd7d5ee0b72dcc70909b1496e564d0763d4798c7de797f1475ac83bbcf08a"
  },
  ".claude/agents/spec-reviewer-agent.md": {
    "mode": 420,
    "sha256": "934f34ea7971332c555f54c94dca76520f3c7d16e72e3f463573e6472fdddd2f"
  },
  ".claude/agents/test-designer-agent.md": {
    "mode": 420,
    "sha256": "626d55b3aa7951c0d388fea4f82f05b0e7a92d5a990e939c342b38c769f8fac1"
  },
  ".claude/fiducial-ownership.json": {
    "mode": 420,
    "sha256": "6e76f2374ca952964ca5867a42bc54826292caf8a201eedc3731778694e64f60"
  },
  ".claude/hooks/_hooklib.py": {
    "mode": 493,
    "sha256": "a53f54c7fe50154d914ee68c48ee1a38e1801fd99780d27040c8df91f5b4e561"
  },
  ".claude/hooks/decision-log-append-only": {
    "mode": 493,
    "sha256": "4a85c5c6245f59abc7dd93dd3a56be3dc8f883bacb4a4ff5c8b8f17cc87f24e5"
  },
  ".claude/hooks/intake-branch-guard": {
    "mode": 493,
    "sha256": "46bf241151ae96bbe81b9a6b7246f6227eca7c0c9f4e277e262773c2a76caa11"
  },
  ".claude/hooks/lane-guard": {
    "mode": 493,
    "sha256": "64da9ab62c235ba2ae7362423cc978cc4fb9be4e729b8de8a978a93ef8c8d733"
  },
  ".claude/hooks/push-readback": {
    "mode": 493,
    "sha256": "0fbcc78a8f03d161a21214167a14dab710f29d576994ce42c69b7ceb2aa846e5"
  },
  ".claude/hooks/review-artifact-immutable": {
    "mode": 493,
    "sha256": "1300f9bda0e410484a62c08ec5f882715f9851e5c9d3f3673b5ea1070f21b0b4"
  },
  ".claude/hooks/store-lint": {
    "mode": 493,
    "sha256": "c7477bf16f9c6e8e92d53700298f0c0cbc7b32d26450630d1ce70b8705f4e47b"
  },
  ".claude/settings.json": {
    "mode": 420,
    "sha256": "a7a60fbb34d1de14eb518420adbc1d0d1f3d411cad5a5d6954e7072afc0c11b0"
  },
  ".claude/settings.local.json": {
    "mode": 420,
    "sha256": "cdccdf9a8e16eda107014e1ec338250b60d86a4fafca1f957d7a89bee1652adb"
  },
  ".claude/skills/adopt/SKILL.md": {
    "mode": 420,
    "sha256": "eb760f43c70723c07380a711ad7e7aa205a23b0bd144f72bd7f9f68e69788c7d"
  },
  ".claude/skills/build/SKILL.md": {
    "mode": 420,
    "sha256": "6fbe17f9284279358a2c1cd36756dab44e84b68278fb6b107a92c8337fcb40a4"
  },
  ".claude/skills/change-flow/SKILL.md": {
    "mode": 420,
    "sha256": "ad65063fbae67d06d98cf8c5f2942a260b6396a861019b2add92e5a0e5c73c0c"
  },
  ".claude/skills/command-blocks/SKILL.md": {
    "mode": 420,
    "sha256": "777f0ad8c7a06a6cf27c6d5d8f96e0022d58a4fa12f32b4eae0152e95d7646a7"
  },
  ".claude/skills/decision-log/SKILL.md": {
    "mode": 420,
    "sha256": "9903433c3e92f46c023827e55a1c50535140d686042390edcc601d5531baa4c5"
  },
  ".claude/skills/gate/SKILL.md": {
    "mode": 420,
    "sha256": "0b9bdb5f6c9f1ca5a8ee90164351c3f4d2cb2b1cb0a961f7cb1c0645fd2837ea"
  },
  ".claude/skills/intake/SKILL.md": {
    "mode": 420,
    "sha256": "66ea88e8720c87eace4212023afdcd41de08fd430376ec12201da7af4c7df6c0"
  },
  ".claude/skills/outline/SKILL.md": {
    "mode": 420,
    "sha256": "99757858c68e1a87247d266f3bf8323916b8b0be9df2429b03d9a4d46d518d4f"
  },
  ".claude/skills/project-status/SKILL.md": {
    "mode": 420,
    "sha256": "6e8ce526b52d8961918ee569d18fb3b8910c6940a5f1f04438277299f64c5e32"
  },
  ".claude/skills/release/SKILL.md": {
    "mode": 420,
    "sha256": "9ca324a6841787fa124012d0bd876666cca268c759a3487dcfa5a9a8b8777bab"
  },
  ".claude/skills/retro/SKILL.md": {
    "mode": 420,
    "sha256": "090fc034644191bcc3c26365482cd41df9889e1a6f8e1b42c94ee279fa1c4af5"
  },
  ".claude/skills/review-artifact/SKILL.md": {
    "mode": 420,
    "sha256": "bed088b71c1bd7c126636e1f40d10cd2e64410148916152e206d6c9e0e74b8af"
  },
  ".claude/skills/spec-template/SKILL.md": {
    "mode": 420,
    "sha256": "c41384ae4fd80b803f50d5d1d039d4cd853c8c6d3c7373479ef24ae4ea9d532f"
  },
  ".claude/skills/verification-checklists/SKILL.md": {
    "mode": 420,
    "sha256": "17e8273215a698cb9c7284381123a45bb56726209ebce75d90c48b2a3b4c37e2"
  },
  ".claude/skills/voice/SKILL.md": {
    "mode": 420,
    "sha256": "9e7178b8ae0b68afb1b5315aebf4fe739a99e1555fc2a37f9b0ec45a623f0ec2"
  },
  ".codex/agents/architect-agent.toml": {
    "mode": 420,
    "sha256": "d1ed43e7fe4a2f8102342acf256e11a8195b05d9be9682145ee0ac99c7ba15c5"
  },
  ".codex/agents/coder-agent.toml": {
    "mode": 420,
    "sha256": "85e3b4761be9b39900319f8d808e945933857307bdbe400d55c3ef2b0e084c98"
  },
  ".codex/agents/context-quality-reviewer.toml": {
    "mode": 420,
    "sha256": "44f0e360f041bb7bcf5c4fb8daa174889f3706b7715305e42cc709d871dbc6f3"
  },
  ".codex/agents/release-manager-agent.toml": {
    "mode": 420,
    "sha256": "193204e999817943fe467e12045dd38b95fbfccae9f08a0dbb816c8f72864b27"
  },
  ".codex/agents/reviewer-agent.toml": {
    "mode": 420,
    "sha256": "4cb7cbfaa7f6e3d3a2933b56c6717a31366a260c44ed9ceb882aa5b111e6ad9e"
  },
  ".codex/agents/skeptic-risk-agent.toml": {
    "mode": 420,
    "sha256": "b9ca466ed83c54ddf4ffa62fdcfdbc6bda794c9c34a9c7bfac70ba22b9294ec4"
  },
  ".codex/agents/spec-reviewer-agent.toml": {
    "mode": 420,
    "sha256": "ff24de78aba64ea06750d7f2b1c7ac208744fe4bb0d6fe7e4b8c64c55cbb3024"
  },
  ".codex/agents/test-designer-agent.toml": {
    "mode": 420,
    "sha256": "d12405033676dcff41f92eaa081ec602786b2e4be48354daf204a7dbdc88a7f9"
  },
  ".codex/hooks.json": {
    "mode": 420,
    "sha256": "cd592f0347157960b7aafc2f914e72305c255de754d56efd2836393230d9f525"
  },
  ".codex/hooks/__pycache__/_hooklib.cpython-315.pyc": {
    "mode": 420,
    "sha256": "62d4f1c36f736f28992af9916c750200b568867fcf12a1e3e2a72f7ca98d848e"
  },
  ".codex/hooks/_hooklib.py": {
    "mode": 493,
    "sha256": "a53f54c7fe50154d914ee68c48ee1a38e1801fd99780d27040c8df91f5b4e561"
  },
  ".codex/hooks/codex-hook": {
    "mode": 493,
    "sha256": "854bc61e268a857adc8ba2096cc976ab0cb711ea15c1b122c13093c5b9612bec"
  },
  ".codex/hooks/decision-log-append-only": {
    "mode": 493,
    "sha256": "4a85c5c6245f59abc7dd93dd3a56be3dc8f883bacb4a4ff5c8b8f17cc87f24e5"
  },
  ".codex/hooks/intake-branch-guard": {
    "mode": 493,
    "sha256": "46bf241151ae96bbe81b9a6b7246f6227eca7c0c9f4e277e262773c2a76caa11"
  },
  ".codex/hooks/lane-guard": {
    "mode": 493,
    "sha256": "64da9ab62c235ba2ae7362423cc978cc4fb9be4e729b8de8a978a93ef8c8d733"
  },
  ".codex/hooks/push-readback": {
    "mode": 493,
    "sha256": "0fbcc78a8f03d161a21214167a14dab710f29d576994ce42c69b7ceb2aa846e5"
  },
  ".codex/hooks/review-artifact-immutable": {
    "mode": 493,
    "sha256": "1300f9bda0e410484a62c08ec5f882715f9851e5c9d3f3673b5ea1070f21b0b4"
  },
  ".codex/hooks/store-lint": {
    "mode": 493,
    "sha256": "c7477bf16f9c6e8e92d53700298f0c0cbc7b32d26450630d1ce70b8705f4e47b"
  },
  "AGENTS.md": {
    "mode": 420,
    "sha256": "126dd5a9e25473476c71dd667ddf4d1b8a84250bb9d116232432379e15d3f263"
  },
  "CLAUDE.md": {
    "mode": 420,
    "sha256": "126dd5a9e25473476c71dd667ddf4d1b8a84250bb9d116232432379e15d3f263"
  }
}
```

## Independent contradiction read

```json
{
  "plan_sha256": "0e5a4d2b6cc4bb9ecd7aa70738a78f6fbb8be88c50d6e38c04f66469665f88c4",
  "reviewer": "independent context-quality-reviewer selfread; reviews/self-adoption-read-20270102T061242Z.md",
  "findings": []
}

```

## Human rulings

```json
{
  "gate": "https://github.com/davepierceops/fiducial/issues/479",
  "go": true,
  "human": "Dave Pierce",
  "plan_sha256": "0e5a4d2b6cc4bb9ecd7aa70738a78f6fbb8be88c50d6e38c04f66469665f88c4",
  "review_sha256": "866e50405d91975b24b92b485d0f9f8657a4bccd77d61ba394c2da06d6924b37",
  "rulings": {}
}
```

## Exact legacy edits

```json
[]
```

## Installation evidence

Observed. The clean store at published v2027.01.02 (`c60855be6b1337b7291a7c9e4cbdef1c9b61a718`) had no dirty diff. The target started at that SHA and advanced to `5295b09d1ee05698485a888730e1abff174a20a0` for the publication records. All 68 inventoried entries still matched before installation. An unrelated untracked research note was left alone. The host was macOS arm64 with Python 3.15.2. Generation and application were local. GitHub access covered release and branch checks, label reconciliation, tracking and PR operations.

Observed project setup. Main requires pull requests with administrator enforcement, force pushes and deletions disabled and no bypass allowances. Claude Code settings and Codex hooks declare force-push restrictions. GitHub label read-back confirmed human-gate, blocking, deferred, accepted-risk and not-material. This configuration check cannot establish enforcement in every runner mode.

Told. Dave answered “yes” to applying the reviewed self-adoption under [#479](https://github.com/davepierceops/fiducial/issues/479). Merge is a separate human decision. The independent contradiction read is in `reviews/self-adoption-read-20270102T061242Z.md`.

Observed verification. All 48 installed files matched the staged bytes and modes, including the two new probe skills. The entire resulting inventory matched the expected 70 entries. Both voice skills now include Dictation. A disposable copy of the installation produced zero writes and zero conflicts on repeat preparation. Repeat apply with synthetic empty-plan records returned no writes and preserved the snapshot including the report and timestamps. The adopter and emitted-hook modules ran 37 tests with 36 passes, one root-only ownership skip and no errors.

## Boundaries and readiness

Inferred. Ready for a human merge decision. No production SLO applies. Rollback is a revert of the adoption PR. The published source remains pinned independently of the installed files.

Deferred. Neither Codex nor Claude Code has a fresh probe report for this adoption. After merge the Chief of Staff should check both in fresh trusted sessions, including Claude Code context loading, agent dispatch and hook enforcement. Stop rollout on discrepancies and retain the prior pin. Repeat after changes to emitted context or hooks. Mixed ownership needs a privileged test fixture. The push-readback hook mistook a quoted search for a push during inspection. The search made no push. [#480](https://github.com/davepierceops/fiducial/issues/480) tracks the pre-existing parsing limitation. Verify actual pushes by remote ref.
