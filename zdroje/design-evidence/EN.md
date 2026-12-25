# From design to evidence

## Ask about decisions in the right order

An agent can quickly build the app you didn't actually want. Settle the choices that would be most expensive to reverse first.

### Find out what's already decided
Before asking, read the code, instructions, relevant tests and previous decisions. If the repo has the answer, cite it and skip the question. Ask one question at a time about what you cannot learn from the repo, such as what should happen when two edits conflict.

### Draw a small decision map
Start with who uses the feature, what success looks like and what they must not lose. Give a recommendation and its consequence. Ask dependent questions only once the choice is made. Separate current behavior, an agreed change and a question that is still open.

### Keep the useful decision
End with a short scenario, a small testable task and, if needed, one record of an important decision. Don't make a formal document for every choice. Try a text-only interview procedure once without installing anything or permitting writes. A skill with code or extra access is different.

> Example: What if somebody edits the server copy before I save my draft? My recommendation: keep both versions until the user chooses.

## A small glossary beats a long rulebook

Two people say project. One means the repository; the other means a particular local folder. The agent picks the wrong meaning and tests the wrong environment.

### Name the things people confuse
Define a few terms precisely. A project might be a record in the tool; a checkout is a local copy; an active environment is the actual machine and its services. Show what changes when work moves to another machine. Skip familiar terms that everybody uses the same way.

### Put instructions where they apply
Keep general preferences short. Put commands, test data, vocabulary and invariants in the project. Leave machine-specific details with the machine. Don't rewrite team rules in response to one failed run.

### Give an example of a real mistake
If an agent repeatedly picks the wrong command, give it the working command and the sign of success. Keep facts discoverable in code at their source. Someone else should be able to verify the result even after the tool updates.

> Before adding another paragraph, see whether two fresh sessions both find the checkout, start the right service and return the right address.

## Split by independence, not job titles

Five agents investigate one small regression. All read the same file and wait for the same test to finish.

### Give each change one owner
During implementation, let one task edit one area. Separate exploration of alternatives from making edits. Identify where branches might meet. If one task needs another's output, define an interface first or run the tasks in order.

### Give the reviewer a fresh view
Don't send all the assumptions made during implementation. Give the reviewer the diff, the risk and how to run it. For a broad audit, several models can get the same task. For implementation, give them separate areas. Evidence and task boundaries matter more than invented job titles.

### Measure the cost of parallel work
Compare one good run with several runs at once. Measure time to a decision, duplicate work, integration time and human intervention. Try a direct run for a small fix; for independent tasks, try one small batch and scale once its results are sound.

> Before delegating, ask: Can every worker hand back something verifiable while the others are still running?

## Review passes on understanding too

One review finds a fault. Another explains why the same branch must not change behavior for old clients. You need both.

### Give the agent routine checks
Run tests before opening the PR and have someone else try the critical scenario. In review, look for boundaries, decisions and the cost of failure. Assign risky areas like billing, updates or CI rules to a person responsible for what happens after release.

### Teach a new teammate one thing
Describe a before-and-after scenario, why the fix belongs here, what stays the same and how to reverse it. Link evidence, not an impression about diff size. A reviewer should be able to explain the hardest choice to someone else in their own words.

### Separate evidence from approval
A model can point out a boundary the team missed, but it doesn't own the consequences. If a conclusion depends on a platform you couldn't access, mark it unverified and name the check that's needed. Another review is not a substitute for a missing test.

> A good review leaves a working change and at least two people who can verify it if it breaks next month.

## A design score is not enough

Before and after look similar. The score improved, but the user still cannot see the button on a small phone.

### Compare the same state
Open both revisions with the same data, window size, language and settings. Capture the full screen and a crop where the change matters. Put annotations beside a clean screenshot. Keep the original visible when comparing alternatives.

### Show awkward states too
Try a long title, an empty page, waiting, errors and keyboard navigation. At the point where a user must act, complete the flow and check where focus returns. A phone-sized viewport and a test on a real device are different kinds of evidence.

### Ask for feedback that leads to an edit
Ask each reviewer for one precise location and why it slows the user down. If another reviewer disagrees, repeat the same scenario. A subjective rating can help compare candidates, but it cannot replace a task the user needs to finish.

> Before opening a PR, show one change in two comparable screenshots and one short check in the running client.

## Measure where performance hurts

The agent made parsing faster. The fan still runs hard even when the page is idle and sending nothing.

### Find the layer that has the problem
Repeat the same behavior in the running client. Separate network, CPU, rendering and idle resource use. Record the number of open panels, resolution, refresh rate and app state. Report measurements from another device separately. Don't identify the cause by which code looks complicated.

### Turn off one thing before rewriting
In a local copy, temporarily disable an animation, filter or recurring request. Repeat the measurement under the same conditions, then restore the behavior. Look for a fix only once the symptom changes with the suspected cause.

### Don't substitute a metric for the user result
Lower CPU usage does not prove a faster interface. Alongside the profile, measure action latency and check that visible feedback still works. If only one scenario improved, report that rather than saying the whole app is faster for everyone.

> Measure an idle page and a page with several active threads. Then repeat that pair without one continuous animation.

## Hand off a link and one constraint

You are moving work between tools. You don't need to move the whole chat, but you do need to preserve what could be verified.

### Share the minimum that works
Give the repo, branch, revision, intended result and a link to the last evidence. Note what was decided, what not to repeat, and where to start verification. An issue link only helps somebody who can open it.

### Dictate intent, not risky parameters
Say the symptom and expected result. Have the agent look up the exact branch, path and issue number before acting. With several topics, ask it to separate the tasks and identify the first one. Review the transcript before a sensitive write.

### Save human time and tool time
If the agent can look up the right PR with one query, don't retype the search results. If it's about to spend an hour rediscovering what you know, pass the exact link and a short note. Measure time to the same verified outcome, not the length of the prompt.

> Example brief: Find the export PRs from the last three days. Return three links, their current state and why each deserves attention. Make no changes.

## Same model, different run

The agent passed a test in one tool and failed in another. Before changing models, check what else changed around it.

### Separate two comparisons
To compare models, hold the environment, tests, tools and limits fixed. To compare environments, keep the same model if possible and test instruction loading, tool access and session continuity. If both have to change, say you are comparing complete setups.

### Test what actually costs you time
Measure when an agent first runs a real check, how it reports an unavailable tool, and what happens after interruption. Record the environment, revision, model, effort and startup path. If the tool switched models or cannot confirm the model, mark that run separately.

### Pick a default setup
For ordinary work, keep a setup that verifies outcomes reliably. Try alternatives when you repeatedly hit a specific limitation. Don't choose based on a single demo. Score the result and the work left for you after the agent stops.

> Exercise: Ask two setups to spot a missing output, then distinguish a failing test from a tool they cannot run.
