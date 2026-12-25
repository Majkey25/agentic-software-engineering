# Workshop for working with agents

## Look back over the last 30 days

I don't start by asking which model was slow. I look for the point where work stopped moving.

### Give the agent a brief
Review the approved history for this project over the last 30 days. Find runs that waited longer than they needed to. For each, report the task, the first avoidable step, elapsed time, evidence and one change that would remove the wait. Do not edit anything yet.

### Separate the causes
Mark waiting for a person, a CI queue, a slow tool, limited CPU or RAM, missing access and work repeated after an error. Separate elapsed time from time spent doing work. If the record has no timestamps, don't guess. Look at frequency and impact. One long build is different from ten needless restarts a day.

### Start on one machine
Start with one project and a few traces. Then compare only approved machines and accounts. Record gaps in the data. Give original logs a retention period based on their sensitivity, not on how many fit on disk.

> Hand back three recurring bottlenecks, the evidence for each, a proposed fix and a way to check whether it helped.

## Recreate the failure in a test room

A trace shows how an agent missed a bug. A repeatable case shows whether a change to its workflow fixes the miss.

### Capture versions, not private text
Record the commit, model and settings, available tools and interfaces, enabled skills and order in which project instructions loaded. Keep the revision of your own instructions, such as AGENTS.md or CLAUDE.md. If the provider's internal instructions aren't available, record the environment version and that gap. Do not copy credentials or private instructions.

### Build the smallest faithful scene
Make a synthetic file, a starting state and the tool response that triggers the miss. Say what is real and what is stubbed. If the failure is about tool registration or skill selection, run the same kind of agent in an isolated test environment. A test of the final chat response alone will not cover that failure.

### Show both sides of the test
Reproduce the original miss with the old configuration. Then change one thing. Run both a broken and a working case, plus at least one new input. Record the same evidence for both revisions. Check the synthetic data, command and scoring rule into the repo.

> Start with the pair of files from page 47. The broken export loses one byte; the working file must not be flagged.

## Make the cheaper setting earn its place

A stronger model may spot a bug that a cheaper one misses. That doesn't mean I need it for every label change.

### Pick different kinds of work
Take ten past tasks if you have them: a routine edit, a change across modules, a subtle regression and a task where the output needs checking. Turn them into scrubbed test cases. Decide in advance what an unacceptable miss looks like. Score the actual outcome and evidence, not the length of the answer.

### Change one thing at a time
Start with two effort levels on the same model, tools and inputs. Use fresh sessions, repeat runs and compare success, elapsed time, retries and cost where available. Then trim context in a separate experiment. Rerun cases you didn't tune on.

### Save time as well as context
Before changing caching, check whether you are waiting on a tool or repeatedly reloading context. Compare cold runs with cold and warm runs with warm. Limits and cache retention vary by tool, plan and date. Do not turn remaining subscription usage into a supposed API bill.

> Use the cheaper setting only where it holds the agreed quality bar. Recheck the procedure when the model or tools change.

## Give longer work an end

Changing one condition need not take an hour. Finding why an app moves so much data can justify several separate experiments.

### Ask for an outcome, not hours
Measure bytes transferred when opening the same thread on mobile. Try to cut them in half without harming freshness or responsiveness. Record the revision, scenario, sample, baseline and actual improvement. A rejected experiment with a reason is useful too.

### Split alternatives, not one file
Have a coordinator propose independent experiments, assign owners and label the related PRs. Compare competing changes to the same part before opening PRs. Each piece should be possible to verify, merge or revert on its own. Merging is not part of an experiment by default.

### Set a brake
Set a deadline with a time zone, a concurrency limit, a maximum number of attempts and approved resources. Set a real time limit if the tool supports it. At cutoff, save evidence and stop starting new attempts. If the agent is repeating a completed check, another loop adds nothing. Use /goal only when there is a finish you can verify.

> It is fine to miss the target. Hand back the best verified attempt, what it cost, and why another run isn't worth it.

## When one machine is not enough

Before moving work, I check what really slows it down. More CPU won't make a remote request faster. Two concurrent builds can make both slower.

### Write down available capacity
Measure peak RAM, CPU, disk use and time on a representative run. Limit concurrency so there is headroom for other work and cleanup. If another approved machine is available, send one reproducible run first. Record access boundaries and cost; get approval before adding capacity.

### Carry over the test conditions
Use the same revision, tool versions and scrubbed snapshot on the approved host. Keep shared fixtures read-only and give each run its own copy. Isolate ports, databases and results. If the data may not leave its original machine, use an approved substitute or keep the task there.

### Use one job record
The coordinator records task, machine, branch, status, evidence and the next step. SSH or cloud runners are just ways to start the work. Another agent should be able to reproduce the result without the original chat. Clean up only the temporary resources belonging to the run.

> When work stalls, check for missing capacity, an input, a decision or permission. Changing machines solves only the first of those.

## A second review is not a second yes

The author says the export works. A second model may agree because it was handed the same assumption.

### Start without the author's verdict
Give reviewers the same commit, scenario, expected result and startup commands. Ask one to look for a regression and another for a simpler approach. For a risky change, require a real run in a clean environment. A reviewer who only saw the diff should say so.

### Turn disagreement into a test
Does the downloaded file stay stale after editing the input? Check it in three steps in the running app. The author can supply missing startup instructions. The reviewer reruns the test on the latest commit and records the result. After three rounds, hand the unresolved decision to a person.

### Keep thread state and work state separate
Leave running threads alone; pin a waiting one if it blocks the next decision. Snooze work that cannot move until a particular event. When you return, ask for the revision, last verified result and open decision. An inbox that clears a merged PR must not hide an outstanding release check.

> Different models can complement each other. Agreement cannot replace missing evidence or a required human approval.

## From PR status to the next step

The branches combine without conflicts, but the merge button still won't work. Find out which condition hasn't been met.

### Read the status and pin the revision
Note the target branch and head SHA. Open the merge panel and required checks on GitHub. From a terminal, use gh pr view and gh pr checks; the appendix sources give both commands. If GitHub is still calculating mergeability, wait briefly and query again. Conflict-free is not the same as ready.

### Fix the cause, not the icon
Resolve a conflict under the branch rules and test again. For a missing check, trace its name, commit and trigger. If the repo uses a merge queue, required checks must run on the combined revision too. Save the log for an intermittent failure rather than retrying everything until it happens to pass.

### Hand back the exact blocker
When the revision changes, verify the checks and whether approvals still apply. If you need a code owner or a deployment decision, name the role and reason. Don't use an administrative bypass as a substitute for a required check.

> Put the tested revision, evidence, remaining merge gates and authorization in a single short handoff.

## An audit is not a mass deletion

An agent found a thousand lines that look unnecessary. That count is not evidence that they are safe to delete.

### Audit in read-only mode first
Look for abstractions without a caller benefit, duplicated logic, unused options or tests covering the same contract. For each finding ask for a location, observed impact and a way to verify it. For old issues look for the fixing commit or a reproducer on a supported build, not a closure target.

### Try one small cut
Pick one coherent case. Before removing a test, deliberately break the behavior in a local copy and check that another test catches the regression. A test that has been green for years may still guard a boundary. If the evidence is missing, keep it.

### Treat rewrites as experiments
Want to compare a language or architecture? Port the behavioral tests first. Rewrite only a small portion in an isolated branch. Compare the same input, speed, memory, build time and maintenance cost. If the gain doesn't meet the agreed bar, keep the original.

> A useful audit may end without a commit. Hand back the changes that are not worth making and why.
