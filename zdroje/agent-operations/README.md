# Everyday operations / Každodenní provoz s agenty

[English source](EN.md) · [Český zdrojový text](CS.md)

| Page | Video and supporting source | What is new |
| --- | --- | --- |
| 112 | [Theo's inbox workflow around 6:40](https://youtu.be/vndWIXZtD1A?t=400) and [T3 Code thread lifecycle](https://t3.codes/docs/thread-sidebar) | Snooze does not stop work. Settle and Archive have distinct effects on visibility, actions and scheduled messages. |
| 113 | [T3 Code retrospective, 8:20–11:59](https://youtu.be/8m89zd891xo?t=500) and [T3 Code subagents](https://t3.codes/docs/subagents) | Tell delegated threads and provider-native children apart; locate the message and approval path before relying on it. |
| 114 | [AGENTS.md and skills, 35:00–36:59](https://youtu.be/e1snsuY4lTI?t=2100), [project actions](https://t3.codes/docs/t3-json) and [built-in browser](https://t3.codes/docs/browser) | An independently startable test environment, cleanup scoped to one process and an unambiguous preview. |
| 115 | [Turn off Claude Code's Memory, 15:30–18:59 and 25:00–30:59](https://youtu.be/Jf54k7tFeEc?t=930) | Treat stale runtime state differently from durable project rules; compare with and without automatic memory. No global memory change is prescribed. |
| 116 | [The hard truth about token spend, 6:40–9:59 and 24:00–29:59](https://youtu.be/FHGfSjDGUIw?t=400) | Compare accepted outcomes, metered cache classes and actual human/tool cost instead of extrapolating one price per token. |
| 117 | [So I was using Fable wrong, 8:00–11:59](https://youtu.be/-XWSJM-Ue-o?t=480) | Test whether the handoff still works when the reader cannot see tool output. |

## Coverage

Coverage is cumulative with the [first map](../research-notes/README.md) and [second map](../design-evidence/README.md). The channel screening reached four months back, and 26 auto-caption files were exported after the later retries. The source maps are a record of excerpts actually used in the guide, not proof that every exported video or long stream was read end-to-end. Several earlier panel-only sources now have a successful export, including the memory, token-spend and Fable workflow videos listed above. Raw transcripts are not published. Timings are seek points for the relevant discussion, not quotations or endorsement of plan pricing, sponsors or benchmark claims.

## Build these pages

Use Python with PyMuPDF 1.26.6. From the repository root in a POSIX shell:

```sh
base=$(mktemp -d)
for lang in EN CS; do
  file=output/pdf/Agentic-Software-Engineering-$lang.pdf
  git show "6f9c2ee8bc8dfc3bd4c0725287237530e33f7d9f:$file" > "$base/$lang.pdf"
  python zdroje/field-notes/append.py "$base/$lang.pdf" "zdroje/agent-operations/$lang.md" "$file"
done
```

Open the new bookmark and check pages 112–117 in both languages. Original pages and their links, numbering, bookmarks and form fields remain in place. This does not rebuild or publish a GitHub Release.
