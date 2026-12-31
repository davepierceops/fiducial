# Fiducial roadmap

Our goal is a release recommendation backed by evidence for every change.

<picture>
  <source media="(max-width: 680px)" srcset="docs/roadmap-compact.svg">
  <img src="docs/roadmap.svg" alt="Five product areas by priority. Three of the four P0 initiatives focus on release decisions. The fourth aims to shorten agent prompts without losing meaning. Each initiative and its priority are listed below.">
</picture>

P0 is the highest priority. The issues below track individual proposals.
See [milestones](https://github.com/davepierceops/fiducial/milestones) for progress.

## Where we are today

Fiducial gives teams a [common way to assess a release](process/release.md)
using test results, independent review and known gaps. When a [reviewer found](https://github.com/davepierceops/fiducial/issues/411)
that installing Fiducial could expose a private configuration file to other
local users, we [held the release](https://github.com/davepierceops/fiducial/issues/433)
until we [fixed the bug and added regression tests](https://github.com/davepierceops/fiducial/pull/434).

## Project definition and delivery

- **P1 · Guide first-time spec writers.** Have the Chief of Staff [walk users
  through writing a spec](https://github.com/davepierceops/fiducial/issues/373)
  one question at a time, explaining where they are and why each answer matters.
- **P1 · Try spec-driven and test-driven development across more kinds of work.**
  For example, when provisioning cloud infrastructure, which deployment
  decisions get easier if the team [writes the spec and tests first](https://github.com/davepierceops/fiducial/issues/460)?
- **P2 · Connect product goals to outcomes.** [Compare production results](https://github.com/davepierceops/fiducial/issues/462)
  with the success measure the product team defined in the spec. Flag a
  missing measure without blocking delivery.

## Verification and release decisions

### P0 · Assemble release evidence automatically

Every change should [get a release assessment by default](https://github.com/davepierceops/fiducial/issues/457),
whether a developer, a coding agent or a dependency updater makes it.
Let each project choose where the assessment fits into its workflow. A team
that releases by hand could have Fiducial assemble the report when a change
goes up for review. Another team could run the same assessment in CI/CD.

For the revision under review, connect each acceptance criterion to test
results, manual checks and review findings. Lead with a recommendation,
link to the evidence, and explain the operational risks and rollback plan.
If every test passed against a simulated service, say what remains untested
against the live service and how that affects the recommendation.

### P0 · Match verification to risk

Give projects a [starting risk matrix](https://github.com/davepierceops/fiducial/issues/430)
they can customize or replace. Each level specifies the evidence and approvals
required. By default, flag a borderline change and apply the higher level,
pausing only if that level requires it. If no level fits, pause for a human
to classify the change.

### P0 · Test whether cheaper models can catch the same defects

Try [Jev](https://github.com/davepierceops/fiducial/issues/431) and other decision models
on focused checks such as linting. Compare them with conventional tools and
the current review process on the same examples. Measure missed defects
and false alarms alongside cost and time.

### P1 · Learn from production

Preserve the evidence and recommendation as they stood at release.
[Link later outcomes](https://github.com/davepierceops/fiducial/issues/458)
and explore how to turn production lessons into regression tests.

### P1 · Make release authority configurable

Let each project decide [when a recommendation is advisory](https://github.com/davepierceops/fiducial/issues/459),
when it blocks deployment and when a human must decide.

## Writing and editing

These proposals have no assigned priority yet.

- [Share an author profile across roles](https://github.com/davepierceops/fiducial/issues/355)
  so the writer, copy editor and critic use the same voice and publication preferences.
- [Create a profile from writing samples](https://github.com/davepierceops/fiducial/issues/356)
  or a short conversation. Let authors skip setup and start writing.
- [Refine profiles from edits](https://github.com/davepierceops/fiducial/issues/357)
  without interrupting a draft. Apply explicit preferences immediately.
  Keep inferred preferences as suggestions until the author accepts them.

## Adoption and integration

**P2 · Support projects across repository boundaries.** Let one repository
contain several projects and [one project span several repositories](https://github.com/davepierceops/fiducial/issues/461).
A change must satisfy every affected project's requirements and produce
one consolidated report and recommendation.

## Rule authoring and distribution

**P0 · Shorten agent prompts without losing meaning.** [Compare shorter prompts](https://github.com/davepierceops/fiducial/issues/464)
on the same tasks across several roles. Check that agents still follow the
same instructions and respect the same limits. Measure token savings and
account for extra questions, retries and rework.

## Across all areas

**P1 · Measure the benefit and the overhead.** [Compare similar work with and
without Fiducial](https://github.com/davepierceops/fiducial/issues/372).
Integrate with the tools teams already use to track delivery performance
(DORA metrics) and service level objectives. Include developer satisfaction,
review time, time waiting for checks, rework, compute and model costs.

## Deferred

Revisit [adoption in an existing codebase with few tests or specs](https://github.com/davepierceops/fiducial/issues/463)
when we have a real project to try it on. A human should confirm which
observed behaviors are intentional before they become requirements.
