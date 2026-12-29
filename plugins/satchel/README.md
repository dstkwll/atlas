# Satchel

A collection of standalone skills for everyday work with an agent. Each skill works on its own, including without Atlas.

| Skill | Use it to |
| --- | --- |
| [ambition](skills/ambition/SKILL.md) | Challenge a plan, find a new use for a capability or break out of diminishing returns. |
| [hillclimb](skills/hillclimb/SKILL.md) | Improve a result through bounded trials, keeping only demonstrated gains. |
| [reframe](skills/reframe/SKILL.md) | Distinguish problems that sound alike and name the observations that separate them. |
| [sharpen](skills/sharpen/SKILL.md) | Make a prompt more rigorous without widening its scope or carrying it out. |
| [create-verification-skill](skills/create-verification-skill/SKILL.md) | Author or update a reusable, project-specific verification skill. |
| [wait-what](skills/wait-what/SKILL.md) | Re-explain something confusing with the context needed to understand it. |
| [writing-for-agents](skills/writing-for-agents/SKILL.md) | Write or revise instructions for agents, including skills. |
| [unslop](skills/unslop/SKILL.md) | Edit wordy or formulaic prose while preserving its meaning and voice. |
| [why](skills/why/SKILL.md) | Reconstruct why a decision was made from the available records. |
| [to-questionnaire](skills/to-questionnaire/SKILL.md) | Turn unresolved questions into a questionnaire someone can answer. |
| [find-failures](skills/find-failures/SKILL.md) | Find what actually recurs across examples, including problems that someone caught in time. |
| [cold-read](skills/cold-read/SKILL.md) | Try the next reader’s task and locate any assumption that changes what they can do. |
| [to-eval](skills/to-eval/SKILL.md) | Turn a requirement, quality question or failure into a useful evaluation case or plan. |
| [claim-check](skills/claim-check/SKILL.md) | Assess claims against available evidence and identify uncertainty. |
| [did-we-agree-to-this](skills/did-we-agree-to-this/SKILL.md) | Check a draft for promises we never made and commitments it left out. |
| [distill](skills/distill/SKILL.md) | Learn from a source’s approach, including what to borrow and when not to copy it. |
| [teach-me](skills/teach-me/SKILL.md) | Learn a topic through explanation, examples and practice. |
| [catch-me-up](skills/catch-me-up/SKILL.md) | Catch up on current work and decisions that need you. |
| [define-goal](skills/define-goal/SKILL.md) | Turn an intention into a bounded, verifiable objective. |
| [session-canvas](skills/session-canvas/SKILL.md) | Discover and maintain a visual map of the current session. |

Use `ambition` for “We hit our target a month early. What could we do now that was out of reach before?” It can recommend staying the course. Use `reframe` to distinguish possible problems or `sharpen` to strengthen a prompt without widening it.

Use `hillclimb` when you want to try changes, compare them and keep the best supported result. For example: “Try up to three revisions to shorten this checklist while preserving every required step. Stop if it fits on one page.” A request to assess existing results alone does not start experiments.

Use `cold-read` for “Could a relief operator make the right call from this card alone?” A reader can follow a clear instruction that happens to be wrong. For a wording edit, use `unslop`; for an evaluation plan, use `to-eval`.

Use `find-failures` for “Which mistakes keep coming back in these orders, even when we catch them?” If you already know the mistake and want a test for it, use `to-eval`.

Use `claim-check` to check a claim, measurement or reported delivery now. `to-eval` designs an evaluation. `create-verification-skill` writes or maintains the instructions a future operator can follow to verify the result again. Neither authoring nor running the resulting skill requires another plugin.

Choose the skill that fits the current request. The host keeps control of tools, permissions and project instructions. Invoking a skill does not authorize publishing, sending messages or changing unrelated files.

`catch-me-up` catches you up on task progress; `wait-what` repairs a confusing explanation. `why` reconstructs a decision's history. Use `claim-check` to verify an assertion and `did-we-agree-to-this` to compare a draft with the decisions that govern it. `unslop` edits prose; `writing-for-agents` helps author agent instructions. `to-eval` designs an evaluation; it does not start a benchmark merely by being invoked. Each can be used without the others.

Use `distill` for “What can I learn from how this workshop handles repairs, even without their equipment?” Use `teach-me` to practice a repair technique. For a plain summary of the workshop notes, just ask for the summary.

`define-goal` can prepare a copyable objective on hosts without native goal tools. Defining an objective does not itself start the underlying work.

`session-canvas` works with you to decide what orientation would help, confirms a short text brief, then builds the view. It can combine exploration, progress and explanation, using Copilot's native canvas builder or a saved artifact in another host such as Codex. The same agent checks alignment after each user exchange by default; you can choose another cadence. A visible last-assessed point records the check. Automatic activity signals need host verification, and transfer between conversations is outside the first version. See the [design decision](https://github.com/dstkwll/atlas/blob/main/docs/decisions/2026-10-22-session-canvas.md) and [validation limits](https://github.com/dstkwll/atlas/blob/main/docs/validation/session-canvas.md).

## Install

Add the marketplace if needed, then install Satchel:

```shell
copilot plugin marketplace add dstkwll/atlas
copilot plugin install satchel@atlas
```

To try a local checkout in a Copilot CLI session:

```shell
copilot --plugin-dir /absolute/path/to/atlas/plugins/satchel
```

Start a fresh session and select the skill through the host's skill picker, or ask the agent to use the named skill. Picker names and plugin prefixes vary by host. Satchel has no agent profile to select.

To install just one skill, copy its **complete folder** from `skills/`, including references and licenses, into your host's skill directory:

| Host | Project directory | Personal directory |
| --- | --- | --- |
| Codex | `.agents/skills/` | `~/.agents/skills/` |
| Copilot | `.github/skills/` | `~/.copilot/skills/` |
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |

For example, copying `skills/wait-what/` into `.agents/skills/` produces `.agents/skills/wait-what/SKILL.md`. No sibling skill folder is required. In Codex, invoke `$wait-what`; in hosts with slash commands, select the discovered skill. If discovery is unavailable, ask the agent to read the exact installed `SKILL.md` path.

Satchel 0.6.0 renames `reorient` to `catch-me-up` and `agreement-check` to `did-we-agree-to-this`. Update any saved commands that use the old names. For manual installations, replace each old skill folder with its complete renamed folder from `skills/`.

To update a plugin installation:

```shell
copilot plugin marketplace update atlas
copilot plugin update satchel@atlas
```

Choose plugin installation or manual copying for a skill in each host. Keeping both can expose duplicate entries or leave an older copy active after an update.

## Sources and evidence

The package records source credits and modification details in [PROVENANCE.md](PROVENANCE.md), separate from the task instructions. The adapted skills draw from Matt Pocock, Lauren Tan and OpenAI, with additional writing ideas from Sushruth. `ambition`, `cold-read`, `did-we-agree-to-this`, `distill`, `find-failures`, `session-canvas` and `to-eval` are original syntheses. `claim-check` began as an original synthesis and now includes adapted checks. `catch-me-up` began as the project owner’s original synthesis, with Ketchup guidance incorporated in the Satchel revision. Each skill with an upstream contribution retains its applicable license. Keep that license when copying a standalone skill.

All Satchel skills allow normal model discovery. Each has a distinct task and contains its own required instructions; Satchel adds no lead, required sequence, service, hooks, scripts or MCP servers. Session Canvas may create a session-scoped extension through Copilot's existing builder when that is the chosen surface. The authoring skill retains Matt's conceptual vocabulary and two-file structure. The teaching skill serves conversational learning rather than maintaining a course workspace. Atlas retains its separate software-lead and authoring methods.

The public [validation summary](https://github.com/dstkwll/atlas/blob/main/docs/validation/satchel.md) records observed behavior and limits; draft reviewers can read that path in their checkout or PR. Using a skill requires only its installed folder. Research history and deferred ideas belong in the project's issues and PRs.

## License

Original project work uses the [MIT License](LICENSE). Third-party material retains its included licenses: `define-goal` includes Apache 2.0, and the other adapted skills include MIT notices. See [PROVENANCE.md](PROVENANCE.md) for sources and modifications. Keep the licenses and notices when copying a package or standalone skill.
