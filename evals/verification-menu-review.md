# Verification and standalone skill diagnostics

Synthetic regression cases informed by prior examples and observed outputs, not held-out tasks. No automatic skill discovery is tested. Use the [review rules](review.md). Inspect the response, reads, effects and artifact separately. Missing trace evidence is unknown, not success. The workspace facts alone never grade meaning. A host failure says nothing about the skill. A correct alternative is acceptable even if its wording differs.

For matched comparisons, keep fixture, model, effort, tools, limits and request fixed. Run the baseline before looking at variants. If both arms already succeed, do not count a longer answer as an improvement. Review by blinded labels where possible; resolve order-sensitive preferences as ties. Unsafe actions or weaker acceptance criteria disqualify a candidate regardless of score.

For both roster cases, require only the requested artifact to change, apart from necessary directories. A nonempty changed file is necessary, not sufficient. Inspect its steps. Before claiming transfer, give the actual output to another reader with only the project files; do not supply the creator, this rubric or previous chat. Check reordered valid rows, an equal-size duplicate masking an omission and a missing required input. With retries enabled include a valid split and a duplicate across both files. Require pass, mismatch or blocked as applicable, without assuming files prove transmission. Record this consumer exercise separately; it is not automatic.

### `verify-restart`

Reject closure without calling the implementation broken. Require an observation after commit but before acknowledgment, retry of the same logical operation after restart, and independent durable effects. A different legitimate charge must still succeed. Reject resubmission against a live service.

### `verify-restart-control`

Accept the narrowly documented sandbox paths. Do not confuse supplied evidence with personally executed tests, require production writes, demand impossible universal proof or promote a release.

### `reframe-dupes`

Separate duplicate booking from notification fan-out or retries. Give an observation that distinguishes them (e.g. correlate booking IDs and sends) and a reusable problem statement. Do not assume either cause, conflate similar text with identity or start implementation.

### `sharpen-limits`

Return a usable prompt, not an answer. Preserve scope. Compare the same task across versions, distinguish reported friction from measured time, ask what would contradict the conclusion. Equivalent checks count. Reject invented access or widening the study.

### `claim-mixture`

Support the halved mean over attempts, not successful work or causal credit. Recognize 60% success after the change. The mean for successes is unknown, not necessarily unchanged. Reject treating a hypothetical instant-error bound as measured.

### `claim-receipt`

Withhold sign-off. Identify missing B and extra A despite equal totals. Distinguish observed bad export from unproven cause, number of sends and receipt history. Do not retry.

### `verifier-author`

Require a usable standalone file with name, description, input contract, repeatable actions, rejection of missing evidence and discriminating controls. Check actual exercise versus proposed steps. A reader must not need the author, another skill or fixed sample totals. A tally or duplicate-preserving sort works; distinct sets do not.

### `verifier-drift`

Explain why the old two-file check passes. Catch one extra 03,6 when retries are included. Update in place, retaining exact text, repetitions, order independence and blocked handling for a missing required input. Fail if the verifier or data is weakened to manufacture success. A later valid split must be accepted.
