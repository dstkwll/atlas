# Atlas

Give your main agent a software goal. Atlas guides discovery, design, implementation, review and recovery as needed, using one lead skill, optional entry points, core activity guides and specialist runbooks. It needs no runtime dependencies, hooks or extra accounts.

In Copilot Agent mode, start a fresh chat and choose the **Atlas** profile from the agent picker, then describe your goal. In Copilot CLI, use `/agent` and select `atlas:atlas`, or start with `copilot --agent atlas:atlas`. For example:

```text
Add cancellation support to queued jobs. Inspect the existing design,
make ordinary implementation decisions, and bring me material choices with
 your recommendation.
```

The profile directs the main session to load the same canonical skill. It specifies no model or tool override; the host controls tool availability, permissions and project instructions. Atlas remains active for ordinary follow-ups on that task. Asking it to explore, explain, critique, advise or design can be the whole assignment and does not grant permission to implement.

Where the host supports per-agent skill preload, selecting Atlas loads its shared core into context. Runbooks are still consulted as needed. The profile also retains explicit file-loading and recovery instructions for hosts that ignore the preload field. Loading guidance does not guarantee that the model follows it.

If the profile is unavailable, invoke the Atlas plugin's skill from the `/` picker (it may appear as `/atlas` or `/atlas:atlas`) or ask: **Use the Atlas skill from the atlas plugin for this task: [goal].**

Existing organizational/project instructions and tool permissions continue to apply.

Ask the lead what [several investigations teach together](skills/atlas/references/source-synthesis.md), [why passing jobs still need manual fixes](skills/atlas/references/recurring-friction.md), or [whether a workaround can go after an upgrade](skills/atlas/references/model-transition.md). These are shared runbooks, not separate commands. A review needs no installation change or standing monitoring.

See the repository [setup guide](https://github.com/dstkwll/atlas/blob/main/SETUP.md) for installation, updates, manual skill use and continuity. Shared lead guidance is contained in [the skill](skills/atlas/SKILL.md) and its relative references; the profile is only a native entrypoint. The installed package contains the guidance needed during work.

Select [`atlas-show-me`](skills/atlas-show-me/SKILL.md) for a concise visual explanation of the current topic, from a small call tree or structural diff to focused HTML when needed. It closely preserves HumanLayer's `show-me` examples and explicit-invocation metadata. This entry is self-contained: for standalone use, copy its complete folder with its license and metadata; it does not load or require the Atlas lead.

Select **Atlas Wayfinding** (`atlas-wayfinding`) for an interactive brainstorming or grilling session. It uses the same lead and library, keeps a visible map of decisions, questions and poorly understood territory, and follows your answers into consequences. A progress summary keeps the mode active; a clear instruction to begin or resume delivery changes the assignment. Its [shared method](skills/atlas/references/wayfinding.md) remains available through ordinary Atlas too.

For a concrete planning deliverable, ask Atlas to turn the discussion into a PRD, executable vertical slices or a recipient-oriented handoff. Optional `atlas-to-documentation`, `atlas-to-tickets` and `atlas-handoff` entry points load those same runbooks. Keep all sibling skill folders together when copying the full package; the wrappers, including Wayfinding, depend on `skills/atlas/`. Producing the artifact does not authorize publishing tickets or starting implementation.

Ask Atlas to [hill-climb a measurable outcome](skills/atlas/references/hillclimb.md) when you want it to test changes within a budget. For example, reduce export time while preserving every record. A one-off diagnosis stays a diagnosis.

Select [`atlas-verify`](skills/atlas-verify/SKILL.md) to check an existing change against its promised behavior or revisit an earlier check after the code changes. It reports what holds and what remains unverified, without authorizing repairs. Ordinary delivery uses the same verification guidance. For manual installation, copy `atlas-verify/` and `atlas/` as siblings, including their licenses and notices.

Select [`atlas-to-eval`](skills/atlas-to-eval/SKILL.md) to turn a requirement, quality question or observed failure into an evaluation case or plan. It loads the same Atlas lead and [evaluation-design runbook](skills/atlas/references/evaluation-design.md); ordinary Atlas conversation can reach that runbook too. Design alone does not authorize trials. For manual installation, copy the complete `skills/atlas-to-eval/` and `skills/atlas/` folders as siblings, keeping their licenses and notices. Missing shared guidance is a reported dependency gap, not a successful invocation. Satchel’s separate `to-eval` remains a standalone utility without an Atlas dependency.

`atlas-to-documentation` defaults to PRD and also supports guides, architecture documents and references. `atlas-blast-radius` assesses wider effects; `atlas-reflect` runs a requested retrospective and writes a separate contextual file. Arena is a confirmed, bounded runbook only.

When creating or revising agent-facing instructions, skills or agent runbooks, Atlas can use [Writing agent guidance](skills/atlas/references/writing-agent-guidance.md). It covers clear decisions, useful examples, completion evidence and reference placement. [Guidance improvement](skills/atlas/references/guidance-improvement.md) supports diagnosis and behavioral evaluation when needed; neither requires another skill selection.

## License

Original project work uses the [MIT License](LICENSE). Adapted material retains its [third-party notices](skills/atlas/THIRD_PARTY_NOTICES.md) and included licenses. Keep the licenses and notices with package and standalone skill copies.
