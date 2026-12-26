# How I work with AI agents

**[České PDF](output/pdf/Agentic-Software-Engineering-CS.pdf) · [English PDF](output/pdf/Agentic-Software-Engineering-EN.pdf) · 312 pages**

Matěj Teplý · Revision 6 · 26 December 2026

**Česky** · Na straně 2 klikni na **Příklady**. Rozcestník na straně 163 vede ke 149 novým situacím. Vyber problém, zkus postup a uprav si zadání pod ním. Odkaz v zápatí otevře konkrétní místo ve videu. [Číst přímo na GitHubu](zdroje/cases/CS.md) · [Najít příklad podle videa](zdroje/decisions/coverage.md)

I use T3 Code to work on an issue while reviewing several pull requests. This guide shows what I delegate, how I verify the result and when I step in. On page 2 choose **Cases** to jump to the ten topics on page 163. [Read the cases here](zdroje/cases/EN.md) or [browse all 149 by page and source](zdroje/cases/README.md#how-to-read-the-sources).

## Start with one decision

| Pages | Topic | Try one case · Česky / English |
| --- | --- | --- |
| 164–174 | From a request to a test | [Proč se úkol povedl napoprvé?](zdroje/cases/CS.md#proč-se-úkol-povedl-napoprvé) · [Why did the first brief work?](zdroje/cases/EN.md#why-did-the-first-brief-work) |
| 175–191 | When several agents work together | [Kde se ztratilo zadání?](zdroje/cases/CS.md#kde-se-ztratilo-zadání) · [Where did the assignment go?](zdroje/cases/EN.md#where-did-the-assignment-go) |
| 192–210 | Which changes can we merge? | [Která chyba přibyla po opravě?](zdroje/cases/CS.md#která-chyba-přibyla-po-opravě) · [Which bug did the fix introduce?](zdroje/cases/EN.md#which-bug-did-the-fix-introduce) |
| 211–222 | How to keep a fix in place | [Jak zavést pravidlo do starého kódu?](zdroje/cases/CS.md#jak-zavést-pravidlo-do-starého-kódu) · [How do I phase in a new lint rule?](zdroje/cases/EN.md#how-do-i-phase-in-a-new-lint-rule) |
| 223–241 | Can we trust the comparison? | [Co v sadě zkoušek chybí?](zdroje/cases/CS.md#co-v-sadě-zkoušek-chybí) · [What tests are missing?](zdroje/cases/EN.md#what-tests-are-missing) |
| 242–255 | Tools, skills and access | [Když diktování změní pokyn](zdroje/cases/CS.md#když-diktování-změní-pokyn) · [When dictation changes the task](zdroje/cases/EN.md#when-dictation-changes-the-task) |
| 256–272 | Find the cause of a slowdown | [Ušetří menší cache i čas?](zdroje/cases/CS.md#ušetří-menší-cache-i-čas) · [Will a smaller cache save time?](zdroje/cases/EN.md#will-a-smaller-cache-save-time) |
| 273–284 | Costs, limits and capacity | [Kolik stálo deset milionů tokenů?](zdroje/cases/CS.md#kolik-stálo-deset-milionů-tokenů) · [What did ten million tokens cost?](zdroje/cases/EN.md#what-did-ten-million-tokens-cost) |
| 285–296 | What the user can see and do | [Co mezi dvěma snímky chybí?](zdroje/cases/CS.md#co-mezi-dvěma-snímky-chybí) · [What happened between the screenshots?](zdroje/cases/EN.md#what-happened-between-the-screenshots) |
| 297–312 | After an interruption or a release | [Která dávka PR chybí?](zdroje/cases/CS.md#která-dávka-pr-chybí) · [Which batch of PRs is missing?](zdroje/cases/EN.md#which-batch-of-prs-is-missing) |

**Jak dostat PR ke sloučení.** Ověř původní chybu na straně 82 a podmínky repozitáře na straně 94. Na straně 194 vyber z velkého pokusu jednu změnu. Na stranách 196–204 zkontroluj nové revize, námitky a čekající komentáře. Na straně 150 domluv předání. Po sloučení ověř skutečně vydanou verzi na stranách 309–310.

**Follow one PR.** Reproduce the original failure on page 82. Read the [live merge requirements](zdroje/workshop/README.md#read-the-live-merge-gates) on page 94. Isolate a change on page 194, work through review on pages 196–204 and agree who merges on page 150. Verify delivery on pages 309–310.

**Try it offline.** Run `python zdroje/cases/pr_batches.py`. A rate limit interrupts a PR review and one branch moves. Predict which results still apply, then [check your answer](zdroje/cases/README.md#recover-a-partial-list-of-prs).

**Lauren Tan (@poteto).** Start with pages 52–64. Then try linking user reports to work in progress (188), sampling merged PRs (210), introducing a rule into existing code (215), migrating repeated calls (218), checking allocations (269) and pairing a state diagram with a recording (287). The [source map](zdroje/cases/README.md#how-to-read-the-sources) separates the talk and interviews from commentary.

[Video inventory and limitations](zdroje/decisions/coverage.md) · [Build both editions](zdroje/decisions/README.md#rebuild) · [81-page edition](https://github.com/Majkey25/agentic-software-engineering/releases/tag/v5) · [162-page edition](https://github.com/Majkey25/agentic-software-engineering/releases/tag/v5.1)

## Exercises on pages 127–162

On page 2, **More chapters** opens the index on page 126. Each new exercise ends with a prompt to adapt and a link to a related page. [Read the exercises on GitHub](zdroje/decisions/EN.md) or go straight to a case.

| What are you trying to do? | Pages | English / Česky |
| --- | --- | --- |
| Turn a user's example into an acceptance test | 127–132 | [Two identical amounts](zdroje/decisions/EN.md#what-would-a-regular-user-catch) · [Stejné částky](zdroje/decisions/CS.md#co-pozná-člověk-z-oboru) |
| Catch a repeated mistake in the code itself | 133–138 | [Fool a test](zdroje/decisions/EN.md#what-can-pass-and-still-be-wrong) · [Oklam test](zdroje/decisions/CS.md#co-projde-i-když-je-to-špatně) |
| Trace a missing tool, a failed preview or a repeated write | 139–144 | [Resume a job](zdroje/decisions/EN.md#what-happens-after-a-restart) · [Obnov úlohu](zdroje/decisions/CS.md#co-se-stane-po-restartu) |
| Prepare a large change for merge | 145–150 | [Split the PR](zdroje/decisions/EN.md#split-a-large-pr-by-behavior) · [Rozděl PR](zdroje/decisions/CS.md#rozděl-velký-pr-podle-chování) |
| Resume a long task or rehearse a rollback | 151–156 | [Hand off a thread](zdroje/decisions/EN.md#what-must-survive-a-shorter-thread) · [Předej vlákno](zdroje/decisions/CS.md#co-musí-přežít-zkrácení-vlákna) |
| Check the tool choice and the version that shipped | 157–162 | [Preview or save](zdroje/decisions/EN.md#two-similar-tools) · [Náhled nebo zápis](zdroje/decisions/CS.md#dva-podobné-nástroje) |

**Try one exercise now.** Run `python zdroje/decisions/read_state.py` from the repository root. Two broken implementations pass the first check. Page 138 shows how to catch both. [Sources and rebuild instructions](zdroje/decisions/README.md) · [Video coverage](zdroje/decisions/coverage.md).


## Original guide and earlier exercises

| Start with a question | Pages | Try it |
| --- | --- | --- |
| What does an agent need before it starts? | 3–8 | Pick one task and reproduce the problem on the original build. |
| How do I handle conflicting reviews? | 9–15 | Give each reviewer the same evidence. Turn a disagreement into a test. |
| When does a swarm help? | 16–22 | [Reproduce a bug that appears only after two changes land together.](output/demo/thumbnail_order.py) |
| What evidence belongs in a pull request? | 35–51 | Compare [the review template](output/rules/EN/cr.md) with a change you've shipped. |
| How do I keep the same mistake out of the next PR? | 65–73 | Turn one review comment into a project rule and a regression test. |

## Field notes · 25 December 2026

Open the **Field notes** / **Poznámky z praxe** PDF bookmark for pages 82–87. Pages 1–81 keep their original numbering.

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
