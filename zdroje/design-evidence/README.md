# From design to evidence / Od návrhu k důkazu

These are original exercises based on selected passages. The same text is available in [English](EN.md) and [Czech](CS.md).

| Page | Video and reviewed passage | Exercise |
| --- | --- | --- |
| 104 | [So I tried Matt's skills, 14:12–17:59](https://youtu.be/0oXOOlqVu5M?t=852) | Order decisions by dependencies; check the repo first and try a text-only procedure before installing anything. |
| 105 | [My AGENTS.md & SKILLS.md breakdown, 25:00–27:59 and 35:00–36:59](https://youtu.be/e1snsuY4lTI?t=1500) | Test a short glossary and a project-specific command in two fresh sessions. |
| 106 | [/swarm is amazing (kinda), 9:30–10:59, 15:00–17:59 and 22:00–24:59](https://youtu.be/XR8DKGE-fMM?t=570); [Getting the most out of Opus, 19:00–21:59 and 24:00–25:59](https://youtu.be/ejjBbaq9RmY?t=1140) | Split independent work and give review a fresh context. Measure integration overhead. |
| 107 | [How Claude Fixes Its Own Code, 5:44–6:59, 15:00–16:59 and 31:00–33:59](https://youtu.be/TFCDWrEBaFM?t=344) | Give review two jobs: catch defects and transfer enough understanding to verify changes later. |
| 108 | [Agents Sucked At UI, 11:03–12:59](https://youtu.be/xq0eB8vxeqk?t=663) | Compare clean before-and-after views and make visual feedback actionable. |
| 109 | [Fable Broke My App, 8:00–10:59 and 16:00–20:59](https://youtu.be/TKlOCjLMNtw?t=480) | Isolate the layer causing the symptom and change one variable before chasing a rewrite. |
| 110 | [How I Code Without Typing, 31:00–36:59](https://youtu.be/NvVbCqDgfCs?t=1860) | Separate spoken intent from exact identifiers; carry enough evidence without copying an entire conversation. |
| 111 | [Stop Searching For the Perfect Model, 6:59–10:59 and 13:00–14:59](https://youtu.be/TWoS5Nmyoc8?t=419); [Getting the most out of Opus, 24:00–25:59](https://youtu.be/ejjBbaq9RmY?t=1440) | Distinguish testing a model from testing its whole setup. Report missing tools and unverified outcomes. |

## Coverage and limits

The official upload list was screened from the latest week into the four-month window. A separate recent stream was checked for caption availability. There were 22 full caption exports for research across this and earlier passes. Downloading captions is not the same as reviewing all of them. The table above and the [preceding source map](../research-notes/README.md) identify passages used for published additions; [the workshop](../workshop/README.md) covers the original December video. Headline-only and model-news items are not treated as workflow evidence.

A visible panel was available for some other videos but not a full export in the review session, including [Stop Pretending You Understand Your Codebase](https://youtu.be/5KvY8CnBB3w), [Turn off Claude Code's Memory](https://youtu.be/Jf54k7tFeEc), [The hard truth about token spend](https://youtu.be/FHGfSjDGUIw), [Anthropic Rebuilt Git](https://youtu.be/hiI0Vk4NgeY), [So I was using Fable wrong](https://youtu.be/-XWSJM-Ue-o), [T3 Code broke me](https://youtu.be/uLGxb4F3SyI) and [the December stream](https://youtu.be/YYw-xiP1His). [The AI harnesses video](https://youtu.be/ebILGCoN4UU) did not yield an export during the review. Those videos and the uncovered intervals are not counted as reviewed in full. Raw captions are not part of this repository.

## Build these pages

Use Python with PyMuPDF 1.26.6. From the repository root in a POSIX shell:

```sh
base=$(mktemp -d)
for lang in EN CS; do
  file=output/pdf/Agentic-Software-Engineering-$lang.pdf
  git show "249ecba710e75e3b994994dada15df23e80bdc40:$file" > "$base/$lang.pdf"
  python zdroje/field-notes/append.py "$base/$lang.pdf" "zdroje/design-evidence/$lang.md" "$file"
done
```

Open the new bookmark and check pages 104–111 in both languages. Original pages and their links, numbering, bookmarks and form fields remain in place. This does not rebuild or publish a GitHub Release.
