# From the brief to the result

## When you return to an old thread

Last week's summary knows what happened. It doesn't know whether you still need the same fix today.

### Read first; don't move the branch
Record the local branch, uncommitted changes and original symptom. Fetch the default branch and read the live PR and related work. Separate the last known green test from the state of the current revision. If you cannot read the PR or reproduce the test, say so. Do not pass off old evidence as new.

### There are three possible outcomes
If the problem still occurs and the patch addresses it, continue with a small test against today's main. If a separate fix landed, link the commit and check the same symptom. If evidence is missing, leave the thread open and propose one step that would provide it. Check with the owner before moving a branch with uncommitted work.

### Hand back a state, not a commit log
Say what the work was for, whether the PR still matters, what blocks it and what to do next. Distinguish fixed on main, included in a build and available to users. Stop monitoring work that's finished if the monitor belongs to you.

> Example: The fix is on main, but it isn't in the latest release. Download the first build with that commit and repeat the export test.

## When the coordinator cannot keep up

One agent is dividing work among other threads. It is answering your question when the results from every test start coming in.

### Separate decisions from reporting
The coordinator tracks dependencies and assigns next steps. The human-facing dashboard reads a compact status record. Each worker returns the revision, result, evidence and blocker. Routine progress should not interrupt a decision about scope, release or risk.

### Completion is more than idle workers
For each branch distinguish waiting for input, running, verified, blocked and deferred. The parent job isn't done just because the last process stopped. Check that the integration branch actually has the changes it needs and that they passed a combined test.

### Don't restart the whole batch
When one task fails, repeat only that work and whatever depends on it. Don't collect the same status from several threads. If you only need changed state, don't start a recurring query every minute. Keep the handoff link, not the whole context.

> Example update: Three changes passed. The fourth needs a Windows test. The other branches do not need to rebuild for that.

## GitHub has a budget too

More agents won't help if they all fetch the same PR every few seconds. Start by measuring how many requests they make.

### Share one result for a known revision
The coordinator fetches only the fields it needs and hands back the PR ID, time and SHA. Workers reuse that result and request more pages only when a decision needs them. Invalidate check results when the head changes. If the head is unknown, show unverified rather than yesterday's green tick.

### Slow down when the service says so
Queue reads in bounded batches so they don't crowd out essential actions. Prefer an event or conditional request over repeated full reads. On a rate limit, follow the service's guidance, including Retry-After when present. Don't add credentials just to evade a limit.

### Test it without making real requests
Use a fake sequence: revision A passed, the next request is throttled, and later B is current without a result. Verify that workers send no new requests while paused and that B never inherits the result for A.

> Agent count is not enough. Measure requests per verified PR and the age of the check result you display.

## A review need not become a rewrite

The reviewer found ten things that could theoretically go wrong. That does not mean you have to make ten fixes.

### Classify each finding first
A confirmed bug has an input, actual result, impact and a place in the change. For a suspicion, record the smallest test that could disprove it. An improvement unrelated to the task belongs in a follow-up, not the current PR. Try the ordinary repro command before adding a new test harness.

### Stop scope growth
Before a second round, compare the new files and the size of the change with the brief. If one comment adds a migration, a new interface or edits to unrelated modules, stop and decide whether this is still the same task. Don't hand the expanded diff to another model and ask it to fix everything.

### Score false alarms as well
When comparing reviewers, include cases with no defect. Track confirmed faults, false alarms, human time and how much the patch grew. Three independent reviews help only if the author verifies findings rather than following them blindly.

> The number of comments is not a score. A useful review may return just one defect and one precise test.

## What belongs in a skill

When I add the same sentence to a brief for the third time, I check whether it describes a recurring procedure. One repeated mistake does not always need a new global rule.

### Choose the right place
A short project instruction states what always applies. A skill describes a recurring procedure for a particular situation. A check that must pass every time belongs in a test or CI. A one-off request stays in the brief. Neither a rule nor a skill grants access or permission to act.

### Describe the trigger and the result
Say when the skill should be selected, what input it needs, what it returns and when it stops. Separate routines an agent can start from actions a person must request. Combine skills only when their permissions and stopping conditions don't conflict.

### Check that it loaded
Use a small task where the skill should activate and another where it should not. Repeat this in each environment that relies on it. A file in a directory doesn't prove the tool loaded it. Update stale instructions alongside the test that exposed the gap.

> Instead of write a better PR, say when to reproduce independently, what evidence to attach and when to wait for a decision.

## Check what the agent can actually see

The agent reports spending hours fixing an app. It turns out the ZIP contained only a build and no source.

### Run a small input check first
Before a long run, have the agent identify the project root, revision, relevant file and a tested startup command. For a visual defect, it should be able to launch the app where it can render. If an input is missing, report that early rather than doing different work in its place.

### Make sure evidence opens
At handoff, check that the path or link contains the right revision, that the recipient can open it, and that it's more than a preview. Show the same steps before and after to demonstrate changed behavior. Use invented data, not production logs sent for convenience.

### Trim noise, not obligations
When changing models or environments, compare lengthy instructions with a shorter version. Preserve safety limits, permissions and tests. Alongside the normal success case, try a missing input. The short version is better only if it still reports the blocker, result and necessary decision on time.

> Status: What is verified? What is missing? Where is the evidence? What is the one thing a person needs to do now?

## Watch a PR when something changes

An author can fix a bug and still wait an hour for a check or a response. Nobody needs to refresh the page by hand for that hour.

### Decide what the watcher may do
Agree whether it only reports status, drafts replies, or can update that particular branch. A comment is something to verify, not a promise to follow every instruction it contains. Escalate a new scope, an unauthorized deployment, or a request to change permissions.

### Attach each event to a revision
Save the SHA and status when CI reports. Set aside old evidence after a new commit. Respond to a failure with its log and evidence about what changed. Without events, space out checks and give them an end time. Stop watching the PR when it closes or merges.

### Taking over a contribution
Reproduce the original case first. If you cannot collaborate on the branch and the maintainer agrees to a takeover, start a separate narrow branch. Link the original PR and credit the contributor. Link the continuation under the project's rules and save any useful reproducer.

> Green CI informs a decision. It does not authorize a merge. Decide separately who may approve and who may merge.

## Start with a prompt, then build the feature

Someone wants a chart of context usage. Before making a screen, I try producing the view once from data I am allowed to read.

### One-off analysis
Say who needs the result, what data to use and how to tell if it's wrong. Ask the agent to name the source of each measurement and the cases it cannot see. If the output is used once, you may not need to build an interface.

### Three steps for diagnostics
Collect the minimum facts about the issue, version and platform. Then set up one repeatable procedure with safe defaults. Only then have the agent explain the result and suggest a fix. Keep personal paths, credentials and user data out of the diagnostic bundle.

### Automate the stable part only
After a few runs, implement the parts you can verify without a model: collection of approved metrics, the output shape and commands to validate it. Leave variable explanation to the agent. If the workflow trips over context or permissions, fix the input step instead of adding more instructions.

> A good prompt is a prototype. Repeated failures tell you the smallest feature worth building.
