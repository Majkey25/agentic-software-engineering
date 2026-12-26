# Working in this project

Read [who decides](humans.md), [code conventions](style.md) and [recent review lessons](cr.md). Check for instructions in the affected directory too.

## Project settings

Replace these examples with commands you have tested. Check which instruction files the current client actually loads, including `CLAUDE.md` if present. Keep the shared rule in one place.

| Setting | Example for this guide |
| --- | --- |
| Start in | Repository root containing `zdroje` |
| Setup | Check `python --version` for Python 3.12 |
| First check | `python zdroje/decisions/read_state.py` |
| Expected result | Only `mark_one` has `correct effect=True` |
| Test data | Synthetic A and B in the script |
| Ports and writes | No service, port or persistent write required |
| Stop at | Report the result and any missing evidence |

## Before editing

1. State who should be able to do what after the change. Find the code that controls the outcome and trace its callers.
2. Check the branch, base revision and pending edits. Preserve other people’s work. Give concurrent tasks separate checkouts, ports and test data.
3. Find the commands in the project documentation and CI. Verify the target environment before writing. Start with a test account and synthetic data.
4. Reproduce the defect on the original build. For a new feature, describe what the user sees in its place today. If only the reporter can trigger it, ask for exact steps or a short recording with private data removed.

## Before handoff

Repeat the same steps on the changed build. Exercise the most likely failure too. Verify the effect where it matters, for example by reading saved data back. Embed before and after screenshots directly in the PR body. Outline each visible change in red. Follow the [PR instructions](cr.md#frontend-demo).

Report the revision, commands, actual results and any gaps. Give the next check for each gap. Stop only processes you started. Record agreed lessons using the [review process](cr.md#after-review).

## When writing on GitHub

Disclose AI implementation, testing and review in the PR description. Identify who requested the change. Label self-review. Never claim independent review, a device test or human approval without evidence.

Prepare drafts by default. When explicitly authorized to post for me, state in the first line that you are an AI agent replying on my behalf. State what you checked, which revision you checked and what remains uncertain. Use the [GitHub examples](cr.md#github). Confirm the account, repository, PR, thread and current revision before sending. Check that the message appeared once in the right place. Permission to comment does not grant permission to approve, merge or deploy.
