# Atlas

[![Evaluator tests](https://github.com/dstkwll/atlas/actions/workflows/evaluator-tests.yml/badge.svg)](https://github.com/dstkwll/atlas/actions/workflows/evaluator-tests.yml)

Atlas is a portable set of AI agent skills for software delivery, with installation paths for Codex, GitHub Copilot and Claude Code. Give your main agent a goal; Atlas guides investigation, architecture, implementation, review and repair, keeps the project context, and brings consequential decisions back to you.

The package contains one lead skill, nine optional entry points, shared activity guides and a specialist runbook library. Your existing host, tools and project rules remain in control; Atlas adds no service, hooks or orchestration runtime.

## Review the engineering

- **Design:** the [architect charter](docs/architect-charter.md) explains the product boundaries; [architecture decisions](docs/decisions/) record accepted choices and tradeoffs.
- **Implementation:** the [lead skill](plugins/atlas/skills/atlas/SKILL.md) selects focused [engineering runbooks](plugins/atlas/skills/atlas/references/specialist-runbooks.md) as the task requires.
- **Evaluation:** the [Python evaluation harness](evals/README.md) provides task fixtures, state checks and review rubrics. [Published observations](docs/validation/behavior-evals.md) include failures and evidence limits. The CI badge above covers evaluator unit tests, not agent reliability.

For installation and a first task, start below or use the [setup guide](SETUP.md).

## Use it in your project

Install the **Atlas** plugin from the **atlas** marketplace in Copilot:

```shell
copilot plugin marketplace add dstkwll/atlas
copilot plugin install atlas@atlas
```

In a fresh main-agent chat, choose the **Atlas** profile and describe your goal. Atlas stays active for that task, so continue with ordinary follow-up messages. The [setup guide](SETUP.md) covers Copilot, Codex, Claude Code, team configuration, local packages and manual skill installation. Direct skill invocation remains available where a host does not expose the profile.

The installable product is [plugins/atlas](plugins/atlas); the standalone [Atlas skill](plugins/atlas/skills/atlas) remains usable in Codex and other file-reading hosts. This repository's root files govern maintenance and are excluded from the plugin.

## How it behaves

The lead keeps accepted commitments separate from provisional choices. It can refine implementation as evidence arrives, correct ordinary defects within authority, and use independent review when the consequences warrant it. It maintains compact project-local continuity for work that needs to resume. Exploration, advice or design can be the completed result; asking for one does not implicitly authorize implementation. A small clear fix can remain a small clear fix. Atlas continues useful authorized work instead of ending a turn to announce it. When it needs your input, it asks a specific question in plain language, explains why, and supplies enough context to answer. At a legitimate stopping point, a brief **Next:** close explains the way forward, including when no further action is needed. That guidance does not create a reason to stop or authorize extra work.

For substantial design, Atlas investigates the whole problem, surfaces relevant concerns and opportunities, and develops consequential choices with you unless you explicitly delegate them. It maintains a living brief, challenges its emerging approach, records meaningful decisions and develops the next usable slice in detail. It can expand that brief into a PRD or specification and produce an HTML view for co-design when useful. Small clear changes can proceed directly. Atlas does not require a ticket graph, fixed sequence of specialists or review ceremony for every change. It never grants permission to publish, deploy, spend or merge.

The [specialist library](plugins/atlas/skills/atlas/references/specialist-runbooks.md) adds focused methods for technical questions such as failure handling, types, migrations, runtime bugs, accessibility and release preparation. It also offers product-interface critique, user research and quantitative visualization, with conditional lifecycle, recovery and model-training methods. Atlas combines the relevant methods around your goal and revisits them when new evidence changes the problem. It decides whether to use a runbook itself or delegate a bounded task. No specialist sequence is mandatory.

## Explore together

For a deliberate brainstorming or grilling session, select **Atlas Wayfinding** (`atlas-wayfinding`). It keeps a shared map of settled decisions, questions we can address now, blocked questions and the fog we cannot yet frame precisely. The lead follows your answers into consequences, investigates facts and uses relevant Atlas methods. The mode continues through ordinary replies until you finish, pause or clearly move into delivery. It uses your existing planning home; no issue tracker or separate agent is required. See [setup](SETUP.md#atlas-wayfinding).

## Finish at a useful artifact

Select `atlas-show-me` to explain the current topic with the smallest useful visual: pseudocode, a call/component/file tree, a structural diff, Mermaid or a focused HTML artifact. It closely preserves HumanLayer's `show-me` examples and works on its own without loading the Atlas lead. See [setup](SETUP.md#atlas-show-me).

Ask Atlas to produce a PRD, an ordered set of testable vertical slices, or a handoff for another agent. Optional `atlas-to-documentation`, `atlas-to-tickets` and `atlas-handoff` skills expose those same runbooks directly. They preserve settled intent and make remaining decisions, dependencies and test prerequisites visible. Artifact creation does not authorize implementation or tracker publication. See [setup](SETUP.md#prd-ticket-and-handoff-deliverables).

Select [`atlas-verify`](plugins/atlas/skills/atlas-verify/SKILL.md) to check an existing change against its promised behavior or revisit an earlier check after the code changes. It reports what holds and what remains unverified, without authorizing repairs. Ordinary delivery uses the same verification guidance.

Select [`atlas-to-eval`](plugins/atlas/skills/atlas-to-eval/SKILL.md) to turn a quality question, requirement or observed failure into an evaluation case or plan through the Atlas lead and its existing evaluation-design runbook. Designing an evaluation does not itself authorize trials. See [setup](SETUP.md#evaluation-design).

Documentation includes PRDs, guides, architecture explanations and references. `atlas-blast-radius` exposes focused impact analysis; `atlas-reflect` exposes an intentional retrospective with a separate contextual record. Atlas can propose a bounded Arena comparison through its runbook, with confirmation before launching.

## Describe the outcome you need

After activating Atlas, use ordinary requests such as:

- “Explain how this request reaches storage; I need enough context to change validation.”
- “Find out why this workaround exists and whether its constraint still applies. Investigate only.”
- “Turn our agreed design into a PRD, then prepare testable tickets. Leave implementation for the next agent.”
- “This report links to a proposed fix. Verify whether it addresses the failure before writing another patch.”
- “Make the existing project checks usable by a fresh agent, including setup, evidence and cleanup.”
- “Migrate this component while preserving its appearance and keyboard behavior.”

For example, “Turn these working notes into a reusable skill” can use the portable [writing runbook](plugins/atlas/skills/atlas/references/writing-agent-guidance.md), shared with Atlas maintainers. “Design an evaluation that catches this failure without rejecting valid alternatives” uses [evaluation design](plugins/atlas/skills/atlas/references/evaluation-design.md).

Atlas chooses the relevant runbooks from the request. Teaching, investigation, verification and planning can each be the completed outcome; implementation follows the authority you actually give it.

## Scope and evidence

The package is intended for ordinary software work, with risk-linked assurance. It is not a guarantee of autonomous correctness or workplace-host compatibility.

Validation results and limits accompany each pull request. Work-environment details do not need to be exported to use or improve the guide locally.

## Standalone utilities with Satchel

Use [ambition](plugins/satchel/skills/ambition/SKILL.md) to check whether a better direction is within reach, especially when an early win changes what is possible.

Use [cold-read](plugins/satchel/skills/cold-read/SKILL.md) to see whether a reader can act without an author’s explanation. Use [distill](plugins/satchel/skills/distill/SKILL.md) to learn from a source’s approach and see where it stops applying. Use [find-failures](plugins/satchel/skills/find-failures/SKILL.md) to check which problems recur across examples, including mistakes caught before delivery.

For a software task, ask the Atlas lead to [combine investigations](plugins/atlas/skills/atlas/references/source-synthesis.md), [trace repeated manual fixes behind successful jobs](plugins/atlas/skills/atlas/references/recurring-friction.md) or [check whether an upgrade makes a workaround unnecessary](plugins/atlas/skills/atlas/references/model-transition.md). These are runbooks inside Atlas, not additional commands. Where the questions overlap, use the route that fits the assignment; you needn’t run both.

For repeated, measured improvements, [Satchel’s `hillclimb`](plugins/satchel/skills/hillclimb/SKILL.md) stands alone. [Atlas’s engineering method](plugins/atlas/skills/atlas/references/hillclimb.md) handles software experiments without a Satchel dependency.

The same marketplace also contains [Satchel](plugins/satchel/README.md), a separate collection of standalone skills. Use `reframe` to distinguish possible problems, `sharpen` to improve a prompt and `create-verification-skill` to build or maintain a project verifier. `claim-check` covers one-time measurement and delivery claims. Each complete skill folder works independently. Satchel’s `to-eval` works independently without activating Atlas; `atlas-to-eval` is the companion entry for using evaluation design through the Atlas lead. Satchel and Atlas can be installed together, and neither requires the other. See [Satchel's setup instructions](plugins/satchel/README.md#install) for plugin installation or copying individual skills.

## Maintain this repository

Read [AGENTS.md](AGENTS.md), [the architect charter](docs/architect-charter.md), and [the contributor workflow](CONTRIBUTING.md), then the assigned [issue](https://github.com/dstkwll/atlas/issues) and linked PRs. Installable packages live in `plugins/atlas/` and `plugins/satchel/`. Atlas's canonical lead lives at `plugins/atlas/skills/atlas/`, with deeper runbooks loaded only when relevant. Repository maintenance instructions and work history are excluded from both packages.

For maintainer behavior checks, use the [evaluation pilot](evals/README.md) and read its [observations and limits](docs/validation/behavior-evals.md). The evaluator and fixtures are not installed with Atlas.

## License and attribution

Original project work is licensed under the [MIT License](LICENSE). Third-party material retains its applicable license and attribution, including the Apache 2.0 license for Satchel's `define-goal` adaptation. See [Atlas's third-party notices](plugins/atlas/skills/atlas/THIRD_PARTY_NOTICES.md) and [Satchel's provenance](plugins/satchel/PROVENANCE.md) for sources and modification details. Keep the included licenses and notices when redistributing packages or standalone skills.
