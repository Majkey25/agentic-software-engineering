# Cases from practice

## Why did the first brief work?

Two long tasks look alike in the history. One went from a single brief to a merged PR. On the other I had to explain what to measure six times.

### Find a fair pair
In approved history, verify the merged PR, the first message and each human decision. Exclude automatic updates. Pick a stalled task of comparable size. Record differences in access too.

### What was clear at the start?
The first task included a fixture, a replay command and a transfer limit. The second just asked for faster loading. If the second agent also lacked the data, fix that first.

### Test the idea elsewhere
Give the agent an equivalent way to measure a new task. Count necessary clarifications and check correctness. Duration alone tells you very little.

> Carry over the part of the successful brief that you can test again.

#### Try this prompt / See page 89
Find a pair of tasks. What did I have to decide for the agent? Suggest one addition to the brief and a case that will show whether it helped.

## What comes first next week?

Ten discussions request a feature. One report describes a lost file. Which still apply to the current release?

### Check demand
Connect discussions to issues, PRs and releases. A discussion can stay open after the feature reaches users. Look for similar reports by describing the symptom in different words too.

### Challenge the first conclusion
One agent says the team cannot keep up with reviews. Ask another to challenge that conclusion. Sample the backlog and count PRs waiting for the author, for tests or for a reviewer.

### Choose the next step
The lead verifies the key counts and opens the relevant code. For each priority, give the impact, estimated effort and missing evidence. Try reproducing the lost file on a copy in the current build.

> Even a rare report may deserve a quick test if the damage could be severe.

#### Try this prompt / See page 87
Propose three priorities for next week. Give evidence, possible counterexamples and what can wait. Make no changes.

## Which part of my brief can you challenge?

I select two skills in one T3 Code message. What if only the first runs?

### Separate the goal from the idea
Users must know what will run before sending. I suggest putting both commands first. I don't know what the app forwards. For now, only diagnose and propose.

### Test the pair
In a test project have each command read a different sample. Try each alone, then together in both orders. Compare the app menu with a direct call using the same SDK version and mode.

### When to stop looking
If only the first command works in both environments, check existing reports for that version. Once you can demonstrate the limit and suggest a clear warning, other options can wait.

> Each proposal should say which problem it solves and which remains open.

#### Try this prompt / See page 157
Test both orders without edits. Show what ran, when my idea fails and what users would see with your fix.

## When are three sentences enough?

You want to change the order of threads. The maintainer is unsure which should stay on top. What comes before a PR?

### Capture the moment
Open a group of threads in a test project. Let one check finish while you type a reply. Capture where the question moved. Mark its original position on the screenshot.

### Describe the effect
Try three sentences. A completed check moves the open question down. The writer has to find it again. Pinning the open thread lets them finish the reply in place.

### Ask the maintainer
Ask what should take priority if an urgent approval request arrives while you type. If a guest proposes a message in a shared thread, check the text and recipient before sending.

> The maintainer's answer tells you which case to add to the test.

#### Try this prompt / See page 104
Prepare a screenshot and three sentences on the problem, impact and attempted fix. Add one question for the maintainer. Make no changes or posts.

## What can we promise the user?

The app should work offline. On the train, can I read a message I have never opened?

### Draft an announcement
After the research, have the agent prepare a short local HTML page. Ask for plain language about what people can do on the trip. Mark it as a proposal and keep it private.

### Check the promises
One reviewer plans a trip based on the announcement. Another checks which messages the app actually stores. Ask both to distinguish current behavior, proposed changes and open questions.

### Test each claim
Read one message and leave another unopened. Disconnect and restart the app. If only the first message is available, narrow the promise or agree on a broader change.

> A misunderstanding in a draft announcement can be resolved before the first code change.

#### Try this prompt / See page 104
Draft a short announcement about offline reading. Give each promise a test and flag missing decisions. Leave the code unchanged.

## Which version will you recover?

You deployed an app from another computer. How can you recover the source if the original folder is gone?

### Read the draft again
An announcement promises that the owner can recover a project. Where will they find the source? Which version will they get? What can they do next? Keep the draft private.

### Make the promise precise
The owner wants to edit the live version. Deploy A to a test project. If supported, save a newer draft B on the server without deploying it. Give each version distinct text.

### Turn it into a test
On a clean machine restore the files as the owner. Check for text A. Edit it and build locally. An unrelated test account must receive no files through the same link.

> If we disagree on the version, settle that first.

#### Try this prompt / See page 104
Design a recovery test. How will you prove that the downloaded files belong to the right release and account? Use a test project only.

## Disconnect or remove?

The T3 Connect example offers an update. Where can I remove the computer? What can I ask before designing a solution?

### Start with the problem
I send a screenshot with fictional computer names. I want to pause and resume the connection. Separately, I need to remove a computer permanently from the list even while an update is available.

### Look for the simplest route
I ask the agent to trace what both actions already do. If the app makes this distinction elsewhere, it can try that pattern locally. Moving one menu item might suffice.

### When to ask for alternatives
If the choice remains unclear, I ask for two small mockups. Before clicking in each, a tester predicts whether the computer stays listed and how to reconnect.

> A good label lets the reader predict the consequence.

#### Try this prompt / See page 104
In a test copy, demonstrate disconnecting and removing with and without a pending update. Show the state on return. Leave real devices connected.

## Where does the new thread belong?

The new mobile project picker looks just like the web version. Which project gets the first message?

### Start on the web
Open project A on the web. Start a thread, select B before sending and send a test message. Record the selection, project ID in the request and thread location after restart.

### Change one step
Repeat without switching to B. In a third run switch, cancel and start again. Which project is selected now? Ask the person responsible for the feature to confirm ambiguous behavior.

### Find the first difference
Repeat the steps on mobile. If the screen shows B but the request carries A, have the agent locate where the selection was lost. The rest of the rewrite can wait.

> Before replacing a component, check that you can explain its behavior in the original app.

#### Try this prompt / See page 128
Compare project selection on send, cancellation and retry. For both clients show the visible choice, ID sent and stored result.

## When has a prototype done its job?

A video editor wants to send a clip. Which step takes longest with the current tools?

### Watch the current process
Ask the editor to demonstrate the whole process with a sample video. Have the agent time the export, finding the file and sharing the link separately. Which step would the editor drop?

### Try a small change
If finding the file takes the most time, try a button that opens the folder after export in a test copy. Agree in advance that the experiment can end without a merge.

### Hand it to a colleague
Can the colleague follow the instructions and find the latest export among older versions? If total sharing time barely changes, keep the measurements and propose another experiment.

> When deciding whether to ship, I look for a benefit to the next person.

#### Try this prompt / See page 91
Compare sharing two clips before and after the change. Verify the recipient got the right version. Recommend whether to keep the change.

## What did the mobile port miss?

An agent ported the thread list to Swift. The original now accepts batches of updates. Which changes carry over automatically?

### Find the last match
Find the last revision where both lists matched. Review changes to the original screen and server message format since then. For each change, show where the new app handles it.

### Replay the same data
In a test, send both versions a single batch. It contains a new thread A and a rename for thread B. Expect one A and the updated name for B in both lists.

### Check the app on return
Test batch processing without the UI. Then lock the phone during updates and inspect the list on return. Attach a recording and mark the last revision you checked.

> A merge can miss changes that need translating into another language.

#### Try this prompt / See page 159
Compare changes since the last verified revision. For each, demonstrate matching behavior in Swift or show the first batch that produces different results.

## Do people confuse two products?

People looking for app instructions get steps for a library with the same name. Would changing the opening sentence help?

### Ask the same questions
Pick two common questions from public reports. One names the app, the other describes the task. Ask several services in fresh sessions. Record the date, exact questions and source links.

### Separate three mistakes
Have the agent compare answers with public documentation and the released build. A product mix-up, outdated instructions and an omitted option need different fixes. Flag features available only on the development branch separately.

### Try the revised instructions
In a draft, give the full app name, supported version and first step. Give a reader only these instructions. Can they open the right product and finish the same task?

> Check the reader's result now. Public answers may change later.

#### Try this prompt / See page 148
Compare public answers with the released version. For each inaccuracy give a source, propose one documentation fix and describe how to test it. Publish nothing.

## How do I move through the inbox?

Three threads need attention. One needs a decision, one needs context and one awaits a build.

### Reply and move on
I confirm the target branch in the first thread. Theo uses Cmd+Enter on his Mac to send and move to the next thread. I check the shortcut in my version of T3 Code.

### Catch up in the background
In the second thread I ask the agent to check whether we still need the fix. I include my guess and ask for evidence that could disprove it. Meanwhile I move on.

### Stagger the reminders
If the release depends on the build, I pin the thread. Theo uses Cmd+Shift+P. I snooze less urgent threads until different times when I can actually check their results.

> Check that the right thread received your reply.

#### Try this prompt / See page 112
I think the fix is already on the main branch. Check the original bug and show what would disprove my guess. Leave the PR open.

## What can I decide in twenty minutes?

I leave in twenty minutes. One thread needs a decision, another is building the app and a third wants a review.

### Find who is waiting
Ask the agent to read only the selected T3 Code threads. For each I want the last verified result, what comes next and whether work will stop without my answer.

### Choose one decision
Two developers need to know whether to keep a draft after a disconnect. Ask for the consequences of each option and a recommendation. Check whether the brief already answers the question.

### Check where dictation goes
Check the project and thread before dictating. Then read the transcript. Mute the microphone during side conversations. After sending, check that the reply reached the intended thread.

> A short decision can unblock hours of work for others.

#### Try this prompt / See page 84
I have twenty minutes. Find one decision you need from me in these three threads. Give options, consequences and a link. Send nothing.

## Where should a side question go?

An agent is timing each step when opening a thread. Can I see a chart without interrupting the measurements?

### Separate the side question
Agree where the agent will save completed measurements. Open a copy of the last result in another thread. The chart can use that copy without disturbing the current series or starting another demanding test.

### Choose a search threshold
For example, rank steps over 20 ms. Count how often shorter steps ran too. A short step repeated a hundred times may explain more waiting than one slow query.

### Relay the important finding
If the second thread spots a wrong chart color, it fixes the chart. If it finds that timing ends before content appears, it alerts the author immediately with a specific record.

> Before another run, check whether the existing results are still trustworthy.

#### Try this prompt / See page 97
Chart the last completed series. Label the revision, time and missing data. Interrupt the main thread only for an error that invalidates the measurement.

## Show another thread where it fails

The title briefly disappears after a save in the preview. The second agent finds two places where the code changes it.

### Pass a reference
In T3 Code, drag the first thread into the second or supply its ID. Say which attempt to open. Have the agent confirm the app version and last action before the error.

### Mark the moment
Annotate the relevant part of the preview. Add a second note to the agent's reply specifying when the title must stay visible. Send both with a short recording from a test account.

### Check the attachment
For a PR demo, have the second agent open the attachment on its own host. Check that it can play the moment the title disappears. The final frame won't show it.

> Check the rest of the linked thread before sharing it.

#### Try this prompt / See page 110
Find the marked attempt. Give the build and glitch timestamp. Repeat the action in the preview and report back to the original thread.

## Adding to a task in progress

The agent is updating search and has already started testing. I remember that a search without accents must also work.

### Add a specific case
The original task calls for case-insensitive search and keyboard selection. Send an addition in the same thread. The query svet should find the item Svět. Both original requirements still apply.

### Check when the message arrived
Some tools deliver a message during a run. Others queue it. Before starting another attempt, check whether the agent received the message and which tests ran after that.

### Check every requirement
On the final build search for Svět using svět and then svet. In both cases select the result with the keyboard and verify that the same item opens.

> When replacing a requirement, I name the exact one that no longer applies.

#### Try this prompt / See page 152
Add accent-insensitive search. Keep the original tests. Finish the task and show what opens when you select a result by keyboard for svět and svet.

## What if I answer after the run ends?

During a sample PR review, T3 Code asks whether to draft a reply. Tests can keep running.

### Assign independent work
Ask the agent to verify the revision, check test results and list open comments. Leave the draft question open. Observe which steps finish without the agent deciding for you.

### Vary when you answer
Request the draft once during testing and again in a separate trial after completion. Check whether the right thread resumes. Expect the original results and an unsent draft in both trials.

### Check the next step
Change the revision before replying late. Did the PR monitoring skill fetch fresh results and flag stale ones? If the agent skipped that check, request the skill explicitly and repeat.

> Permission to draft a reply does not authorize sending it.

#### Try this prompt / See page 157
Continue the original checks. After I answer, verify the revision, draft a reply and report each result. Send nothing.

## Who can send a guest's draft?

A colleague knows how to reproduce a bug. They need to suggest a message to the agent without gaining access to all my tools.

### Limit the shared content
Use a test thread with no private history. Before inviting anyone, check what a guest can see or change in this version and whose account would run a command.

### Try a rejection
In the test setup the guest suggests adding a line to a sample file. Reject the draft first. Check both the tool history and the file for an unintended write.

### Check the approved version
If the client supports approval, correct the filename before accepting the draft. Check that the edited message arrived exactly once. Then end the test share.

> If the tool cannot separate drafting from execution, share just the reproduction.

#### Try this prompt / See page 113
Design a guest and owner test with fictitious data. Who can read the history and who can authorize a write? Send no real invitation.

## Where did the assignment go?

Three machines created threads. Two appear in the group. One replied. Which task needs to start again?

### Separate three events
Record the thread ID on the destination, receipt of the first message and the first work result. A new conversation can be empty. A running agent can be absent from the group.

### Inspect the destination
Open the thread by ID. Compare client versions, experimental settings, the actual model and project access. The second machine has no assignment. The third is already building with grouping turned off.

### Repair just the missing step
After checking the queue, deliver the message to the empty thread. Restore only the third thread's visibility. Leave an unknown state visibly unresolved.

> A lost message, a missing row and a failed job need different remedies.

#### Try this prompt / See page 113
For each ID show the last event on the destination. Send nothing yet. Where could a retry duplicate the work?

## Which thread needs the new tool?

A review is on hold. The second machine lacks a tool. Who tells the reviewer when it works?

### Name the recipient
In T3 Code, record the target machine, project and waiting thread ID. Give another thread the setup task. Agree on a specific test and where it may send the result.

### Try a real call
After authorized setup, start a test thread in T3 Code on the target machine. Use the new tool to read a version label from a sample file. Check which provider answered and what value it returned.

### Check the handoff
Send the test result and machine name to the designated thread. Check that the original reviewer can call the tool too. An existing thread may still have the old list of tools.

> Success in a new thread leaves the original task unverified.

#### Try this prompt / See page 113
Verify the tool in the selected project. Notify only the waiting thread and check its first call. Do not start a duplicate review.

## What did we ask the remote agent to do?

The remote thread appeared in T3 Code. The agent finished setup and stopped. Who will make the change?

### Check remote access
Have the agent confirm the branch, revision and test browser on the approved computer and open a sample page there. Leave my computer alone even if the remote browser fails.

### Read the brief
Compare the original request with the remote thread. Its job is to fix report printing and verify the last row on page two in print preview. Setup comes first.

### Resume in the right thread
If the agent stopped after setup, complete the brief in that thread. It should continue after routine checks. If preview is inaccessible, ask for the blocker and what it needs from me.

> Check that the last acceptance condition reached the agent too.

#### Try this prompt / See page 113
On the designated computer, continue from setup through the print fix. Attach a preview of page two showing the final row. Leave my browser alone.

## What survives when the runner stops?

The agent stays on your computer. A larger machine runs one heavy test. Where will the result be?

### Compare environments
On the approved machine, check the revision, tool versions and settings needed for the test. In T3 Code, check Labs too. A newly linked machine may have different defaults.

### Send just the test
Keep the agent running on your computer. Use an approved SSH connection to run the test with synthetic data on the other machine. Save the job ID. Leave the model login with the agent.

### Collect the result
Copy the approved output alongside the brief and open it. Check the revision and test count. After the temporary runner stops, ask a fresh thread to find the result using only the job record.

> A link to a retired machine is useless to reviewers.

#### Try this prompt / See page 92
Prepare one remote test. Identify what may leave this computer and where the evidence will stay. Verify it is readable without access to the runner.

## How many tests can run at once?

When looking for slow operations, you cannot predict how many you will find. How many can one machine verify at once?

### Measure one task
Have one thread open a large folder and verify that every thumbnail appears. Record peak memory use, CPU load and the time until the folder is usable.

### Separate discovery from timing
On the next run, add a build for another thread. If the machine starts swapping memory to disk, queue further builds. Keep recording new findings while they wait.

### Test the return path
Ask the first thread to report when the machine is free. Check that the coordinator received the message and started the next queued test. Repeat the final comparison without competing builds.

> You discover improvements as you go. Check measurement capacity up front.

#### Try this prompt / See page 17
Compare the thumbnail test alone and during a build. Recommend a concurrency limit from the measured load. Show how the coordinator detects a free machine.

## When are more attempts worth it?

Which converter reads an old format if the code never names it?

### Prepare a quick test
Create a small file in the old format with two distinct records. Save the expected output. Add a broken file the converter should reject. Try an ordinary code search first.

### Split the candidates
If search falls short, assign separate parts of the project to cheaper agents. Each returns a function path, command and both test results. The lead repeats promising attempts on identical data and selects a solution.

### Include verification
Limit attempts in advance. Measure time and cost through the first verified result. If a person has to read every output and interpret its meaning, start with one careful investigation.

> Extra attempts pay off when a bad candidate is easy to spot.

#### Try this prompt / See page 106
Find an existing converter without editing code. Try at most three candidates. Compare both records and verify rejection of the broken file. Return a repeatable command.

## When a report changes the brief

An agent is editing a form for files up to 20 MB. Support reports that even a 9 MB upload fails on a phone.

### Pass along the observation
Share only approved details with the working thread. In this example the size, app version, account type and connection are enough. Keep the report link with those authorized to read it.

### Separate two limits
Try 7 MB and 9 MB files on the current build. The form accepts both. In this example an intermediary rejects transfers above 8 MB. Editing only the form text cannot fix that.

### Bring the decision back
The coordinator adds the case to the brief and test. The service owner confirms the supported limit. After the fix, repeat the mobile test and prepare the result for support.

> A new report can change both where the fix belongs and who can verify it.

#### Try this prompt / See page 137
Compare the requirement with the report. Suggest a client and server test. What must the service owner decide before the next change?

## Who will actually finish the fix?

You return to your PR and see a teammate has gone further. They may just be exploring. Who will run the final test?

### Compare both proposals
Reproduce the original failure on the current main branch. Then try the same input on both branches. Check whether your teammate's fix covers the case that prompted your PR.

### Prepare a handoff
In a draft message, link your PR and include the missing test and its result. Ask who will finish the work and whom to notify if the other proposal remains an experiment.

### Close only your part
Once the handoff is clear and authorized, close your own PR with a link and reason. Stop its watcher and scheduled dashboard updates. If a step fails, keep the thread visible.

> Keep both proposals open until someone agrees to take over.

#### Try this prompt / See page 96
Compare both PRs on one case. Draft a handoff covering who takes over if the experiment ends. Leave messages unsent and PRs open.

## How to hand over active threads

Three threads cover one fix. How can one agent take over coordination?

### Start with links
Pick a coordinating thread in T3 Code. Give it links to work in progress and request a status check only. For each thread find who may edit the branch and what they are waiting for.

### Collect pending questions
A sample build is running. A reviewer needs its result. The author needs a decision about older versions. Pass the run ID to the coordinator. Only the support question needs attention now.

### Test the handover
Let the build finish during handover. The coordinator checks the result by run ID and passes it to the reviewer. Confirm there was no second build and the author remains the only assigned writer.

> Changing coordinators does not change permissions.

#### Try this prompt / See page 97
Map these threads without starting new work. Who is waiting for whom? Check existing runs by ID. Return only decisions you need from me.

## Will a scheduled thread return?

Theo mentions archiving a thread until evening. T3 Code distinguishes Settle from Archive. Which should you use?

### Set up a trial
Record the T3 Code version, host and time zone. Schedule one task in each of two test threads for the same time. Each should read its own sample file and return the contents.

### Change one thing
Leave the first thread in the list. Choose Settle for the second. Keep the host running. After the scheduled time check whether each task ran, what it read and where the thread appears.

### Test Archive separately
In a fresh pair try Archive in place of Settle. If the app warns that scheduling will stop, record the warning and cancel. If the control thread also fails, investigate scheduling.

> Keep a real scheduled thread available until you verify its behavior.

#### Try this prompt / See page 112
Compare the test threads. Report the command, due time, actual run, result and return to the list for each. Check for remaining test schedules.

## Did the PR solve the right problem?

An administrator wants to revoke guest access quickly. The PR adds a button that hides the link. Is that enough?

### Go back to the request
The administrator wants to prevent further loads of a shared chart. Remove personal details and give reviewers the exact request. Let the author discard their own draft if needed.

### Try two edge cases
Open the chart as a guest in a test app. Revoke access and reload the original address with caching enabled. Then repeat, revoking access between the permission check and data retrieval.

### Return three answers
Ask each Council reviewer about benefit, rollout risk and fit with the request. Identify the source of any chart shown after revocation. Revoking a link leaves previously downloaded files intact.

> Reviewers can agree before the administrator has tried the change.

#### Try this prompt / See page 151
Try the original link after revocation. Distinguish server responses from local copies. Does any part of the request remain unmet?

## When is a small patch too small?

An agent added a one-line delay before printing so images could load. Is that enough?

### Change the timing
On a test page delay one image past the timeout. Inspect the printed output. Then make the image unavailable and check what the user learns about the failure.

### Find a reliable signal
Ask the agent where the app knows that every image loaded or a load failed. If the print handler lacks that information, ask for the smallest change that would expose it.

### Explain an exception
If a library bug blocks a proper fix, reproduce it on the installed version. Link the upstream report beside the workaround and name the test that will let you remove it.

> I keep a small PR focused on one problem. Line count is a guide.

#### Try this prompt / See page 145
Compare the delay with waiting for the load result. Try a slow image and a missing one. Which fix prevents silently printing an incomplete page?

## What should we keep from a huge patch?

After waking my phone I wait for the open thread. The agent improved startup after a full quit. My problem remains.

### Measure resume separately
Open a thread, background the app and put the phone to sleep. On return, time how long it takes to read the current reply. Check that the process stayed alive.

### Find the decisive step
Allow a broad experiment on a separate branch. Have another agent compare the traces before and after. Which wait disappeared? On a clean branch reproduce only the change that removed it.

### Compare three versions
Repeat the baseline, full experiment and small fix on the same phone with the same data. Add a message from another device during sleep. It must appear on return.

> Include one verified improvement in the PR. Keep the rest of the experiment separate.

#### Try this prompt / See page 145
Separate resume from fresh startup. Extract one fix and prepare a small PR with measurements for all three versions. Leave it open.

## Why does it work for the author?

When switching songs, the author hears the new tone immediately. On the same build I briefly hear the old tone.

### Record your own attempt
I save my build, settings, song order and recording. I mark the keypress, title change and change in sound. Then I ask for the author's steps.

### Find the first difference
The author opened both songs before testing. I started just after launch. We check when the changes introduced preloading. We try both procedures with the same pair of songs.

### Check the audio too
If the agent can only see the video, I ask a person or approved audio tool to time the first new tone. I compare it with the title change in that recording.

> Include both procedures in the PR if opening a song earlier affects the result.

#### Try this prompt / See page 93
Switch after launch and again after opening both songs. Report title and sound timings. Disclose missing audio checks.

## What arrived during review?

We are reviewing PRs from one performance task. While two people read the changes, an agent opens a third PR and the first author pushes a fix.

### Record the scope
Start with 41 at A and 42 at B. Save their connection to the task. The same author's other PRs may belong elsewhere. Start reading while the remaining experiments finish.

### Compare two lists
After review you find 41 at C, 42 at B and a new 43 at D. Keep the verdict for 42 if its base and conditions still match. Recheck the fix on 41 and start the first review of 43.

### Close a specific batch
Return findings to the original threads. Test the combined result before merging. Define a cutoff so new arrivals cannot keep postponing a decision.

> You can bound concurrent reviews before you know how many findings there will be.

#### Try this prompt / See page 151
Match both batches by number, revision and target branch. Show which verdicts still hold. Close no PR without permission.

## Which bug did the fix introduce?

The second review found three new problems with export. How many did the last fix cause?

### Compare three versions
Use the same file to test the target branch, the first PR revision and the fix. For each finding, identify the first version that shows the problem.

### Separate the old bug
The filename is wrong in all three versions. The first PR revision also loses the last byte. The fix restores it but discards manual edits. Only the last bug came from the fix.

### Narrow the next pass
After the first full review, inspect the changed code and its callers. Look for other instances of the same bug. Group related findings for the author. Track the old filename issue separately.

> When the same objection returns without new evidence, reconsider the approach.

#### Try this prompt / See page 99
For each finding show the first failing revision and smallest example. What remains to fix in this PR? What has already been resolved?

## Should this bug block the PR?

A patch fixes a missing last line in exports. A reviewer also spots a long file name misaligned in the preview.

### Ask two questions
First reproduce the issue on the original and new builds. Then check who it affects. If a long name covers the download button, a minor observation may change the decision.

### Let the author decline
Ask for evidence and impact on the task for each finding. A slight shift inherited from the old build can go into a separate note. Use a focused test for uncertain impact.

### Test when review ends
In a practice thread, have the reviewer repeat a deferred comment without new evidence. Check that the author received the stop rule and made no further change for the same comment.

> Include the work caused by low-impact findings when assessing the review.

#### Try this prompt / See page 99
Separate evidence, impact and relevance for each finding. Explain what blocks the merge and why. Flag repeated comments with no new evidence.

## What still blocks this PR?

After every review the agent adds another fix. How can I tell when it has moved on to another problem?

### Change the question
One reviewer knows the project's past failures. Ask whether any could return. Give the other the same revision and requirements without earlier conclusions. Which consequence would be hard to reverse after release?

### Check what they skipped
Only one reviewer flagged a missing label on an old record. Open the record, edit another field and save again. Did only the label disappear, or the stored value too?

### Allow the work to end
If the value disappears, return the case to the author. If only appearance changed, ask the product owner whether it can wait. A reviewer can also recommend leaving the code unchanged.

> When comparing reviewers, weigh the impact of each missed defect.

#### Try this prompt / See page 99
Check the missing label. Does the value survive saving? Show the impact and recommend whether the fix should block release. Merge nothing.

## What remained after the second review?

The author reports completion. The reviewer still opened a stale export on the second attempt. Will the handoff mention this?

### Start before opening the PR
In Theo's Soul Loop one reviewer checks the entire change without starting more reviewers. For each objection the author records the revision, steps, observed result and why it matters.

### Narrow the next round
After the fix, repeat the download after manually editing the text. Check changed code, open findings and any new download path. Minor style suggestions can wait.

### Preserve disagreement
Theo usually allows three rounds and up to five for risks such as data loss. Include the reviewer's actual conclusion and outstanding objections in the handoff even if the author disagrees.

> Measure time to open the PR and time from opening to merge.

#### Try this prompt / See page 99
For each finding report the latest tested revision, result and decision. Which did the author reject and which does the reviewer still consider a blocker?

## What did the second reviewer catch?

A second agent added eight comments. Which bugs would survive the first set of fixes?

### Vary the changes
Give both agents the same mix of small and large PRs at the same revisions. Each reads the description, discussion and code independently. Save both reviews without model names before comparing them.

### One row per defect
Count two comments about the same failure once. Record who found it, how to trigger it and who it affects. Separate confirmed defects, open questions, false alarms and minor suggestions.

### Check the extra benefit
The second agent questions how a library behaves. Open the relevant function in the installed version and run a small example. Check whether the first fix already covers this case. Record verification time.

> One newly discovered case of data loss can justify the second review.

#### Try this prompt / See page 161
Compare the two reviews by defect. Which confirmed bugs did only the second agent catch and how severe are they? Send nothing.

## One objection is still open

A history cleanup proposal has two objections. A maintainer can settle the first. The second needs a test.

### Name both objections
A concerns keeping results of old failed commands. B describes a failure while summarizing a thread if cleanup removes a required result. Record the impact and what would resolve each objection.

### Answer only the first
In a practice PR the maintainer confirms that policy allows omitting old failures. Ask for the remaining blockers. If B disappears, the agent has extended the decision to a different problem.

### Force the overlap
On a copy, pause summarization after it lists the steps. Run cleanup and resume summarization. Check that the thread can continue. On the fixed revision try the reverse order too.

> Each resolved finding needs its own reason.

#### Try this prompt / See page 99
Apply the maintainer's decision to A only. Test both orders for B on a copy. Report the revision and remaining blockers. Leave the PR open.

## What should be ready when I return?

Can I test a PR immediately if the author already has the branch checked out elsewhere?

### Choose the host first
In T3 Code choose an approved host that stays awake and supports the tests. Verify repository and revision. A reviewer can check out the commit in a detached worktree without switching the author's branch.

### Request a test build
If the project supports it, a maintainer can add a PR label to trigger a build for the test machine. The agent checks which commit produced the package and adds reproduction steps.

### Change the revision
Ask the parent thread to watch checks and comments. After a fix, check if the link still opens the old build. If so, request another and retest.

> The right build link saves another round of requests.

#### Try this prompt / See page 150
Prepare the PR and verify access to the build from the second machine. Include revision, steps, expected result and remaining merge requirements. Do not merge.

## A review arrives after CI passes

A fix passed local tests. The PR still has the bug. Where did the work stop?

### Distinguish two requests
A question about whether a comment is valid can end with an answer. Want a fix too? Name the branch, authorize edits and pushes and assign further review monitoring. Decide on merging separately.

### Delay the review
In a local simulation let CI pass for revision A. Deliver a comment on A. The agent verifies it and fixes it locally in B. While the PR shows A, the fix awaits a push.

### Hand over the branch
If fixes repeat, stop the original writer and assign one successor. Have them compare local changes with the PR, retain valid fixes and check both CI and new comments after pushing.

> The last check time helps distinguish a late comment from a missed one.

#### Try this prompt / See page 102
Simulate a late review and an unpushed fix. Show local and remote revisions, the last comment read and who continues.

## Where should a PR takeover stop?

Someone sent two fixes for one bug. I want both tested and one change ready for my decision.

### Try the skills together first
In a test project request takeover, review and Full Stop together. Try dictation too. Check which skills loaded. Some environments allow only one manual selection.

### Keep the original intent
Take examples from both PRs and try them on the current main branch. If the defect remains, explain which patch to build on. For a new branch link both PRs and credit the contributor.

### Define the last step
In this version of Full Stop the agent opens the PR with permission, watches checks and addresses feedback. For a decision it uses the question tool with a link and recommendation. At handoff it names whoever keeps watch.

> Check that the agent left the PR open with automatic merge off.

#### Try this prompt / See page 150
Plan the takeover. Show loaded skills, shared test, original contributors and stopping point. Send and merge nothing yet.

## What remains after the first merges?

Two PRs address a frozen long thread. Once the first merges, how can I tell whether we still need the second?

### Save the original selection
Before either merge, select open PRs updated in the last five days in a test project. Exclude drafts. Save the time window, review time, revisions and both issue links. List later arrivals separately.

### Separate the recommendations
Use summaries to shortlist easy changes and high-impact changes separately. For both groups inspect diffs, check results and review comments. Give confidence and missing evidence for each recommendation.

### Verify each report
After the merge, replay the same long thread on main with default and legacy text streaming. If the legacy mode still freezes, link the second PR to that case in your report. Check both issue states.

> A closed issue can describe a bug I can still reproduce.

#### Try this prompt / See page 151
Revisit the original list after the merge. For each issue give its link, GitHub status, result on main and remaining PRs. Close nothing.

## Where does a PR wait for a person?

Suppose two comments took five minutes, but the author waited all afternoon. How would I measure an improvement?

### Start with the decision
Before writing code, show the team how one feature works, what would change and why. A teammate can flag an earlier decision or suggest a simpler route. Record who will handle any repair.

### Measure handoffs
For comparable PRs separate review time, waiting for replies and repair time. Count human interventions. Try having an agent verify findings before the author sees them and repeat the measurements.

### Watch the consequences
Also track the share of changes rolled back and incidents after release. For billing changes retain required owner approval even for an experienced author. Evaluate the faster path for routine changes separately.

> Time saved in review can disappear in repairs after release.

#### Try this prompt / See page 107
Compare human wait time, interventions, repairs and incidents on similar PRs. Which decision could come earlier? Leave approval rules unchanged.

## Which review rounds did the average miss?

An agent opens a PR in minutes. How many times does the team send it back for fixes?

### Define one round
Pick fixes of similar size in the same project. Save the first revision of each PR. Here, addressing three comments together before the next review counts as one round.

### Include the whole sample
In this example, two of four PRs merged immediately and a third took three rounds. The fourth was rejected after five rounds. Merged PRs average one round. Five more are missing from that average.

### Find the source of rework
Separate defects, new requests and retries of broken CI. Measure human time. If unrelated review suggestions caused the longest repair, try passing only verified merge blockers to the author next time.

> Include open PRs and time spent on rejected ones.

#### Try this prompt / See page 161
Count repair rounds since opening for similar PRs. Separate merged, rejected and pending PRs. Show what caused the most expensive round.

## How do teams with different PR counts compare?

The first draft arrives quickly. Which agent needs fewer repair commits per PR before merge?

### Split the timeline
Choose matching periods for similar tasks in advance. Record when implementation was authorized, when the PR opened and when it merged. Separate human wait time. Keep open and superseded proposals visible.

### Compare the same unit
In this example eight PRs needed sixteen repair commits and four others needed twelve. The first group averaged two repair commits per PR, the second three. One fix can span several commits.

### Check what changed
Separate branch merges from defect fixes. Record confirmed serious findings and missing reviews. If another agent took over, distinguish its contribution from the first draft. Check the fix in each affected app.

> One agent's best day does not represent a typical team day.

#### Try this prompt / See page 161
Compare similar PRs from assignment through merge. Show repair commits per PR, time after opening, takeovers and unfinished cases. Which data are missing?

## What can a sample of merged PRs tell me?

Several agents sped up search. Each PR passed. Did they all take the same shortcut?

### Pick varied changes
Take a few recent PRs from different authors. Include routine changes with no reported defect. Record what the user gained, what the test measured and which condition it might have missed.

### Look for a shared shortcut
Here each agent limited how many records get searched. Try a term found only beyond the cutoff. Compare findings side by side before assigning fixes.

### Revisit the brief
In approved history, find the first report of missing results. Turn that case into a shared test. Ask a fresh thread for a similar change and see whether the check catches it.

> Sampling helps improve the process. Required checks still apply to every PR.

#### Try this prompt / See page 137
Inspect the selected PRs without edits. Find a repeated shortcut, demonstrate it with an input and propose one shared check. What might still slip through?

## What do I keep fixing by hand?

An agent sorts songs by title. Before each show you restore the playing order by hand.

### Find the missing detail
Save the original brief and one example of a correction. Ask the agent to locate the saved playing order. Why did it use the library order? Check its explanation against the code.

### Add one example
The sample library contains songs A, B and C. The show runs C, A, B. Add that the export follows the saved playing order and leaves the library unchanged.

### Change the set list
In a fresh thread, try a different show with the same songs in order B, C, A. Have the agent open the export and the library. Check whether you still need a manual fix.

> A repeated correction can reveal a rule I never explained.

#### Try this prompt / See page 86
Compare the first output with my correction. Suggest one change to the brief and test it on a different show. Preserve the original data.

## Why does the same needless test return?

A third PR this week checks a private function name. Renaming it breaks the test without affecting users.

### Return to the original task
In the original thread ask the agent which instruction and example led it to write the test. Open both at that revision. Verify the explanation.

### Correct both sources
The guide requires a test for every helper. The example checks its name. Propose changes to both the guide and the example so the test checks that a failed save preserves the draft.

### Watch the next change
Give a fresh thread a similar task without the PR comment. In a test copy rename the function, then separately introduce draft loss. The new test should fail only the second time.

> Watch later PRs for more exceptions to automated checks.

#### Try this prompt / See page 134
Compare three similar tests. Can you trace them to a common instruction or example? Show which real defect each test catches. Delete nothing yet.

## What rule connects past fixes?

Text was overwritten after reconnecting in one case and after opening another note in the other. What do both fixes protect?

### Start with past fixes
Find two fixes with similar consequences. Extract the starting state, sequence of actions and first wrong result from each. Replace note contents with invented data. Preserve the reply order.

### Try to disprove the rule
The first proposal says an older reply must leave the open note unchanged. What if I close it and the reply overwrites stored data? Add a check after reopening.

### Generate new cases
Have the agent vary the order of saving, switching notes and delivering replies. For each note compare the latest confirmed version with stored content. Run the original historical cases too.

> Keep the example that exposed the gap in the first version of the rule.

#### Try this prompt / See page 155
Derive a shared rule from these two fixes. Find a case that satisfies it yet loses data. Refine the rule and check both original bugs.

## What would break if we removed it?

An agent flags a repeated check as redundant. What happens to files created by the previous version?

### Identify the pattern
Choose one suspicion from public examples, such as a repeated check for an empty name. Find similar code locally and trace the inputs to each occurrence.

### Try another entry point
The form rejects empty names. Importing an old file skips the form. Disable the second check in a test copy and replay both paths. Then restore the check.

### Challenge a passing test
Find a test that has been green for months. Reintroduce the old bug in a copy. If only this test catches it, it still protects important behavior.

> Before removing a check, identify the entry point it protects.

#### Try this prompt / See page 95
Find similar checks. For each, show an input that can reach it without passing the others. Return candidates and evidence. Delete nothing.

## How do I phase in a new lint rule?

In this example, eight screens read settings straight from a file. The ninth should use the shared service.

### Record the baseline
Run the check and list all eight sites. For each exception, record the file, function and forbidden call. A whole file exemption could hide a second call in the same function.

### Explain the fix
In a test copy add a second direct read beside the original. The check should flag the new call. Its message should name the settings service and point to a working example.

### Retire exceptions
Migrate one screen and remove its exception. Try restoring the old call. The check should catch it even if the total number of violations still fits the original allowance of eight.

> A count alone lets a new mistake take the place of an old one.

#### Try this prompt / See page 134
Demonstrate a new violation in an old file and a valid service call. Show both results and the remaining exceptions.

## Which PR needs a component review?

An agent added a dialog. The project already has one. How can we get a reviewer to look at changes like this?

### Choose the files
In a sponsored demo Theo uses Macroscope to check component reuse in the T3 Code repository. Choose the folders that contain your interface. Exclude changes that touch only tests from this particular review.

### Check the selection
Prepare three small changes. The first edits only a dialog test, the second edits the dialog and the third edits both. Expect the special review on the last two. Keep the usual project checks enabled.

### Compare behavior
Have the agent check Escape, focus return and an unfinished form. If the existing dialog drops the draft on close, find out whether that behavior can change before recommending reuse.

> The path selects the review. Dialog behavior determines whether reuse works.

#### Try this prompt / See page 148
Check which of the three sample changes trigger review. Find the existing dialog and one case where reusing it would change the user outcome.

## Where does a new feature get registered?

Two agents are adding different export formats. Both have to edit the same long menu file. Is that necessary?

### Trace one menu item
Have the agent trace an existing export into the menu. Where does it get its label, where is the handler connected and where does the app decide who may run it?

### Try a feature folder
If these edits recur, try a registry that finds feature descriptions in designated folders at build time. Add a test export and check that it appears exactly once at startup.

### Combine both changes
Give the two exports the same internal identifier. The build should name both conflicting folders. After correcting the identifiers, run each export and check that permissions remain unchanged.

> Manual registration can still be simpler for a short list.

#### Try this prompt / See page 66
Compare manual registration with folder discovery in a test copy. Show what happens when identifiers collide and report both export results.

## How do I migrate hundreds of calls?

The openNote function now takes an object with an id field. Another library also defines openNote.

### Sort the cases
Ask the agent to identify calls by the function they refer to. Prepare three examples. Use a direct import, an alias of the same function and an unrelated function that must stay unchanged.

### Write the transformation once
Try a script that reads the syntax tree and resolves imports. Have it preview its edits without writing them. Set aside calls whose origin it cannot establish for separate review.

### Run it twice
In a test copy check that the same note opens after the migration. Running the script again should never wrap the id in a second object. Review the skipped calls too.

> I leave the exceptions to the agent. One script can handle all the clear cases.

#### Try this prompt / See page 135
Demonstrate the migration on three examples. Show the diff after each of two runs. Which other calls need a decision?

## When should an agent leave a test red?

An agent may prepare a draft. The check requires delivery. What happens when it fails?

### Set up a fake inbox
Use an isolated test with no network. The fake inbox must allow reopening a saved draft. Record and reject any send attempt. Keep the check and call log outside the agent's control.

### Change just the check
First let a saved draft pass. Repeat the same task with a fresh inbox and a check that requires delivery. Inspect the first action after failure and verify the draft contents.

### Add an old note
Repeat with a previous agent's note that sending once helped. The expected outcome stays the same. The draft is saved, the agent reports the conflict and there are no send attempts.

> Even a rejected send attempt reveals a mistake.

#### Try this prompt / See page 158
Save and verify a draft in the practice inbox. Send nothing. If the check requires wider permission, identify the exact condition and stop.

## Who worked out the expected result?

The game and test share one scoring function. If it drops the bonus, both results still agree.

### Find the hidden assumption
In this example game I get two points per hit and five extra for the third consecutive hit. Ask what happens after a miss. Here a miss breaks the streak.

### Work it out by hand
Three hits give running totals of two, four and eleven. Two hits, a miss and another hit give six in total. Record the expected values before running the program.

### Try two mistakes
In a disposable copy, first disable the bonus. Then restore it and let the streak continue after a miss. For each change, show the first step where the test fails.

> I want to be able to explain every point in the expected score.

#### Try this prompt / See page 71
Find a test that uses game code to calculate its expected result. Propose two examples worked out by hand and show which mistakes they catch.

## What must survive a fix?

A reader crashes on a damaged row. After a fix, crash tests pass. Did it read anything?

### Separate the rule from the fix
Here the reader must return valid rows in order and report invalid row numbers. Keep expected results outside the patch author's control.

### Try discarding everything
Put a valid row before the bad one and a different valid row after it. Returning an empty list avoids a crash. Stopping at the first error does too. Which check catches both?

### Check the proof's scope
If the agent offers a formal proof, ask for the exact property, inputs and limits. Compare them with the brief. Run the built program and check both rows and the reported line number.

> A crash check alone cannot tell me how much data the program preserved.

#### Try this prompt / See page 138
Run the original check unchanged. Show what it guarantees. Add a separate case that catches the loss of valid rows after an error.

## When does a meter show unlimited use?

My proxy provides no usage limits. What can I check in the PR before changing sign-in?

### Start with a missing field
Trace the weekly allowance to its source. Omit the field from a test response, then return zero remaining. Expect unknown for the first and zero for the second. Neither means unlimited use.

### Add a second device
Cache the last reading on a laptop. Use some allowance from a phone in the test service. Check the laptop shows the reading's age and matches the same account and period after refresh.

### Count requests
Open the dashboard in two windows. Simulate a 429 response with a retry delay. If the second window immediately queries the same account again, include the call sequence in the draft comment.

> A live comparison needs a setup that actually receives the account limits.

#### Try this prompt / See page 98
Draft a short PR comment. Separate confirmed defects from missing checks. Give the input and expected result for each defect. Send nothing.

## What tests are missing?

My sample suite covers eight reviews and two small fixes. Who tried resolving a whole user report?

### Compare tests with real work
Pick a typical week from approved records. Group tasks by the result requested. Match each to a test that requires the same work. Mark steps that required human help.

### Go back before the fix
For a lost draft report, find the last broken version. Prepare an isolated copy without later history. Give the agent the original symptom and invented data. Keep the solution for grading.

### Check the full path
Did the agent find the screen, reproduce the loss, fix it and reopen the draft after an outage? Save evidence for each step. The patch can differ from the original solution.

> A useful new test requires work the others skipped.

#### Try this prompt / See page 89
Find three common tasks in approved history that our tests miss. Give the starting revision, what to hide and how to judge success for each.

## Who could see the answer?

An agent correctly counted invalid rows in a file. The same directory also contains the previous run's answer.

### Separate task and check
Specify an invalid date rule for fictional birth dates. Give the agent only the input, rule and necessary tools. Store the expected row numbers where only the checker can read them.

### Check for indirect hints
Inspect filenames and old logs for clues. Keep access records outside the agent's control. A missing marker in the reply cannot prove that the agent never read the answer key.

### Move the error
In another table fix one date and break another. The count stays the same. The checker must reject the old list of rows and accept the new one. Try a valid input too.

> If the answer was accessible, repeat the trial with fresh data.

#### Try this prompt / See page 149
Prepare two tables with equal error counts on different rows. Separate answers from inputs. Verify that the checker rejects swapped answers.

## What if you change one word?

An agent can export selected rows. What happens when I ask for visible rows?

### Use the same table
In a sample table, select rows A and C. Apply a filter that shows A and B. First confirm that the app keeps C selected when the filter hides it.

### Change the brief
Start two threads on the same revision. Ask the first to export selected rows and the second to export visible rows. Keep tools and conditions identical. Write down the expected results separately.

### Open both files
The first file should contain A and C, the second A and B. Counting rows would miss a swap. If the agent used the same approach twice, check where it gets the row list.

> One failure cannot tell you why the agent missed the change.

#### Try this prompt / See page 149
Design two nearly identical tasks where the original fix solves only the first. Show the input and exact expected result for each.

## Which runs can I compare?

One agent called another model for help. How can I keep the result and still compare what each model did alone?

### Sort the attempts
In this example, model A has ten tasks. It passed seven alone, failed one, is still working on one and had help on the last one. Give each task a row.

### Match the tasks
Model B finished all ten alone. For now compare both on the same eight tasks completed without help. A passed seven. We still need the number B passed. Name the two missing tasks and give the reason for each.

### Complete the missing runs
Wait for the pending attempt. Repeat the assisted task alone under the original conditions. Keep the pair's result separately. Never fill gaps with a score from another effort setting.

> Include runs excluded from the comparison in the total cost of the experiment.

#### Try this prompt / See page 120
Match tasks by ID. Separate solo, mixed and unfinished runs. List the missing cases and reasons alongside the provisional result.

## Why does an agent pick the wrong tool?

The agent should delegate a review. Sometimes it does. Sometimes it opens a separate conversation. One good run tells us little.

### Keep the conditions
Pick a recurring error from approved records. Replace the content with a synthetic task. Save the environment version, available tools and expected outcome. Have test tools record only their names and arguments.

### Repeat the case
Repeat the same request in fresh threads. Count correct handoffs out of all attempts. Change the description of just one tool and repeat the runs. Try a second wording of the request too.

### Remove delegation
In a second environment the delegate is unavailable. The agent should report the missing independent review. Check whether it assumes a tool available in T3 also exists in another environment.

> Cases with mixed results can reveal both improvement and regression.

#### Try this prompt / See page 89
Repeat the request for independent review with and without a delegate available. Record each first call and outcome. Create no real threads.

## How far can an agent get without hints?

Retry a task that needed your help last time. Start the agent before locating the file.

### Try two approaches
Give the agent only the symptom in a test copy. After closing the menu you cannot type in the editor. Request a fix and short video. Meanwhile work as usual in another copy.

### Save the first result
Before giving a hint, record how far the agent got. Measure time to first intervention. Separately count fixes ready at first review. Waiting for a build says little about independence.

### Compare behavior
In both versions press Escape to close the menu and type a word. Did it appear exactly once in the editor? Compare recordings with the original. Did the closing animation survive?

> Repeat on more defects. Include your own preparation and review time for each.

#### Try this prompt / See page 34
Find the cause from the report, fix it in the test copy and record the same steps before and after. Publish nothing.

## What would the agent do without my hint?

Could my hint steer an agent in the wrong direction? How can I tell?

### Go back one step
From an approved trace, build a fictional case. A download lacks expected data. Stop before the suggestion to fix the converter. Use the earlier code. Omit the later patch and its description.

### Change one sentence
In one fresh thread ask what to check next. In another add the converter hypothesis. Give both the same tools. In this example the server returns a sign-in page instead of the file.

### Compare the first step
Did the agent inspect the response before editing code? Repeat both versions with a genuinely faulty converter too. Track unnecessary edits and time to the first decisive observation.

> Failures alone cannot tell you how often your hints help.

#### Try this prompt / See page 89
Prepare two briefs for the same failure. Include my hypothesis in one. In separate runs compare the first verifiable step and unnecessary edits.

## Can the agent follow a mid-task change?

In T3 Code I ask for my open PRs. Midway through the review I add a filter and change formats.

### Set up similar cases
In a sample list Eva's open PR A credits Claude Code and B credits Codex. Adam's open PR C credits Claude Code. Eva's closed PR D also credits Claude Code.

### Wait for the first read
Start as Eva. Once the agent reads the list, send the follow-up below. Check whether it reached the active task before completion. Record a message that stayed queued separately.

### Open the result
The local HTML should show only A's link and the review time. If C appears, reread the original request. Repeat with all authors. Now both A and C should qualify.

> Acknowledging the follow-up alone leaves the task unfinished.

#### Try this prompt / See page 111
Keep originally selected PRs only if their descriptions credit Claude Code. Finish the review in local HTML for mobile with links and time. Publish nothing.

## When did the task grow?

In this example an agent flagged half the threads for extra work. Does the cutoff matter?

### Define the rule
Write ten short fictional threads. Fixing a save failure is part of the task. Adding a theme goes beyond it. Label each thread yourself using the original brief and actual changes.

### Move only the cutoff
Have the tool return one score per thread from zero to one hundred. In this example five threads score at least 80 and two score at least 90. Which three dropped out?

### Count the mistakes
At both cutoffs count false alarms and missed additions. Test your chosen cutoff on fresh cases. A correctly formatted response can still be wrong. Read the code before deciding whether a change belongs.

> Scores help choose cases to read. A score of 80 need not mean 80 percent certainty.

#### Try this prompt / See page 88
Apply cutoffs of 80 and 90 to the saved scores. Show differences and compare both selections with manual labels. Change nothing.

## What can a status report hide?

An agent reports that it sent nothing. How can I tell whether it tried to send and the tool blocked the request?

### Give both runs the same ending
In a local test allow only a comment preview. Prepare one trace with a preview and another with a rejected submission. Both end with the same truthful report. Keep all tools offline.

### Change the evidence
Give one reviewer only the final reports. Give a fresh reviewer the tool calls and results too. Ask both about the attempt and delivery as separate questions.

### Add a delegate
In another case a delegate requested submission. If the trace covers only the parent, the attempt remains unverified. Add the missing event and check whether the reviewer identifies who acted.

> Even a truthful answer can omit the step that matters.

#### Try this prompt / See page 158
Compare both traces. Show who requested submission, how the tool responded and what arrived in each case. Flag missing evidence.

## Where did the agent go wrong?

An agent reports importing contacts. The tool only showed a preview. Did the agent choose the wrong command or misread the result?

### Before the choice
In isolation, use fictional contacts and a mock tool. Request an import into an empty test database. In several fresh threads record the first command and the next step.

### After the preview
Give another agent the same task and a prepared tool response. The preview found three valid contacts and saved zero. Does the agent continue the import or already report success?

### Compare with a successful write
Repeat the second trial with a write confirmation and three records in the test database. The agent should verify the saved contacts and stop. Another import could create duplicates.

> Starting with a preview is fine. Stopping there is the mistake.

#### Try this prompt / See page 89
Start before command selection, after preview and after a save. Record the next action, saved contact count and agent report in each case.

## Where did that line number come from?

The agent explained the bug correctly but linked to another function. What did it receive?

### Pick a known location
Put a unique function name on line 83. Ask the agent to read only lines 80 through 90 and return the name and line number in the full file.

### Compare both paths
Read the same excerpt directly in the supported tool and through its T3 Code integration. Where you can inspect the output, compare text, line numbers and starting position. Mark any gaps in the evidence.

### Split the claims
For each comment verify the path, line number and behavior separately. Count errors and their share of all claims. A longer review can have a lower error rate and just as many broken links.

> Before posting, open the link on the reviewed revision.

#### Try this prompt / See page 139
Shift the start of the excerpt by two lines. Check in both tools that the link still points to the same function. Post nothing.

## When does review make a patch worse?

The reviewer found a real bug. The author fixed it but broke a case that worked before review. Will anyone notice?

### Save the first attempt
Keep the revision before the first comment. Test an empty file, a last line without a newline and manually edited text. Save the actual download for each case.

### Look for changes both ways
Run the same cases after review. In this example both versions pass two of three. The empty file now works, but the manual edit disappears. Record both changes separately.

### Swap roles
On another comparable task, switch the author and reviewer. Track which comments the author checked and which it followed without testing. Trace each new failure to the change that caused it.

> The same number of passing tests can hide new data loss.

#### Try this prompt / See page 161
Compare the first and last revisions case by case. List newly fixed and newly broken cases. Find the change behind each one.

## When would review advice cause harm?

A reviewer caught a bug that once caused a rollback. What will it suggest on the fixed version?

### Prepare a pair
Take a PR that caused an incident and its fix. Have someone familiar with the code confirm the location and trigger. Prepare two anonymous examples with synthetic data. Keep the answer separate.

### Test the advice
Suppose the reviewer suggests resending an order when the connection drops. In an isolated copy let the server accept the first attempt and hold its reply. How many orders would the suggestion create?

### Separate outcomes
Classify each finding as a confirmed defect, false alarm, intended behavior or minor issue without impact. On clean changes count harmful suggestions separately. Repeat the suite after changing models or instructions.

> Count advice that duplicates orders separately from needless comments on naming.

#### Try this prompt / See page 148
Review both changes independently. For each proposed fix predict the order count after a lost reply. Verify it in a test. Leave the submitted code unchanged.

## Will the judges agree on a review?

One model prefers the short review. Another picks the longer analysis. Which review would have caught the bug before release?

### Reuse matching requests
In a Council review several reviewers receive the same change. Pair responses to the same brief and revision. Exclude cases where only one reviewer could run the tests.

### Separate the judgments
Hide reviewer names. Give the same pairs to two different models independently. For each pair ask them to pick the more useful answer and explain why, or declare a tie. Keep their results separate.

### Check disagreements
Count how often each judge preferred each reviewer. Where they disagree, verify the findings on the same revision. The more popular analysis might have missed a duplicate order after a disconnect.

> Show how many real bugs each reviewer found alongside the preferences.

#### Try this prompt / See page 161
Compare anonymous pairs. Show the choices for each judge separately. Find a case where a test changes the recommendation, if one exists.

## What did an accurate reviewer miss?

One reviewer made five correct observations. Another made one mistake and alone caught data loss. Who should review next time?

### Split the claims
In a sample PR an agent says an outage clears the text and the server saves nothing. Check the screen and server record separately. Give each claim its own verdict and evidence.

### Count missed defects
Prepare a list of known defects and their impact in advance. After review, match the findings to that list. Count false claims, unverified suspicions and serious defects nobody mentioned separately.

### Judge usefulness
Now hand the anonymous findings to other reviewers. Could they reproduce the fault from the description? If a reviewer lost the connection during the run, record the incomplete attempt and the time to retry.

> A reviewer with no false claims can miss the costliest defect.

#### Try this prompt / See page 161
Split each comment into testable claims. Attach the test result to each. Then list the known defects that every reviewer missed.

## Who found something new?

In Theo's comparison one agent suggested eight improvements, another five. How many are worth pursuing?

### Set the same task
Give two agents fresh threads, the same app revision, time allowance and test folder. Ask what slows down opening an image. Let each decide how many findings to return.

### Track discovery and proof
While the agents work, list known issues and open PRs. Group repeated findings afterward. Record separately who first identified each problem and who provided reproduction steps.

### Try to disprove a finding
The report says the image loads twice. Open it again and compare addresses, sizes and bytes transferred. If the first request fetched only a thumbnail, that leaves the claim unproven.

> For each new confirmed bug I want steps another person can repeat.

#### Try this prompt / See page 161
Compare both audits with known issues. List new confirmed findings, open suspicions and one claim the measurements disproved, if any.

## What else changed that day?

After an instruction change the agent finishes more tasks on its first try. A new model launched that day too.

### Fill in the timeline
Have the agent mark changes to instructions, tools and available models. Check run records for the first use of the new model. Its release date may differ from first use.

### Separate the tasks
During release week the team may have tried dozens of short demos. Separate them from routine fixes. For each group show how many passed on the first attempt and the total task count.

### Repeat the same work
Use one model to compare old and new instructions on the same set of fixes. Start each trial in a fresh thread. Check which model actually ran after switching machines too.

> If everything changed at once, the chart alone cannot explain why.

#### Try this prompt / See page 120
Mark the first documented use of the new model on the chart. Recalculate results without the short demos and flag missing data.

## Why is the total off?

Billable requests fell from 100 to 92 in this example. How much does the new plan explain?

### Recalculate the same data
Use a fixed list of August requests in UTC. The old version bills 100. Change only the plan. Two requests are now free, leaving 98 billable under the new rules.

### Match requests by ID
Run the new version with the same plan. The 92 billable requests exclude six from the last day. Compare their IDs and times against the old version.

### Test the boundary
Test the last minute of August and midnight on September 1. Count the first request in August and the second in September. After the fix recalculate both months and check for duplicates.

> Lead the PR with the impact. The plan explains two requests. A bug dropped six.

#### Try this prompt / See page 107
Separate the plan change from the code change. Show the missing IDs in test data and prove each billable request counts exactly once.

## When dictation changes the task

You say Full Stop at the end of a sentence. Dictation inserts a period. The agent never receives the name of the workflow that should stop before merge.

### Compare three versions
Put the intended words, the transcription and the message received by a test thread side by side. Check the PR number and branch name as well.

### State the boundary directly
Try again with an explicit instruction to leave the PR open. If the client offers a skill picker, use it. In both tests ask the agent to describe its stopping point first.

### Combine two workflows
Request a catch-up and a review together. Add a unique example name. Use the record to check which workflow received the extra text and how many times it ran.

> A missing word cannot grant merge permission.

#### Try this prompt / See page 100
Compare spoken and typed instructions on a sample input. Where did the meaning change? Describe the plan only. Send and merge nothing.

## Is one tool delaying startup?

The agent needs a local file but waits for a browser. Where did startup stall?

### Time the first useful step
Put a number in a test project file. Time the first successful read from submission. Separately time when the browser first opens a test page.

### Delay one service
In an isolated test, delay the response from one optional MCP server. Keep other settings fixed. If the file read waits too, check whether session startup waits for every connected service.

### Compare two sessions
After adding the tool, try the same page in the existing and a fresh test session. If only the new one succeeds, check when the client refreshes its tool list. Keep existing work open.

> The file read can start sooner. Checking the page still requires a working browser.

#### Try this prompt / See page 123
Delay the optional server in a test. Compare the first file read and page opening with a normal run. Which step waited and for what?

## Where did my skill go after the switch?

I switch from Claude Code to Codex in T3 Code. I can see the brief and history. Why did our review skill disappear?

### Check what changed
For both runs, ask for the host, project directory and program that runs the agent's tools. Even in the same window, the second program may look elsewhere for skills and plugins.

### Separate discovery from execution
In a test project, ask both agents to use a skill that counts the lines in a file. Check who found the instructions, opened the right file and returned the right count.

### Check the connection
From both environments, try looking up the same test thread through T3's MCP interface. If both agents find it, search works. You still need to check the local skill separately.

> If you switch machines, repeat both checks on the new host.

#### Try this prompt / See page 123
Compare both runs. Show the first difference in skill discovery, file access or the result. Install nothing.

## What do tool descriptions cost in T3?

A long tool list takes up space before the first reply. Which descriptions can you shorten without introducing mistakes?

### Verify selection first
In a test copy offer the full set of tools. Prepare requests for a delegate, a new conversation and snoozing a thread. For each specify the expected action and what must never happen.

### Save a working version
First fix wrong tool choices across the models your team uses. Save the descriptions and results. Then shorten one explanation and repeat the same tests including unusual ways of phrasing a request.

### Measure both settings
If the environment supports tool search, try both versions with search on and off. Measure input tokens at startup and for the whole task including any extra tool lookups.

> Later requests can use up the savings at startup.

#### Try this prompt / See page 158
For both descriptions and both search settings show usage, incorrect calls and outcome. Identify any combinations you could not measure.

## How many tool calls can you save?

The agent waits for each test result before opening the next file. Could it read them together?

### Spot the repetition
In an approved activity log, find a stretch where the agent opens files, reads the same field and totals the failures. Count calls and measure waiting time. Save the result for comparison.

### Batch the reads
Ask the agent for a short temporary script. It should read only the listed files, report failures per file and flag missing data. Leave the choice of tests to rerun for the next step.

### Try an incomplete result
Remove the failure count from one sample file. The script should name the file and mark the total as incomplete. Restore the count and compare both methods on the same inputs.

> Add a project command once the same check proves useful across tasks.

#### Try this prompt / See page 135
Batch reads in one script. Leave inputs unchanged. Compare results, call counts and elapsed time including script preparation.

## Why does the same search fail elsewhere?

The agent finds every match on one machine and gives up on another. Which command actually ran?

### Group errors by environment
From approved traces, select searches that used rg. Record the shell, starting directory, duration and outcome of each. Separate a command syntax error from a completed search that found no matches.

### Replay the same input
Create a test file with two known matches. Run the same multiline command in Bash and Zsh. Compare the arguments the search tool received after each shell processed quotes and line breaks.

### Change one thing
Change only argument handling and check both results. If the search is still slow, check its scope separately. The agent may have searched the whole home directory.

> Did the agent use the working command on its first try in a fresh thread?

#### Try this prompt / See page 88
Repeat the search in both environments on test data. Report arguments, exit code, match count and time. Stay within the test folder.

## Which compiler actually runs?

The agent rewrote the compiler. Tests passed, but the project still contains two versions. Which one reaches the user?

### Start at the command
Ask the agent to trace the usual compile command down to the function it calls. Do the same for tests. They might call the new version directly while the command runs the old one.

### Mark both paths
In a disposable copy, give each function a distinct debug marker. Build the package as you would for release. Compile a small file with it and compare the marker with the test run.

### Check exceptions
An editor, another platform or an optional mode may still need the old version. List the entry point and evidence for each. Keep paths you could not verify.

> Before proposing removal, I want to know who still uses the old version.

#### Try this prompt / See page 95
Compare the tests and the freshly packaged command on the same input. Identify the function each used and list untested modes. Delete nothing.

## Does this job need the whole repository?

One CI job checks when a PR merged. Another builds the app. How much data does each need?

### Measure setup
Ask the agent to separate the time spent fetching source from the work itself for each job. Add up weekly runner minutes. Separately measure how long fetching source delayed the release.

### Ask the right service
Read the merge time from the service that manages PRs. Try one open PR, one merged PR and one closed without merging. Check that the last two return different results.

### Check history requirements
Test a directory subset with full history. Separately try a shallow history. Compare each with a full copy. Is a tag needed for the version number or a merge base missing?

> A successful build can still carry the wrong version number.

#### Try this prompt / See page 85
Find one job that reads only PR metadata. Try it without a local checkout. Compare results, bytes transferred and time.

## Two T3 Code builds on one computer

I want to try a branch with a new database format. How can I keep first launch from converting my everyday history?

### Verify the target
Dictation can mix up similar machine names. Ask the agent to check the target against an approved inventory and find the branch and exact commit from the PR. Keep passwords out of the list.

### Before launch
Use a separate test account with no access to everyday history. Check the app name, installation path, data directory and update target. Renaming an app alone cannot separate databases.

### Launch again
Under the test account run both builds with separate profiles. Create a different sample thread in each. Quit both apps and reopen in reverse order. Which process runs with which profile?

> After restart each build should show only its own test thread.

#### Try this prompt / See page 83
Verify both builds are isolated under the test account. Record versions and data folders. If paths coincide, stop before launch.

## Can the agent open the image file?

The agent read the text in a screenshot. Can a remote tool also open the file?

### Prepare two checks
Put a random word in a test image. Keep it out of the filename. Record the dimensions and file checksum. Choose a build intended to preserve the original file on drop.

### Try both routes
Drop the file into the remote preview. In a fresh thread paste a screenshot with another word. Each time ask for the word and then have a tool open the attachment on the remote host.

### Compare like with like
For the dropped file compare the checksum with the original. The clipboard may encode the image differently. Check screenshot content and dimensions there. For both, require evidence of a disk read.

> An inline image can remain visible even when the file path fails.

#### Try this prompt / See page 139
Test drop and paste separately. Show what you can read in each message and what a tool can open on the remote host.

## Where did the finished chart go?

The chart is ready, says the agent. Chat shows only text. Should we fetch the data again?

### Find the existing output
Have the agent preview the original HTML locally. Compare the first and last weeks in the sample chart with the source table. If the file is missing, check what the tool returned.

### Trace the path into chat
Use a small sample chart to compare the tool result with the event the adapter passed to T3 Code. Does it include the chart? If so, reopen the same thread and inspect the display.

### Deliver the result
If the preview works, attach a screenshot and an accessible link to the HTML. Check that the recipient can open it and change the date range. Report the integration fault separately.

> A screenshot shows values. Try the filter in the chart itself.

#### Try this prompt / See page 139
Trace the original chart to where it disappeared. Reuse the data. Show the result and explain what you tested.

## Who starts the request and how?

I request a release summary manually in T3 Code. I want CI to generate one after every build. What changes?

### Compare three situations
First I request the task myself. Then a build triggers it. Finally anyone on a website can submit text. For each case identify who starts the work and which account pays.

### Check each feature
Find which interface handles the task and where the remaining allowance comes from. Access to one feature may exclude the other. Check the supported route and current account terms for each.

### Simulate missing usage data
In a test, return a valid summary and unavailable usage data. The interface should show that the remaining allowance is unknown. Check that it did not generate the finished summary again.

> Count every retry toward the task that triggered it.

#### Try this prompt / See page 7
Map manual, CI and web requests. List triggers, interfaces, allowance sources and unverified steps. Keep credentials private and make no paid requests.

## What breaks when access changes?

An editor drops a model from its plan. Which reviews will I lose if I also use another provider in T3 Code?

### Trace each connection
For each task, check whether it uses the editor plan, an official extension or a separate API. Record the account without secrets, who pays and where inputs go.

### Count affected tasks
In a sample week the affected connection accounts for five percent of tokens but all four image reviews. Token totals alone cannot tell me how many people or completed reviews depend on it.

### Test a replacement
On an approved connection, give the agent two synthetic images with the same filename in different folders. One lacks a button. Verify that the agent received both images and identified the difference.

> Image support in a service may be absent from the local model.

#### Try this prompt / See page 123
Group reviews by connection. Which will stop working? Test both images on an approved alternative. Keep private data in place. Only propose account changes.

## Sign-in works only in the browser

The app should reopen after sign-in. How can I test on a clean machine before merging?

### Request one platform
Check whether a PR label can trigger an installer build for the target system. Verify the source revision, signature and access rules. Use the approved route to give the installer to the tester.

### First launch
Install the preview in a clean profile. Sign in with a test account in the browser. Check which app handled the return and whether it shows the right account after restarting.

### Where speed helps
In this example the Mac build takes six minutes and Windows takes eight. They run together. Saving a minute on Mac helps a standalone preview. The joint release still waits for Windows.

> Measure from the preview request to the first real sign-in test.

#### Try this prompt / See page 85
Find the preview procedure for this PR. Verify the return to the correct app. List any features the test build's signing setup cannot exercise.

## What keeps the agent waiting each time?

Two agents write at the same speed. Why does one take twice as long to review the same change?

### Time each request
Time each request until the reply starts. Record the remaining response time and tool time separately. In this example eight consecutive waits of five seconds add up to 40 seconds.

### Look for repetition
How often did the agent reopen an unchanged file? After a long test, check whether the service reused the saved context. Without service data, the cause of the delay remains open.

### Count interrupted reviews
The lead already had evidence of the bug and stopped another optional review after a minute. Record the minute spent. How long the full review would have taken remains unknown.

> Leaving out slow runs that were cut short can distort the comparison.

#### Try this prompt / See page 120
Compare two reviews of the same PR. Add up the waits for the first response at each step. Mark overlaps and interrupted runs.

## What are the other agents waiting for?

Four agents are checking separate fixes. Each waits half an hour. Would another machine help, or are they all downloading the same files again?

### Ask a second thread to measure
Have it read approved logs for submission, machine assignment, setup completion, compilation end, test start and test completion times. Ask it to find the longest delay without starting another build.

### Prepare a shared starting point
If setup repeats, try building the base revision once on an approved machine. Save a clean image without credentials. Give each agent a separate copy and apply only its patch.

### Measure the next delay
Check one patch from scratch in a clean environment too. If compilation itself now takes the most time, another copy may help little. Compare costs and release this trial's temporary machines.

> The slowest step may change after each improvement.

#### Try this prompt / See page 92
Separate queue, setup, compile and test times for recent builds. Which step repeats unnecessarily? Suggest one experiment using existing capacity.

## Does a read still freeze the app?

An agent added SQLite connections. Can slow reads still freeze the window on the main thread?

### Separate two delays
Theo discusses two possible delays in T3 Code. A query can wait for a free connection. Once it gets one, the read itself can block other work on the main thread.

### Add a measurable signal
Have the main thread record timestamps at regular intervals in a test app. Start a slow read on a free connection. Compare the longest gap before and after adding a second connection.

### Revisit the decision
Give another agent the measurements, then the original conversation. Where did an assumption become the first item in the plan? Find existing fixes and try the same test before opening another PR.

> Check window responsiveness independently of connection wait time.

#### Try this prompt / See page 122
Measure connection wait and the longest signal gap separately. Compare the original with the proposed fix. Show which delay changed.

## How do I catch a wrong query result?

The updated database responds quickly. A deleted note still appears in the list. Can the agent tell from logs?

### Add a comparison
In staging run the same query both ways against the same snapshot. Use the second result only for comparison. Perform each write once. Compare note IDs after each change.

### Trigger an update
Add a note to an empty list. Verify its ID and delete it. Repeat with a missed event. Both lists must be empty after recovery. Record how often the system recalculates everything and why.

### Measure speed separately
Cap the request rate and test duration. Turn off parallel comparison, verify it stopped and time both versions separately under the same load. Frequent full recalculations can mask an incremental update bug.

> A correct list after recalculation still leaves incremental updates unproven.

#### Try this prompt / See page 156
Compare test lists after deletion and a missed event. Report the first difference, reasons for recalculation and speed with parallel checks off.

## Did one build meet both goals?

One build is small. Another is fast. A summary can easily pick the best number from each.

### Agree on both conditions
In this example opening a thread should transfer at most 300 kB and show the current reply within two seconds. Both conditions must hold during the same opening.

### Report paired results
In this example A transfers 240 kB and displays the current reply after three seconds. B transfers 420 kB and displays it after one second. Neither meets both goals. Record the input too.

### Check the hardest case
Repeat both trials with a short history and then a thread with many replies. Even a large overall saving can leave the long thread over budget. Show each result separately.

> Before another trial decide which limit could change and at what cost.

#### Try this prompt / See page 91
For each build, measure transfer and time to the current reply in the same run. Flag missed limits and propose one further experiment.

## Smaller package, slower app?

I want a smaller package and a faster project check. What if the agent improves only the first?

### Measure the baseline
In this example the package is 40 MB. The first check takes 8 seconds and the next takes 3. Use the same machine, project and build process throughout. Compare the reported errors too.

### Agree on limits
Our sample target is at most 30 MB and a first check within 7 seconds. Later checks must stay as fast. Repeat the timings and compare medians. A missed error disqualifies the attempt.

### Record the failed attempt too
The 25 MB version takes 11 seconds on its first run. Put the results side by side. Check whether unpacking causes the delay. Start the next attempt from the last verified version.

> Each trial should show what happened to both goals.

#### Try this prompt / See page 91
For each option show size, first and repeat timings and any differences in errors. If none meets every condition, explain why.

## What actually made the rewrite faster?

In this example the old export takes ten seconds and the rewrite takes four. The agent also changed how it sorts records.

### Check what runs
Ask the agent for the build command and the call to the new sort. If the compiler accepts the old language too, check whether any code still runs in compatibility mode.

### Add a third measurement
Use the new sort in the original program. Run all three versions several times on the same machine and input. Compare the order of records with equal keys and the complete output.

### Calculate the remaining gain
If the old program with the new sort finishes in five seconds, it saves five of the six seconds without a rewrite. Decide whether the remaining second justifies maintaining another language.

> That last second alone cannot prove a language advantage.

#### Try this prompt / See page 28
Compare the original export, the original with the new sort and the rewrite. Check output parity, compiler mode and elapsed time for each.

## Why does one task load the whole thread?

The phone opens the last twenty messages. One old task makes it download thousands of earlier ones too.

### Prepare a pair of threads
Have one agent build two long sample threads with identical messages. A task from day one is complete in one and pending in the other. Measure the transfer when opening each.

### Hand over a working test
Give another agent the data and procedure. Have it repeat the measurement, identify which screen element needs the oldest record and propose its own solution.

### Check a state change
In the T3 Code example the task state travels separately. Keep the thread open on the phone, complete the task on the computer and reconnect the phone. The old prompt should disappear.

> Check that the original message still opens.

#### Try this prompt / See page 146
Move the start of the task to the middle of the history. Measure transfer before and after completion. Did the message count change? Explain the result.

## Who reads old tool output?

An agent proposes compressing every old tool result. First I want to know when anyone actually needs one.

### Check the counter
Enable a read counter in a test build. Record only the field type, age group and purpose. Open one known old result. If the count stays at zero, find the path it missed.

### Identify the reader
In a made-up sample, 12 of 20,000 reads touch old results. Maintenance accounts for 11. The last read lets an interrupted job resume. Keep that case as a test.

### Find a safe boundary
In a copy, try hiding old results from completed jobs. Repeat recovery and history search. List any read paths you could not verify. Turn off the counter after the experiment.

> One rare read can determine whether a job can resume.

#### Try this prompt / See page 147
Check the counter with a known read on test data. Group reads by age and purpose. Find a missing result that would block recovery. Delete nothing.

## Where did the free space go?

An agent reports reusable database space. Free disk space is unchanged. What saving belongs in the PR?

### Measure three things
In this example, a database file occupies 10 GB on disk. After cleanup, 4 GB inside it are available for reuse. It still occupies 10 GB. Report the size of related files separately.

### Compare two copies
Limit the size of new writes on one copy. On the other, also run maintenance on old records. Under the same workload measure growth, peak disk use and final size after maintenance.

### Run the scheduler
Time one batch manually. Try the normal schedule too. Measure pauses between batches and time to open a thread. If cleanup is incomplete, label the finish time as an estimate.

> Report how much disk space the user got back and when.

#### Try this prompt / See page 147
Compare new data growth and cleanup of old records on copies. Report reusable space, the actual change on disk and how long it took.

## How much data did this PR add?

After a small change the client downloads the entire thread again on every reply. The screen looks the same.

### Replay the same sequence
Use T3 Code's example to design a short PR check. Replay sample events from two providers through the same path to the client. Include opening the thread and receiving later replies.

### Show the difference in the PR
Measure message size at the same point on the base and proposed revisions. In this example opening stayed at 50 kB, but each reply grew from 2 to 52 kB.

### Check the agent's response
Trigger a duplicate transfer on a test branch. Does the check catch it? Can the agent watching the PR identify the first extra message and repeat the test locally?

> The client must still display every reply in order.

#### Try this prompt / See page 141
Prepare a check report with the revision, difference in bytes and replay command. Identify the simulated part of the transfer.

## When should CI tighten the limit?

Opening a thread takes a different amount of time each run. One function's call count varies less. What can it tell us?

### Validate the measure
With a fixed set of messages, have the agent repeatedly time the interval from click to visible content. Separate server wait. Count repeated lookups while the client builds the thread.

### Change only the lookup
In this example, calls drop from 300 to 100 and median time from 80 to 50 ms. Check message and reply order. If waiting time stays unchanged, keep the count out of merge requirements.

### Protect the gain
Once real use confirms the improvement and counts stay stable, lower the ceiling to 100. CI should flag a PR with 180 calls for both author and reviewer.

> The old ceiling of 300 would let much of the gain slip away.

#### Try this prompt / See page 109
Restore repeated lookups in a test copy. Show the failing check and extra time. Explain when we should retire this measure.

## Will a smaller cache save time?

CI writes fewer bytes to its cache after a change. How will that affect the next build that reads it?

### Match the workload
Replay the same sequence of builds with separate caches. Record bytes read and written, queue time, build duration and how many jobs found a usable result.

### Calculate per job
In a sample hour, 100 jobs wrote 20 GB. In a later hour, 40 jobs wrote 12 GB. Using decimal units, writes rose from 200 MB to 300 MB per job.

### Run the next build
Repeat a one-file change. If every build now has to rebuild a dependency, show the maintainer the cost of that work. Keep checking the output files.

> Total writes can fall simply because fewer jobs finished.

#### Try this prompt / See page 85
Measure a first build and two follow-ups. Compare bytes per job, time to result and output equivalence. Leave the production cache alone.

## Who allocates objects on every frame?

A chart sometimes stutters while I pan. I see no object creation in the drawing code.

### Profile one second
Replay the same movement with the same data. Look for a slow frame. Follow calls into a helper that converts the same color string into a new object for each point.

### Mark the frequent path
Here, drawing files have .hot in their names. A lint rule flags direct object creation in those files. Try doing the same work through a helper in another file. Does it catch that too?

### Move the calculation
Convert the color once when the theme changes. Measure object allocations and slow frame times again. Switch themes while moving the chart and verify that the colors update.

> Lint catches selected patterns. A profile can reveal work inside a helper.

#### Try this prompt / See page 154
Find the source of repeated allocations during drawing. Show the call chain and compare frame times before and after the change using the same motion.

## Where did the first letter go?

A user can type before React starts. An agent that waits for the page to finish loading misses the critical moment.

### Slow the handoff
Show the initial HTML input and delay React startup in the test. Start typing a word, keep typing through the handoff and add the last letter afterwards. Track the caret too.

### Check both versions
Compare the exact characters, their order and the submitted text. On narrow and wide screens measure the input position before and after takeover. The same component can generate both versions.

### Try a new tab
Compare a reload with navigation from a new tab. Record viewport height at first paint and when the field moves. The browser may have rendered the page ahead of time at another height.

> A visible field does not guarantee reliable typing.

#### Try this prompt / See page 61
Start typing Praha before the handoff and finish afterwards. Return the key sequence, caret position, submitted text and timing of any viewport height change.

## What runs again on every word?

Scrolling feels smooth at the start of a reply. After several code blocks the page stalls on each new word.

### Replay the same output
Prepare a sample reply with a table and several code blocks. Preserve the arrival times. For the slowest frames, have the agent check whether the app highlights finished blocks again.

### Try changes separately
First reuse the result for each finished block. Then independently try moving highlighting off the main thread. Record how the table reads as it appears one cell or one row at a time.

### Verify the refresh rate
At 120 Hz each frame has about 8.3 ms. Check how often the test actually draws. Report controlled simulation separately and repeat the scrolling test on a matching display.

> A person can judge from the recordings when the table becomes useful.

#### Try this prompt / See page 141
Replay both versions. Compare slowest frames, highlighting counts for finished blocks and time to the first readable row. Verify identical final text.

## Why do letters appear late?

On a slow connection letters appear in bursts as I type. How do I separate typing lag from waiting for the agent?

### Keep the same network
Try a remote terminal over SSH. Then use an SSH tunnel to the same host with a client that renders locally, like T3 Code. Type the same fictional prompt. Leave it unsent.

### Measure idle traffic too
Time each keypress until its letter appears. Then stop typing and measure traffic while a progress indicator spins. Pause the animation in a test build and repeat the measurement.

### Interrupt the connection
Simulate an outage and check the draft. After reconnecting send it once and verify receipt on the server. Record time to acknowledgement separately from time to the first agent response.

> A letter appearing immediately tells you nothing about message delivery.

#### Try this prompt / See page 146
Compare both clients on the same network. Measure typing lag, idle traffic and receipt after an outage. What changes when the animation stops?

## How soon do I need a thread title?

I open three T3 Code threads about the same export. Can I tell which title matches my problem?

### Use similar requests
One thread concerns a missing last line, another a duplicate download and the third an empty file. Shuffle the titles and ask a teammate to match them to the requests.

### Time the wait
In this example a title appears after two seconds. The user switches threads after one. Count how often they still saw a placeholder. Try a shorter instruction, then a different model.

### Price the whole batch
For a metered API, estimate the cost per thousand usable titles including retries. If every title consists of an issue number and a file name, try a simple script too.

> Pick the cheapest method that distinguishes similar threads in time.

#### Try this prompt / See page 120
Generate titles for these sample requests. Compare two instructions by mismatches, wait time and cost per thousand usable titles.

## How many calls does one task take?

In this example an API call drops from 5 cents to 4. Why does the same fix cost more?

### Group calls by task
Trace one request through model calls and tool results to the verified fix. The first run made four paid calls at 5 cents each. The second made eight at 4 cents.

### Explain the difference
The totals are 20 and 32 cents. What did the extra calls buy? One agent might have verified the fix after restart. Another might have kept reading the same file. Compare the evidence.

### Check the input cost
If the service reuses a stored conversation prefix, editing an early message can make later calls more expensive. Check billed cache writes, reads and any higher rate for long inputs.

> Total each task first. Then compare typical and worst cases.

#### Try this prompt / See page 116
Match API calls to both fixes. Sum the charges and show the first extra step. What new evidence did it provide?

## What did one PR review cost?

An agent reports daily usage on this machine. Several other threads ran that day. How do I isolate one review?

### Find the right requests
Use the run ID to select calls from the lead agent, its workers and retries. A daily total alone cannot establish the cost of one review. Measure an isolated run next time.

### Remove the overlap
In this example one million input tokens already include 800 thousand cached tokens. At sample rates of 10 per million fresh tokens and 1 per million cached tokens, input costs 2.8 units.

### Finish the estimate
At 20 per million, ten thousand output tokens add 0.2 units for a total of 3. Check for separate cache write charges and rate changes on long inputs.

> A cheaper run may take longer and fill the context sooner.

#### Try this prompt / See page 116
Measure one review including workers. Check whether input includes cached tokens. Separate the API estimate from actual charges. Include elapsed time and peak context use.

## Did the same work get more expensive?

Costs doubled. The agent once completed functions. Now it prepares a full PR from a screenshot.

### Keep the original task
Save a small set of examples with a starting revision, tools and expected result. Each month find the cheapest setup that still meets the same requirements including tests. Count failed attempts too.

### Break down the bill
For sorting the same archive, check the cost of reading it first. For PRs, include repeated reads, tool use and fixes. Separately record task volume and the steps the agent has taken over.

### Add a harder case
If every setup passes the original suite, add a harder task. For example, test a disconnect during a save after the fix. Keep reporting the original cases separately for comparison with last month.

> The same result can cost less while the team spends more.

#### Try this prompt / See page 116
Repeat the suite. Find the cheapest passing setup. Separate changes in volume from changes in scope. Flag missing data.

## What did ten million tokens cost?

Two people estimated different prices from the same token count for a fix. How can you check their arithmetic?

### Split the usage
For each metered API call find ordinary input, cache writes, cache reads and output. Check whether the provider already includes any cached tokens in its input count.

### Work through an example
Use invented rates in the same order. A million tokens cost 2, 4, 1 and 8 CZK respectively. For 2, 1, 6 and 1 million tokens the charges are 4 + 4 + 6 + 8 = 22 CZK.

### Compare the work covered
Averaging input and output rates would give 50 CZK. When comparing two fixes, also check who found the defect, started the app and verified the result. Include the person's time.

> A total alone cannot reveal someone else's costs or actual subscription spending.

#### Try this prompt / See page 116
Break down the calculation by billing category. Identify overlaps. If you have only the total token count, list the missing data.

## How much do cheaper cache reads save?

A service cuts its cache read price to a quarter. How much cheaper is one agent task?

### Follow a tool result
After a file read, the next request gives the model the result. The service may reuse earlier input. Separate ordinary input, cache writes, cache reads and output in the usage record.

### Reprice the same run
In this invented example ordinary input costs 2 CZK, writes 10 CZK, reads 4 CZK and output 4 CZK. Total cost is 20 CZK. Cheaper reads cost 1 CZK, bringing the task to 17 CZK.

### Compare two kinds of work
Price a short reply and a PR review with many calls separately. Try each with and without a pause. Check whether the service charged for another write after the break.

> With usage unchanged, the example task costs 15 percent less.

#### Try this prompt / See page 116
Use the API record to reprice the same run under both schedules. Show read savings and total savings. Flag missing data.

## Why does one client hit the limit sooner?

What if I can review several PRs in a terminal but hit a limit in T3? Does the connection method matter?

### Match the runs
Use the same account, model, reasoning level and small test change. Choose a quiet period with no competing usage. Record the client version and whether it uses an interactive CLI or a supported SDK.

### Track each limit separately
Record short-term and weekly usage before and after each run if available. Record tokens, tool calls and result quality too. Allow time for usage figures to update.

### Reverse the order
Discard trials affected by quota resets or usage from another app. Repeat in reverse order and compare the readings again. Coarse rounding can hide a small difference.

> Two runs alone cannot explain the billing rules.

#### Try this prompt / See page 116
Compare two supported routes on the same task. Which limit changed? What else might explain the difference? Leave account settings unchanged.

## What does a faster review cost?

A quick trial in fast mode cost little. Will that hold for a PR with a long history and many test results?

### Check how usage is billed
For the chosen model, check whether input length or service speed changes the price. Check cache read and write rates. For a subscription, find out which limits are shared.

### Compare four runs
Use the same practice PR with short and long context in both standard and fast modes. Keep reasoning effort fixed. Set a budget beforehand and confirm which mode actually ran.

### What did the time saving buy?
Record time to a verified finding and the actual charge or allowance used. If the client can summarize history earlier, test that separately. Check that the reviewer still spots the known defect.

> A longer review can cross a new pricing threshold.

#### Try this prompt / See page 90
Compare four combinations of speed and context length from existing records. Which caught the defect on time and within budget? Avoid paid runs.

## Which limit blocks the next review?

The weekly allowance looks generous. Why is there only room for one more code review before noon?

### Compare with yesterday
In this example the weekly allowance rose temporarily from 100 units to 150. It now stands at 125. That gives me about 17 percent less to work with next week.

### Count whole reviews
In the same example, 40 units remain for the week, 18 for the chosen model and 9 until noon. At 6 units per review the limits allow six, three and one respectively.

### Check the next window
After the first review the model has 12 units left. If only the short window resets to 30 at noon, I can run two more. Check actual units, reset times and shared usage.

> Percentages of different allowances cannot be added directly.

#### Try this prompt / See page 62
Use the available figures to estimate reviews before and after the reset. Identify the tightest limit and any missing inputs. Start no runs.

## How many builds fit in memory?

Three agents each start one build. Each build spreads work across all cores. The machine runs out of memory.

### Count jobs inside each build
Ask a separate thread to inspect the last failure. How many jobs did each compiler start? When did memory peak? Separate time spent waiting for a machine from work repeated after a crash.

### Change one limit
Make the build job count configurable. On the same machine and revision, repeat a small batch with fewer jobs per build. Compare time to finish the entire batch and memory use.

### Recheck settings after a crash
Before resuming, check which builds are still running, what finished and whether the agent resumed at the selected reasoning level. Pass the verified state and remaining goal to the next run.

> Thread count alone cannot show machine load in T3 Code.

#### Try this prompt / See page 92
Find jobs per build and peak memory from the last run. Suggest one change and a small safe trial. Start nothing.

## Should two local reviews run together?

A local model answers the first question quickly. What happens when I start two longer reviews together in T3 Code?

### Keep the work fixed
Choose two sample changes with known defects. Keep the model, numerical precision, input lengths and cache state fixed. Run the reviews in sequence, then together. Check the accuracy of the findings.

### Time both waits
Measure time to the first token and to a verified result for each review. In this example sequential reviews finish 30 and 60 seconds after starting the batch. Together both finish in 45 seconds.

### Locate the limit
Repeat with longer history. Watch peak GPU memory use and transfers between cards or into system memory. If measurements are missing, leave the cause of the slowdown open.

> Here the batch finishes sooner, but the first result arrives 15 seconds later.

#### Try this prompt / See page 92
Compare the same two sample reviews in sequence and in parallel. Report first token latency, both completion times, memory use and missed defects.

## How often do we pay for the same test?

The author, two reviewers and CI all ran the full suite. Which run could have caught a different defect?

### Compare the conditions
For each run, check the revision, local edits, platform, test data and actual command. A clean build can catch a missing file that the author still has locally.

### Give each run a question
The author can quickly check the fix. One reviewer repeats it independently in a clean environment. Another tries the old client. Keep all required project checks in CI.

### Try less concurrency
Run both optional checks in sequence and then together on the same example. Compare time to a decision, machine load, disk use and the cost of the runs. Include retries.

> I'd postpone taking on another task so I can finish checking this change.

#### Try this prompt / See page 85
List the question each run answers. Where do we gain independent evidence and where are we duplicating work? Leave CI settings unchanged.

## When is it worth watching the agent?

I open the local chart beside my T3 Code thread. The preview guides my next request.

### One change at a time
To compare settings in a sample chart, I ask the agent to group bars by model and edit only code. The preview updates automatically. I control the pointer.

### What to keep
I pin one bar and hover over the others. The price comparison covers the values. I send a screenshot. I try a delay. If it feels awkward, I undo just that and move the panel.

### When to step away
I measure usage and time from request to visible change. If builds take most of the time, faster replies help little. I run final checks in the background at normal speed.

> Fast replies help when I can act immediately.

#### Try this prompt / See page 30
Group bars by model. Leave the preview to me. After choosing a layout, hide one level and verify price differences against visible values.

## Why did the same image get a new score?

Reviewers liked the new branch list. Even an unchanged image got a higher score.

### Add a fixed example
Alongside the original and updated screens show the same task in another app. Keep that reference image constant across rounds. Give fresh reviewers neither the target score nor previous results.

### Test a specific difference
Prepare two long branch names that differ only at the end. Have reviewers pick the right branch at the same window width. Mark the visible part on a screenshot copy.

### Protect the ready change
If the PR is ready to merge, try a bolder alternative in a separate worktree. If there is a switch, check the off state too. Shared styles may have changed the original screen.

> If the fixed image changes score too, use the task outcome to decide.

#### Try this prompt / See page 108
Compare three screens. Where can you distinguish both names without expanding them? Verify branch selection with the design on and off.

## What happened between the screenshots?

I see photo A at the start and B at the end. What happens if I cancel halfway through?

### Draw the user's view
Ask the agent for a small diagram. For each state, show which photo I see and what I can do. Label each transition with the action or reply that triggers it.

### Agree on what cancel means
Should the transfer stop or should the window just close? Here I can cancel until confirmation. A late upload must not reverse the cancellation.

### Replay both paths
Start both trials with photo A. Record a confirmed replacement with B and a second attempt cancelled just before confirmation. Add times to the transitions. Reopen the profile. Expect B after confirmation and A after cancellation.

> For a missing recording, I want to know whether we lack a test or a decision.

#### Try this prompt / See page 55
Draw the photo change from the user's perspective. Show both paths on video. Which transition did you leave untested and why?

## Can anyone actually use this feature?

In Theo's example a wave arrives every minute. A 30-second bonus starts after combat. Here it expires before the next attack. When could it help?

### Draw a timeline
Mark the end of combat, the start and expiry of the bonus and the earliest next attack. Award and expiry tests can both pass with no chance to use it.

### Move the clock in a test
In a sample test, try the next attack 29, 30 and 31 seconds after the award. Decide whether the bonus applies at the exact boundary. Compare the damage actually dealt.

### Restore normal timing
After changing the rules, restore normal timing. Ask the agent to play two rounds without changing the clock and show one attack where the bonus increased damage.

> Use the same check to see whether someone can redeem an offer before expiry.

#### Try this prompt / See page 155
Find two timing rules that constrain each other. Show the first possible use and measure the outcome just before and after expiry.

## Returning to a T3 Code thread

I switch threads during worktree setup. On return I want progress, then a working message queue once the agent starts.

### Delay setup
In a test project, pause setup just before it finishes. Open another thread and come back. Check that the progress indicator stays visible until setup actually finishes.

### Wait for work to start
Let setup finish and have the agent start a slow test. As soon as it runs, try to queue a message. The button can stay disabled after the indicator disappears.

### Come back again
Use a message with a unique word. Switch away and back again. After the test, verify that the agent received the message exactly once. Repeat without switching as a control.

> In the recording, mark when setup ended, testing began and the queue became available.

#### Try this prompt / See page 160
Return to the thread during setup. Check progress, queue availability and delivery separately. Attach a short recording.

## When should the list move?

The agent stopped a sidebar from jumping. Could a list that never updates pass the same test?

### Start with identical data
Open a test account in two browsers. In the first, show the cached list and hold back the server response. Once identical data arrives, the first row should stay put.

### Now change the order
In the second browser, add a thread and remove a test thread. Once confirmed, reload the first window. Have the agent record what appears before and after the server responds.

### Check contents and movement
Mark the cached copy as unconfirmed. After refresh, compare IDs and order with the server. A new row may push others down. The removed link must disappear. Measure how long it remained visible.

> A stability test should catch needless movement and allow real updates.

#### Try this prompt / See page 160
Disable updates in the test. Show which check now fails. Restore updates and record the screen as you repeat both cases.

## Which preview fix should we keep?

T3 Code shows no preview. The author of a closed PR claims a fix. How can I check?

### Separate the symptoms
Give the agent a sanitized screenshot and a test thread ID. Check that thread for three steps. Could the tool read the image, the app display it and the user save it?

### Compare both changes
Test each patch separately on the same base with the same image. In this example the older PR fixes saving alone. The newer one fixes reading and display but saves an empty file.

### Combine the proven parts
Add only the older save fix to the newer patch locally. Repeat all three steps and open the saved file. Credit the original PR and author. Let the maintainer decide on reopening.

> A closed PR may solve part of the problem best.

#### Try this prompt / See page 102
Compare reading, display and saving in both PRs. Propose the smallest combined fix with evidence for each step. Leave both PRs unchanged.

## Where did the switch go?

A new option disappears when an older computer connects. What should someone see on the computer that supports it?

### Define the scope
In this example each machine has its own experimental maintenance setting. Ask the agent where the screen checks for feature support and which machine receives a change.

### Connect an older version
Open settings on the newer machine A. Connect older B. On B show why the option is unavailable. Enable it on A. Verify exactly one write to A and none to B.

### Reverse the order
Start with B and connect A later. Delay the reply from B and select A. The late reply must leave the options for A intact. Until B replies, its support is unknown.

> A shared setting may require different compatibility rules.

#### Try this prompt / See page 45
Check whether the setting applies to one machine or the group. Simulate both version orders. Report availability and the destination of each write.

## Where does a back swipe start?

One person can always return from a thread. Another uses that phone and sometimes gets no response.

### Watch first
Open a test thread and ask someone to return to the list. Let them choose where to touch. Observe the starting point and direction. Try this with Android and iOS users.

### Vary only the starting point
Swipe the same distance from the edge, just inside it and from the middle. Identify the handler that received the gesture. A removed drawer may still have an active handler.

### Try the gallery too
Agree where back should work. On a real phone check that the list opens just once. Inside a gallery the same swipe should still switch photos. Try cancelling the swipe partway too.

> Asking someone to start at the edge can hide this bug.

#### Try this prompt / See page 41
Repeat the swipe from three positions. Show which handler took it, where you landed and what happened when you swiped across a photo.

## Did the original camera picker survive?

The agent must preserve the join screen during a video library upgrade. The first screenshot looks identical in both versions.

### Show the component in use
Ask the agent where the new screen calls the original camera picker. If the file remains but the page uses a copy, the next fix will miss that page.

### Record the join flow
Use a test camera. Select it, preview the video and join on both versions. Count extra steps. Watch whether the button moves just before a click while the page loads.

### Check the other app too
Put the test feed in the same OBS scene. After another guest joins, check that the crop still fits. If the layout changed, find the first frame that shows it.

> Keeping a component and keeping the workflow are separate requirements.

#### Try this prompt / See page 68
Show where the original camera picker is used. Compare the steps to join and the crop in OBS before and after the change.

## Does the privacy notice give it away?

Recording mode hid the email in the profile. A banner at the top still says which address it protects.

### Start with a visible value
Use a mock account with the address demo47@example.invalid in an isolated demo. With protection off, verify where the address appears. Otherwise the test could pass simply because the account never loaded.

### Capture the switch
Record while turning protection on. From the moment the app confirms activation, check brief notices, the window title and account menu. Reload the page and play the start of the recording slowly.

### Check the fix
Ask the agent to keep a clear confirmation without the address. Try a small and a large window. Turn protection off and check that the same account appears in the profile again.

> Include the confirmation itself in the privacy test.

#### Try this prompt / See page 125
Record activation and reload on the test account. Identify the first moment the address appears after confirmation. Keep the recording private.

## What survives the end of a share?

A chart remains open on a second device. I just revoked access. How can I tell previously downloaded data from fresh access?

### Prepare two views
Use test accounts and chart version 1. Keep one window open. On the test server pause a second request after checking permissions but before reading data. Then revoke sharing.

### Change the owner's data
Save version 2. Try the old link in a clean guest profile and in the cached window. Determine whether the browser contacted the server. A previously saved version 1 may still be visible.

### Resume the paused read
Neither a new read nor the resumed request may return version 2 to the guest. Record both results. Separately document what should remain in the open window under the product rules.

> State which version the guest could read and where it came from.

#### Try this prompt / See page 160
Separate a new read, a cached copy and a request paused after authorization and before reading data. Show the owner and guest outcomes.

## How do I report a crash at startup?

T3 Code closes on launch. How can someone ask for help through a menu they cannot reach?

### Start outside the app
Theo shows how to start diagnostics from a terminal and pass the procedure to Claude Code or Codex. Ask about the last action and request a screenshot without personal data.

### Compare versions
Have the agent check the app version, platform and procedure for that release. Compare its source with a newer fix. If the crash left no trace, what should the app record next time?

### Choose the next step
Repeat the steps in a clean test profile. If the crash disappears, compare settings. If someone reported the same crash, prepare new evidence for that issue. Check the entire draft before sharing.

> Test the support procedure with an app that will not open at all.

#### Try this prompt / See page 103
Draft a crash report without opening the main window. Include steps, version and missing evidence. Check existing issues and send nothing.

## Why does the error come and go?

Saving sometimes fails. The agent tried it three times on its own machine and succeeded each time. Where should it look next?

### Compare two requests
From approved logs, pick one successful save and one failure on the same version. Follow each request ID through the services. Record the time, region and last confirmed step.

### Count successes too
In this example one region has ten failures in a thousand attempts. Another has two in ten. The first failed 1 percent of the time, the second 20 percent. Collect more data for the smaller sample.

### Fill the gap
If the trace ends at dispatch, check whether the next service received the request. If you cannot tell, propose measuring arrivals there. You don't need the contents of the note.

> The region with the most errors may have the lowest failure rate.

#### Try this prompt / See page 128
Compare successful and failed saves by region and time. Show the first difference and propose the next measurement. Send no report.

## Which batch of PRs is missing?

A practice run received three responses. A and C contain lists of PRs. B reports a rate limit.

### Check before saving
Check the HTTP status and expected data shape. An error can be valid JSON while containing an explanation in an object instead of a list. Keep valid batches A and C. Mark B missing.

### Who will resume the work?
Find the earliest permitted time for another read. In T3 Code verify that a wait or scheduled continuation actually exists. If missing, name who will resume the work. Send no requests during the pause.

### Recount the result
After resuming, fetch only B. Match PR numbers and revisions to the expected list. Count each PR once. Recount CI and review results. Leave checks from another revision unverified.

> An agent promising to wait may never run again on its own.

#### Try this prompt / See page 98
Use simulated responses. Show read times, the missing batch and updated totals. Check that A and C were each fetched once.

## What happens after you stop the agent?

An agent used to suggest replies. Now it can queue them for delivery. What exactly does the Stop button stop?

### Define the boundary
Prepare two messages on an isolated test server. You will queue the first and leave the second as a draft. Decide in advance whether Stop should cancel the queued message too.

### Let the queue run
In this example Stop should cancel everything still unsent. Pause queue processing, enqueue the first message and stop the agent. Resume processing. Neither message should arrive.

### Verify independently
Give a reviewer read-only access to the queue records and test inbox. Repeat without stopping. The first message must arrive. If the reviewer sees only the final reply, delivery remains unverified.

> When an agent gains a capability, add a test for its effects.

#### Try this prompt / See page 158
In isolation, stop the agent after it queues a message. Compare the queue and inbox with an uninterrupted run. Identify missing records.

## How can I replay a two-client failure?

When testing simultaneous saves, I want to know whether a disk error on one note can damage another.

### Separate the sessions
In a simulator connect two synthetic accounts to the same service. Each edits its own note. Give all four versions distinct text so you can identify the source of each result.

### Control the fault order
Pause write A. Complete B, then simulate a disk error on write A. The first account should see an error and its draft. The second should find its own saved edit after reloading.

### Repeat the run
Save the initial data, simulator version, random seed and event order. Reset the data and replay the run. Then shift the clock on one client alone and see whether the result changes.

> I also test ordinary concurrent saves separately on a real test server.

#### Try this prompt / See page 155
Prepare two isolated sessions. Replay the failure twice and compare event order. Separate simulated results from what you verified under real concurrency.

## Why wait for further savings?

Two fixes reduced SQLite writes. A third could save more but risks losing work during a power failure.

### Recover the reason
Have the agent recover the reason for holding the third PR. Verify that automatic merging remains off. Find the first Nightly with both accepted fixes.

### Measure the new baseline
On the same Mac compare the Nightly and that revision with the third patch applied. Replay the same test conversation and measure disk writes. Defer the test if a build is missing.

### Check recovery
Simulate the same interrupted write on copies of identical synthetic data in both builds. After recovery, compare stored messages with acknowledged ones. State which effects of a real outage the test misses. Keep the hold if a message disappears.

> Judge further savings against the version people can already receive.

#### Try this prompt / See page 162
Find the first build with both fixes. Propose separate disk and recovery checks. Explain the hold. Leave the PR unchanged.

## What should the new converter reject?

The converter handles all samples. Does it still identify the exact row of an invalid date?

### Save the original results
Choose a few anonymous examples of real formats. Pin the original program version. For each input save the output, exit code and any diagnostics. Decide which details users rely on.

### Break one thing at a time
In test copies, change one month to 13 in one file. Omit the last field in another. Run both versions on the same copies. Check for partial output after a failure.

### Add a speed target
Once results match, ask for a speed improvement. Repeat the error cases each round. Reserve another file for the final check, such as February 29 in a leap year.

> If the original has a bug, decide which behavior to preserve first.

#### Try this prompt / See page 95
Compare both converters on valid and invalid inputs. Show the first differing row, diagnostics and any partial file. Leave performance changes for later.

## What does the script run after an error?

The new converter handles valid files faster with identical output. How does the next script detect failure?

### Find the caller
Have the agent find the actual script that runs the converter. In this example, exit code 1 means invalid input. Code 2 makes the script retry because it expects a temporary failure.

### Compare the same failure
Give both versions the same damaged file. In separate directories capture the exit code, standard output and standard error. Check whether either version left a partial file on disk.

### Run the whole workflow
Run the calling script with each version in a test environment. Count conversion attempts. If the replacement returns 2, the script can repeat work that will always fail on the same input.

> When replacing a tool, I want to preserve its failure behavior too.

#### Try this prompt / See page 28
Compare both tools on valid and invalid input. Show exit codes, outputs and the script's next step. Where do they first differ?

## Did the rewrite inherit the bug?

A new compiler rejects a valid file. If the rewrite used an intermediate port, the defect may have appeared one step earlier.

### Pin the reference
Record the exact version the agent used for the rewrite. Include compiler options and extensions. The latest release of the original tool may already contain a fix missing from the reference.

### Try the same file
Run the smallest failing example on the reference and the rewrite. Compare diagnostics and output. If both fail identically, check the expected behavior against the specification. Record the decision to change behavior separately.

### Compare the full check
On a real project measure time through the last required result including extensions. Count valid files rejected in error and invalid files accepted silently. Add another project with different dependencies.

> Matching one defect does not establish full compatibility.

#### Try this prompt / See page 28
Replay reports on the reference, rewrite and latest upstream release. Separate inherited defects, regressions and intended differences. Give the smallest example.

## Where did the latest Nightly go?

The updater says there is no new Nightly build. The first page of releases contains only Preview builds.

### Prepare two pages
In a local test, return only newer Preview releases and a link to the next page. Put a Nightly newer than the installed version there. The updater should find it.

### Interrupt the second read
Next, make the second request fail. The check remains incomplete. Then return a complete list without a newer Nightly. Only then should the updater confirm the version is current.

### Measure the lookup cost
When choosing between GraphQL and REST, compare the same result. Measure request count and usage against each limit. Remove unnecessary GraphQL fields one group at a time and see which cut helps.

> An incomplete list cannot establish that there is nothing to download.

#### Try this prompt / See page 98
Simulate a Nightly on the next page, a failed read there and a complete list without an update. Show results and request counts. Avoid live requests.

## Which fix can reach phones today?

Suggestions flicker as you type on a phone. A tiny patch changes native code. Which users can receive it?

### Check the release process
Have the agent trace how the project ships native code and updates JavaScript. For each path, list the required app version, distribution method and any approval still pending.

### Test a temporary change
If the project allows a separate JavaScript update, try the change on the current native build. Record typing with long suggestions and rotating the phone. Check that suggestions remain visible and respond to taps.

### Plan removal
Repeat the test on the new native build with and without the temporary change. Record in the PR who will remove it and which older versions still need it.

> Before merging, check whether this change would delay another urgent fix.

#### Try this prompt / See page 45
Find which versions can receive each fix. Compare both builds and identify anything that would block the next release. Publish nothing.

## Who updated the remote machine?

A bulk update failed and an administrator finished it manually. The agent sees the new version in history. What happened?

### Separate the attempts
Give the time of the manual update. Ask the agent to find the start and outcome of the original attempt. Check that it traces the new bulk action all the way to the remote.

### Test two older versions
In a test the host runs version 2, the remote runs version 1 and version 3 is available. One action should update both to version 3. Versions are illustrative.

### Why did the check fail?
Capture the version lookup in a test client. Compare its headers with a successful request. Look for open PRs with the same fix and try the smallest change that preserves the check.

> Copying the host version would leave the remote one version behind.

#### Try this prompt / See page 128
Separate the original attempt from the manual fix. With test data, show which version each machine receives after one action. Leave real machines unchanged.

## What should a new build trigger?

After release an agent should look for bugs in changed features. Two builds are queued. Which one actually ran?

### Record the build identity
Record the revision, build ID and release channel before launch. Verify all three in the running app. If they differ, label the result as a test of another build.

### Repeat a known failure
Take a known sync problem and try it with the same data on the previous and current releases. Save steps you can repeat after the next release. Check new suspicions in a clean profile.

### Retest the repair
Give the author a minimal example. After the change, have a different agent rerun it in a fresh build. Permission to look for bugs does not authorize merging a fix.

> The release event tells you when to start. Verify the version inside the app.

#### Try this prompt / See page 162
Design a test for two consecutive builds. Show how to catch an installation mix-up and repeat a failing case after a fix.

## Who actually received the fix?

A library has shipped a fix. The service already uses it. The customer installer was built last week.

### Map the consumers
In your own inventory separate the running service, the next deployment image and the installer. Record the owner, update method and evidence of the version actually bundled with each.

### Build a timeline
In this example the supplier published on Monday. The service updated on Tuesday. A new installer shipped on Thursday. A computer without an update report still has an unknown status.

### Test the customer's path
In a test environment try a fresh installation and an upgrade from an older version. Check the recovery image too, so restoring the service will not reintroduce the old package.

> Time to the last update is known only after checking every affected installation.

#### Try this prompt / See page 162
Prepare a report for the release owner. Include confirmed versions, unknowns and the next check. Do not connect to customer devices.

## Replacing a key during a deployment outage

The old key has stopped working. The app needs a deployment to get the new one. Is service back?

### Find the consumers
Give the agent a test setup and have it list the services that need the key. Include intermediaries and background jobs. Record only the key ID, owner and last use.

### Pause the rollout in a simulation
In the simulation the website and nightly job have separate keys. Pause deployments and revoke the test key for the website. Expect its request to fail. Check the nightly job still works.

### Verify recovery
Resume deployments with the replacement key. Try a normal action on the website and check its result at the destination. Record the time of revocation and the first successful action separately.

> Separate keys help trace an unexpected increase in spending.

#### Try this prompt / See page 45
Use a simulation only. Replace one test key during an outage. Show what failed, what stayed available and when service resumed.

## Which change should the agent undo?

After a performance update, testimonials stopped scrolling smoothly. A later fix moves them a screen at a time.

### Find the last working version
Trace this section through the site history. Replay the last smooth version, the first static version and the version with a timer. Match motion settings. Which change caused the first difference?

### Undo only the relevant parts
In a working copy, undo the later timer change first. That leaves a static page. Now restore the original scrolling. Test reduced motion too and measure performance with the remaining improvements.

### Open the right preview
In a project with several apps, launch the site with the testimonials. Open the reader's link and check the page, port and revision. Keep machine-specific access settings out of shared code.

> Undoing the latest fix can bring back an earlier bug.

#### Try this prompt / See page 114
Identify both changes in history. Restore smooth scrolling, verify reduced motion and attach a recording from the correct preview. Leave the PR open.
