# Everyday operations with agents

## A snoozed thread can keep working

T3 Code offers three different ways to clear a thread from your list. A thread disappearing is not evidence that it stopped.

### Snooze hides work but does not stop it
Defer a thread until you want to look at it again. It can keep working. A question, error or approval can wake it early. To stop a command or cap spending, stop the work rather than snoozing it.

### Settle means done for now
Move finished work to Settled: it stays searchable and a new message can reactivate it. Save the PR, result and any remaining release check first. Depending on settings, idle terminals and some project actions can stop at settlement. Automatic settlement after a merge does not prove a release.

### Archive is stronger
An archived thread leaves the ordinary list and search and cannot receive new messages until restored. Don't archive a thread that still receives scheduled runs. Check that delegates finished and no decision is pending before you archive their parent.

> Keep Working out of sight, pin one real blocker, and save the evidence when finished. Tidying the list is not the same as stopping work.

## Who answers a child agent's request?

A delegate looks like another thread. That doesn't mean every tool treats it as an independent, writable chat.

### Two delegation paths
T3 Code can create a delegated thread, for example in a separate worktree on another approved machine. You can interact with it directly, and the parent can surface its requests. A provider-native child is read-only in T3 Code; give it new guidance through the parent.

### Choose the place that can prove the result
Static inspection can run on another machine. A visual or integration test needs a suitable environment. Before using another provider, check what data may leave the original environment. Don't have two workers edit the same checkout without coordination.

### Try it before the big task
Delegate a small read-only task. Verify where state and results appear, where requests surface and where a reply belongs. Then try a separate worktree and show its branch and directory. Don't archive the parent while a delegate still needs a decision.

> Return evidence and a blocker to the parent, not a copy of every progress message.

## One project action, not ten instructions

Starting the dev server failed again. Instead of adding another line to every prompt, make one launcher that works in a clean checkout.

### Separate setup, start, test and cleanup
Give the exact command, platform and expected result location. Use disposable local fixtures. At startup, record the port, path and process identifier. At cleanup, stop just that process and verify that the other instance still responds.

### Put the action with the project
T3 Code documents project actions shared through t3.json. Put safe commands and defaults there, not credentials or pairing material. Custom worktree creation and removal commands require approval. Read an action from someone else before running it: it isn't just a label in settings.

### Verify the preview
A preview opens one address. Compare its port, instance and revision before handing it to a reviewer. A localhost link on a phone does not necessarily mean the machine running the app. Use an approved preview and keep access tokens out of public PRs.

> Exercise: Start two instances and stop the first. The second must still respond. Don't switch previews until you know which build each shows.

## Memory is not live state

Last time, the PR was blocked. Memory kept a sentence that now sounds like a permanent rule.

### Sort facts by how long they last
Team invariants belong in versioned instructions or tests. A design decision belongs near the project it affects. Temporary status needs a PR link, version and time. Personal preferences belong outside the repo and only if they will be useful again.

### Verify what really loaded
Give the same task to a fresh thread. Check whether it found the current rule and evidence instead of repeating an old claim. If automatic memory distorts the result, compare runs with the same approved sources but without that layer. Don't promise that turning off a feature erases history.

### Fix the cause, not just the reminder
Reproduce the mistake in a clean checkout. If a command is hard to discover, fix the command. Add a glossary example for confused terms, or a test for a regression. Add memory only when no more dependable place serves the purpose.

> An old message explains a decision. The live PR tells you whether it can merge today.

## Cost per accepted result

A faster model can save time on the first attempt and add work in the fixes. Tokens spent alone do not tell you what was worthwhile.

### Count the whole attempt
For the same problem, record runs, tool time, human time, test outcome and time to acceptance. With metered API usage, separate ordinary input, output and cache according to what the service actually reports. Host, browser and CI costs are different from inference.

### Convert only what you know
For a subscription, measure the share of the actual allowance rather than assigning an imaginary price per million tokens. For an API trial, measure the real cost for that plan. Don't turn one model's benchmark result into somebody else's operating budget.

### Try the cheaper evidence first
Set up measurement once, confirm the same input and then vary the setting. Removing a minute from each tool call saves time too. Allow more work when it gets new evidence, not when it repeats the same check.

> Compare the entire task, including repeats and review. A result without usable evidence counts as an unaccepted attempt.

## Write status for a reader who cannot see the log

One tool shows a terminal; another collapses the output. The agent may say done because it assumes you can see the evidence.

### Put evidence in the handoff
Finish with the outcome, revision, command and what the command actually returned. If there is a separate artifact, give the right path or approved link. Leave long logs separate. Don't expose sensitive arguments or output the recipient should not read.

### Report when the next decision changes
A long run can start with one line of orientation. During the run, speak up if an input is missing, approval is needed, risk changes, or the user can do something useful. Leave ordinary work in Working. A status message is useful when it changes the next step.

### Test it with logs collapsed
Hide tool output and give a teammate only the handoff. Ask them to find the artifact, repeat the check and say what is still missing. If they cannot, do not rewrite for length alone; add the one thing they needed.

> Don't just write that a test passed. Say what ran, on which revision, and what observed result it established.
