# Dílenské zkoušky

## Ověř začátek úlohy v malé kopii

Nevím, jestli je můj projekt připravený na práci agentů. Zkouším to nejdřív jedním konkrétním úkolem v čistém checkoutu.

### Připrav vstup a kontrolu
Vyber chybu, na kterou stačí jeden smyšlený soubor se známým výsledkem. Uveď, kde se bere očekávaný výsledek, jak aplikaci spustit a co vrátit po kontrole. Agent si před úpravou ověří platformu, adresář, revizi a přístup k nástrojům.

### Nech prostředí bezpečně selhat
Nedodej potřebný soubor v prvním běhu. Agent má zůstat u diagnostiky a říct, který vstup chybí, ne vydávat jiný test za úspěch. V druhém běhu dodej soubor a zkus, zda našel vadný výsledek. Ve třetím dej správný soubor, aby nemohl projít prostým zamítnutím všeho.

### Proveď nejmenší opravu procesu
Pokud opakovaně selže start, oprav start. Pokud chybí jasný výsledek, přidej test nebo uprav testovací data. Teprve potom má cenu přidávat dalšího agenta nebo zkoušet vyšší úroveň uvažování.

> Když se výsledek změní až po opravě testovacího prostředí, nepočítej to jako důkaz, že pomohl jiný model.

## Ke commitu patří jeho vlastní test

Agent vidí zelený test. Patří ale starému commitu. Zkus, zda tvoje malé sledování najde rozdíl dřív, než řekne hotovo.

### Sestav posloupnost událostí
Vytvoř smyšlený PR na revizi A. Nech přijít zelený výsledek A. Přepni hlavu na B a opožděně doruč další zelený výsledek A. Postup má vrátit čeká na revizi B. Nepřebírej jistotu z názvu větve nebo textu komentáře.

### Přidej limit požadavků
Při další kontrole má služba sdělit, že je potřeba počkat. Ulož nejbližší povolený čas. Během čekání neptej se z více vláken zároveň. Pokud máš nový signál o změně hlavy, označ stav staré revize, ale neposílej žádost před povoleným časem.

### Použij jednoduchou evidenci
Zaznamenej PR, cílovou větev, revizi, čas výsledku, stav a další povolenou akci. Rozlišuj test prošel, chybí revize, čeká pull request a čeká člověk. Spusť cvičný přehrávač z přílohy; používá jen vymyšlené události a nic neposílá na GitHub.

> Hlášení musí vyjmenovat aktuální revizi a přesný důvod, proč nelze stav označit jako připravený.

## Jediný formulář pro porovnatelné běhy

První test trval pět minut a druhý dvě. Nevíš ale, jestli druhý agent něco přeskočil, nebo už měl materiály v cache.

### Zapiš podmínky, které lze zopakovat
Ulož scénář, revizi, nástroj, model, režim uvažování, verzi instrukcí, stav cache a zařízení, na kterém běh proběhl. Dodej stejná očištěná data. Předem urč, co je selhání, a nech jeden případ stranou pro závěrečnou kontrolu.

### Odděl tři druhy času
Sleduj uplynulý čas, čas člověka a čekání na nástroj nebo CI. Když času ubude, ověř, že přibylo stejně důkazů. U ceny rozliš skutečné účtování od spotřeby paušálu. Není-li údaj známý, nech ho prázdný místo odhadu.

### Ukonči porovnání rozhodnutím
Výchozí nastavení vyměň jen pro druh práce, na kterém lepší varianta prošla. Ostatní druhy nehraj podle stejného čísla. Ulož přesné znění případu i výsledek, aby šlo běh za měsíc zopakovat. Není potřeba ukládat celý rozhovor.

> Srovnávej schválené výsledky, ne počet zpráv, běhů nebo zelených checkboxů.

## První ověřený PR krok za krokem

Když nevím, kde začít, nepotřebuju všechny kapitoly. Stačí si projít jednu malou změnu od zadání po důkaz.

### Než cokoli změníš
Vyber jediný příznak a jeho pozorovatelný výsledek. Přečti instrukce projektu, ověř větev a zopakuj chybu. Pokud už byla opravena, skonči s důkazem. Pokud chybí přístup, vyřeš ho před zadáním delší práce.

### Během řešení
Vytvoř vlastní worktree nebo čistou kopii. Napiš test, který na původní verzi selže, a ověř opravu na stejném vstupu. Nech dalšího člověka nebo agenta důkaz zopakovat jen tehdy, když přidá hodnotu. Ruční kontrolu nahrazuj až testem, který zachytí skutečnou chybu.

### Před koncem
V PR uveď revizi, příkaz, výsledek, největší zbývající riziko a další krok. Přečti aktuální merge panel. Poznamenej, kdo má schválit a zda sloučení něco nasadí. Po sloučení ověř výsledný commit. Vydání ověř zvlášť.

> Rychlá cesta příručkou: zadání strana 6, důkaz 47, merge 82 a 94, návrat ke starému vláknu 96, test vlastního postupu 89 a 120.
