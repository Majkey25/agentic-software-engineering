# Run the examples / Spuštění příkladů

From the repository root, use Python 3.12. All six Python exercises run offline with the standard library. The browser test is separate. Its setup downloads code.

Příkazy spouštěj z kořene repozitáře v Pythonu 3.12. Šest příkladů v Pythonu nepotřebuje síť ani další balíčky. Příprava ukázky v prohlížeči níže vyžaduje stažení kódu.

| PDF | Command | Expected result / Co máš vidět |
| ---: | --- | --- |
| 4 | `python zdroje/decisions/read_state.py` | All three repeat. Only `mark_one` has the right effect. Jen poslední verze změní správnou zprávu. |
| 10 | `python output/demo/check_balance.py` | The recorded values cross zero at event 7 and end at −0.24 dB. Záznam projde nulou v kroku 7. Skript nespouští zvukový modul. |
| 70 | `python output/demo/thumbnail_order.py` | A thumbnail appears on B in the fourth simulation. Pátá simulace používá identifikátor a vrací náhled na A. |

## Two stages of a PR check / Dvě fáze kontroly PR

Run these in sequence. Both simulate time. They never contact GitHub. Simulace nepoužívají skutečné účty ani nedávají oprávnění ke sloučení.

```sh
python zdroje/replay-lab/replay.py
python zdroje/cases/pr_batches.py
python -m unittest discover -s zdroje/replay-lab -p replay.py
python -m unittest discover -s zdroje/cases -p pr_batches.py
```

1. **103** · A late success for commit A leaves B pending. At time 12 B fails. Pozdní výsledek A neplatí pro B.
2. **104** · At time 11 nothing is due. At 12 only batch B can resume. PR 41 has both records, PR 42 only its check and PR 43 neither. Ve 12 obnov jen dávku B. U PR 42 patří schválení ke starší verzi. U PR 43 ověř obojí.

For a real pull request on **105**, first confirm the repository. Replace 41 with the actual number. Jde o čtení stavu. Zkontroluj také pravidla cílové větve, otevřené diskuse a frontu sloučení.

```sh
gh pr view 41 --json state,isDraft,baseRefName,headRefOid,mergeable,mergeStateStatus,reviewDecision,statusCheckRollup
gh pr checks 41 --required
```

Use the merge panel or applicable repository rules for anything these commands do not show, including unresolved conversations and queue requirements. No matching checks is not proof that all required checks ran. See the [GitHub CLI reference](https://cli.github.com/manual/gh_pr_view), [required checks](https://cli.github.com/manual/gh_pr_checks) and [merge queue documentation](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-a-merge-queue).

## Score an observation / Vyhodnocení odpovědi

**138** · `python zdroje/workshop/score_export.py zdroje/workshop/example-answer.json`

Expect **2/3 and exit code 1**. The first pair differs at offset 1, counting from zero. In a separate answer file set the first verdict to `mismatch` and its `first_difference` to `1`. Run the same command with the new file to get 3/3 and exit 0. For a blind trial show only the two hex strings with an opaque ID and restore the scorer’s IDs after collection.

První rozdíl je na druhém bajtu. V kopii odpovědi oprav první verdikt na `mismatch` a pozici na `1`. Po opakování s kopií čekej 3/3 a návratový kód 0. Při slepém hodnocení skryj názvy případů, protože prozrazují řešení.

## ByteNoise in Chromium / ByteNoise v prohlížeči

**9** · Použij dvě volné sousední složky. Původní hlášení se týkalo 42 bajtů. Tady porovnáváš čtyři bajty se třemi a hlídáš stažení zastaralého výsledku po úpravě vstupu. Další převod zůstává samostatnou zkouškou.


The [browser test](../zdroje/test-download.cjs) requires Node.js, Playwright and Chromium. Run the commands from a fresh copy of the guide. They create two [ByteNoise](https://github.com/Majkey25/ByteNoise) folders next to it. Make sure the names `before` and `after` are free first.

```sh
git clone https://github.com/Majkey25/ByteNoise.git ../before
git -C ../before checkout --detach bc1230e9cc3180f88009b1b11c015fc5b915983b
git -C ../before worktree add --detach ../after e824ae2c4d17e57024855c48ad1810f7e9f75e51
npm install --no-save --package-lock=false playwright
npx playwright install chromium
node zdroje/test-download.cjs ../before/docs ../after/docs
```

At both viewport widths (390 and 1440 px), the original download loses the byte `0D`. The fix preserves all four bytes and prevents a stale download after editing the input.


This tests a four-byte fixture and the stale download after an edit. It does not rerun conversion on the edited input.
