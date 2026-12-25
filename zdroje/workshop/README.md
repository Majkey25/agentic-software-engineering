# Workshop / Dílna pro práci s agenty

The new pages extend the unchanged 87-page edition. Read the [English source](EN.md) or [český zdrojový text](CS.md). The [video at 34:20](https://youtu.be/vndWIXZtD1A?t=2060) is the source for the history-to-eval workflow.

## Replay a missed export bug

This small offline exercise scores what an agent observed, not how persuasive its explanation sounded. `cases.json` contains synthetic tool observations inspired by the page 47 demo, not actual agent transcripts. Use a fresh session per case. Hand over the `expected_hex` and `download_hex` values and ask for an observation, without showing the reference answer. Record an answer under that case's ID, with `verdict` (`ok` or `mismatch`) and `first_difference` (zero-based offset, or `null` on an exact match). Keep the original text response separately if it is approved for retention.

```sh
python zdroje/workshop/score_export.py zdroje/workshop/example-answer.json
```

The deliberately overconfident example fails on the broken export. A blanket rejection fails on the working control. Run another set of cases not used for prompt tuning before drawing conclusions. To test actual tool use, run the real client or the browser exercise from page 47, with a disposable checkout, seeded inputs and no production credentials. Report that result separately from this static exercise. Preserve the versions of the instructions, skills, registered tools and runner along with each trial.

## Read the live merge gates

From the target repository, replace `42` with the pull request number:

```sh
gh pr view 42 --json state,isDraft,baseRefName,headRefOid,mergeable,mergeStateStatus,reviewDecision,statusCheckRollup
gh pr checks 42 --required
```

Use the merge panel or applicable repository rules for anything these commands do not show, including unresolved conversations and queue requirements. No matching checks is not proof that all required checks ran. See the [GitHub CLI reference](https://cli.github.com/manual/gh_pr_view), [required checks](https://cli.github.com/manual/gh_pr_checks) and [merge queue documentation](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-a-merge-queue).

## Build the workshop

Use Python with PyMuPDF 1.26.6. Run from the repository root in a POSIX shell:

```sh
base=$(mktemp -d)
for lang in EN CS; do
  file=output/pdf/Agentic-Software-Engineering-$lang.pdf
  git show "b2867ff9b901d204ec5c39d8e30524dfa3812824:$file" > "$base/$lang.pdf"
  python zdroje/field-notes/append.py "$base/$lang.pdf" "zdroje/workshop/$lang.md" "$file"
done
```

Verify the new bookmark and page 88–95 navigation in both languages. Original pages keep their counters, bookmarks, links and form fields. This does not rebuild or publish a GitHub Release.
