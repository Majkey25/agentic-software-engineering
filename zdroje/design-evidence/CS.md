# Od návrhu k důkazu

## Ptej se na rozhodnutí ve správném pořadí

Agent dokáže rychle postavit aplikaci, kterou jsi vlastně nechtěl. Nejdřív si ujasněte nejdražší rozhodnutí k vrácení.

### Nejdřív zjisti, co je dané
Před otázkou projdi zdroje, instrukce, související testy a dřívější rozhodnutí. Kde repo už odpověď obsahuje, dej ji s odkazem a neptej se. Ptej se po jedné otázce na věc, kterou nemůžeš z repozitáře vyčíst, třeba co se má stát při konfliktu.

### Krátká mapa rozhodnutí
Začni tím, kdo funkci používá, jak pozná úspěch a co nesmí ztratit. K volbě přidej výchozí návrh a důsledek. Až po volbě zapiš navazující otázky. Rozlišuj popsané současné chování, domluvenou změnu a neuzavřenou otázku.

### Zachovej jen užitečný závěr
Výsledkem rozhovoru je krátký scénář, malý testovatelný úkol a případně jeden záznam o důležitém rozhodnutí. Nevytvářej formální dokument ke každé volbě. Textový návod na takový rozhovor si nejdřív zkus jednou bez instalace a bez zápisu; dovednost s kódem nebo rozšířenými právy je jiný případ.

> Příklad otázky: Má se uložit nový koncept, když už na serveru mezitím přibyla cizí úprava? Doporučení: zachovej obě verze, dokud uživatel nevybere.

## Malý slovník má větší cenu než dlouhá pravidla

Dva lidé řeknou projekt, ale jeden tím myslí repozitář a druhý konkrétní místní složku. Agent použije špatnou definici a ověří jiné prostředí.

### Pojmenuj věci, které spolu pletete
Sepiš pár výrazů s přesným významem. Například projekt je záznam v nástroji, checkout je místní kopie a aktivní prostředí je skutečný stroj s vlastními službami. Na příkladu ukaž, co se stane při přesunutí úkolu na jiný stroj. Nepopisuj běžné termíny, jimž všichni rozumí stejně.

### Instrukce podle dosahu
Obecné preference drž krátké. Příkazy, testovací data, pojmy a chování, které nelze rozbít, patří do projektu. Podrobnosti o jednom stroji nech u daného stroje. Nepřepisuj firemní pravidla jinou variantou kvůli jednomu neúspěšnému běhu.

### Napiš příklad skutečné chyby
Když agent opakovaně spouští špatný příkaz, přidej fungující příkaz a ukaž, jak má poznat úspěch. Informace, které lze zjistit v kódu, nech u zdroje. Správný výsledek má jít nezávisle zkontrolovat i po aktualizaci nástroje.

> Než přidáš další odstavec, vyzkoušej, zda dvě nové relace shodně najdou checkout, spustí službu a vrátí správnou adresu.

## Rozděluj podle nezávislosti, ne podle názvů rolí

Pět agentů zkoumá jednu malou regresi. Všichni čtou stejný soubor a čekají na stejný běh testu.

### Jeden vlastník změny
Při implementaci nech jeden úkol upravovat jednu část. Odděl průzkum nezávislých možností od psaní změn. Předem urč, kde se větve mohou potkat. Když výstup druhého úkolu potřebuje první, nejdřív vytvoř popis rozhraní nebo spouštěj úlohy v pořadí.

### Posuzovatel dostane čerstvý kontext
Nekopíruj mu průběžné domněnky z implementace. Dej mu diff, riziko a způsob spuštění. Pro širší audit lze dát několika modelům stejný úkol; pro psaní odděl oblasti, které se nepřekrývají. Výběr rolí je méně důležitý než důkaz a hranice úkolu.

### Zkontroluj cenu souběhu
Porovnej jeden dobrý běh s několika souběžnými. Měř čas k rozhodnutí, opakovanou práci, čas integrace a zásahy člověka. U malé opravy dej přednost přímému běhu. U série nezávislých úkolů zkus malou dávku a rozšiřuj až po ověření výsledků.

> Otázka před delegováním: Může každý pracovník odevzdat ověřitelný výsledek, i když ostatní ještě neskončili?

## Review předává i porozumění

Jedna kontrola najde vadu v kódu. Druhá vysvětlí, proč stejná větev nesmí změnit chování pro staré klienty. Potřebuješ obojí.

### Dej agentovi rutinu, člověku rozhodnutí
Před PR spusť testy a nech někoho jiného nezávisle zkusit kritický scénář. V review chceš vysvětlení hranic, nové volby a cenu chyby. Rizikové věci jako účtování, aktualizace nebo pravidla CI přiděl člověku, který odpovídá za chování i po vydání.

### Nauč nového člověka jednu věc
Při předání popiš jednu situaci před a po, proč je oprava právě na tomto místě, co zůstává stejné a jak by se změna vrátila. Odkazuj na důkaz, ne na dojem z velikosti diffu. Ať reviewer dokáže jinému člověku vysvětlit nejtěžší volbu vlastními slovy.

### Rozlišuj důkaz od souhlasu
Model může najít hranici, kterou tým přehlédl, ale nevlastní důsledky. Když závěr závisí na platformě, k níž nebyl přístup, napiš neověřeno a zadej konkrétní ověření. Uvedení dalšího review není náhrada chybějícího testu.

> Dobré review zanechá funkční změnu a aspoň dva lidi, kteří vědí, jak ji ověřit, když se za měsíc něco rozbije.

## Na vzhled nestačí skóre

Před a po vypadá podobně. Hodnocení se zvedlo, ale uživatel pořád nevidí tlačítko na malém telefonu.

### Srovnávej stejný stav
Otevři obě revize se stejnými daty, rozměrem okna, jazykem a nastavením. Zachyť celou obrazovku i detail, kde se změna projeví. Poznámky k obrázku přidej vedle čistého snímku. U nezávislých návrhů neschovávej původní záběr.

### Ukazuj i nepohodlné stavy
Otestuj dlouhý název, prázdnou stránku, čekání, chybu a navigaci klávesnicí. U kroku, kde má uživatel něco udělat, zkus postup dokončit a ověř, kam se po něm vrátí fokus. Simulace telefonu a test na skutečném zařízení jsou dva různé důkazy.

### Zpětná vazba musí vést k úpravě
Od každého posuzovatele chtěj jedno konkrétní místo a proč brání v práci. Pokud jiný posuzovatel nesouhlasí, zopakuj stejný scénář. Subjektivní známka umí pomoci vybrat kandidáta, ale nenahrazuje úkol, který má uživatel zvládnout.

> Před otevřením PR ukaž jednu změnu ve dvou stejných snímcích a jedno krátké ověření na běžícím klientu.

## Zrychlení ověř tam, kde to drhne

Agent zrychlil parsování dat. Ventilátor pořád běží naplno, i když stránka stojí a nic neposílá.

### Urči, která vrstva má problém
Zopakuj stejné chování v běžícím klientu. Odděl síť, CPU, kreslení a spotřebu v nečinnosti. Zaznamenej počet otevřených panelů, rozlišení, obnovovací frekvenci a stav aplikace. Měření na jiném zařízení uveď zvlášť. Nehledej příčinu jen podle toho, který kus kódu vypadá složitě.

### Před přepisem zkus vypnout jedinou věc
Na místní kopii dočasně vypni animaci, filtr nebo pravidelný dotaz. Za jinak stejných podmínek zopakuj měření a pak chování vrať. Teprve pokud se problém mění spolu s vypnutou věcí, má smysl hledat vhodnou opravu.

### Nezaměň metriku za uživatelský výsledek
Pokles CPU není důkaz rychlejšího rozhraní. Vedle profilu změř zpoždění akce a ověř, že viditelný stav stále funguje. Pokud zisk vyšel jen u jednoho scénáře, předej ho jako dílčí výsledek, ne jako rychlejší aplikaci pro všechny.

> Příklad: Nejdřív měř nečinnou stránku a stránku s otevřenými vlákny. Pak zkus stejnou dvojici bez trvalé animace.

## Kontext předej odkazem a jednou podmínkou

Přesouváš úkol mezi nástroji. Nemusíš přenášet celý rozhovor. Potřebuješ ale zachovat to, co se dalo ověřit.

### Předej malé minimum
Stačí repo, větev, commit, požadovaný výsledek a místo s posledním důkazem. Doplň, na čem už jsi se rozhodl, co se nemá dělat znovu a kde začít ověřováním. Odkaz na problém je užitečný jen tomu, kdo k němu má přístup.

### Diktuj záměr, ne rizikové parametry
Vyslov příznak a očekávaný výsledek. Název větve, cestu a číslo issue nech před akcí opsat z ověřeného zdroje. U víc témat si vyžádej oddělené úlohy a potvrzení, která je první. U citlivé změny zkontroluj přepis dřív, než agent začne zapisovat.

### Šetři čas člověka i čekání nástroje
Jestli agent dokáže najít správný PR jedním dotazem, nepřepisuj mu výsledky vyhledávání. Pokud by to znamenalo hodinu znovu objevovat stejnou věc, předej přesný odkaz a poznámku. Měř, jak dlouho trvá dojít ke stejnému ověřenému výsledku.

> Krátké zadání: Najdi změny z posledních tří dnů v exportu. Dej mi tři odkazy, aktuální stav a proč si každý zaslouží pozornost. Nic neměň.

## Stejný model nemusí znamenat stejný běh

Agent prošel testem v jednom nástroji a selhal v jiném. Než vyměníš model, zjisti, co se skutečně změnilo kolem něj.

### Rozlišuj dvě porovnání
Při výběru modelu nech stejné prostředí, test, nástroje a limity. Při výběru pracovního prostředí drž pokud možno stejný model a zkoušej jiné načítání instrukcí, dostupnost nástrojů či přetrvání relace. Pokud obojí změnit musíš, řekni, že porovnáváš celé sestavy.

### Zkoušej situaci, která tě stojí čas
Změř, kdy agent poprvé skutečně spustí test, jak hlásí nedostupný nástroj a co se stane po přerušení. Zapiš prostředí, revizi, model, režim a způsob spuštění. Když nástroj model změnil nebo jej neumí potvrdit, označ běh zvlášť.

### Vyber výchozí kombinaci
Pro běžnou práci si nech nastavení, které spolehlivě ověří výsledek. Jiné kombinace vyzkoušej tam, kde opakovaně narážíš na konkrétní omezení. Nevybírej podle toho, kdo měl nejlepší výsledek v jedné ukázce. Posuzuj výsledek i práci, kterou po agentovi musíš dodělat.

> Cvičení: Zkus nechat dvě sestavy odhalit chybějící výstup a potom rozlišit neúspěšný test od nedostupného nástroje.
