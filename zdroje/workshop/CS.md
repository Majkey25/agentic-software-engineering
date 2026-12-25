# Dílna pro práci s agenty

## Projdi posledních 30 dní

Nezačínám otázkou, který model byl pomalý. Nejprve hledám okamžik, kdy se práce přestala posouvat.

### Zadání pro agenta
Projdi schválenou historii za posledních 30 dní pro tento projekt. Najdi případy, kdy práce čekala déle, než bylo potřeba. U každého uveď úkol, první zbytečný krok, čas, důkaz a jednu změnu, která by čekání odstranila. Zatím nic neměň.

### Rozděl příčiny
Označ čekání na člověka, frontu CI, pomalý nástroj, nedostatek CPU či RAM, chybějící přístup a práci opakovanou po chybě. Změř uplynulý čas a dobu práce zvlášť. Nejsou-li časové údaje k dispozici, nehádej. Sleduj četnost i dopad. Jedna dlouhá kompilace je něco jiného než deset zbytečných restartů denně.

### Od jednoho stroje k více
Začni jedním projektem a několika záznamy. Pak porovnej jen schválené stroje a účty. Eviduj, co v datech chybí. U originálů nastav dobu uchování podle citlivosti, ne podle toho, kolik se jich vejde na disk.

> Výstup: tři opakované překážky, důkaz, navržená oprava a způsob, jak poznat zlepšení.

## Selhání přenes do zkušebny

Z logu zjistím, jak agent minul chybu. Z opakovatelného případu poznám, jestli jsme ji opravili v jeho pracovním postupu.

### Zachyť verze, ne interní text
Zapiš commit, model a nastavení, použité nástroje a jejich rozhraní, zapnuté dovednosti a pořadí projektových pokynů. Uchovej verzi vlastních pokynů, třeba AGENTS.md nebo CLAUDE.md. U poskytovatele, jehož interní instrukce nejsou dostupné, zaznamenej verzi prostředí a tuto mezeru. Nikam nekopíruj přihlašovací údaje ani neveřejné instrukce.

### Postav nejmenší věrnou scénu
Vytvoř smyšlený soubor, výchozí stav a jednu odpověď nástroje, na které se chyba láme. Uveď, co běží skutečně a co je náhražka. Jestli zkoušíš registraci nástroje nebo výběr dovednosti, spusť stejný typ agenta v odděleném testovacím prostředí. Samotný test odpovědi v chatu tu chybu neověří.

### Ukaž chybu dvakrát
Nejdřív zopakuj selhání se starou konfigurací. Pak změň jednu věc. Pusť rozbitý i správný případ a aspoň jeden nový vstup. Zapisuj důkazy stejně u obou revizí. V repozitáři nech smyšlená data, příkaz a hodnoticí pravidlo.

> Praktický začátek: dvojice souborů ze strany 47. Vadný export ztratí jeden bajt; správný soubor nesmí být označen jako vadný.

## Levnější nastavení si musí místo zasloužit

Silnější model může najít chybu, kterou levnější přehlédne. To neznamená, že ho potřebuju na každou změnu popisku.

### Vyber různé úlohy
Vezmi třeba deset minulých úloh: běžnou změnu, problém napříč moduly, nejasnou regresi i ověřování výstupu. Z nich připrav očištěné případy. Předem stanov, které chyby jsou nepřijatelné. Hodnoť funkční výsledek a důkaz, ne délku odpovědi.

### Změň jen jednu věc
Nejdřív porovnej dvě úrovně uvažování stejného modelu se stejnými nástroji a vstupem. Použij nové relace, opakuj běhy a měř úspěšnost, čekání, počet pokusů a cenu tam, kde ji dokážeš zjistit. Potom zkrať kontext v samostatném pokusu. Zopakuj měření i na případech, na kterých ses neučil.

### Šetři čas i kontext
Před čištěním cache zjisti, jestli čekáš na nástroj, nebo platíš za opakované načtení kontextu. Studený a teplý běh srovnávej zvlášť. Limity a čas uchování cache se mění mezi nástroji, tarify a dny. Nepřeváděj zůstatek předplatného na domnělou cenu API.

> Levnější volbu nasaď jen tam, kde výsledek neklesl pod domluvenou mez. Při změně modelu nebo nástroje runbook znovu ověř.

## Delší práce potřebuje konec

Úprava jedné podmínky nemusí běžet hodinu. Výzkum, proč aplikace přenáší tolik dat, už může mít několik samostatných pokusů.

### Zadej výsledek, ne počet hodin
Změř počet přenesených bajtů při otevření stejného vlákna na mobilu. Zkus ho snížit o polovinu bez zhoršení čerstvosti dat nebo odezvy. Uveď revizi, scénář, vzorek, výchozí hodnotu a skutečnou změnu. Odmítnutý pokus se zdůvodněním má taky hodnotu.

### Rozděl možnosti, ne jeden soubor
Koordinátor navrhne samostatné pokusy, přidělí vlastníky a označí PR společným štítkem. Pokusy o stejnou část nejprve porovná; neotvírá tři konkurenční PR. Každý kus musí jít ověřit, sloučit nebo vrátit zvlášť. Slučování není automatická součást experimentu.

### Dej agentovi brzdu
Stanov čas s pásmem, maximální souběh, počet pokusů a povolené prostředky. Pokud nástroj umí časově omezený běh, nastav skutečný limit. Po vypršení ulož výsledek a ukonči nové pokusy. Pokud agent jen opakuje hotovou kontrolu, další kolo nepomůže. /goal má smysl jen tam, kde umíš definovat ověřitelný konec.

> Výsledek nemusí dosáhnout cíle. Předej nejlepší ověřený pokus, jeho cenu a důvod, proč se dál nevyplatí pokračovat.

## Když jeden počítač nestačí

Než přesunu práci jinam, ověřím, co ji opravdu zpomaluje. Na síťový dotaz nepomůže více CPU. Dva současné buildy mohou naopak udělat oba pomalejší.

### Udělej rozpis kapacity
Pro jednu typickou práci změř špičku RAM, CPU, využití disku a čas. Omez počet souběžných úloh tak, aby zůstalo místo na další práci i úklid. Máš-li další schválený stroj, vyzkoušej tam nejdřív jeden reprodukovatelný běh. Zapiš omezení přístupu a náklady; další kapacitu nepřidávej bez souhlasu.

### Přenes podmínky zkoušky
Na povoleném stroji použij stejný commit, verzi nástrojů a očištěný snapshot. Společná sada vstupů je jen ke čtení; každý agent pracuje v oddělené kopii. Odděl porty, databáze a výstupy. Pokud data nesmí zůstat mimo původní stroj, použij schválenou náhradu nebo úlohu nepřesouvej.

### Zachovej jednu evidenci
Koordinátor vede tabulku úkol, stroj, větev, stav, důkaz a další krok. SSH nebo cloud je jen způsob spuštění. Výsledek musí jít zopakovat bez přístupu k původnímu vláknu. Po běhu ukliď jen dočasné prostředky, které patří dané práci.

> Když práce stojí, zjisti nejdřív, jestli chybí kapacita, vstup, rozhodnutí nebo oprávnění. Přesun vyřeší jen první z nich.

## Druhý posudek, ne druhý souhlas

Autor říká, že export funguje. Druhý model může dát stejnou odpověď, protože dostal stejnou domněnku.

### Začni bez závěru autora
Předej stejný commit, scénář, očekávaný výstup a příkazy ke spuštění. Jednoho posuzovatele požádej o regresi, druhého o jednodušší řešení. U rizikové změny vyžaduj skutečný běh v čistém prostředí. Pokud má posuzovatel jen diff, ať to výslovně napíše.

### Neshodu proměň v test
Je soubor po úpravě vstupu pořád starý? Ve třech krocích to ověř přímo v aplikaci. Autor může dodat chybějící návod. Posuzovatel zopakuje test na posledním commitu a uvede konkrétní výsledek. Po třech kolech zbývající spor předej člověku.

### Rozlišuj stav vlákna a stav práce
Běžící vlákno nech pracovat; to, které čeká, připni jen když blokuje další krok. Co teď nepomůže, odlož na konkrétní událost. Při návratu požádej o revizi, poslední ověřený výsledek a otevřené rozhodnutí. Automatické skrytí po mergi nesmí schovat kontrolu vydání.

> Modely se doplňují. Shoda více modelů nevynahradí chybějící důkaz ani povinné lidské schválení.

## Od stavu PR k dalšímu kroku

PR je bez konfliktu, ale tlačítko ke sloučení pořád nejde použít. Nejprve zjisti, která podmínka chybí.

### Přečti stav a ověř revizi
Poznamenej cílovou větev a SHA posledního commitu. V GitHubu otevři přehled sloučení a povinné kontroly. Na terminálu stejný přehled nabídnou gh pr view a gh pr checks; příkazy jsou ve zdrojích doplňku. Pokud GitHub výsledek ještě počítá, chvíli počkej a načti stav znovu. Bezkonfliktnost není totéž co připravenost.

### Oprav příčinu, ne zelenou ikonu
Konflikt vyřeš podle pravidel větve a znovu testuj. Chybějící kontrolu dohledávej podle názvu, commitu a spouštěče. Pokud má repo frontu, musí požadované kontroly běžet i nad kombinovanou revizí. Selhání, které se opakuje jen občas, zachyť s logem; neopakuj celý běh naslepo, dokud náhodou nezezelená.

### Předej přesný blokátor
Při nové revizi ověř výsledky i platnost schválení znovu. Pokud čekáš na vlastníka kódu nebo rozhodnutí o nasazení, řekni koho a kvůli čemu. Nepoužívej administrátorskou výjimku jako náhradu povinné kontroly.

> Ověřená revize, výsledek testu, stav pravidel a oprávnění ke sloučení patří do jednoho krátkého předání.

## Audit není hromadné mazání

Agent našel tisíc řádků, které vypadají zbytečně. Počet není důkaz, že je bezpečné je odstranit.

### Audituj ve čtecím režimu
Nech označit konkrétní abstrahovaný kód bez užitku, zdvojenou logiku, nevyužité konfigurační přepínače nebo testy, které opakují stejný kontrakt. U každého nálezu chceš umístění, pozorovaný dopad a možnost ověření. U starých issues hledej opravný commit nebo reprodukci na podporované verzi, ne procento k zavření.

### Vyzkoušej malý řez
Nejdřív vyber jeden souvislý případ. Před odstraněním testu úmyslně poruš chráněné chování v místní kopii a ověř, že jiný test závadu zachytí. Dlouho zelený test může pořád hlídat důležitou hranici. Pokud důkaz chybí, test nech.

### Přepis jako měřený pokus
Chceš porovnat jiný jazyk nebo architekturu? Nejdřív přenes testy viditelného chování. V oddělené větvi přepiš jen malou část a změř stejný vstup, výkon, paměť, čas sestavení a náklady na údržbu. Bez předem dohodnutého zisku ponech původní řešení.

> Nejlepší výsledek auditu nemusí být commit. Může to být krátký seznam změn, které se nevyplatí dělat.
