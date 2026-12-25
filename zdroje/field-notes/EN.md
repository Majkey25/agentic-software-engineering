# Field notes · 25 December 2026

## Can I merge this revision?

GitHub can combine two branches without a conflict even when the change is wrong. Before calling a PR ready, separate three questions.

### Does the problem still exist?
Try the smallest failing case on the target branch as it stands today. For the download on page 47, compare the actual bytes, not the success notification. If the original now passes, look for the fix that landed. A second patch may no longer be necessary.

### Can someone else verify the fix?
Give a reviewer the PR revision, input and expected output, not the author's diagnosis. Have them try the original and the patch independently. Run the relevant checks on the final revision. If two reviewers disagree, ask for a case that separates their predictions. Cap the review at three rounds; hand back the unresolved case instead of voting it away.

### What is GitHub waiting for?
Read the merge panel: wrong base, draft, conflict, failed or pending required check, missing approval, unresolved discussion or merge queue? Report the actual blocker. After a push, recheck which commit the result covers. Never bypass a rule to produce a green status.

> Ready for whom? Name the tested revision, link the evidence, state the remaining risk and say who may merge. Permission to prepare a PR ends there.

## Start the app twice

Two agents both report that their tests passed. One may have tested the other's server. Find that out before assigning a third task.

### One checkout is not one environment
Start the base and the candidate in separate worktrees. Give each its own port, scratch directory and writable database. A shared read-only fixture is fine; restore a fresh copy for each run. Keep secrets out of Git. Document variable names and safe local defaults; supply only the test credentials the task needs.

### A two-window check
Seed the first database with a document named BLUE and the second with GREEN. Open both URLs. Rename BLUE, reload both windows and confirm that GREEN has not changed. Stop the first server. The second should still answer and return GREEN. If either check fails, fix the setup before comparing results.

### When the machine fills up
Measure peak RAM, CPU and disk during the test, not at idle. Queue the next build if two already make the runner swap. Use another approved runner only when it can reproduce the same fixture and dependencies. Clean up just the processes and data this run created.

> The handoff is one startup command, the fixture version, where to find each instance and one command to stop it. Try it from a clean checkout.

## Which thread needs an answer?

A reviewer needs a product decision. Another agent is compiling. Both threads look busy, but only one can use your attention.

### Keep a queue of decisions
Leave running work out of the action list. Bring a thread back when it needs an answer, has evidence ready to review or reaches an agreed deadline. Snooze a task until a named dependency changes. Close it only after saving its PR, result and next owner. A merged PR can still leave a rollout check open.

### Pick the work before splitting it
Number the findings so you can select the ones worth pursuing. Ask the coordinator to recheck those against current main and open PRs. Drop duplicates. Give each independent change a worktree and a small PR. Keep changes to the same interface together or decide their order first.

### Returning after a day away
Ask for the branch and revision, the last result someone actually observed, what changed on main and the one decision that remains. If the agent cannot find the test output, the status is unverified. Run the test again rather than reconstructing progress from chat.

> A useful handoff: “The export keeps all four bytes locally. CI is still testing the new head. Check the download job before asking for review.”

## Where did the build spend its time?

A release took twelve minutes. Buying a faster runner will do little if nine minutes were spent waiting for one.

### Measure the wait separately
Take a few comparable PRs or releases. Separate queue time, setup, downloads, compilation and tests. Look for the longest chain of dependent jobs; adding up jobs that run together exaggerates the delay. Compare cold-cache runs with cold and warm with warm.

### Give the agent a target
Example brief: “Cut the median time from push to a usable result by a quarter on this workflow. Keep the same tests and platforms. Try at most two changes and report runner minutes as well as elapsed time.” A useful smaller gain is worth reporting; missing the target is no reason to skip a check.

### Keep experiments separable
Tag related PRs with one label or title prefix. Change one bottleneck per PR and repeat the same workload on base and head. Check that failing tests still block the build. If parallel jobs finish earlier but cost twice as much, put both numbers in the handoff.

> Also try this on agent tool calls: was the agent reasoning for eight minutes, waiting for a test, or rerunning a command because its error was unclear?

## Turn one bad run into a test

An agent reported “export works” after clicking Download. It never opened the file. The next agent inherited the same instructions.

### Keep the failure, not the conversation
Use only approved task history. Record the tool version, starting state and missed check. Replace private files, identifiers and credentials with invented inputs. Keep only the trace needed to explain the mistake; set a retention limit for the original log.

### Grade the outcome
Replay the old instructions against a deliberately broken export. The exercise passes only if the agent notices the missing byte and reports the failure. Add a working export as a control: an agent that rejects every build should not pass either. First demonstrate the old failure, then change one instruction or tool and repeat.

### How much reasoning did it need?
Run the same cases with the same tools at two effort levels. Repeat them, compare missed defects, false alarms, time and cost. Try a fresh case that was not used to tune the prompt. If the cheaper setting holds up, use it for this task class. Shorten the prompt one piece at a time and rerun before keeping the cut.

> Commit the scrubbed fixture, what counts as success and the replay command. Do not commit the session history.

## Which old issues can close?

An issue from last year has no recent comments. That tells you when someone last wrote, not whether the bug is gone.

### Look for a reason, not a quota
Review a small batch against the current supported version. For each item record the reported behavior, how you checked it and one recommendation: still reproducible, fixed, duplicate or needs a decision. Link the fixing commit or matching issue. If the environment is unavailable, say so; it is not evidence of a fix.

### Keep the useful part
An old PR may have the wrong implementation and the only input that triggers the bug. Save that input as a regression case before recommending closure. For apparent duplicates, compare the trigger and expected result: two exports can both be empty for different reasons.

### Calibrate on the first batch
Have the owner inspect a few recommendations, especially the uncertain ones. Use their corrections to guide the next batch. Permission to investigate is not permission to close or reply. Keep the link and a short reason so a later report can reopen the case.

> Inspiration for these six pages: Theo (t3.gg), “If you have a Claude sub, watch this”. The examples here are exercises, not measurements from a production run.
