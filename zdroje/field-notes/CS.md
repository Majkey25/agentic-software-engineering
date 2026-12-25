# Poznámky z praxe · 25. prosince 2026

## Můžu tuhle revizi sloučit?

GitHub umí spojit dvě větve bez konfliktu, i když oprava nefunguje. Než označím PR za připravený, potřebuju odpověď na tři otázky.

### Je pořád co opravovat?
Zkus nejmenší chybový případ na dnešní cílové větvi. U staženého souboru ze strany 47 porovnej bajty, ne hlášku o úspěchu. Pokud už původní verze projde, najdi změnu, která ji opravila. Druhý patch možná vůbec nepotřebuješ.

### Ověří opravu i někdo jiný?
Dej posuzovateli revizi PR, vstup a očekávaný výstup, ne autorovu diagnózu. Ať si zkusí původní i opravenou verzi. Potřebné kontroly spusť na poslední revizi. Když se dva posudky rozcházejí, hledej případ, u kterého čekají rozdílný výsledek. Po třech kolech předej nevyřešený případ člověku místo dalšího hlasování.

### Na co čeká GitHub?
Podívej se na stav sloučení: špatná cílová větev, koncept PR, konflikt, chybějící schválení, otevřená diskuse, povinný test nebo fronta? Uveď konkrétní překážku. Po každém pushi ověř, ke kterému commitu výsledek patří. Kvůli zelené značce neobcházej pravidla.

> Při předání uveď ověřenou revizi, odkaz na důkaz, zbývající riziko a kdo smí PR sloučit. Souhlas s přípravou PR není souhlas ke sloučení.

## Dvě instance stejné aplikace

Dva agenti hlásí, že jim test prošel. Možná oba testovali stejný server. Zjisti to dřív, než zadáš třetí úkol.

### Dvě složky nestačí
Spusť původní a upravenou verzi v oddělených worktree. Každé dej vlastní port, pracovní složku a databázi pro zápis. Vzorová data můžou být společná jen pro čtení; pro každý běh obnov vlastní kopii. Do Gitu patří názvy proměnných a bezpečné výchozí hodnoty, ne tajné klíče. Předej jen potřebné testovací přístupy.

### Zkouška ve dvou oknech
Do první databáze vlož dokument Modrá, do druhé Zelená. Otevři obě adresy. Přejmenuj první dokument, obnov obě okna a ověř, že se Zelená nezměnila. Vypni první server. Druhý má dál odpovídat a vracet Zelenou. Pokud ne, nejdřív oprav prostředí. Výsledky obou verzí zatím nesrovnávej.

### Když stroji dochází paměť
Sleduj paměť, CPU a disk při testu, ne v klidu. Pokud dva buildy nutí systém odkládat paměť na disk, třetí nech ve frontě. Na jiný povolený stroj přesuň práci, jen když má stejná data a závislosti. Na konci ukliď jen procesy a data svého běhu.

> Při předání stačí příkaz ke startu, verze testovacích dat, adresa každé instance a příkaz k vypnutí. Vyzkoušej návod v čisté kopii projektu.

## Které vlákno čeká na mě?

Reviewer potřebuje rozhodnutí o chování aplikace. Ve vedlejším vlákně se kompiluje. Obě vypadají rozpracovaně, ale odpověď pomůže jen jednomu.

### Nech si na očích rozhodnutí
Běžící práci schovej ze seznamu k vyřízení. Vlákno vrať, až potřebuje odpověď, má výsledek ke kontrole nebo vypršel dohodnutý čas. Odloženému úkolu napiš, na co čeká. Než vlákno zavřeš, ulož odkaz na PR, výsledek a kdo pokračuje. I po sloučení může zbývat kontrola nasazení.

### Nejdřív vyber, co stojí za práci
Nech nálezy očíslovat a vyber ty podstatné. Koordinátor ověří, které na dnešním mainu pořád platí a jestli je už někdo neřeší. Každé nezávislé změně dej vlastní worktree a malý PR. U zásahů do stejného rozhraní nejdřív domluv pořadí nebo je nech pohromadě.

### Když se vrátíš druhý den
Vyžádej si větev a revizi, poslední skutečně pozorovaný výsledek, co mezitím přibylo na mainu a které rozhodnutí chybí. Když agent nenajde výstup testu, výsledek není ověřený. Rychlejší než pročítat chat bývá pustit test znovu.

> Příklad předání: „Lokálně zůstaly ve staženém souboru všechny čtyři bajty. CI ještě testuje poslední commit. Před žádostí o review zkontroluj výsledek testu stahování.“

## Kde se zdržel build?

Vydání trvalo dvanáct minut. Pokud z toho devět minut čekalo ve frontě, rychlejší procesor moc nepomůže.

### Odděl čekání od práce
Vyber pár srovnatelných PR nebo vydání. Rozděl čas na frontu, přípravu, stahování, kompilaci a testy. Najdi nejdelší řetězec navazujících kroků. Součtem úloh, které běží současně, zpoždění nadsadíš. Porovnávej zvlášť běhy s prázdnou a naplněnou cache.

### Dej agentovi měřitelný cíl
Příklad zadání: „Zkrať medián času od pushe k použitelnému výsledku o čtvrtinu. Zachovej testy i platformy. Vyzkoušej nejvýš dvě změny. Vedle času čekání uveď i spotřebované minuty runnerů.“ I menší prokázaná úspora stojí za předání. Kvůli nesplněnému cíli nevynechávej kontroly.

### Jeden pokus, jeden PR
Souvisejícím PR dej stejný štítek nebo začátek názvu. V jednom změň jen jednu příčinu zdržení a zopakuj měření se stejnou zátěží na obou revizích. Ověř, že neúspěšný test dál blokuje build. Pokud paralelní běh skončí dřív, ale stojí dvojnásobek, uveď obě čísla.

> Podobně čti i záznam práce agenta: osm minut přemýšlel, čekal na test, nebo opakoval příkaz, protože z chyby nepoznal, co dál?

## Z chybného běhu udělej test

Agent klikl na Stáhnout a ohlásil funkční export. Soubor ale neotevřel. Další agent dostal stejné instrukce.

### Uchovej chybu, ne celý rozhovor
Pracuj jen s historií, kterou smíš číst. Zapiš verzi nástroje, výchozí stav a vynechanou kontrolu. Soukromé soubory, identifikátory a přihlašovací údaje nahraď smyšlenými daty. Nech jen část záznamu potřebnou k vysvětlení chyby. Původnímu logu nastav dobu uchování.

### Známkuj skutečný výsledek
Zkus původní pokyny na záměrně rozbitém exportu. Agent uspěje, jen když odhalí chybějící bajt a popíše závadu. Přidej funkční soubor jako kontrolu: agent, který odmítne každý build, nemá projít. Nejdřív zopakuj původní selhání, pak změň jednu instrukci nebo nástroj a zkus to znovu.

### Kolik přemýšlení úkol potřeboval?
Pusť stejné případy se stejnými nástroji při dvou úrovních uvažování. Běhy opakuj. Porovnej přehlédnuté chyby, falešné poplachy, čas a cenu. Přidej nový případ, podle kterého se zadání neladilo. Pokud levnější nastavení obstojí, používej ho pro tenhle typ úlohy. Pak zkrať pokyny o jednu část a znovu vše ověř.

> Do repozitáře ulož očištěná data, podmínku úspěchu a příkaz k opakování. Historii chatu tam nedávej.

## Která stará issue můžu zavřít?

Na issue už rok nikdo neodpověděl. To říká, kdy někdo naposledy napsal, ne jestli chyba zmizela.

### Hledej důvod, ne počet
Prověř malou dávku na aktuální podporované verzi. U každé položky zapiš původní příznak, jak jsi ho ověřil, a závěr: chyba trvá, je opravená, jde o duplicitu, nebo chybí rozhodnutí. Připoj opravný commit nebo související issue. Chybějící prostředí není důkaz opravy.

### Zachraň užitečnou část
Starý PR může obsahovat špatnou opravu, ale i jediný známý vstup, na kterém chyba nastává. Než doporučíš zavření, uchovej ten vstup jako regresní test. U zdánlivých duplicit porovnej spouštěč i očekávaný výsledek. Dva exporty můžou být prázdné z různých důvodů.

### První dávku projděte spolu
Nech správce projít několik doporučení, hlavně ta nejistá. Jeho opravy použij při další dávce. Povolení prověřovat není povolení zavírat ani odpovídat za správce. Ulož odkaz a stručný důvod, ať jde případ znovu otevřít, když se někdo ozve.

> Inspirace pro těchto šest stran: Theo (t3.gg), „If you have a Claude sub, watch this“. Příklady jsou cvičné úlohy, ne měření z produkce.
