# Workshop drills / Dílenské zkoušky

[English source](EN.md) · [Český zdrojový text](CS.md)

| Need | Start here |
| --- | --- |
| First useful brief and known baseline | pp. 3–8, 118, 121 |
| Review and a PR with reproducible evidence | pp. 35–51, 82, 94, 99, 102, 107, 119 |
| Thread organization and parallel work | pp. 16–22, 32, 83–84, 91–92, 96–98, 106, 112–114 |
| Learn from the last 30 days and test cheaper settings | pp. 86, 88–90, 111, 115–117, 120 |
| Design, UI and performance | pp. 85, 104–105, 108–109 |
| Unblock an agent, compare runtimes, preview broad actions | pp. 122–125 |
| Stop overgrown experiments and clear stale work safely | pp. 87, 91, 95–96, 99 |

### Run an offline GitHub-state replay

From the repository root:

```sh
python zdroje/replay-lab/replay.py
python -m unittest discover -s zdroje/replay-lab -p replay.py
```

The example accepts a passing check for **A**, waits when **B** becomes current, ignores a late result for **A**, respects a fake rate-limit deadline and records a failure on **B**. All events are invented. The code doesn't implement a production watcher or grant merge eligibility based on one check. For real rules, see the [merge-gate commands](../workshop/README.md#read-the-live-merge-gates) and [GitHub REST best practices](https://docs.github.com/en/rest/using-the-rest-api/best-practices-for-using-the-rest-api).

For a comparison log, use one row per trial:

| Case and expected outcome | Head and instruction revisions | Runtime, model, effort, cache | Elapsed, human, wait | Observed outcome and evidence |
| --- | --- | --- | --- | --- |
| Truncated export should be flagged | Test build + rule-set revision | Pin setup; recording only | Record if measurable | File delta and whether flag was correct |

### Sources and scope

These exercises combine material already sourced in the [workshop](../workshop/README.md), [brief-to-result notes](../research-notes/README.md), [design-to-evidence notes](../design-evidence/README.md) and [operations notes](../agent-operations/README.md). Video cues: [use an environment that can run the app](https://youtu.be/DkNUoPbqdQ4?t=300) (5:00–7:59), [read budgets](https://youtu.be/8m89zd891xo?t=2260) (37:40–40:59), [replay and compare effort](https://youtu.be/vndWIXZtD1A?t=2060) (34:20–37:00) and [give reviewers runnable evidence](https://youtu.be/TFCDWrEBaFM?t=920) (15:20–16:59). The replay and template are original examples.

### Build these pages

Use Python with PyMuPDF 1.26.6. From the repository root in a POSIX shell:

```sh
base=$(mktemp -d)
for lang in EN CS; do
  file=output/pdf/Agentic-Software-Engineering-$lang.pdf
  git show "210e0c323ff05716284ba6e98684698e4f2b0b32:$file" > "$base/$lang.pdf"
  python zdroje/field-notes/append.py "$base/$lang.pdf" "zdroje/replay-lab/$lang.md" "$file"
done
```

Verify the new bookmark and pages 118–121 in both languages. Original pages and links stay unchanged. No release is published by this command.
