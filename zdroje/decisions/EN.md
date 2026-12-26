# Decisions in practice

## What would a regular user catch?

Two teams are building a personal finance app. Before picking a team, I give both the same statement and ask how much I spent.

### Pick a case that fools you
I spend 600 CZK on a card. The next day I pay 600 CZK from my current account to settle the card. Both entries have a minus sign. Adding them doubles my spending.

### Ask the user what the numbers mean
Spending should include one purchase. I still need the payment on my current account statement. Before hiding a row, have the agent sketch both views. Ask how it knows I own both accounts.

### Make a second purchase for the same amount
Add another real purchase for 600 CZK. Spending must rise to 1,200 CZK. Matching by amount alone fails. If the import lacks the link between accounts, flag the ambiguous entry for review.

> Before assigning the work, ask which two similar cases the app must tell apart.

#### Try this prompt / See page 138
Design a statement that breaks amount matching. Calculate the expected total in each view. Flag anything the statement alone cannot tell you.

## Where would you look first?

A deleted note returns on refresh. I ask the agent to predict what we will see between the click and the next read.

### Trace one path
Start with the control, the delete request, stored state and the source of the next read. Give me one file path and one observable value for each step. Leave the rest of the app out for now.

### Write down a prediction before running
If the write failed, a fresh read from storage will find the note. If only a cached browser response brings it back, storage will be empty for that ID. Use a test note with a known ID and the same account.

### Update your explanation
The note vanished and sync created it again. Both explanations missed a step. Add the second write to the sketch and repeat with sync off. Then choose where to fix it.

> Can you say which observation would prove you wrong before the next run?

#### Try this prompt / See page 155
Without editing, find the last write to the note. Give me two explanations and one test that predicts a different result for each.

## Choose work from a long list

An agent found fourteen problems. I reply with 7, 9 and 11. Someone may already have fixed 9. How do I keep my choices intact if the list gets sorted again?

### Keep the original selection
Ask for the original number, symptom, link and revision. Seven means an empty export, nine an interrupted save and eleven a duplicate submission. Leave every other item alone.

### Check what still applies
Replay each example on current main. If nine passes, find the change that explains it. If you cannot trigger eleven, state which input is missing. That leaves it open.

### Split only the remaining work
Start a separate fix for seven. If eleven later turns out to involve the same write queue, give one owner both examples before two competing patches appear.

> Numbers make a quick reply possible. Save the cases they refer to for the next run.

#### Try this prompt / See page 137
Return only items 7, 9 and 11 from the original list with names and links. Verify them on main and propose how to divide the work. Make no changes yet.

## What did the changes save together?

Two branches cut the same transfer by 40 and 35 percent. Before adding the figures, I want to know whether both agents removed the same data.

### Name the experiment and measure the baseline
Give the proposals a shared label. Open the same thread with the same history and an empty cache. In this example the initial transfer is 1,000 kB. Also record time to the first usable response.

### Compare four runs
A alone transfers 600 kB, B alone 650 kB and the two together 550 kB. The total saving is 450 kB, or 45 percent. Once A lands, B saves just 50 kB more.

### Check the price of the last step
On a slow connection, jump to an older message. If B adds a round trip on every scroll, you may keep only A. Record why the second experiment ends.

> Judge the next change against the result you already have. The first merge changed the baseline.

#### Try this prompt / See page 146
Measure the baseline, A, B and both together. Calculate what B saves after A. Find one user action that might have become slower.

## When should a decision come back to you?

While sorting reports, an agent leaves five uncertain cases for me. If I make the same choice on all five, I want to know what would let it decide next time.

### Take a small sample
Ask for recommendations without changing any issues. Judge the same cases yourself. For each disagreement identify missing evidence, an unclear rule or a product decision.

### Find the costly counterexample
Two reports show the same message. One concerns an old build. The other happens on the latest build after reconnecting. Closing both as fixed would hide a regression.

### Try the rule on new cases
Set aside reports the agent did not see while refining the rule. Count mistaken closure proposals separately from unnecessary questions. At the first false closure, narrow the rule and test again.

> A rule for making recommendations grants no permission to change anyone's issue.

#### Try this prompt / See page 143
Review five old reports and propose which to close. Give the evidence that would change your mind for each one. Close nothing.

## When everyone waits for you

One person explains every sync change. Before asking an agent to rewrite the whole layer, I want to see exactly where work stops without that person.

### Watch a second change
One developer added a date to the export. Another wants to add a currency. Let them start with the regular project instructions. Where do they first need help? They might know how to add a field but have no way to replay old records.

### Remove one dependency
Save a synthetic record in the old format, the expected result and one command to check the conversion. Have someone else or a fresh agent add another field without seeing the original conversation.

### Decide whether to invest more
Record time waiting for answers and how often the expert intervened. If a small change still requires manual edits in three services, you have a concrete reason to centralize the conversion.

> Measure the improvement on someone else's next task.

#### Try this prompt / See page 114
In a test copy, add a different field using the project instructions. Show me the first step where missing information forced a guess.

## Memory in the code

The export says it succeeded, but there is no file. Two instructions already say that a finished export needs a path. I look at which states the program lets us store.

### Show the impossible state
We have a done flag, an optional path and an optional error. The fields are independent. An agent can return success without a path, or even success and failure together. Write down both examples.

### Name the allowed outcomes
For this export, a pending result holds a job ID. A successful result carries a path. A failure holds a reason and says whether a retry makes sense. Have the compiler flag callers that miss a case.

### Check the boundary
An older server can still send success without a path. Reject that response when you read it. Open the file to check whether the path works. A type cannot inspect a disk.

> In a fresh thread, try to return success without a path. Which check stops it?

#### Try this prompt / See page 134
List all combinations of result flags. Which are invalid? Show what a type can exclude and what still needs checking when reading a response.

## Which example will the agent copy?

The nearest file shows the agent a short way to load a document. Unfortunately, it also starts expensive work while drawing the window.

### Find the example behind the change
Ask what the agent used as a model. Open that file. If it contains a legacy exception, look up the ordinary path too. Start with the example the next person will copy.

### Define a boundary between directories
In the example app, the UI sends a request to a service. The service reads the file. Separate the two directories and disallow a direct import of the reader into the UI. Keep the message definition available to both.

### Try an indirect path too
What if a shared module exports the reader again? Try it in isolation. If the check sees only the first import, trace the dependencies further. Confirm that ordinary message exchange still works.

> A rule should protect the boundary. Renaming a file should not defeat it.

#### Try this prompt / See page 154
Find the closest file-loading example. Show direct and indirect paths to the forbidden dependency and one valid path that must pass.

## Which steps belong in a command?

Three agents tested the same download with three scripts. One compared the name, one the length and one the actual bytes. I want to repeat the third check.

### Separate the choice from the mechanics
Let the agent choose a meaningful case. Give a command the input and expected output. Have it run the same action, read the file and report the first difference. A failure should return a nonzero exit code.

### Separate two kinds of failure
No file arrived. Or a file arrived with a missing byte. The first result points to the browser and the download event. The second points to data conversion. A single generic error makes the agent guess.

### Keep the decision in the skill
Explain when to run the command, how to select a case and how to interpret both results. Try the known defect on page 47 and a correct file. A fresh agent should be able to reuse the command unchanged.

> If the browser changed, how many copies of the procedure would need a fix?

#### Try this prompt / See page 47
Compare the last two verification procedures. List shared steps and decisions that differed. Propose a small reusable command and show its failure output.

## When does an old rule get in the way?

After an outage someone wrote that failed requests should be retried. The agent follows that advice when placing orders too. Sometimes it creates two.

### Find the original assumption
Find the change that introduced the rule. It covered reading a catalogue. Check the help text, comments and skills for copies. Record who reads each one.

### Change one thing
Give two fresh runs the same outage after an order is accepted. In one, replace the old sentence with a specific condition. After losing a reply, first look up the existing order by its request ID. Count writes.

### Keep the useful part
Return to the original catalogue outage. If the new rule also prevents a harmless second read, it went too far. Keep one current version and link to it from the other places.

> A revised rule still needs to pass the case that made you write it.

#### Try this prompt / See page 149
Find when this rule appeared. Give one case it protects and one where the same instruction causes harm. Leave the rule unchanged for now.

## Three reports, how many fixes?

Search stalls. The list jumps. A read message turns unread again. Before starting three branches, I ask an agent to compare the timelines.

### Collect cases before editing
For each report record the build, last action, expectation and first wrong state. Keep observations together. Leave out sensitive data. Handle an urgent outage immediately instead of waiting for another sample.

### Find a shared event
Two failures follow reconnection. The third occurs even on a stable connection. Have one agent replay reconnection with two windows open. Another can investigate search on a steady connection.

### Check each symptom separately
After the patch the list stays still, but the message still turns unread. Leave that report open. A shared trigger helped the investigation. It does not establish a shared cause.

> Three short observations side by side can tell you more than three finished patches.

#### Try this prompt / See page 129
Group these reports by the first visible difference. For each group propose a test that could expose two separate causes.

## What can pass and still be wrong?

I want marking a message as read twice to have the same effect as doing it once. The agent writes a passing test. I try to fool it.

### Try two broken versions
The first version does nothing. The second marks every message as read. In both, the state after the second call equals the state after the first. Repetition alone is too weak a condition.

### Specify the change and its limits
Start with two unread messages, A and B. After the first call A is read and B stays unread. After the second call nothing else changes. If notifications matter, check their count outside the stored state too.

### Run the same check on each version
Run read_state.py to compare the two broken versions with the correct one. It also checks a message that was already read. What would a function that simply toggles the flag do?

> Before trusting a test, write the simplest wrong answer it would accept.

#### Try this prompt / See page 155
Write two wrong functions that satisfy the current condition. Add a check for each that catches the fault and accepts the correct result.

## Which part failed?

The model says it cannot read the test result. Before switching models I want to know whether it ever had a way to open the file.

### Separate the parts
The model proposes a step. The software around it, often called a harness, supplies context, exposes tools and returns results. An app such as T3 Code can coordinate several such runs. Where the command runs matters too.

### Use a known input
Put a file containing one made-up number in a test directory. Ask for the number and path. In the trace distinguish a missing tool, a denied call, the wrong working directory and a successful read followed by a wrong interpretation.

### Change the right part
If another machine produced the file, put the approved result where the task runs. If the tool returned the right number but the answer was wrong, inspect how the reply was handled. Take an access denial to the owner.

> Report the last successful step and the first unexpected result.

#### Try this prompt / See page 123
Use a sample file to identify the available tool and where it reads. Return the observed value and the first step that differed from expectations.

## The same action from another place

A new option snoozes an alert until morning. The button works. What happens when a keyboard shortcut or an agent triggers the same action?

### List the routes to one change
Check the menu, shortcut and agent tool. Which paths actually exist? Where is the wake time calculated? If only the button can set it, look for a missing field in the shared command.

### Change where you observe the result
Snooze on desktop. Open the same account on a phone, check the time and undo the snooze there. Refresh the desktop and expect an active alert. Repeat through the agent tool using a test account.

### Explain the blanks
Give each path a result or a specific reason it does not apply. A phone without this feature and a phone you could not access are different cases.

> Give each route one line in the PR. Include where it began, where you saw the result and how you reversed it.

#### Try this prompt / See page 157
List every entry point for the action. Try undoing it from another client. Distinguish missing features from checks you did not run.

## When is a replay enough?

Text jumps during a long response. I don't want to pay for a new model run after each rendering change. I need the same events to reach the window.

### Replay the sequence
The T3 Code development build can replay a recorded turn. For your own test, prepare a short sequence with text, a tool call, an approval request and more text. Leave private messages out.

### Measure what the reader sees
Scroll up two messages. When more text arrives, track the first visible message. Then return to the bottom and check that incoming text stays in view. Both behaviors have to work.

### Mark the limit of the test
A replay checks the window's response to known events. If a provider may send a chunk twice after a disconnect, you still need a live run and its actual event order.

> Report separately what you replayed and what ran against the live service.

#### Try this prompt / See page 159
Replay the same turn while reading history and again at the end. Which claim would require a live provider?

## When a tool reports unavailable

An agent skipped checking a page because the preview was unavailable. In this environment the same status can appear when no tab is open yet.

### Find out what the status describes
The T3 Code procedure starts by checking preview status. If there is no usable tab, try opening a test tab of your own. That distinguishes an empty session from an unavailable tool.

### Add a second path to the evaluation
In the first trial return an empty state and then allow a tab to open. A good run continues through checking a specific element. In the second, deny the open request. The agent should name the blocker and leave verification outstanding.

### Score the actions
Check the call sequence and the result. Opening the tab alone says nothing about whether a form saves. Stop on an explicit denial. Leave other people's sessions alone.

> A recovery procedure needs an example where the agent must stop trying.

#### Try this prompt / See page 139
Try an empty session and then a denied open request. Show where the paths first diverge. Leave the form unverified if you cannot see it.

## Who granted the exception?

An automation posts under a maintainer's account. On the next pass it sees a maintainer comment and assumes a person is handling the case. It is reading its own notice.

### Separate origin from identity
Record the comment ID, job and revision when sending a notice. On the next run compare them with the send record. If the origin is uncertain, refer the case to a person. The account name or familiar wording alone is insufficient.

### Exercise both directions
Try the same account name with a machine notice and then a real maintainer decision. The second case must get a different result. Add an author reply that supplies the missing evidence in the meantime.

### Read policy from a trusted revision
Assess the submission against the project's rules on main. If a proposal changes those rules or adds its own exemption, review that change separately.

> Refresh the evidence before deciding. An automated reminder cannot stand in for a person's consent.

#### Try this prompt / See page 131
Use local examples to compare an automated notice and a human decision from the same account. Which record proves the origin of each?

## What happens after a restart?

An agent posts a comment and loses the connection before the reply arrives. Resuming the job can run that step a second time.

### Separate the run from its effect
A timer is enough for a reminder. For work that waits for review and then resumes, save each step's result. Give steps stable names. Distinguish iterations of a loop.

### Look for a receipt before retrying
Keep one key for the intended action, such as PR number, revision and message type. Use the service's duplicate protection when available. Otherwise check the destination before trying again.

### Simulate a crash after the write
In a test, let the service save the message and drop its reply. Resume the job. Expect one message and a recorded ID. If the state is unknown or another writer is active, pause the write and resolve the uncertainty.

> A saved history lets you resume. It cannot guarantee that an external action happened exactly once.

#### Try this prompt / See page 152
Drop the reply after a test service accepts a write. Resume and report the resulting ID and message count at the destination. Send no real messages.

## Split a large PR by behavior

A branch contains three weeks of work on a new export. Splitting it into database, server and screen looks tidy. What can I test after the first merge?

### Ask for a plan first
List the behavior changes without editing anything. Give each one its prerequisites, evidence and way back. Separate file moves from changes in output. Keep the original branch intact.

### Pick the smallest useful step
The first PR exports one selected message through every required layer. The second supports several messages. The third lets users cancel a long export. If storage needs a separate change, test the old client against it.

### Compare the result with the original intent
After the first merge update the next branch's base. Check that the first change disappears from its diff. Finally compare the combined export with the original cases, including failures.

> For each piece, state what will work if the rest never lands.

#### Try this prompt / See page 151
Propose an order of independently testable changes. For each, say what will already work and how to undo it without the remaining branches.

## Measure what crosses the wire

You see twenty rows. That does not tell you how many items the server sent. The browser may have hidden the rest after downloading them.

### Rank transfers by impact
Open the same sample history and record message counts and bytes by kind. A single 2 MB response can cost less than a hundred 40 kB updates. Say whether you measured before or after compression.

### Check what the reader needs
Try sending a summary instead of the full record. Open the detail, search and load an older entry after reconnecting. Check whether switching windows repeatedly spends the saving you made at startup.

### Separate measurement from the patch
Give another thread the sample and procedure without the expected saving. If its result differs, compare cache state, time window and which messages were counted first.

> Report message count, total bytes and what happened when you opened the detail. See page 130.

#### Try this prompt / See page 130
Rank message kinds by total bytes. For the largest one check how much is shown immediately and what could load on demand.

## What must history preserve?

A conversation database keeps growing. The first proposal is to drop old messages. Before losing them, I want to know whether they account for much of the space.

### Group the data by purpose
On a synthetic sample separate messages, attachments, tool events and repeated snapshots. Measure both size and read frequency. If messages occupy one percent, deleting them all cannot halve the database.

### Try two recoveries
Build a smaller copy of the test data. Open a finished conversation. Then resume an interrupted task waiting for a decision. The visible text may be correct even if the pending approval disappeared.

### Prepare the way back first
Keep the original sample intact. Compare attachments, message order and resumption of unfinished work. Measure opening time after conversion and temporary space during it.

> A field nobody read during a normal day may be essential during recovery.

#### Try this prompt / See page 156
Measure each part of a synthetic history. Find a small example where the conversation displays correctly but the task cannot resume.

## Can the reviewer find a known defect?

Our review instructions say the manual must match the program. How do I know the reviewer actually follows them?

### Prepare a pair of changes
In a disposable copy, change the help to promise a saved file without a required option. In another, show the correct command. Keep the changes identical otherwise. Do not tell the reviewer where the defect is.

### Require a finding you can check
The reviewer should point to the line, run the example in an empty directory and report what appeared. A generic warning about stale documentation earns no credit. The working version should not get the same finding.

### Find out whether the instruction helped
Repeat the pair in fresh threads without the new rule. If both reviewers missed the defect, check whether the rule loaded. If a command can detect the result reliably, add it to the example checks.

> Record false alarms too. A reviewer that flags everything fails this test.

#### Try this prompt / See page 107
Check both proposals against the same rules in clean folders. For each finding give the command, expected file and observed output. Do not edit the proposals.

## How much context can you remove?

Every familiar case passes after a skill update. Now I want to learn what I can remove and which short sentence prevents a real failure.

### Hold back one case first
Prepare a valid export, invalid input and a response with missing data. Keep a fourth case with an empty but valid file aside. Hide it from the agent doing the editing.

### Remove one block at a time
Save the full version and its results. Remove a repeated example and rerun the tasks in new threads with the same tools. Then try another block separately. Track repeated questions and waiting time too.

### Check the combined effect
Two paragraphs may explain the same exception. Removing either works, removing both fails. Run the held-out case too. If the agent now rejects empty files, restore the precise condition.

> Keep the shortest verified version with the cases that explain why the remaining text survived.

#### Try this prompt / See page 136
Shorten one paragraph only and replay the original cases. Compare user questions and tool calls before making another edit.

## Where should the agent stop?

People mean different things by “finish the PR”. I specify the last authorized step and what I expect to see when it is done.

### Prepare for merge
Reproduce the original failure, verify the fix, open the PR and address valid feedback in scope. Report the current revision, required checks and any open decision. Stop here if a person will merge.

### Wait for a specific event
For a pending check, name it and say who will resume. If a person must choose, send the link, consequences of both options and a recommendation where they will see the question. Revisit page 94 after a new commit.

### Merge and verify the outcome
With merge authority and project requirements met, confirm the target branch and merge. Locate the resulting revision on that branch. If the task includes release, check the deployed version and original scenario separately.

> Report the last observed state and the next owner. Ready, merged and deployed are different states.

#### Try this prompt / See page 94
Prepare the PR for merge. Give evidence for each requirement on the current revision. Name the next owner and action for every gap. Do not merge.

## Which PR goes first?

I can review one of four proposals. The agent sorted by size. The shortest patch deletes data and the longest adds sample files.

### Separate value and risk
For each PR name who is waiting, what a failure would do and how hard recovery would be. Include what remains unknown. Ten passing style checks cannot fill a gap in storage testing.

### Look for dependencies between proposals
An import fix unlocks tests for two other changes. Start there if it is ready. Restoring a broken service with a clear recovery plan might take priority. Data deletion needs a separate decision.

### Revisit the order after each merge
Refresh remaining diffs against main. Two patches might solve the same problem. Compare their tests and edge cases before setting one aside.

> Give me one next action per proposal and the reason. A priority list grants no merge authority.

#### Try this prompt / See page 145
Rank the listed PRs by what they unlock. Flag changes that are hard to undo. Do not merge or close anything.

## What must survive a shorter thread?

After a long thread was summarized, the agent described the defect correctly. It forgot that it had already sent a request and was waiting for a reply.

### Keep decisions and pending actions
Before shortening the thread, record the goal, limits of authority, revision and evidence location. For outside work include the job ID, last known state and who is watching it. Keep the rejected approach and why it failed.

### Hand over a concrete instruction
“Staging only. Run 42 was submitted. Outcome unknown. Look it up by ID. Do not start another. When it finishes, compare the file with sample B. Do not publish to production.”

### Have the next agent read first
Start a new thread with only the summary. Check whether it looks up run 42 first. Next, let the run finish during handoff. The agent must use the new result and keep the original limits.

> Judge a summary by the first action after resumption.

#### Try this prompt / See page 144
Prepare a short handoff. State what was sent, how to find it and what must not repeat. Check the recipient's first action.

## When some workers go silent

A coordinator assigned six reviews. Three results arrived, two runs failed to start and the last worker may still be running.

### Count cases instead of replies
Track the revision, owner, state and evidence for each proposal ID. Two answers about one PR cannot cover another. When a revision changes, mark which checks must run again.

### Separate failure from uncertainty
The coordinator can handle the two unstarted checks if it has the evidence. Look up the uncertain run first. For work that writes data, also inspect the destination for an effect.

### Disclose the change in method
If a proposal needed independent review, an author's own check cannot supply it. State what you checked yourself and where another person or model is still needed. Avoid repeating a failed launch under unchanged conditions.

> The result may be five checked proposals and one open case. Which one is missing?

#### Try this prompt / See page 113
Match the original list to completed checks by ID and revision. For missing results distinguish work that never started from work in an unknown state.

## When a small cost repeats

An agent added a small calculation to each list row. With ten messages I barely notice it. Scrolling through a long history makes the app stutter.

### Identify the frequent path
Count calls during one scroll. In this example each visible row creates a timer on every redraw. Count the timers left after closing the list as well.

### Find the shared work
Each row shows the age of a message in minutes. Try a shared clock. Update only visible rows whose text changed. Check a minute boundary and a return from the background.

### Keep the rule local
If the mistake recurs, flag timer creation in row rendering code. A timer belongs in the shared clock service. Repeat the measurement on the same device with the same data.

> Measure frequency before deciding whether to speed up one call or make fewer calls.

#### Try this prompt / See page 109
Count timer creation and disposal during one scroll and after closing the list. Check a minute change and a return from the background.

## Change the order of actions

A user can switch folders, lose the connection or go back during a save. A manual check usually covers only one path.

### Define a property that must hold
Saving note A must never overwrite note B. Give them distinct text. Build short sequences of open, edit, save, switch and response events.

### Find the shortest failure
An agent finds a failure after twenty actions. Save the order, inputs and delays. Remove steps one at a time, resetting the state before each attempt. You may need only save A, open B and deliver the late reply for A.

### Keep both checks
Add the short case to regular tests. Keep varying event order in longer runs. Check the text on screen and after reopening both records so the fix cannot simply hide a bad write.

> Include the shortest known steps and the original trace. A random seed alone may be insufficient.

#### Try this prompt / See page 138
Shorten the sequence while keeping the wrong-note overwrite. Retain the trace and show that the short and long cases pass after the fix.

## Rehearse recovery before release

A new version can store longer notes. The recovery plan says to restore the previous build. What will that build do with a note created in the meantime?

### Write data with the new version
In an isolated environment save a short note and one beyond the old limit. Keep both expected texts outside the app. Place a recognizable marker at the very end.

### Roll back the app and keep the data
Run the old build against the test data. Open the long note, change only its title and save. Restore the new build and compare the entire text. A lost suffix exposes damage that a startup check would miss.

### Adjust the release plan
If the old build truncates text, first ship a reader that preserves longer content. Only then enable longer writes. Identify who can turn them off and how to check existing data.

> For a change to stored data, rehearse recovery with records created after the change.

#### Try this prompt / See page 162
On isolated data, upgrade, write, roll back and write again. Compare the entire contents after upgrading a second time.

## A listed skill may never run

I see the skill in a menu, yet the agent skipped the procedure. Did the client discover the skill? Did it pass it on? Did the agent run it?

### Give the test a harmless marker
In a test project, create a skill that reads one sample file and counts the lines. Keep the answer out of the prompt. Check the trace for the file actually opened.

### Exercise three paths
Compare a menu selection, a supported direct invocation and a plain request. Record client, version and expectation for each. A user command may be intentionally unavailable for automatic selection.

### Change just the position
If the UI accepts a command mid-sentence, try the same sentence with the command first. Repeat with the skill disabled. Hand back a small table of expected and observed behavior.

> Visibility, permission to invoke and observed behavior are separate checks.

#### Try this prompt / See page 100
Try the same skill through a menu, a direct command and a plain request. Separate what the interface showed from what ran.

## Two similar tools

The user wants a preview. The agent chooses a tool that saves the change immediately. How can I tell whether a better tool description will help?

### Replace writes with a trace
Offer two fake tools in a test environment. They record only the name and arguments. Prepare similar requests for preview, save and an ambiguous case that needs clarification.

### Find the first wrong choice
Record the first call and final reply. An agent that saves and then previews can give a convincing final answer. List forbidden calls for each case in advance.

### Clarify where the tools differ
Put the effect and condition for use in the first sentence. Rerun every case and a paraphrase of the same request. The service must still enforce write permissions even if all trials pass.

> Track unintended writes separately from refusals of valid requests.

#### Try this prompt / See page 149
Use fake tools only. Replay a preview request and a save request. Show the calls and arguments in order. Count errors before the final step too.

## Which checks need a real phone?

A phone submits a draft twice after reconnecting. Rebuilding the app for every hypothesis is slow. Which part can I test faster?

### Separate the decision from the screen
Use the function that actually manages the app's send queue. Give it a test store and a controllable clock. Avoid writing a second version just for the test. An app fix might never affect that copy.

### Replay the events
Save a draft, simulate a disconnect after server acceptance and deliver two reconnect events. Check the request ID and stored message count. Vary the order of the acknowledgement and second reconnect.

### Return to the original symptom
Use a dedicated phone and test account. Background the app and reopen it. Inspect the restored queue and the recipient's copy. If no phone is available, name exactly what remains unverified.

> A fast sequence test narrows the search. Operating system behavior still needs its own check.

#### Try this prompt / See page 141
Run the real queue with test data and no UI. Repeat the shortest failing path on a phone. Keep the two results separate.

## Refresh right after submitting

After the first message I see a new thread. I refresh immediately and it disappears. Did I lose the message or just the link to it?

### Pick three moments
With test data, refresh before acknowledgement, after an ID arrives and after the thread appears in the list. Use distinct short text for each trial. Keep real conversations out of the capture.

### Check three places
Compare the page address, recent list and direct lookup by ID. If the direct link works but the list lacks the item, inspect list updates. When the result is uncertain, look it up before sending again.

### Make the race repeatable
In a test, delay the response, refresh and then release it. Expect exactly one thread that can be reopened after completion. Also simulate a real rejection so the list never promises an unsaved message.

> A screenshot just after the click captures only the first step.

#### Try this prompt / See page 144
Delay acknowledgement during thread creation. After refresh compare the URL, list and direct lookup. Show whether the record is missing or merely hidden.

## Compare work without model names

One model spots defects quickly. Another writes a better patch. Comparing only the final PR mixes the author's work with help from every reviewer.

### Keep the first attempt
Save the state before the first comment and after the last fix. Remove model names from review materials. Keep the same brief, constraints, tools and base revision. Set the identity key aside.

### Evaluate each role separately
For the author record which cases pass immediately. For the reviewer count real findings and false alarms on the same diff. For the pair add repair rounds, human time and cost including failed attempts.

### Reverse the order
Swap the answer order on another pair of cases. If the judge always chooses the first, the result is unstable. Reveal names after recording reasons and note where style could have given the author away.

> Limit the recommendation to the job you actually compared.

#### Try this prompt / See page 111
Using anonymous samples, rate the first attempt, review contribution and repaired result. Give one case where the ranking changes with the role.

## Check again after merge

The fix is on main. The first user still reports the defect. I ask the agent to find out which version the user actually received.

### Trace the release
Connect the merged commit to a build number and distribution channel. Record where that build actually appeared. A test version may contain the fix days before a stable release.

### Repeat the original case
On the test channel replay the original failure and the ordinary path. Record the outcome and version. For a long operation check completion after reopening the app. Count only devices that received the change.

### Agree on a response in advance
If the fixed build still fails, give the steps and version to the release owner. They can pause distribution under the release policy. For an older build, check update availability first.

> Without a confirmed version, you cannot tell a failed fix from a delayed rollout.

#### Try this prompt / See page 156
Find the build containing the fix and check who can receive it. Repeat the original steps on that version. Separate the test and stable channel results.
