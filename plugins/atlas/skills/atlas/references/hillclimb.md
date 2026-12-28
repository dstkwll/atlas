# Hill climbing

Use when the assignment is to improve an outcome through measured attempts. For a single performance diagnosis, use [Performance](performance.md). An inspection request is not authority to change code. A bounded experiment does not authorize new spending, ongoing services, extra workers, commits or deployment.

## Establish the comparison

Name the workload, user-visible outcome, direction of improvement and nonnegotiable constraints. Preserve the best supported revision, test inputs, target, budget already used and stopping conditions across resumes. After interruption, match the score to the exact tested revision and account for attempts already spent, including failed starts where they count. Don't assume the latest file earned the best score. Pick a practical effort bound if none was given. Don't invent a product tradeoff to settle competing objectives.

Prove that the check distinguishes the failure from correct alternatives. Include work completed and errors alongside time or cost. For example, a faster export that dropped records fails. Establish normal variation before treating a small difference as meaningful. For [agent guidance](guidance-improvement.md), include an ordinary-prompt baseline for new behavior, keep expected results outside the actor's workspace and reserve independent cases for confirmation. A test that every version passes cannot demonstrate superiority.

On a long search, ask which premise even the improving trials leave untouched. If a different premise could matter, leave room to test it and confirm the result before small gains consume the budget. An early detour spends that same allowance. No fixed cadence, restart or extra workers are implied.

## Decide each change

Use one observed shortfall to predict what a reversible change will improve. Try it against the current best in isolation. Inspect the actual outputs and important failure paths under the same workload, instrument and limits. Recheck promising differences when noise could change the decision. Keep a change only when the gain clears uncertainty and the constraints hold. Prefer the incumbent on a tie unless a simpler or cheaper result independently meets an accepted objective. Undo only your trial changes and preserve unrelated work.

An invalid measurement is neither a win nor a loss. Pause affected comparisons. If fixing the measurement is in scope, establish comparable baselines again before resuming. Resource limits still apply. Keep attempts and evidence in the existing record or response. For a useful rejection, retain what it lost against, under which conditions and what would warrant revisiting it.

Choosing what to build on isn't choosing what to return. A specialist that wins on rare inputs can suggest the next change even if it loses overall. Test the borrowed idea against the incumbent on those inputs **and** the full workload. Return the verified winner under the agreed objective, not the most interesting experiment.

## When progress stalls

After repeated misses, identify an assumption shared by the failed attempts. Test what would disprove it before tuning another variant. When the failure recurs, prefer a regression check that rejects the observed mistake and accepts legitimate alternatives over another reminder.

A missing decision, permission or resource blocks only the work that needs it. Name what would unblock it and continue independent authorized work within the remaining budget. Respect explicit pauses. Stop at the target, the applicable limit, or when no worthwhile authorized trial remains. Report the baseline, best result, tradeoffs, rejected alternatives and stopping reason proportionately.
