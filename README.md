# How I work with AI agents

**Matěj Teplý · Jak pracuji s AI agenty · Vydání 7.6 / Edition 7.6 · 179 stran / pages**

[**Číst online / Read online**](https://majkey25.github.io/agentic-software-engineering/)

| | Web | PDF | GitHub | |
| --- | --- | --- | --- | --- |
| Česky | [Otevřít knihu](https://majkey25.github.io/agentic-software-engineering/cs/) | [Stáhnout PDF](https://github.com/Majkey25/agentic-software-engineering/releases/latest/download/Agentic-Software-Engineering-CS.pdf) | [Všechny lekce](book/CS/README.md) | [Vybrat podle úkolu](book/CS/tasks.md) |
| English | [Open the book](https://majkey25.github.io/agentic-software-engineering/en/) | [Download PDF](https://github.com/Majkey25/agentic-software-engineering/releases/latest/download/Agentic-Software-Engineering-EN.pdf) | [All lessons](book/EN/README.md) | [Find a task](book/EN/tasks.md) |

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

Vyber si z **27 zadání** na stranách 160 až 174. Připiš rozsah, povolené podklady, limit a čas ukončení. Prvních 26 zadání jsem upravil podle sbírek [Thea](https://theo-prompts-3yjpl7.jartifacts.dev/) a [Marka](https://theo-prompts-3yjpl7.jartifacts.dev/marko) a deseti námětů dalších autorů.

Choose from **27 prompts** on pages 160 to 174. Add scope, permitted inputs, budget and deadline. I adapted the first 26 from [Theo](https://theo-prompts-3yjpl7.jartifacts.dev/) and [Marko](https://theo-prompts-3yjpl7.jartifacts.dev/marko) and ten ideas from other authors.

**Agent Efficiency & Token Waste Audit · Matěj Teplý** · [Český překlad](book/CS/13.md#1325-kdy-méně-tokenů-znamená-víc-práce) · [Original English prompt](book/EN/13.md#1325-when-do-fewer-tokens-mean-more-work)

Kdy se úspora 30 % tokenů prodraží? V mém zadání započítáš i opravy a ověření výsledku. How can a 30% saving backfire? My prompt counts fixes and verification as part of the task.

| PDF | Autor / Author | Česky | English |
| ---: | --- | --- | --- |
| 160 | Theo Browne | [Historie](book/CS/13.md#01-co-se-dá-zjistit-z-historie) · [Vytížení](book/CS/13.md#02-pomůže-přidat-dalšího-agenta) | [History](book/EN/13.md#01-what-history-can-tell-you) · [Resource use](book/EN/13.md#02-would-another-agent-help) |
| 161 | Theo Browne | [Volání nástrojů](book/CS/13.md#03-na-které-volání-čekáš-nejdéle) · [Zrychlení aplikace](book/CS/13.md#04-co-by-přineslo-desetinásobné-zrychlení) | [Tool calls](book/EN/13.md#03-which-call-costs-the-most-waiting-time) · [App speed](book/EN/13.md#04-what-would-a-tenfold-speedup-buy) |
| 162 | Theo Browne | [Selhání agenta](book/CS/13.md#05-proměň-selhání-ve-zkoušku-agenta) · [Zbytečný kód](book/CS/13.md#06-kdo-tu-funkci-potřebuje) | [Agent failures](book/EN/13.md#05-turn-a-failure-into-an-agent-evaluation) · [Redundant code](book/EN/13.md#06-who-still-needs-this-function) |
| 163 | Theo Browne | [Náklady](book/CS/13.md#07-který-dotaz-prodražuje-běžný-úkon) · [Hlášení a PR](book/CS/13.md#08-která-hlášení-a-pr-ještě-potřebují-zásah) | [Costs](book/EN/13.md#07-which-query-drives-up-the-cost-of-a-routine-action) · [Issues and PRs](book/EN/13.md#08-which-issues-and-prs-still-need-attention) |
| 164 | Theo Browne | [Hodnota testů](book/CS/13.md#09-který-test-se-vyplatí-ponechat) · [Čekání na CI](book/CS/13.md#10-kolik-čekání-ušetří-rychlejší-ci) | [Test value](book/EN/13.md#09-which-test-earns-its-place) · [CI waits](book/EN/13.md#10-how-much-waiting-would-faster-ci-save) |
| 165 | Marko Marinovic | [Skryté stavy](book/CS/13.md#m1-které-kombinace-dat-systém-připouští) · [Souběžné zápisy](book/CS/13.md#m2-co-když-dva-lidé-vyberou-totéž-místo) | [Implicit states](book/EN/13.md#m1-which-combinations-does-the-system-allow) · [Concurrent writes](book/EN/13.md#m2-what-if-two-people-choose-the-same-seat) |
| 166 | Marko Marinovic | [Výpadky](book/CS/13.md#m3-kdo-si-všimne-rozdělané-operace) · [Návrat verze](book/CS/13.md#m4-přečte-starý-program-novou-zprávu) | [Interruptions](book/EN/13.md#m3-who-notices-a-partial-operation) · [Rollback](book/EN/13.md#m4-can-the-old-program-read-a-new-message) |
| 167 | Marko Marinovic | [Tiché chyby](book/CS/13.md#m5-kdy-systém-mlčí) · [Rozpory v datech](book/CS/13.md#m6-kde-vzniká-platná-hodnota) | [Silent failures](book/EN/13.md#m5-when-does-the-system-stay-silent) · [Conflicting data](book/EN/13.md#m6-which-value-wins) |
| 168 | Lauren Tan | [Pokyny](book/CS/13.md#l1-co-se-zhorší-po-zkrácení-pokynů) · [Mapa funkcí](book/CS/13.md#l2-najde-nový-agent-funkci-podle-návodu) | [Instructions](book/EN/13.md#l1-what-gets-worse-with-shorter-instructions) · [Feature map](book/EN/13.md#l2-can-a-fresh-agent-find-the-feature) |
| 169 | Lauren Tan | [Návrat k práci](book/CS/13.md#l3-co-se-změnilo-od-poslední-zprávy) · [Události](book/CS/13.md#l4-kolik-kontrol-by-mohlo-odpadnout) | [Catch up](book/EN/13.md#l3-what-changed-since-my-last-message) · [Event triggers](book/EN/13.md#l4-how-many-checks-could-we-skip) |
| 170 | Lauren Tan | [Ověření domněnky](book/CS/13.md#l5-který-pokus-vyvrátí-zadání) · [Diagramy stavů](book/CS/13.md#l6-kde-na-sebe-dvě-části-čekají) | [Test a premise](book/EN/13.md#l5-which-experiment-could-disprove-the-brief) · [State diagrams](book/EN/13.md#l6-where-do-two-parts-wait-on-each-other) |
| 171 | Matt Pocock | [Návrh rozhraní](book/CS/13.md#p1-co-by-se-přesunulo-po-zrušení-vrstvy) · [Rozbor práce](book/CS/13.md#p2-kde-se-agent-zbytečně-vrátil-na-začátek) | [Interfaces](book/EN/13.md#p1-what-would-move-if-we-removed-a-layer) · [Retrospective](book/EN/13.md#p2-why-did-the-agent-start-over) |
| 172 | Simon Willison | [Průchod kódem](book/CS/13.md#s1-kudy-projde-jedna-zpráva) · [Interaktivní příklad](book/CS/13.md#s2-co-uvidíš-při-změně-jednoho-čísla) | [Code walkthrough](book/EN/13.md#s1-which-path-does-one-message-take) · [Interactive example](book/EN/13.md#s2-what-happens-when-you-change-one-number) |
| 173–174 | Matěj Teplý | [Audit práce agentů](book/CS/13.md#1325-kdy-méně-tokenů-znamená-víc-práce) | [Agent efficiency audit](book/EN/13.md#1325-when-do-fewer-tokens-mean-more-work) |

## Obsah / Contents

| PDF | Česky | English |
| ---: | --- | --- |
| 4–13 | [První ověřený výsledek](book/CS/01.md) | [Your first verified result](book/EN/01.md) |
| 14–25 | [Od problému k zadání](book/CS/02.md) | [From a problem to a brief](book/EN/02.md) |
| 26–45 | [Nástroje a přístupy](book/CS/03.md) | [Tools and access](book/EN/03.md) |
| 46–60 | [Jak udržet směr práce](book/CS/04.md) | [Keeping a task on track](book/EN/04.md) |
| 61–71 | [Více agentů a počítačů](book/CS/05.md) | [Agents and machines](book/EN/05.md) |
| 72–85 | [Pravidla, která se dají ověřit](book/CS/06.md) | [Rules you can check](book/EN/06.md) |
| 86–97 | [Kontrola změn v praxi](book/CS/07.md) | [Reviewing a change](book/EN/07.md) |
| 98–108 | [Od návrhu ke sloučení](book/CS/08.md) | [From proposal to merge](book/EN/08.md) |
| 109–117 | [Rozhraní, web a telefon](book/CS/09.md) | [Interface, web and mobile](book/EN/09.md) |
| 118–126 | [Data a obnova po chybě](book/CS/10.md) | [Data and recovery](book/EN/10.md) |
| 127–139 | [Měření výkonu](book/CS/11.md) | [Measuring performance](book/EN/11.md) |
| 140–148 | [Jak porovnat dva postupy](book/CS/12.md) | [Comparing approaches](book/EN/12.md) |
| 149–174 | [Čas, cena a výsledky](book/CS/13.md) | [Time, cost and results](book/EN/13.md) |
| 175–178 | [Od vydání k uživateli](book/CS/14.md) | [From release to user](book/EN/14.md) |
| 179 | [O zdrojích a příkladech](book/CS/credits.md) | [Sources and examples](book/EN/credits.md) |

## Jak dokončit PR / Finish a pull request

Na straně 98 převádíš hlášení na návrh změny. Vyřeš připomínky na stranách 89–91. Pak si na stranách 105–107 vyzkoušej, co zůstává v platnosti po dalším commitu. Na straně 175 otestuj návrat ke starší verzi a na straně 178 ověř, co uživatel skutečně dostal.

Turn an issue into a proposed change on page 98. Resolve review findings on pages 89–91. On pages 105–107, test what still holds after another commit. Rehearse a rollback on page 175 and check the version the user actually received on page 178.

## Šablony pro projekt / Project templates

Vyber jeden jazyk. Ponech pravidla projektu a uprav příkazy, data i odpovědnosti podle svého týmu. Choose one language. Keep the existing rules and adapt the commands, data and responsibilities to your project.

| File | Česky | English |
| --- | --- | --- |
| AGENTS.md | [Jak začít a kde skončit](output/rules/CS/AGENTS.md) | [Startup and stopping points](output/rules/EN/AGENTS.md) |
| humans.md | [Kdo rozhoduje](output/rules/CS/humans.md) | [Decision owners](output/rules/EN/humans.md) |
| style.md | [Pravidla pro kód](output/rules/CS/style.md) | [Code conventions](output/rules/EN/style.md) |
| cr.md | [Kontrola změny](output/rules/CS/cr.md) | [Review and evidence](output/rules/EN/cr.md) |

## Zdroje / Sources

[81 videí a časy / Video index](zdroje/decisions/coverage.md) · [Další zdroje / Reading list](book/references.md) · [Převod stran / Find a v6 page](book/migration.md) · [Sestavení a starší vydání / Build and history](book/BUILD.md)

[České PDF v této revizi](output/pdf/Agentic-Software-Engineering-CS.pdf) · [English PDF at this revision](output/pdf/Agentic-Software-Engineering-EN.pdf)
