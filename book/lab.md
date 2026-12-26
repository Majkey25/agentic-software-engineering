# Run the examples / Spuštění příkladů

From the repository root, use Python 3.12. All six Python exercises run offline with the standard library. The browser test is separate. Its setup downloads code.

Příkazy spouštěj z kořene repozitáře v Pythonu 3.12. Šest příkladů v Pythonu nepotřebuje síť ani další balíčky. Příprava ukázky v prohlížeči níže vyžaduje stažení kódu.

If the terminal cannot find `python`, check `python3 --version` or `py -3.12 --version` on Windows. Use the launcher that reports Python 3.12 in each command below.

Pokud terminál nenajde `python`, zkus `python3 --version`, ve Windows také `py -3.12 --version`. V příkazech níže používej variantu, která vypíše verzi 3.12.

| PDF | Command | Expected result / Co máš vidět |
| ---: | --- | --- |
| 4 | `python zdroje/decisions/read_state.py` | All three repeat. Only `mark_one` has the right effect. Všechny tři projdou opakováním. Jen `mark_one` změní správnou zprávu. |
| 10 | `python output/demo/check_balance.py` | The recorded values cross zero at event 7 and end at −0.24 dB. The audio engine stays off. Záznam projde nulou v kroku 7 a skončí na −0,24 dB bez spuštění zvukového modulu. |
| 70 | `python output/demo/thumbnail_order.py` | A thumbnail appears on B in the fourth simulation. The fifth uses an ID to restore it to A. Ve čtvrtém běhu se náhled ukáže u B. Pátý ho podle ID vrátí na A. |

## Two stages of a PR check / Dvě fáze kontroly PR

Run these in sequence. Both simulate time. They never contact GitHub. Simulace nepoužívají skutečné účty ani nedávají oprávnění ke sloučení.

```sh
python zdroje/replay-lab/replay.py
python zdroje/cases/pr_batches.py
python -m unittest discover -s zdroje/replay-lab -p replay.py
python -m unittest discover -s zdroje/cases -p pr_batches.py
```

1. **103** · A late success for commit A leaves B pending. At time 12 B fails. Pozdní výsledek A neplatí pro B. Kontrola B v čase 12 selže.
2. **104** · At time 11 nothing is due. At 12 only batch B can resume. PR 41 has both records, PR 42 only its check and PR 43 neither. V čase 11 neobnovuj nic, ve 12 jen dávku B. U PR 41 platí oba záznamy. U PR 42 patří schválení ke starší verzi. U PR 43 ověř obojí.

For a real pull request on **105**, first confirm the repository. Replace 41 with the actual number. Ověř repozitář a nahraď 41 skutečným číslem PR. Jde o čtení stavu. Zkontroluj také pravidla cílové větve, otevřené diskuse a frontu sloučení. Prázdný výpis nepotvrzuje úspěch povinných kontrol.

```sh
gh pr view 41 --json state,isDraft,baseRefName,headRefOid,mergeable,mergeStateStatus,reviewDecision,statusCheckRollup
gh pr checks 41 --required
```

Use the merge panel or applicable repository rules for anything these commands do not show, including unresolved conversations and queue requirements. No matching checks is not proof that all required checks ran. See the [GitHub CLI reference](https://cli.github.com/manual/gh_pr_view), [required checks](https://cli.github.com/manual/gh_pr_checks) and [merge queue documentation](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-a-merge-queue).

## Score an observation / Vyhodnocení odpovědi

**138** · `python zdroje/workshop/score_export.py zdroje/workshop/example-answer.json`

Expect **2/3 and exit code 1**. The first pair differs at offset 1, counting from zero. In a separate answer file set the first verdict to `mismatch` and its `first_difference` to `1`. Run the same command with the new file to get 3/3 and exit 0. For a blind trial show only the two hex strings with an opaque ID and restore the scorer’s IDs after collection.

Původní odpověď dostane **2/3 s návratovým kódem 1**. První rozdíl je na druhém bajtu. V kopii odpovědi oprav první verdikt na `mismatch` a pozici na `1`. Po opakování s kopií čekej 3/3 a návratový kód 0. Při slepém hodnocení skryj názvy případů, protože prozrazují řešení. Ukaž jen dvojici hodnot v šestnáctkové soustavě a náhodný identifikátor. Před vyhodnocením vrať původní označení.

## ByteNoise in Chromium / ByteNoise v prohlížeči

**9** · Spusť příkazy z čisté kopie příručky s Gitem, Node.js a npm. Ověř, že vedle příručky ještě nejsou složky `before` a `after`. Vzniknou v nich obě verze ByteNoise. Do příručky se nainstaluje Playwright a příkaz níže stáhne Chromium. Původní hlášení se týkalo 42 bajtů. Tady porovnáváš čtyři bajty se třemi a hlídáš stažení zastaralého výsledku po úpravě vstupu. Při šířce 390 i 1 440 px původně zmizel bajt `0D`. Oprava zachová všechny čtyři bajty a zabrání stažení starého výsledku. Další převod zůstává samostatnou zkouškou.

The [browser test](../zdroje/test-download.cjs) requires Node.js, Playwright and Chromium. Run the commands from a fresh copy of the guide. They create two [ByteNoise](https://github.com/Majkey25/ByteNoise) folders next to it. Make sure the names `before` and `after` are free first.

```sh
git clone https://github.com/Majkey25/ByteNoise.git ../before
git -C ../before checkout --detach bc1230e9cc3180f88009b1b11c015fc5b915983b
git -C ../before worktree add --detach ../after e824ae2c4d17e57024855c48ad1810f7e9f75e51
npm install --no-save --package-lock=false playwright@1.66.0
npx playwright install chromium
node zdroje/test-download.cjs ../before/docs ../after/docs
```

At both viewport widths (390 and 1440 px), the original download loses the byte `0D`. The fix preserves all four bytes and prevents a stale download after editing the input.

The original report involved 42 bytes. This tests a four-byte fixture and the stale download after an edit. It does not rerun conversion on the edited input.
