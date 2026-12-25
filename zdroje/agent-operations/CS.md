# Každodenní provoz s agenty

## Odložené vlákno může dál pracovat

V T3 Code jsou tři různé způsoby, jak uklidit vlákno. Jen podle toho, že zmizelo z očí, nepoznáš, jestli ještě něco dělá.

### Snooze schová, ale nezastaví
Odlož vlákno na dobu, kdy se k němu chceš vrátit. Práce může běžet dál. Otázka, chyba nebo žádost o schválení ho může vrátit dřív. Pokud chceš zastavit příkaz nebo omezit náklady, použij zastavení práce, ne odložení.

### Settle ukončí práci pro tuto chvíli
Hotové vlákno přesuň do Settled: zůstane dohledatelné a nová zpráva ho může znovu aktivovat. Nejdřív si ulož PR, výsledek a zbývající kontrolu nasazení. Podle nastavení mohou při uzavření skončit nečinné terminály a některé projektové akce. Automatické uzavření po mergi není důkaz vydání.

### Archive je silnější
Archivované vlákno se běžně nenajde v seznamu ani vyhledávání a do obnovení nepřijímá nové zprávy. Nepoužívej ho pro vlákno, na které má dále psát naplánovaná úloha. Před archivací ověř, že skončili i delegáti a nečeká se na žádné rozhodnutí.

> Prakticky: Nech Working mimo pozornost, připni jednu blokující věc a po dokončení ulož důkaz. Nezaměňuj pořádek v seznamu za zastavení práce.

## Kdo odpovídá na žádost podřízeného

Delegát vypadá jako další vlákno. To ale neznamená, že se v každém nástroji chová jako samostatný chat.

### Dva druhy delegování
T3 Code může založit vlastní delegované vlákno, například v oddělené worktree na jiném schváleném stroji. Můžeš s ním mluvit přímo a žádost může být vidět i u rodiče. Nativní podřízený agent poskytovatele je v T3 Code jen ke čtení; další pokyn mu předej přes rodičovské vlákno.

### Vyber místo podle důkazu
Statické čtení zvládne jiný stroj, ale test zobrazení nebo lokální integrace potřebuje odpovídající prostředí. Než využiješ jiného poskytovatele, zkontroluj, která data smí opustit původní prostředí. Dva lidé nebo agenti nemají bez domluvy upravovat stejnou kopii.

### Udělej zkoušku před velkou akcí
Deleguj malý úkol bez zápisu. Ověř, kde vidíš stav a výsledek, kde se objeví žádost a kam patří odpověď. Potom zkus práci v samostatné worktree a ukaž její větev i adresář. Nezavírej rodiče, dokud delegát ještě potřebuje rozhodnutí.

> Rodiči se vrací důkaz a překážka, ne kopie každé průběžné zprávy.

## Jeden spouštěč projektu místo deseti pokynů

Podruhé se pokazilo spouštění dev serveru. Místo nové odrážky do každého promptu udělej jeden spouštěč, který funguje i v čisté kopii.

### Odděl přípravu, start, test a úklid
Uveď přesný příkaz, platformu a kde čekáš výsledek. Zvol lokální testovací data, která lze po běhu zahodit. Při startu zapiš port, cestu a identifikátor procesu. Při úklidu zastav jen tento proces a ověř, že druhá instance běží dál.

### V T3 Code dej akci k projektu
Dokumentace umožňuje sdílet projektové akce v t3.json. Ulož do něj bezpečné příkazy a předvolby, ne klíče a párovací údaje. Vlastní vytváření a rušení worktree vyžaduje potvrzení příkazů. Než spustíš akci napsanou někým jiným, přečti, co dělá. Není to jen popisek v nastavení.

### Ověř správný náhled
Náhled zobrazuje jednu adresu. Než ho dáš reviewerovi, porovnej port, instanci a revizi. Při práci z mobilu nepředpokládej, že odkaz na localhost ukazuje na stroj, na kterém běží aplikace. Použij schválený náhled a žádný přístupový token nevkládej do veřejného PR.

> Cvičení: Otevři dvě instance a zastav první. Druhá musí pořád běžet. Náhled nepřepínej, dokud nevíš, jakou verzi ukazuje.

## Aktuální stav ověř na zdroji

Minule byl PR blokovaný. V paměti zůstala věta, která dnes zní jako trvalé pravidlo.

### Rozděl informace podle životnosti
Konvence, které mají platit pro všechny, patří do verzovaných pokynů nebo testu. Vyřešená architektonická volba patří k místu v projektu, kde dává smysl. Průběžný stav má odkaz na PR, verzi a čas. Osobní preference patří mimo repo, jen pokud je užitečné je dál používat.

### Zkontroluj, co se skutečně načetlo
V čistém vlákně zadej stejný úkol. Ověř, zda agent našel správnou verzi pravidla a aktuální důkaz, místo aby použil staré tvrzení. Když výsledek kazí automatická paměť, porovnej běh se stejnými povolenými zdroji a bez této vrstvy. Neslibuj, že vypnutí jedné funkce smaže historii.

### Oprav příčinu, ne jen připomínku
Zopakuj stejnou chybu na čisté kopii. Pokud chybí jednoduchý příkaz, oprav příkaz. Pro záměnu podobných pojmů přidej příklad ke slovníku. Pro regresi napiš test. Dodatečnou paměť používej jen tam, kde tomu žádné spolehlivější místo neslouží.

> Dřívější zpráva vysvětluje rozhodnutí. Zda se dá dnes sloučit, ověřuješ na aktuálním PR.

## Cena jednoho přijatého výsledku

Rychlý model může ušetřit čas při prvním pokusu a přidat práci při opravách. Počet utracených tokenů sám o sobě neříká, co se vyplatí.

### Počítej s celým pokusem
U stejného problému zaznamenej počet běhů, dobu nástroje, čas člověka, výsledek testu a čas do přijetí změny. U měřené API spotřeby odděl běžný vstup, výstup a cache podle toho, co API skutečně vykazuje. Host, prohlížeč a CI jsou jiné náklady než inference.

### Přepočítej jen to, co znáš
U paušálu měř třeba podíl limitu, ne vymyšlenou cenu za milion tokenů. U testu v API měř skutečnou cenu v daném tarifu. Nepřeváděj lidem výkon jednoho modelu nebo laboratorní benchmark na náklady jejich práce.

### Využij nejdřív levný důkaz
Jednou nastav měření, ověř stejný vstup a až potom vyzkoušej jiné nastavení. Levnější je i odstranit minutu z každého volání nástroje. Víc výpočetního času povol jen tehdy, když přináší nové výsledky, ne zvyšuje počet opakovaných kontrol.

> Příklad: Přímý běh, opakování a review sečti za celý úkol. Výsledek bez použitelného důkazu vykazuj jako nepřijatý pokus.

## Piš stav pro člověka, který nevidí výpis nástroje

V jednom nástroji vidíš terminál, v jiném zůstane výpis sbalený. Agent může napsat hotovo, protože předpokládá, že důkaz vidíš.

### Důkaz předej ve zprávě
Ukonči práci krátkým výsledkem, revizí, příkazem a tím, co příkaz skutečně vrátil. Pokud výsledek leží v souboru, uveď správnou cestu nebo schválený odkaz. Dlouhý log nech přístupný zvlášť. Neuváděj citlivé argumenty ani výstup, který uživatel nemá dostat.

### Ozvi se při změně rozhodnutí
Na začátku delšího běhu stačí krátká orientace. Uprostřed se ozvi, když chybí vstup, potřebuješ souhlas, mění se riziko nebo dokáže uživatel něco udělat. Při běžném běhu nech vlákno pracovat. Stav je užitečný, jen když mění další krok.

### Zkus to i bez rozbalených logů
Schovej výpisy a dej kolegovi pouze předání. Ať zkusí najít artefakt, zopakovat kontrolu a říct, co ještě chybí. Pokud to nedokáže, neopravuj délku zprávy naslepo; doplň jednu věc, kterou potřeboval.

> Nepiš jen test prošel. Napiš co se spustilo, na jaké revizi a jaký pozorovaný výsledek to potvrdil.
