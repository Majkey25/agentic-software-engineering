# Reviewing a change

Compare the current PR revision with the target branch. Read the brief, the entire diff and the discussion. For independent reviews, give everyone the same build and steps without previous verdicts. Label self-review.

For each finding give the location, trigger, impact and smallest fix. Distinguish defects from questions. Before sending, check whether the issue still occurs and whether someone has already raised it.

## Frontend demo

Include the following evidence in every frontend PR.

- **Before and after.** Run the same flow on both builds. Match role, language, data, theme and zoom. For web changes try 390 and 1,440 px. Mark every visible change on both screenshots with a thin red outline without obscuring content. Use safe fixtures, compress the images and add captions and alt text. Embed both views in the PR body outside collapsed sections.
- **Demo.** Give the steps and expected result. Include a GIF or video for motion. Open the rendered PR after the last change, check both images inline and replay the demo. Explain any missing captures and outstanding checks.
- **Environment.** Identify the app build, OS and device. Distinguish a browser, an emulator and a physical phone. Reproduce device-specific bugs on the affected model.
- **Verification.** Check the effect beyond the image. For example, after saving, reload the page and compare the content with the server response. Say what remains untested.

Example for one viewport. Replace the descriptions and both attachment URLs.

```markdown
| Before | After |
| --- | --- |
| ![Keyboard covers the button](BEFORE_URL) | ![Retry appears above the keyboard](AFTER_URL) |

390 px, offline form. The user can retry with the keyboard open.
```

## After review

Run the original test again on the latest revision. Leave resolution to the person who raised the finding. Check similar code paths.

Update the existing entry with the revision, cause, change, test and limits. Add the agreed rule to [style.md](style.md). Enforce it in a test where possible. Retire obsolete instructions.

**File review example.** Two lines look identical on screen, yet the export lost a byte. Compare the downloaded bytes before decoding. Verify that a manual edit also prevents a stale download from the previous conversion.

## GitHub

Use only statements you can substantiate. Replace every bracketed field. Put the note at the top level and check the rendered preview.

**PR description**

> [!NOTE]
> [Requester] requested this change. [Model or agent] implemented [scope] and ran [checks]. [Reviewer] independently reviewed [revision]. [Outstanding check] remains open.

**Comment posted by an authorized agent**

> [!NOTE]
> I’m an AI agent replying on behalf of the PR author as part of a multi-agent workflow. I checked [revision] using [method]. [Observed result]. [Remaining gap].

**Human sending a reviewed draft**

> [!NOTE]
> An AI agent drafted this reply. I reviewed it and verified [specific result] myself.

A single agent should omit the reference to multiple agents. Drop the reviewer sentence if nobody reviewed the change. Never include private instructions, review scores, private links or credentials.
