# How I work with AI agents

**Current guide (125 pages): [English PDF](output/pdf/Agentic-Software-Engineering-EN.pdf) · [České PDF](output/pdf/Agentic-Software-Engineering-CS.pdf)**

Matěj Teplý · Updated 25 December 2026

I use T3 Code to work on an issue while reviewing several pull requests. This guide walks through what I delegate, how I verify the result and when I step in. The [tagged release](https://github.com/Majkey25/agentic-software-engineering/releases) is revision 5, published 19 December 2026 (81 pages).

| Start with a question | Pages | Try it |
| --- | --- | --- |
| What does an agent need before it starts? | 3–8 | Pick one task and reproduce the problem on the original build. |
| How do I handle conflicting reviews? | 9–15 | Give each reviewer the same evidence. Turn a disagreement into a test. |
| When does a swarm help? | 16–22 | [Reproduce a bug that appears only after two changes land together.](output/demo/thumbnail_order.py) |
| What evidence belongs in a pull request? | 35–51 | Compare [the review template](output/rules/EN/cr.md) with a change you've shipped. |
| How do I keep the same mistake out of the next PR? | 65–73 | Turn one review comment into a project rule and a regression test. |

## Field notes · 25 December 2026

The first supplement adds pages 82–87: [English PDF](output/pdf/Agentic-Software-Engineering-EN.pdf) · [České PDF](output/pdf/Agentic-Software-Engineering-CS.pdf). The release links above still point to the published edition. Pages 1–81 keep their original numbering; open the **Field notes** / **Poznámky z praxe** PDF bookmark for the supplement.

| Start with a question | Page | Try it |
| --- | --- | --- |
| Can someone else verify this PR? | 82 | Reproduce the defect on the base, then check the candidate and the merge panel separately. |
| Are both agents testing their own app? | 83 | Rename a document on one server and check the other. |
| Which thread actually needs me? | 84 | Resume from the last observed result and one open decision. |
| Why is the build slow? | 85 | Separate queue time from execution before changing the runner. |
| Could a cheaper setting catch this mistake? | 86 | Replay a broken export and a working control at two effort levels. |
| Is the old issue really fixed? | 87 | Find the fixing commit or reproduce the original symptom. |

Inspired by [Theo’s video](https://youtu.be/vndWIXZtD1A). Read or edit the new pages as text: [English](zdroje/field-notes/EN.md) · [Česky](zdroje/field-notes/CS.md).

## Workshop · 25 December 2026

The workshop runs through page 95. Open the **Workshop** / **Dílna pro práci s agenty** bookmark for the new pages; pages 1–87 are unchanged.

| Start with a question | Pages | Try it |
| --- | --- | --- |
| Where did my agents lose time? | 88 | Review 30 days of approved history and separate waiting from work. |
| Can I replay an agent's mistake and use less reasoning? | 89–90 | [Score the same export cases with two settings.](zdroje/workshop/README.md#replay-a-missed-export-bug) |
| How can a longer task run without consuming the whole machine? | 91–92 | Put a cap on each experiment, then move one verified run to an approved host. |
| Does this revision need a second check or a person? | 93–94 | Compare a fresh review with GitHub's actual merge gates. |
| What can I remove or rewrite without guessing? | 95 | Break a behavior locally and check what still catches it. |

[Workshop source in English](zdroje/workshop/EN.md) · [Český zdrojový text](zdroje/workshop/CS.md) · [Rebuild the PDFs](zdroje/workshop/README.md#build-the-workshop) · [Video: from history to evals](https://youtu.be/vndWIXZtD1A?t=2060).

## From the brief to the result

Open **From the brief to the result** / **Od zadání k výsledku** in the PDF bookmarks for pages 96–103. These pages are based on selected passages from Theo's videos, not a complete channel survey.

| Start with a question | Pages | Try it |
| --- | --- | --- |
| Is the old thread still worth continuing? | 96 | Check the current symptom on main and the live PR before editing. |
| How do I see progress without interrupting the coordinator? | 97–98 | Separate the status handoff from the coordinator and replay a throttled GitHub fetch. |
| Is the review improving this PR or expanding it? | 99–100 | Classify findings and test whether a skill actually loads. |
| What did the agent really test? | 101–102 | Check inputs, artifacts, and the head commit before accepting a result. |
| When does a useful prompt become a tool? | 103 | Try the task once, then automate the part you can verify. |

[English source](zdroje/research-notes/EN.md) · [Český zdrojový text](zdroje/research-notes/CS.md) · [Timestamped sources and rebuild commands](zdroje/research-notes/README.md).

## From design to evidence

Open **From design to evidence** / **Od návrhu k důkazu** in the PDF bookmarks for pages 104–111. Use a design interview before opening new work, then turn the decision into evidence a reviewer can check.

| Start with a question | Pages | Try it |
| --- | --- | --- |
| What must I decide before assigning the work? | 104–105 | Ask one costly question and write down the terms that caused confusion. |
| Where does parallel work help and what should a review teach? | 106–107 | Give the change one owner and a reviewer a fresh, runnable scenario. |
| What evidence shows that the UI actually improved? | 108–109 | Compare matching views and profile the layer where the symptom occurs. |
| What should move across tools? | 110–111 | Pass a small handoff, then separate a model comparison from an environment comparison. |

[English source](zdroje/design-evidence/EN.md) · [Český zdrojový text](zdroje/design-evidence/CS.md) · [Source map and coverage](zdroje/design-evidence/README.md).

## Everyday operations

Open **Everyday operations** / **Každodenní provoz s agenty** in the PDF bookmarks for pages 112–117. Check the effect of a thread action before using it, and track what happened to the work rather than what disappeared from the sidebar.

| Start with a question | Pages | Try it |
| --- | --- | --- |
| Did the work stop, or did the thread just disappear? | 112–113 | Try a read-only delegation and find where answers and approvals go. |
| Can a teammate reproduce my local setup? | 114 | Start two isolated instances, stop one and check the other. |
| Will the agent use current state or an old note? | 115 | Give a fresh thread a case where remembered status and live evidence disagree. |
| What did the accepted change cost, and can another person verify it? | 116–117 | Count the entire attempt and hand it back with the logs collapsed. |

[English source](zdroje/agent-operations/EN.md) · [Český zdrojový text](zdroje/agent-operations/CS.md) · [Source and coverage notes](zdroje/agent-operations/README.md).

## Workshop drills

Pages 118–121 tie the guide together with short exercises. Use the [quick route and source map](zdroje/replay-lab/README.md) to start with a single task. The [offline replay](zdroje/replay-lab/replay.py) demonstrates why a passing result from an earlier commit cannot satisfy the current one.

## Recovery and control

Pages 122–125 cover a second agent's role when work stalls, runtime checks, batch previews and safe screen sharing. Open **Recovery and control** / **Oprava postupu a kontrola** in the PDF bookmarks.

[English source](zdroje/recovery/EN.md) · [Český zdrojový text](zdroje/recovery/CS.md) · [Video passages and rebuild commands](zdroje/recovery/README.md).

## Run the examples

[Download the repository ZIP](https://github.com/Majkey25/agentic-software-engineering/archive/refs/heads/main.zip), extract it and run these commands from the folder containing this README. Both examples use only the Python 3 standard library.

```sh
python output/demo/thumbnail_order.py
python output/demo/check_balance.py
```

**Page 21.** The simulation sorts two files while a thumbnail is loading. The fourth case prints `BUG REPRODUCED` because the thumbnail lands on the wrong file. The fifth uses the file ID and prints `OK`.

**Page 36.** The second script checks [13 recorded inputs](output/demo/values.csv). Both versions reach zero on input 7. On input 8 the original stays at zero and the patch reaches −0.04 dB.

<details>
<summary>Page 47 · Test a browser download against two revisions of ByteNoise</summary>

The [browser test](zdroje/test-download.cjs) requires Node.js, Playwright and Chromium. Run the commands from a fresh copy of the guide. They create two [ByteNoise](https://github.com/Majkey25/ByteNoise) folders next to it. Make sure the names `before` and `after` are free first.

```sh
git clone https://github.com/Majkey25/ByteNoise.git ../before
git -C ../before checkout --detach bc1230e9cc3180f88009b1b11c015fc5b915983b
git -C ../before worktree add --detach ../after e824ae2c4d17e57024855c48ad1810f7e9f75e51
npm install --no-save --package-lock=false playwright
npx playwright install chromium
node zdroje/test-download.cjs ../before/docs ../after/docs
```

At both viewport widths (390 and 1440 px), the original download loses the byte `0D`. The fix preserves all four bytes and prevents a stale download after editing the input.

</details>

## Adapt the project templates

Pick one language and adapt the four files to your project. Keep the existing rules, name the people who make decisions and include commands you have tested.

| File | Purpose | English | Česky |
| --- | --- | --- | --- |
| `AGENTS.md` | How to start, verify work and hand it back | [EN](output/rules/EN/AGENTS.md) | [CS](output/rules/CS/AGENTS.md) |
| `humans.md` | Who makes decisions about data, budgets and releases | [EN](output/rules/EN/humans.md) | [CS](output/rules/CS/humans.md) |
| `style.md` | Coding conventions and regression tests | [EN](output/rules/EN/style.md) | [CS](output/rules/CS/style.md) |
| `cr.md` | Review findings, screenshots and AI disclosure | [EN](output/rules/EN/cr.md) | [CS](output/rules/CS/cr.md) |

The [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7540000217476096000/) includes the English PDF of Revision 5. Pages 74–81 list sources and credit [Theo](https://www.youtube.com/watch?v=XR8DKGE-fMM) and [Lauren Tan](https://ai.engineer/talks/O_zcc6Xl12g-all-code-is-slop-except-mine).
