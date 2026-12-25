# From the brief to the result / Od zadání k výsledku

The exercises are original. The timestamps below point to the passages that prompted them; they are not claims about production results or particular models' universal behavior.

| Page | Source reviewed | What the exercise adds to the guide |
| --- | --- | --- |
| 96 | [Catch-up skill, 8:24–15:35](https://youtu.be/oOSVfJ3PUIs?t=504) | Read-only continue/superseded/missing evidence decision on the current main and live PR. Relates to pp. 84 and 93. |
| 97 | [Everything I Hate About T3 Code, 9:00–12:00](https://youtu.be/8m89zd891xo?t=540); [Opus is back on top?, 21:00–23:24](https://youtu.be/ezKv7ToxU60?t=1260) | Separate the human dashboard from orchestration; do not treat idle children as an integrated result. |
| 98 | [T3 Code retrospective, 37:00–41:30](https://youtu.be/8m89zd891xo?t=2220); [GitHub REST best practices](https://docs.github.com/en/rest/using-the-rest-api/best-practices-for-using-the-rest-api) | Queue reads, test a throttle and invalidate checks when head SHA changes. No assumptions about numeric rate limits. |
| 99 | [Review feedback spirals, 2:55–8:00](https://youtu.be/z2m8RI1upl4?t=175) | Classify confirmed defects versus hypotheses; require scope review and measure false alarms, not just findings. |
| 100 | [Three skills, 3:40–6:00 and 24:30–27:00](https://youtu.be/5Bmp9cz1JN8?t=220); [It finally happened, 9:30–11:00](https://youtu.be/4I3xRJ5xwtA?t=570) | Separate project rules, skills, tests and one-off tasks; verify invocation and non-invocation across environments. |
| 101 | [Opus review, 19:42–24:59](https://youtu.be/ezKv7ToxU60?t=1182) | Preflight access to source and the actual runtime; verify both successful and blocked handoffs after trimming instructions. |
| 102 | [Using agents, 29:45–31:59](https://youtu.be/q1D90-uGvBg?t=1785); [Three skills, 17:00–27:45](https://youtu.be/5Bmp9cz1JN8?t=1020) | Bound the watcher, key status to a revision, and credit an original contribution when it is superseded. |
| 103 | [Prompts and diagnostics, 13:00–17:00 and 21:00–22:59](https://youtu.be/m-B3jIMMmUE?t=780) | Try a one-off prompt before building a tool; separate minimal diagnostic collection from the agent's interpretation. |

## Build these pages

Use Python with PyMuPDF 1.26.6. From the repository root in a POSIX shell:

```sh
base=$(mktemp -d)
for lang in EN CS; do
  file=output/pdf/Agentic-Software-Engineering-$lang.pdf
  git show "a29e18a1640db987766cda394dec168b9c8b7283:$file" > "$base/$lang.pdf"
  python zdroje/field-notes/append.py "$base/$lang.pdf" "zdroje/research-notes/$lang.md" "$file"
done
```

Open the new bookmark and check the page 96–103 navigation and video links. The original 95 pages keep their existing numbering, links, bookmarks and form fields. This does not rebuild or publish a GitHub Release.
