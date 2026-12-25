# Get unstuck

## Give the next agent a different job

When an agent keeps retrying the same fix, I don't ask a second model to finish the first model's plan. I ask it to question the plan.

### Pass the symptom, not the conclusion
Give it the current revision, a failing case and the last useful output. List approaches already tried and what they ruled out. Don't pass the first agent's diagnosis as a fact. Ask for the cheapest check that separates the two most likely causes.

### Let it remove a constraint
Say which requirements are fixed and which are just preferences. If an optional refactor blocks the actual fix, ask what the change looks like without it. If the first agent touched five modules, see if the repro still fails on a clean branch before carrying any of that work over.

### Pick a next move
Ask for one of three outcomes: try one discriminating check, take a smaller path, or stop and name what is missing. Give the implementer that decision and the evidence, not the whole second conversation. Don't start another loop just because a different model is available.

> The second agent is there to change what you know, not to repeat what you tried.

## Check the runtime before changing models

The same model name in two clients doesn't tell me whether they can do the same work. I check the path from the interface to the runtime.

### Write down the setup that ran
Record the client, the agent runtime and version, and whether it is running locally or on another host. Note the account type and effort setting without saving credentials. An interface may start the provider's runtime or use a separate integration. Check which path is actually in use.

### Probe the missing capability
If one run cannot follow a task, test the exact step on a tiny example: read the project rule, run a test, start a child task, or pause for approval. Check where the event appears. A button or a menu entry doesn't prove the end-to-end path worked. Try the failing step directly in the supported runtime when practical.

### Change one layer at a time
Pin the revision and the example. Swap the interface first if both use the same runtime; swap the runtime separately if comparing integrations. Note a missing feature as unavailable, not a bad answer from the model. Confirm that the account supports the route before using it.

> If the tool never reached the agent, a new prompt won't make the tool appear.

## Preview a batch before changing it

“Archive old projects” sounds simple until you ask what counts as old. I have the agent propose an exact list before anything moves.

### Put the rule in the preview
Say which workspace is in scope, what date counts as inactive and which projects to exclude. Ask for a stable ID, display name, last activity and reason for each candidate. Keep pinned, active and unreadable projects out unless they are explicitly included. Start with a read-only list.

### Apply only what was approved
Reject rows with no reliable timestamp or ambiguous identity. Approve an exact list, not a broad instruction like archive the rest. Recheck each ID and its activity just before changing it. If a candidate now has an active thread, skip it and show why. Use the supported archive action, not direct database edits.

### Verify what stayed put
Start with one reversible case. Check that the selected project is archived and the excluded projects are untouched. For the batch, keep separate lists of changed, skipped and failed IDs, plus the way to undo the changes. Don't rerun successes when retrying failures.

> A preview is useful only if it matches what the agent will actually change.

## Give screen control a clean workspace

An agent that can click around can open the wrong window before I notice. I don't make a warning in the prompt my only safeguard.

### Make the safe screen the only screen
For a recording or a shared session, use a separate browser profile or a test desktop with mock accounts and sample files. Close unrelated tabs and turn off notifications. A remote machine still needs a clean desktop; distance alone doesn't protect anything.

### Name the target before acting
Give a specific page, window or project and the expected first screen. Ask the agent to stop if the title or account differs. Keep shortcuts that open unrelated apps out of the workflow. For an important action, check the selected item and effect before clicking.

### Check the recording and the result
Try the same path privately before sharing it. Check the recording for sidebars, account names, terminal paths and popups. If anything unexpected opens, stop the demo and use the test setup again. Don't post a clip you've only reviewed as a thumbnail.

> A read-only action can still show private data. Limit what the agent can see, not just what it can change.
