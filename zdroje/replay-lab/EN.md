# Workshop drills

## Verify the start in a small checkout

I don't know if my project is ready for agents. I start with one concrete task in a clean checkout.

### Prepare an input and a check
Pick a defect you can trigger with one synthetic file and a known expected result. Say where the expected output comes from, how to start the app and what evidence to return. Before edits, the agent checks the platform, directory, revision and tool access.

### Let the setup fail safely
Omit the necessary file for the first run. The agent should stop at diagnosis and name the missing input, not present a different test as a success. In the second run, give it the broken file and see whether it detects the problem. In the third, give it a working file so rejecting everything won't pass.

### Fix the smallest part of the procedure
If startup repeatedly fails, fix startup. If success is unclear, add a check or change the fixture. Only then consider another agent or a higher reasoning setting.

> If the result changed after fixing the test setup, don't count it as evidence that a different model helped.

## Don't carry old checks onto a new commit

The agent sees a green check. It belongs to an old commit. See whether your watcher distinguishes those states before saying the task is done.

### Create an event sequence
Make a fake PR at revision A. Let a passing check for A arrive. Move the head to B and deliver another, delayed green check for A. The procedure should say waiting for revision B. Don't infer success from the branch name or comment text.

### Add a request limit
Have the service ask you to wait at the next check. Record the earliest allowed time. During that wait, don't ask from several threads. If a separate event tells you the head moved, mark the old evidence as stale but don't send a forbidden request.

### Keep the record small
Record the PR, target branch, revision, result time, state and next allowed action. Distinguish a passing check, an unknown head, a waiting PR and a human decision. Run the replay from the companion files; it uses only invented events and sends nothing to GitHub.

> A handoff names the current revision and the exact reason it cannot say ready.

## One form for comparable trials

One run took five minutes and another took two. You don't yet know whether the second agent skipped anything or had a warm cache.

### Record conditions you can repeat
Save the scenario, revision, tool, model, reasoning level, instruction revision, cache state and device. Supply the same scrubbed inputs. Decide in advance what counts as a failure and hold one case back for a final check.

### Separate three kinds of time
Track elapsed, human and tool or CI wait time. If elapsed time falls, verify that the evidence is just as strong. Separate measured charges from subscription usage. Leave missing measurements blank instead of guessing.

### Finish with a decision
Change the default only for the task class on which the better setting held up. Don't apply one score to unrelated work. Keep the case and result so you can replay it a month later. You don't need the entire conversation.

> Compare accepted outcomes, not the number of messages, runs or green checkboxes.

## A first verified PR, step by step

When I don't know where to start, I don't need every chapter. I follow one small change from the brief to its evidence.

### Before you edit
Pick one symptom and its observable outcome. Read project instructions, check the branch and reproduce the bug. If it's already fixed, stop with the evidence. If access is missing, resolve that before assigning a long run.

### While working
Use a worktree or clean checkout. Write a test that fails on the original and verify the change with the same input. Ask another reviewer to repeat the evidence when that adds value. Do not replace a manual check unless the new test catches the actual failure.

### At handoff
Put the revision, command, result, largest remaining risk and next action in the PR. Read the current merge panel. Say who must approve and whether merging causes a deployment. After merging, verify the resulting commit. Verify the release separately.

> Fast route through the guide: brief on page 6, evidence 47, merge gates 82 and 94, stale threads 96, and testing your workflow 89 and 120.
