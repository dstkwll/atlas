---
name: atlas-verify
description: Verify a delivered software change against its intended behavior, or check whether existing evidence still covers it. Not a request to fix or release it.
disable-model-invocation: true
---

Use the [Atlas lead](../atlas/SKILL.md) and [test adequacy](../atlas/references/test-adequacy.md) to check the actual result. For a repeatable or potentially stale recipe, also use [project verification](../atlas/references/project-verification.md). Name the methods and their purpose. Unless separately authorized, verify only; do not repair, approve or publish. Report missing dependencies rather than assuming a successful check. Install this entry with its sibling `atlas` folder.
