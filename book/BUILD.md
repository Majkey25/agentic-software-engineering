# Build revision 7.6

The two sets of fourteen Markdown chapters are the source. Editing any lesson, including the first one, requires no earlier PDF. The layout uses FiraGO and Fira Mono from PyMuPDF Fonts. Use a disposable Python 3.12 environment from the repository root.

```sh
python -m pip install PyMuPDF==1.26.6 pymupdf-fonts==1.0.5
python book/build.py
```

The script replaces both files in [output/pdf](../output/pdf). It checks the lesson numbers, cross-references, matching source links, page counters, bookmarks and five checkboxes. Run the [examples](lab.md) and inspect the rendered pages too. Try checking a box in a PDF reader, saving, then reopening. Some browser previews ignore forms.

Each chapter has one heading. Each second-level heading starts a page. Use a single paragraph in ordinary fenced prompts. For a two-page prompt, use one final text fence with blank lines separating paragraphs. The PDF splits it at the paragraph break nearest the midpoint. Check both halves in each language. GitHub keeps one copy button. Keep one paragraph per source line, third-level subheadings, a final prompt (a quote or a fenced `text` block), the related lesson and the source links. Only the five days use task list headings. The task finder reads the numbered links from each language’s `tasks.md`. Keep English and Czech section numbers aligned. When you rename a heading, fix incoming Markdown links. Refresh both indexes, the task finders, the [migration map](migration.md), the [video inventory](../zdroje/decisions/coverage.md) and the root README whenever pagination changes. In a paired lesson, put the first prompt after its example and the second at the end.

## Website

The [online book](https://majkey25.github.io/agentic-software-engineering/) is an Astro site in [site](../site). It reads the chapters and both PDFs from this repository, so build the PDFs first. The script turns every PDF page into a vector image with a text layer. Use Node.js 24 and the Python environment above.

```sh
cd site
npm ci
npm run pages
npm run verify
npm run preview
```

GitHub Actions runs the same steps for each pull request and publishes the site after a merge to main.

## Edition history

The previous [building instructions](https://github.com/Majkey25/agentic-software-engineering/tree/578c6913eff9e028f2e4eb4a36facf647b89c81a/zdroje) and the [125-page base](https://github.com/Majkey25/agentic-software-engineering/tree/6bc9b28734d6101ad1bcaf17cec77ed6f132898a) remain in Git history. Revision 7 replaces all earlier supplements. It has no dependency on the old build scripts or screenshots.

[v5 · 81 pages](https://github.com/Majkey25/agentic-software-engineering/releases/tag/v5) · [v5.1 · 162 pages](https://github.com/Majkey25/agentic-software-engineering/releases/tag/v5.1) · [v6 · 312 pages](https://github.com/Majkey25/agentic-software-engineering/releases/tag/v6) · [v7 · 160 pages](https://github.com/Majkey25/agentic-software-engineering/releases/tag/v7) · [v7.1 · 166 pages](https://github.com/Majkey25/agentic-software-engineering/releases/tag/v7.1) · [v7.2 · 166 pages](https://github.com/Majkey25/agentic-software-engineering/releases/tag/v7.2) · [v7.3 · 174 pages](https://github.com/Majkey25/agentic-software-engineering/releases/tag/v7.3) · [v7.4 · 176 pages](https://github.com/Majkey25/agentic-software-engineering/releases/tag/v7.4) · [v7.5 · 179 pages](https://github.com/Majkey25/agentic-software-engineering/releases/tag/v7.5)
