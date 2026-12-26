# How I work with AI agents

**Matěj Teplý · Jak pracuji s AI agenty · Vydání 7.1 / Edition 7.1 · 166 stran / pages**

| | PDF | GitHub | |
| --- | --- | --- | --- |
| Česky | [Stáhnout PDF](https://github.com/Majkey25/agentic-software-engineering/releases/latest/download/Agentic-Software-Engineering-CS.pdf) | [Všechny lekce](book/CS/README.md) | [Vybrat podle úkolu](book/CS/tasks.md) |
| English | [Download PDF](https://github.com/Majkey25/agentic-software-engineering/releases/latest/download/Agentic-Software-Engineering-EN.pdf) | [All lessons](book/EN/README.md) | [Find a task](book/EN/tasks.md) |

## První pokus / First exercise

Máš dvě nepřečtené zprávy. Agent označí A jako přečtenou. Zopakování už nic nezmění. Stačí takový test? Na straně 4 zjistíš, proč jím projdou i dvě chybné verze. V další lekci předáš stejný úkol agentovi v T3 Code.

You have two unread messages. The agent marks A as read. Running it again changes nothing. Is that enough? On page 4, see why two broken implementations pass that check. Then have an agent in T3 Code repeat the exercise.

From the repository root with Python 3.12 / Z kořene repozitáře s Pythonem 3.12

```sh
python zdroje/decisions/read_state.py
```

Pokud příkaz `python` chybí, zkus `python3` nebo ve Windows `py -3.12`. If `python` is missing, try `python3` or `py -3.12` on Windows.

[Spuštění a výsledky všech ukázek / Run all examples](book/lab.md)

## Zbývající tokeny / Spare tokens

[Jak využít čas před obnovou limitu](book/CS/13.md#1311-jak-využít-zbývající-tokeny-před-obnovou-limitu) · [How to use spare capacity before a reset](book/EN/13.md#1311-how-to-use-spare-tokens-before-a-reset)

Na stranách 156 až 161 si vybereš úlohu podle času a limitu. Deset upravených zadání podle [Theových příspěvků](https://theo-prompts-3yjpl7.jartifacts.dev/) pokrývá měření výkonu, chyby agentů, údržbu kódu, náklady, třídění hlášení i testy.

On pages 156 to 161, choose a task that fits the remaining time and allowance. Ten prompts adapted from [Theo’s posts](https://theo-prompts-3yjpl7.jartifacts.dev/) cover performance, agent failures, code maintenance, costs, issue triage and tests.

## Obsah / Contents

| PDF | Česky | English |
| ---: | --- | --- |
| 4–13 | [První ověřený výsledek](book/CS/01.md) | [Your first verified result](book/EN/01.md) |
| 14–25 | [Od problému k zadání](book/CS/02.md) | [From a problem to a brief](book/EN/02.md) |
| 26–45 | [Nástroje a přístupy](book/CS/03.md) | [Tools and access](book/EN/03.md) |
| 46–59 | [Jak udržet směr práce](book/CS/04.md) | [Keeping a task on track](book/EN/04.md) |
| 60–70 | [Více agentů a počítačů](book/CS/05.md) | [Agents and machines](book/EN/05.md) |
| 71–83 | [Pravidla, která se dají ověřit](book/CS/06.md) | [Rules you can check](book/EN/06.md) |
| 84–95 | [Kontrola změn v praxi](book/CS/07.md) | [Reviewing a change](book/EN/07.md) |
| 96–106 | [Od návrhu ke sloučení](book/CS/08.md) | [From proposal to merge](book/EN/08.md) |
| 107–115 | [Rozhraní, web a telefon](book/CS/09.md) | [Interface, web and mobile](book/EN/09.md) |
| 116–124 | [Data a obnova po chybě](book/CS/10.md) | [Data and recovery](book/EN/10.md) |
| 125–136 | [Měření výkonu](book/CS/11.md) | [Measuring performance](book/EN/11.md) |
| 137–145 | [Jak porovnat dva postupy](book/CS/12.md) | [Comparing approaches](book/EN/12.md) |
| 146–161 | [Čas, cena a výsledky](book/CS/13.md) | [Time, cost and results](book/EN/13.md) |
| 162–165 | [Od vydání k uživateli](book/CS/14.md) | [From release to user](book/EN/14.md) |
| 166 | [O zdrojích a příkladech](book/CS/credits.md) | [Sources and examples](book/EN/credits.md) |

## Jak dokončit PR / Finish a pull request

Na straně 96 převádíš hlášení na návrh změny. Vyřeš připomínky na stranách 87–89. Pak si na stranách 103–105 vyzkoušej, co zůstává v platnosti po dalším commitu. Na straně 162 otestuj návrat ke starší verzi a na straně 165 ověř, co uživatel skutečně dostal.

Turn an issue into a proposed change on page 96. Resolve review findings on pages 87–89. On pages 103–105, test what still holds after another commit. Rehearse a rollback on page 162 and check the version the user actually received on page 165.

## Šablony pro projekt / Project templates

Vyber jeden jazyk. Ponech pravidla projektu a uprav příkazy, data i odpovědnosti podle svého týmu. Choose one language. Keep the existing rules and adapt the commands, data and responsibilities to your project.

| File | Česky | English |
| --- | --- | --- |
| AGENTS.md | [Jak začít a kde skončit](output/rules/CS/AGENTS.md) | [Startup and stopping points](output/rules/EN/AGENTS.md) |
| humans.md | [Kdo rozhoduje](output/rules/CS/humans.md) | [Decision owners](output/rules/EN/humans.md) |
| style.md | [Pravidla pro kód](output/rules/CS/style.md) | [Code conventions](output/rules/EN/style.md) |
| cr.md | [Kontrola změny](output/rules/CS/cr.md) | [Review and evidence](output/rules/EN/cr.md) |

## Zdroje / Sources

[80 videí a časy / Video index](zdroje/decisions/coverage.md) · [Další zdroje / Reading list](book/references.md) · [Převod stran / Find a v6 page](book/migration.md) · [Sestavení a starší vydání / Build and history](book/BUILD.md)

[České PDF v této revizi](output/pdf/Agentic-Software-Engineering-CS.pdf) · [English PDF at this revision](output/pdf/Agentic-Software-Engineering-EN.pdf)
