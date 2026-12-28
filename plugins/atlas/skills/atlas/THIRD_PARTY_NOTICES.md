# Third-party notices

Portions of the guidance are adapted from [ECC](https://github.com/affaan-m/ECC), [HumanLayer skills](https://github.com/humanlayer/skills), [Matt Pocock's skills](https://github.com/mattpocock/skills) and [Diagram Design](https://github.com/cathrynlavery/diagram-design). Their contributions cover specialist engineering checks, visual explanation, type contracts, instruction authoring and maintenance, refactoring, planning deliverables, collaborative questioning and wayfinding, test-first techniques and diagram craft. Selected product-interface, user-research, quantitative-visualization, lifecycle, recovery and specialist diagnostic methods are adapted from [Agency Agents Collection](https://github.com/collectivestruggle/agency-agents-collection/tree/8ef49232e02431f7ca4792b487e5a85a7939ff3a). All use the following MIT license; these notices accompany plugin and standalone skill distributions. The diagram starter also carries its applicable notice for standalone copying.

The visual PR description guidance in `references/deliver-and-repair.md` is adapted from HumanLayer's [visual-pr skill](https://github.com/humanlayer/skills/tree/ca7c8088db69e315a8b2deea43820270457f8f3c/plugins/visual-pr). Its concise change outlines are integrated with Atlas's existing repository-format, validation and publication boundaries.

The PR before/after evidence and rollback-consequence guidance in that runbook is informed by Matt Pocock's [pr skill](https://github.com/mattpocock/skills/blob/49dd158d1076134a641b33efb035946536778336/skills/engineering/pr/SKILL.md), with observed comparisons distinguished from unverified improvements and recovery evidence distinguished from code reversibility.

The package's sibling `atlas-show-me` skill closely preserves HumanLayer's [show-me skill](https://github.com/humanlayer/skills/tree/ca7c8088db69e315a8b2deea43820270457f8f3c/plugins/show-me), with an Atlas name, portable HTML opening and explicit assignment boundaries. Its own `LICENSE` retains the HumanLayer MIT notice for independent distribution.

The bounded comparison and stalled-search guidance in `references/hillclimb.md` draws on the [pstack Hillclimb playbook](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/hillclimb.md), with local authority, evidence and stopping rules.

The verification examples and maintenance guidance in `references/test-adequacy.md` and `references/project-verification.md` draw on [Lauren Tan’s pstack verification skills](https://github.com/cursor/plugins/tree/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills).

MIT License

Copyright (c) 2026 Lauren Tan

Copyright (c) 2026 Affaan Mustafa

Copyright (c) 2026 HumanLayer

Copyright (c) 2026 Matt Pocock

Copyright (c) 2025 Cathryn Lavery

Copyright (c) 2025 AgentLand Contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

## Evaluation design

The original evaluation-design method is informed by the project’s existing evaluation work and Microsoft Vally’s [Writing Eval Specs](https://microsoft.github.io/vally/guides/writing-eval-specs/) guide. No Vally text, implementation or runtime is distributed.

The distinction between requesting a guide and receiving its contents was informed by Anthropic’s [trigger evaluation](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/skills/skill-creator/scripts/run_eval.py#L137-L154). No script or external grader is required.

## Source synthesis

The example in `references/source-synthesis.md` draws on the contrast between Addy Osmani’s [simplification guidance](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/code-simplification/SKILL.md#L32-L39) and its [behavior grader](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/evals/plugin/simplify-fires-on-pasted-function/graders/behavior-kept-and-explained.md#L5-L7). The caller context distinction is informed by Compound Engineering’s [evaluation note](https://github.com/EveryInc/compound-engineering-plugin/blob/968d5ad445a5f8d4844f3174a0834606cf334373/docs/solutions/skill-design/callee-skill-evals-need-caller-shaped-tasks.md#L43-L45). The guidance and exercises are original; no upstream code or tests are bundled.

## Recovery, transitions and alternatives

The following sources informed original Atlas guidance and examples. These references credit ideas, not dependencies or bundled implementations.

- Recurring friction and model transitions: Compound Engineering’s [retrospective evidence](https://github.com/EveryInc/compound-engineering-plugin/blob/968d5ad445a5f8d4844f3174a0834606cf334373/skills/ce-retro/references/candidates-and-proof.md), [caller context](https://github.com/EveryInc/compound-engineering-plugin/blob/968d5ad445a5f8d4844f3174a0834606cf334373/docs/solutions/skill-design/callee-skill-evals-need-caller-shaped-tasks.md) and [model turnover](https://github.com/EveryInc/compound-engineering-plugin/blob/968d5ad445a5f8d4844f3174a0834606cf334373/.agents/skills/ce-skill-work/references/model-turnover.md); Anthropic’s [skill creator](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/skills/skill-creator/SKILL.md) on repeated work in successful runs.
- Planning and corrections: Matt Pocock’s [Wayfinder](https://github.com/mattpocock/skills/blob/a4351dd7ce7ab86cc94a183efb05abaccbae2470/skills/engineering/wayfinder/SKILL.md) and HumanLayer’s [outline revisions](https://github.com/humanlayer/skills/blob/4d69d20f6e9b57b4fcf0d501ccfb1be961f0f329/plugins/rpi/skills/rpi/references/iterate-structure-outline/process.md). The distinction between delivery and a saved critique draws on Paul Bakaus’s [Impeccable critique](https://github.com/pbakaus/impeccable/blob/4216d6b1d942f86182a098b63badabaff4019138/skill/reference/critique.md).
- Review and synthesis: Addy Osmani’s [doubt-driven development](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/doubt-driven-development/SKILL.md), Garry Tan’s [deliberate keeps](https://github.com/garrytan/gstack/blob/09b19ebef0fdc27fa24251459a1b30035416491e/learn/sections/taste.md), Peter Steinberger’s [change attribution](https://github.com/steipete/agent-scripts/blob/77fc218f56e3bedcbb881d2bab529d34e83a0267/skills/github-deep-review/SKILL.md) and Compound Engineering’s [verification of combined proposals](https://github.com/EveryInc/compound-engineering-plugin/blob/968d5ad445a5f8d4844f3174a0834606cf334373/skills/ce-bakeoff/references/verification.md).
- Bounded search: Andrej Karpathy’s [experiment log](https://github.com/karpathy/autoresearch/blob/6c087cb5e2185879fc7fe0426336b95e5fb65275/results.tsv), Udit Goenka’s [exploration strategy](https://github.com/uditgoenka/autoresearch/blob/81ec53b0e82046c5a085b70ea7a25a808a4c928d/.claude/skills/autoresearch/references/fork-and-flush.md) and GEPA’s separate [candidate selection](https://github.com/gepa-ai/gepa/blob/a745fdff850e352650bb419809295843c07485be/src/gepa/gepa_utils.py) and [returned result](https://github.com/gepa-ai/gepa/blob/a745fdff850e352650bb419809295843c07485be/src/gepa/core/result.py). Atlas does not prescribe their schedules or scoring policies.
