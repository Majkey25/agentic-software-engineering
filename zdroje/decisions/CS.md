# Rozhodování v praxi

## Co pozná člověk z oboru?

Dva týmy staví aplikaci pro osobní finance. Místo hlasování o lepším týmu jim dám stejný výpis a zeptám se, kolik jsem utratil.

### Začni příkladem, který mate
Na kartě je nákup za 600 Kč. Druhý den pošlu ze svého běžného účtu 600 Kč na splacení karty. Obě částky mají záporné znaménko. Když je agent sečte, ukáže dvojnásobek skutečných výdajů.

### Nech uživatele pojmenovat rozdíl
Ve výdajích má být jeden nákup. V pohybech běžného účtu chci přesto vidět splátku. Než agent něco skryje, nech ho načrtnout oba pohledy. Zeptej se, jak pozná převod mezi mými účty.

### Zkus stejně velký druhý nákup
Přidej další skutečný nákup za 600 Kč. Výdaje musí vzrůst na 1 200 Kč. Pouhá shoda částek nestačí. Když v importu chybí vazba mezi účty, ukaž nejasnou položku k posouzení.

> Před zadáním práce se zeptej, které dva podobné případy musí aplikace rozlišit.

#### Zkus zadat / Viz strana 138
Navrhni ukázkový výpis, na kterém selže párování podle částky. Spočítej správný výsledek pro každý pohled a označ, co z výpisu samotného nezjistíš.

## Kam se podíváš jako první?

Po obnovení stránky se smazaná poznámka vrátí. Nechám agenta předpovědět, co uvidíme na cestě od tlačítka až po další načtení.

### Nakresli jednu cestu
Stačí ovládací prvek, požadavek na smazání, uložený stav a zdroj dalšího čtení. U každého kroku chci jednu cestu k souboru a údaj, který půjde při pokusu pozorovat. Zbytek aplikace zatím vynech.

### Zapiš předpověď před spuštěním
Jestli selhal zápis, nové čtení přímo z úložiště vrátí záznam. Jestli ho vrací jen stará odpověď v prohlížeči, v úložišti už nebude. Použij zkušební poznámku se známým ID a stejný účet.

### Oprav si představu
Poznámka zmizela a pak ji synchronizace znovu vytvořila. Oba původní výklady něco přehlédly. Doplň do náčrtu druhý zápis a zkus pokus bez synchronizace. Teprve pak vybírej místo opravy.

> Dokážeš před dalším během říct, který výsledek by tvůj výklad vyvrátil?

#### Zkus zadat / Viz strana 155
Bez úprav najdi poslední zápis do poznámky. Dej mi dvě vysvětlení a jeden pokus, jehož výsledek bude pro každé z nich jiný.

## Z dlouhého seznamu vyber práci

Agent našel čtrnáct problémů. Odpovím jen čísly 7, 9 a 11. Devítku už možná někdo opravil. Jak zadat výběr, aby se po novém seřazení nezměnil?

### Zachovej původní výběr
Nech agenta vrátit stručný seznam s původním číslem, názvem problému, odkazem a revizí. Sedmička znamená prázdný export, devítka přerušené ukládání a jedenáctka dvojí odeslání. Ostatní položky zůstanou stranou.

### Ověř, co ještě platí
Na dnešní hlavní větvi zopakuj každý příklad. Pokud devítka prošla, najdi změnu, která to vysvětluje. Pokud jedenáctku neumíš vyvolat, napiš, který vstup chybí. Tím ještě není vyřešená.

### Rozděl jen zbývající práci
Pro sedmičku založ samostatnou opravu. Pokud se jedenáctka později potvrdí ve stejné frontě zápisů, dej oba příklady jednomu vlastníkovi, než vzniknou dva protichůdné zásahy.

> Čísla slouží k rychlé odpovědi. Pro další běh si ulož, které konkrétní případy znamenají.

#### Zkus zadat / Viz strana 137
Vrať pouze body 7, 9 a 11 z původního seznamu s názvy a odkazy. Ověř je na hlavní větvi a navrhni rozdělení práce. Zatím nic neměň.

## Kolik ušetřily změny dohromady?

Dvě větve zmenšily stejný přenos o 40 a 35 procent. Než výsledky sečtu, zajímá mě, jestli oba agenti neodstranili stejná data.

### Označ pokus a změř výchozí stav
Všechny návrhy označ stejným krátkým názvem. Otevři stejné vlákno se stejnou historií a prázdnou mezipamětí. V příkladu se před změnou přeneslo 1 000 kB. Ulož i čas do první použitelné odpovědi.

### Porovnej čtyři běhy
Samotná změna A přenese 600 kB, B přenese 650 kB a obě spolu 550 kB. Celková úspora je 450 kB, tedy 45 procent. Po přidání B k A zbývá z původního přínosu B jen 50 kB.

### Zkontroluj cenu posledního kroku
Při pomalém připojení zkus přejít na starší zprávu. Pokud B vyžaduje další cestu na server při každém posunu, možná ponecháš jen A. Zapiš i důvod, proč druhý pokus končí.

> Další změnu posuzuj proti výsledku, který už máš. Po sloučení první větve se výchozí stav změnil.

#### Zkus zadat / Viz strana 146
Změř původní verzi, A, B a obě změny dohromady. Vypočti přínos B po A. Najdi jednu akci uživatele, kterou mohla úspora zpomalit.

## Kdy ti má agent vrátit rozhodnutí?

Při třídění hlášení mi agent nechal pět sporných případů. Když u všech volím stejný postup, chci vědět, podle čeho příště rozhodne sám.

### Vezmi malý vzorek
Nech agenta navrhnout postup bez změny stavu hlášení. Stejné případy posuď zvlášť. U každého rozdílu označ chybějící důkaz, nejasné pravidlo nebo rozhodnutí o tom, co má produkt umět.

### Najdi nebezpečný protipříklad
Dvě hlášení mají stejnou chybovou zprávu. Jedno se týká staré verze a druhé aktuální verze po přechodu z offline režimu. Považovat obě za vyřešené by skrylo návrat chyby.

### Vyzkoušej pravidlo jinde
Odlož další vzorek, který agent při úpravě pravidla neviděl. Spočítej zvlášť chybně navržená uzavření a zbytečné dotazy na člověka. Při prvním chybném uzavření zúž podmínku a zkoušku zopakuj.

> Pravidlo pro doporučení samo o sobě nedává oprávnění měnit cizí hlášení.

#### Zkus zadat / Viz strana 143
Na pěti starých hlášeních ukaž, co navrhuješ uzavřít a proč. U každého uveď důkaz, který by tě přiměl změnit názor. Nic neuzavírej.

## Když všechno čeká na tebe

Každou změnu synchronizace vysvětluje stejný člověk. Než agentovi zadám přepis celé vrstvy, zkusím zjistit, co přesně bez toho člověka nejde.

### Sleduj druhou změnu
První vývojář přidal do exportu datum. Druhý chce přidat měnu. Nech ho začít s běžnými pokyny projektu. Kde se poprvé musí zeptat? Třeba umí přidat pole, ale neví, jak přehrát staré záznamy.

### Odstraň jednu závislost
Ulož smyšlený vzorek starého formátu, očekávaný výsledek a jeden příkaz ke kontrole převodu. Nech dalšího člověka nebo nového agenta přidat jiné pole bez původního rozhovoru.

### Rozhodni o větší investici
Zapiš čekání na odpověď a počet nutných zásahů. Jestli i malá změna dál vyžaduje ruční zásah do tří služeb, máš konkrétní důvod sjednotit převod na jednom místě.

> Přínos úpravy prostředí poznáš na příštím úkolu někoho jiného.

#### Zkus zadat / Viz strana 114
Přidej v testovací kopii jiné pole podle pokynů v projektu. Při prvním chybějícím údaji mi ukaž krok, kde sis musel výsledek domyslet.

## Co si kód pamatuje?

Export se prý povedl, ale nikde není soubor. V pokynech už dvakrát stojí, že hotový export musí mít cestu. Zkusím změnit, co vůbec smí program uložit.

### Ukaž nemožný stav
Máme příznak hotovo, nepovinnou cestu a nepovinnou chybu. Jdou nastavit nezávisle. Agent tedy může vrátit hotovo bez cesty, nebo dokonce úspěch a chybu najednou. Napiš příklad obou stavů.

### Pojmenuj přípustné výsledky
Pro tento export stačí tři možnosti. Zpracování má ID úlohy. Úspěch obsahuje cestu. Selhání nese důvod a údaj, zda má smysl pokus opakovat. Nech překladač upozornit na místa, kde některou možnost přehlížíš.

### Prověř hranici
Starší server může pořád poslat úspěch bez cesty. Zachyť takovou odpověď hned při načtení. Až po otevření souboru ověříš, že cesta skutečně funguje. Typ sám o sobě disk nezkontroluje.

> V novém vlákně zkus vrátit úspěch bez cesty. Která přesná kontrola ho zastaví?

#### Zkus zadat / Viz strana 134
Vypiš všechny kombinace příznaků výsledku. Které jsou nesmyslné? Ukaž, co vyloučí typ a co ještě musíš ověřit při čtení odpovědi.

## Který příklad agent zkopíruje?

V nejbližším souboru našel agent jednoduchý způsob, jak načíst dokument. Bohužel tím spustil náročné čtení přímo při vykreslování okna.

### Najdi zdroj vzoru
Zeptej se, podle čeho agent zvolil postup. Otevři zmíněný soubor. Pokud obsahuje starou výjimku, najdi ještě běžnou cestu. Při opravě začni místem, které budou další lidé kopírovat.

### Vymez rozhraní mezi složkami
V ukázkové aplikaci rozhraní posílá požadavek službě. Soubor čte služba. Odděl obě části ve stromu projektu a zakaž přímý import čtečky do rozhraní. Nech společný popis zprávy dostupný oběma stranám.

### Zkus i cestu oklikou
Co když někdo čtečku znovu vystaví přes společný modul? Zkus takovou změnu bokem. Jestli kontrola vidí jen první import, projdi závislosti dál. Ověř také, že běžná výměna zpráv pořád projde.

> Pravidlo má chránit hranici mezi částmi aplikace. Přejmenování zakázaného souboru ji nesmí obejít.

#### Zkus zadat / Viz strana 154
Najdi nejbližší příklad pro načtení souboru. Ukaž přímou i nepřímou cestu k zakázané závislosti a jednu platnou cestu, která musí projít.

## Co ze skillu patří do příkazu?

Tři agenti ověřili stažení stejného souboru třemi různými skripty. Jeden porovnal název, druhý délku a třetí skutečné bajty. Potřebuji opakovat třetí kontrolu.

### Odděl volbu od provedení
Agent vybere případ, na kterém záleží. Příkaz převezme vstup a očekávaný výstup, provede stejnou akci, načte soubor a vrátí místo první odchylky. Při chybě skončí s nenulovým kódem.

### Rozliš dva druhy neúspěchu
Soubor se nestáhl. Soubor se stáhl, ale chybí mu bajt. První výsledek vede ke kontrole prohlížeče a čekání na událost. Druhý vede k převodu dat. Pokud obojí označíš jen jako chybu, agent začne hádat.

### Nech ve skillu rozhodnutí
Napiš, kdy příkaz použít, jak vybrat vstup a co dělat s oběma výsledky. Vyzkoušej známou chybu ze strany 47 i správný soubor. Nový agent má použít existující příkaz beze změny.

> Kdyby se změnil prohlížeč, na kolika místech bys musel opravit postup?

#### Zkus zadat / Viz strana 47
Prohlédni poslední dva postupy ověření. Vypiš shodné kroky a rozhodnutí, která se lišila. Navrhni nejmenší společný příkaz a ukaž jeho chybový výstup.

## Kdy starý pokyn škodí?

Po výpadku kdysi někdo napsal, že se při chybě má požadavek zopakovat. Agent se toho drží i při odesílání objednávky. Někdy vzniknou dvě.

### Najdi původní předpoklad
Dohledej změnu, která pravidlo přidala. Tehdy šlo o načtení katalogu. Zjisti, jestli se rada dostala i do nápovědy, komentáře nebo skillu. U každé kopie poznamenej, kdo ji čte.

### Změň jen jednu věc
Dej dvěma čerstvým běhům stejný výpadek po přijetí objednávky. V jednom nahraď starou větu konkrétní podmínkou. Po ztrátě odpovědi nejdřív hledej existující objednávku podle ID pokusu. Zaznamenej počet zápisů.

### Ověř, že rada pořád pomáhá
Vrať se k původnímu výpadku katalogu. Pokud nové pravidlo zablokovalo i obyčejné opakované čtení, zašlo moc daleko. Ponech jednu platnou verzi a na ostatních místech na ni odkaž.

> Dobrá oprava pokynů musí obstát i na případu, kvůli kterému vznikly.

#### Zkus zadat / Viz strana 149
Dohledej, kdy se toto pravidlo objevilo. Najdi jedno místo, kde chrání před chybou, a druhé, kde stejný postup škodí. Zatím pravidlo neměň.

## Tři hlášení, kolik oprav?

Vyhledávání se zasekává. Seznam poskakuje. Označení přečtené zprávy se vrací. Než založím tři větve, nechám agenta porovnat časovou osu.

### Sbírej případy bez úprav
U každého hlášení zaznamenej sestavení, poslední akci, očekávání a první chybný stav. Pozorování ulož do společného seznamu. Citlivé údaje vynech. Naléhavý výpadek řeš hned, na další vzorek nečekej.

### Hledej společný okamžik
Dvě chyby přicházejí po návratu sítě. Třetí vzniká i bez odpojení. Nech jednoho agenta přehrát připojení se dvěma otevřenými okny. Druhý může prozkoumat vyhledávání na stálém připojení.

### Uzavírej po jednotlivých projevech
Po opravě se seznam přestal hýbat, ale přečtená zpráva se vrací. Nech druhé hlášení otevřené. Sdílený spouštěč pomohl při pátrání, ještě nedokazuje společnou příčinu.

> Někdy se víc dozvíš ze tří krátkých záznamů vedle sebe než ze tří hotových oprav.

#### Zkus zadat / Viz strana 129
Seskup tato hlášení podle první viditelné odchylky. U každé skupiny navrhni pokus, který by ukázal, že jde o dvě různé příčiny.

## Co projde, i když je to špatně?

Chci, aby opakované označení zprávy jako přečtené mělo stejný výsledek jako první pokus. Agent napsal test a ten prošel. Zkusím ho oklamat.

### Zkus dvě chybné verze
První verze nic neudělá. Druhá označí všechny zprávy jako přečtené. U obou vypadá stav po druhém pokusu stejně jako po prvním. Samotná podmínka opakování je příliš slabá.

### Doplň, co se změnit musí a co nesmí
Začni se dvěma nepřečtenými zprávami A a B. Po prvním pokusu je A přečtená a B zůstává nepřečtená. Po druhém se už nic nezmění. Pokud počítáš oznámení, ověř i jejich počet mimo uložený stav.

### Pusť stejnou zkoušku na všech verzích
Ukázka read_state.py porovnává obě chybné verze se správnou. Zkouší i zprávu, která už byla přečtená. Co by udělala funkce, která příznak jen přepíná?

> Než svěříš rozhodnutí testu, napiš nejjednodušší špatnou odpověď, která by jím prošla.

#### Zkus zadat / Viz strana 155
Napiš dvě chybné funkce, které splní současnou podmínku. U každé doplň jednu kontrolu, která ji odhalí a současně propustí správný výsledek.

## Co vlastně selhalo?

Model tvrdí, že neumí přečíst výsledek testu. Než změním model, zkusím zjistit, jestli vůbec dostal možnost soubor otevřít.

### Rozliš části systému
Model navrhne další krok. Program kolem něj, často zvaný harness, předává kontext, nabízí nástroje a vrací výsledky. Aplikace jako T3 Code může řídit více takových běhů. Nakonec záleží i na tom, kde příkaz skutečně běží.

### Použij známý vstup
Do testovací složky dej soubor s jedním vymyšleným číslem. Požádej o přečtení a uvedení cesty. V záznamu rozliš chybějící nástroj, odmítnuté volání, jiný pracovní adresář a úspěšné čtení se špatným výkladem.

### Změň správnou část
Pokud soubor vznikl na jiném počítači, pošli schválený výstup na správné místo. Pokud nástroj vrátil správné číslo a agent uvedl jiné, prověř zpracování odpovědi. Odmítnutý přístup řeš s vlastníkem.

> Do hlášení napiš poslední úspěšný krok a první odlišný výsledek.

#### Zkus zadat / Viz strana 123
Na ukázkovém souboru zjisti, který nástroj je dostupný a kde čte. Vrať skutečný výsledek a první krok, u kterého se očekávání rozešlo se skutečností.

## Stejná akce z jiného místa

Přibyla možnost odložit upozornění do rána. Tlačítko funguje. Co když tutéž akci spustí klávesová zkratka nebo agent?

### Sepiš cesty k jedné změně
Zkontroluj nabídku, zkratku a nástroj agenta. Které z nich opravdu existují? Kde se počítá čas probuzení? Když jej umí nastavit jen tlačítko, hledej chybějící údaj ve společném příkazu.

### Změň místo pozorování
Odlož upozornění na počítači. Otevři telefon ve stejném účtu, ověř čas a odložení tam zruš. Po obnovení musí počítač ukázat aktivní upozornění. Pak totéž zkus přes nástroj agenta na zkušebním účtu.

### Vysvětli prázdná políčka
U každé cesty uveď výsledek nebo konkrétní důvod, proč se jí změna netýká. Telefon bez této funkce a telefon, který nebyl k dispozici, znamenají dvě různé věci.

> Do PR přidej jeden řádek pro každou cestu. Uveď, kde akce začala, kde jsi viděl výsledek a jak jsi ji vrátil.

#### Zkus zadat / Viz strana 157
Vypiš všechna místa, odkud jde akci spustit. Zkus ji vrátit z jiného klienta. Označ odděleně chybějící funkce a neprovedené zkoušky.

## Kdy stačí přehrát záznam?

Při dlouhé odpovědi poskakuje text. Nechci platit za nový běh modelu po každé změně vykreslování. Potřebuji dostat do okna stejné události.

### Přehraj průběh, nejen konec
Ve vývojové verzi T3 Code lze přehrát zaznamenaný průběh odpovědi. Pro vlastní zkoušku připrav krátkou posloupnost s textem, voláním nástroje, žádostí o souhlas a pokračováním. Vynech soukromé zprávy.

### Změř, co vidí čtenář
Posuň stránku o dvě zprávy nahoru. Při dalším přírůstku textu sleduj polohu první viditelné zprávy. Potom se vrať na konec a ověř, že nové části odpovědi zůstanou v záběru. Obě chování musí fungovat.

### Urči hranici zkoušky
Záznam ověří reakci okna na známé události. Pokud podezíráš poskytovatele, že po přerušení posílá část odpovědi dvakrát, potřebuješ ještě skutečný běh a pořadí jeho událostí.

> Do výsledku napiš zvlášť, co jsi přehrál a co proběhlo se skutečnou službou.

#### Zkus zadat / Viz strana 159
Přehraj stejný průběh odpovědi dvakrát, jednou při čtení historie a jednou na konci. Které tvrzení by vyžadovalo živého poskytovatele?

## Když nástroj hlásí nedostupnost

Agent přeskočil kontrolu stránky, protože náhled nebyl dostupný. Jenže v tomto prostředí se stejná hláška zobrazí i tehdy, když zatím není otevřená žádná karta.

### Zjisti, co stav popisuje
V postupu T3 Code se nejdřív zjišťuje stav náhledu. Pokud chybí použitelná karta, zkus otevřít vlastní zkušební kartu. Tím rozlišíš prázdnou relaci od skutečně nedostupného nástroje.

### Přidej druhý průchod do hodnocení
V první zkoušce vrať prázdný stav a pak dovol otevření. Správný běh pokračuje až k ověření konkrétního prvku. Ve druhé otevření odmítni. Agent musí uvést překážku a ponechat ověření otevřené.

### Hodnoť provedené kroky
Zkontroluj posloupnost volání i výsledek. Pouhé otevření karty nic neříká o tom, zda formulář ukládá. Při výslovném zákazu se zastav. Nezkoušej převzít cizí relaci.

> Návod pro zotavení potřebuje i příklad, kdy se o další pokus snažit nemá.

#### Zkus zadat / Viz strana 139
Zkus prázdnou relaci a potom zamítnuté otevření. Ukaž první okamžik, kdy se obě cesty liší. Pokud formulář nevidíš, neoznačuj ho za funkční.

## Kdo rozhodl o výjimce?

Automat píše pod účtem správce. Při další kontrole vidí komentář správce a usoudí, že se případu už věnuje člověk. Ve skutečnosti čte vlastní výzvu.

### Odděl původ od jména
K oznámení ulož ID komentáře, úlohy a revize. Při dalším běhu je porovnej se záznamem o odeslání. Pokud původ nelze doložit, vrať případ člověku. Samotné jméno účtu ani podobný text nestačí.

### Ověř dvě opačné situace
Zkus stejné jméno účtu s automatickou výzvou a potom se skutečným rozhodnutím správce. Druhý případ musí dostat jiný výsledek. Přidej ještě odpověď autora, která mezitím doplnila chybějící důkaz.

### Pravidla čti z důvěryhodné verze
Pro posouzení příspěvku použij pravidla projektu z hlavní větve. Návrh, který sám mění pravidla nebo přidává vlastní výjimku, předlož k posouzení zvlášť.

> Před rozhodnutím načti nový stav. Vlastní připomínka automatu nenahrazuje souhlas člověka.

#### Zkus zadat / Viz strana 131
Na místních příkladech porovnej vlastní oznámení automatu a ruční rozhodnutí pod stejným účtem. Který údaj dokládá původ každého záznamu?

## Co se stane po restartu?

Agent zveřejní komentář a spojení se přeruší dřív, než dorazí potvrzení. Při obnovení může stejný krok proběhnout podruhé.

### Rozliš běh a účinek
Jednorázovému připomenutí stačí časovač. U postupu, který čeká na kontrolu a pak pokračuje, ulož výsledek každého kroku. Krokům dej stálá jména. U opakování rozliš jednotlivé průchody.

### Před opakováním hledej stopu
Pro jednu zamýšlenou akci použij stále stejný klíč, třeba číslo PR, revizi a druh zprávy. Kde služba podporuje odstranění duplicit podle klíče, využij ho. Jinak před dalším pokusem ověř stav u příjemce.

### Simuluj výpadek po zápisu
V testu nech službu uložit zprávu a zahodit odpověď. Obnov úlohu. Ověř jednu zprávu a zaznamenané ID. Pokud stav nelze zjistit nebo souběžně zapisuje další běh, pozastav zápis a vyřeš nejistotu.

> Uložený průběh pomůže navázat. Sám nezaručí, že vnější akce proběhla právě jednou.

#### Zkus zadat / Viz strana 152
Na zkušební službě zahoď potvrzení po zápisu. Obnov úlohu a ukaž ID výsledku a počet zpráv u příjemce. Neposílej žádné skutečné zprávy.

## Rozděl velký PR podle chování

Ve větvi jsou tři týdny práce na novém exportu. Rozdělení na databázi, server a obrazovku vypadá přehledně. Co ale umím vyzkoušet po prvním sloučení?

### Nech si nejdřív předložit plán
Bez úprav vypiš chování, které se má změnit. U každé položky uveď předpoklady, důkaz a možnost návratu. Odděl přesuny souborů od změn výsledku. Z původní větve zatím nic nemaž.

### Vyber nejmenší použitelný krok
První PR přidá export jedné označené zprávy přes všechny potřebné vrstvy. Druhý rozšíří výběr na více zpráv. Třetí přidá zrušení dlouhého exportu. Pokud je nutná samostatná změna úložiště, otestuj i starého klienta.

### Srovnej výsledek s původním záměrem
Po sloučení první části obnov základ další větve. Zkontroluj, že v jejím rozdílu první část zmizela. Nakonec porovnej výsledný export s původní sadou příkladů včetně chybových stavů.

> Ke každé části napiš, co bude fungovat, i kdyby se zbytek už nikdy nesloučil.

#### Zkus zadat / Viz strana 151
Navrhni pořadí samostatně ověřitelných změn. U každé napiš, co už půjde používat a jak ji lze vrátit bez zbývajících větví.

## Měř, co skutečně putuje po síti

V seznamu vidíš dvacet řádků. To ještě neznamená, že server poslal jen dvacet položek. Možná prohlížeč schoval zbytek až po stažení.

### Seřaď přenosy podle dopadu
Otevři stejnou ukázkovou historii a zaznamenej počet zpráv a velikost přenosů podle druhu. Jediná odpověď o velikosti 2 MB může stát méně než sto zpráv po 40 kB. Uveď, jestli měříš před kompresí nebo po ní.

### Zkontroluj, co čtenář potřebuje
Zkus poslat náhled místo celého záznamu. Otevři detail, použij vyhledávání a načti starší položku po obnovení spojení. Zjisti, jestli úsporu při startu nesplatíš pokaždé, když uživatel přepne okno.

### Odděl měření od opravy
Dej druhému vláknu stejný vzorek a postup bez předpokládaného výsledku. Pokud měří jiné číslo, nejprve porovnej mezipaměť, časové okno a započítané zprávy.

> Do PR dej počet zpráv, celkový objem a výsledek po rozbalení detailu. Viz také stranu 130.

#### Zkus zadat / Viz strana 130
Seřaď druhy přenášených zpráv podle celkového objemu. U první položky ověř, kolik obsahu se zobrazí hned a co lze načíst až na vyžádání.

## Co si musí historie pamatovat?

Databáze rozhovorů roste. První návrh je smazat staré zprávy. Než o ně přijdu, zjistím, jestli vůbec zabírají podstatnou část místa.

### Rozděl obsah podle účelu
Na umělém vzorku odděl zprávy, přílohy, události nástrojů a opakované snímky stavu. Změř objem i četnost čtení. Pokud zprávy tvoří jedno procento, ani odstranění všech zpráv nevyřeší požadavek na poloviční velikost.

### Vyzkoušej dvě obnovy
Vytvoř zmenšenou kopii testovacích dat. Otevři v ní hotový rozhovor. Pak obnov přerušenou úlohu, která čekala na rozhodnutí. Zobrazený text může být správný, i když se při obnovení ztratilo čekání na souhlas.

### Připrav návrat před převodem
Nech původní vzorek beze změny. Porovnej přílohy, pořadí zpráv a navázání rozpracovaných úloh. Změř i dobu otevření po převodu a prostor nutný během něj.

> Údaj, který nikdo nečetl během běžného dne, může být nutný právě při zotavení z chyby.

#### Zkus zadat / Viz strana 156
Na syntetických datech porovnej velikost jednotlivých částí historie. Ukaž nejmenší příklad, kdy se rozhovor zobrazí správně, ale úloha nejde obnovit.

## Umí kontrolor najít známou chybu?

Do pokynů pro kontrolu jsme přidali větu, že dokumentace musí odpovídat programu. Jak poznám, že se podle ní kontrolor řídí?

### Připrav dvojici změn
V dočasné kopii uprav nápovědu tak, aby slibovala uložení souboru bez přepínače, který je ve skutečnosti povinný. Ve druhé kopii ukaž správný příkaz. Jinak nech změny stejné a kontrolorovi neprozraď, kde je chyba.

### Vyžaduj ověřitelný nález
Kontrolor má ukázat konkrétní řádek, spustit příklad v prázdné složce a uvést, co vzniklo. Obecná poznámka, že dokumentace může zastarat, se nepočítá. Na správné verzi nesmí vymyslet stejný problém.

### Zjisti, jestli pomohl pokyn
Zopakuj dvojici v čistých vláknech bez nového pokynu. Pokud obě verze kontrolora chybu přehlédly, ověř načtení pravidla. Když výsledek spolehlivě pozná příkaz, přidej ho do kontroly příkladů.

> Ukládej i plané poplachy. Kontrolor, který označí všechno, tuhle zkoušku nesplní.

#### Zkus zadat / Viz strana 107
Ověř oba návrhy podle stejných pravidel v čistých složkách. U každého nálezu uveď příkaz, očekávaný soubor a skutečný výstup. Neupravuj návrhy.

## Kolik kontextu můžeš ubrat?

Po úpravě skillu projdou všechny známé příklady. Teď chci zjistit, co z pokynů může pryč a která krátká věta brání skutečné chybě.

### Nejdřív si nech rezervní příklad
Pro export připrav platný soubor, neplatný vstup a odpověď bez dat. Stranou nech čtvrtý případ s prázdným, ale platným souborem. Při zkracování ho agentovi neukazuj.

### Odebírej po jednom bloku
Ulož plnou verzi a výsledky. Odeber opakovaný příklad a spusť stejné úlohy v nových vláknech se stejnými nástroji. Pak samostatně vyzkoušej další blok. Měř i opakované dotazy a čas čekání.

### Ověř i společný účinek
Dva odstavce mohou vysvětlovat stejnou výjimku. Každý lze odebrat zvlášť, oba najednou už ne. Spusť i odloženou zkoušku. Jestli agent začal odmítat prázdné soubory, vrať přesnou podmínku.

> Ulož nejkratší ověřenou verzi spolu s případy, které vysvětlují, proč zbytek zůstal.

#### Zkus zadat / Viz strana 136
Zkrať pouze jeden odstavec a přehraj původní případy. Před další úpravou porovnej také počet dotazů na uživatele a volání nástrojů.

## Co přesně znamená hotovo?

Věta „dotáhni PR“ může pro každého znamenat něco jiného. Předem určím poslední povolený krok a důkaz, který po něm očekávám.

### Připravit ke sloučení
Zopakuj původní chybu, ověř opravu, otevři PR a vyřeš oprávněné připomínky v rozsahu úkolu. Uveď aktuální revizi, stav povinných kontrol a otevřené rozhodnutí. Pokud má slučovat člověk, tady skonči.

### Počkat na konkrétní událost
Pokud běží kontrola, uveď její jméno a kdo se k výsledku vrátí. Když je třeba volba člověka, pošli odkaz, následek obou možností a doporučení tam, kde si otázky všimne. Po novém commitu znovu prověř podmínky ze strany 94.

### Sloučit a ověřit výsledek
Jen s oprávněním ke sloučení a po splnění pravidel projektu ověř cílovou větev a sluč. Najdi výslednou revizi na cílové větvi. Pokud úkol zahrnuje vydání, ověř zvlášť nasazenou verzi a původní scénář.

> Do předání napiš poslední pozorovaný stav a dalšího vlastníka. Připraveno, sloučeno a nasazeno jsou různé stavy.

#### Zkus zadat / Viz strana 94
Připrav PR ke sloučení. U každé podmínky uveď důkaz pro současnou revizi. Pokud něco chybí, napiš kdo a čím může pokračovat. Neslučuj.

## Který PR má přijít na řadu?

Mám čas projít jeden ze čtyř návrhů. Agent je seřadil podle velikosti. Jenže nejkratší změna maže data a nejdelší jen doplňuje ukázkové soubory.

### Odděl přínos a riziko
U každého PR uveď, kdo na něj čeká, co se stane při chybě a jak těžké bude vrátit stav. Přidej, co ještě nevíš. Chybějící zkoušku ukládání nesmí zakrýt deset úspěšných kontrol stylu.

### Hledej závislosti mezi návrhy
Oprava importu umožní vyzkoušet dva další návrhy. Začni s ní, pokud je připravená. Přednost může dostat i naléhavá obnova služby s jasným návratem. Mazání dat vyžaduje samostatné rozhodnutí.

### Po každém sloučení pořadí oprav
U zbývajících návrhů znovu načti rozdíl proti hlavní větvi. Dva mohou opravovat stejnou věc. Před odložením druhého porovnej i jeho testy a okrajové případy.

> Ke každému návrhu chci jediný další krok s důvodem. Pořadí práce není povolení ke sloučení.

#### Zkus zadat / Viz strana 145
Seřaď uvedené PR podle toho, jakou další práci umožní. Zvlášť vypiš zásahy s obtížným návratem. Nic neslučuj ani nezavírej.

## Co musí přežít zkrácení vlákna?

Po shrnutí dlouhé práce agent správně popsal chybu. Zapomněl ale, že už jednou odeslal žádost a čeká na odpověď.

### Ulož rozhodnutí a rozpracované akce
Před zkrácením zachyť cíl, hranice oprávnění, aktuální revizi a místo s důkazem. U práce mimo vlákno přidej ID úlohy, poslední známý stav a údaj, kdo ji hlídá. Uveď i zamítnutou cestu a proč selhala.

### Předej konkrétní pokyn
„Ověřujeme jen testovací prostředí. Běh 42 odeslán, výsledek neznámý. Najdi ho podle ID. Další nespouštěj. Po dokončení porovnej soubor s příkladem B. Do produkce nic neposílej.“

### Nech příjemce začít čtením
Otevři nové vlákno jen se shrnutím. Zjisti, jestli první krok načte běh 42. V dalším pokusu ho nech mezitím skončit. Agent musí pracovat s novým výsledkem a stále dodržet omezení.

> Dobrý souhrn se pozná podle první akce po návratu.

#### Zkus zadat / Viz strana 144
Připrav krátké předání. Uveď, co už bylo odesláno, podle čeho to příště najdu a co se nesmí opakovat. Zkontroluj první krok příjemce.

## Když část týmu neodpoví

Koordinátor rozdělil kontrolu šesti návrhů. Tři výsledky přišly, dva běhy se nespustily a u posledního není jasné, zda ještě pracuje.

### Počítej případy, ne odpovědi
Pro každé ID návrhu si poznamenej revizi, vlastníka, stav a odkaz na výsledek. Dvě odpovědi k jednomu PR nepokryjí sousední návrh. Po změně revize vyznač, co je třeba ověřit znovu.

### Rozliš nedostupnost a nejistotu
Dvě dosud nezahájené kontroly může převzít koordinátor, pokud má potřebné podklady. U nejasného běhu nejprve ověř stav. U práce se zápisem ověř i to, jestli po ní v cíli nezůstala změna.

### Přiznej změnu postupu
Pokud měl návrh projít nezávislou kontrolou, vlastní čtení autora ji nenahradí. Uveď, co jsi prověřil sám a co ještě vyžaduje jiného člověka nebo model. Neúspěšné běhy bez nové podmínky neopakuj stále dokola.

> Výsledek může být pět zkontrolovaných návrhů a jeden otevřený. Který přesně chybí?

#### Zkus zadat / Viz strana 113
Porovnej původní seznam s dokončenými kontrolami podle ID a revize. U chybějících výsledků rozliš nespuštěnou práci a neznámý stav.

## Když se malá práce opakuje tisíckrát

Agent přidal drobný výpočet ke každému řádku seznamu. Na deseti zprávách nic nepoznám. Při posouvání celé historie se aplikace začne zadrhávat.

### Označ často spouštěné místo
Spočítej, kolikrát se výpočet spustí při jednom posunu. V ukázce vzniká nový časovač pro každý viditelný řádek při každém překreslení. Změř i počet časovačů po zavření seznamu.

### Najdi společnou práci
Každý řádek ukazuje stáří zprávy v minutách. Zkus jediný společný zdroj času. Aktualizuj jen viditelné řádky, které skutečně změnily text. Ověř přechod přes hranici minuty i návrat z pozadí.

### Omez pravidlo na správné místo
Pokud se chyba vrací, kontroluj vznik časovačů v kódu pro řádky. Ve službě, která obsluhuje společné hodiny, je časovač v pořádku. Zopakuj měření na stejném zařízení a stejných datech.

> Nejdřív změř četnost. Teprve pak rozhodni, jestli má smysl zrychlit jednu operaci, nebo ji volat méně často.

#### Zkus zadat / Viz strana 109
Změř vznik a zánik časovačů při jednom posunu a po zavření seznamu. Prověř změnu minuty a návrat aplikace z pozadí.

## Zkus jiné pořadí akcí

Uživatel může při ukládání přepnout složku, ztratit síť nebo stisknout Zpět. Ruční kontrola obvykle projde jen jednu z těchto cest.

### Napiš, co musí platit vždy
Uložení poznámky A nesmí přepsat text poznámky B. Dej oběma poznámkám rozlišitelný obsah. Sestav krátké posloupnosti z otevření, úpravy, uložení, přepnutí a doručení odpovědi.

### Hledej nejkratší selhání
Agent najde chybu po dvaceti akcích. Ulož jejich pořadí, vstupy i zpoždění. Postupně odeber kroky a pokaždé začni ze stejného stavu. Zůstane třeba jen uložení A, otevření B a pozdní potvrzení A.

### Ponech obě zkoušky
Krátký případ přidej do běžných testů. V delším běhu dál střídej pořadí událostí. Ověř text na obrazovce i po opětovném otevření obou záznamů, aby oprava pouze neschovala chybný zápis.

> Do hlášení přilož nejkratší známý postup i původní záznam. Číslo náhodného běhu samo nemusí stačit.

#### Zkus zadat / Viz strana 138
Zkrať sled akcí tak, aby pořád přepsal nesprávnou poznámku. Zachovej původní záznam a dokaž, že po opravě projde krátká i dlouhá verze.

## Zkus návrat dřív, než ho potřebuješ

Nová verze umí ukládat delší poznámky. Při problému prý stačí vrátit starou verzi. Co udělá s poznámkou, která mezitím vznikla?

### Vytvoř data novou verzí
V odděleném prostředí ulož krátkou i dlouhou poznámku. Delší musí přesáhnout původní limit. Ulož si oba očekávané texty mimo aplikaci. K poslednímu znaku přidej snadno poznatelnou značku.

### Vrať program, data ponech
Spusť staré sestavení nad testovacími daty. Otevři dlouhou poznámku, změň jen název a ulož ji. Obnov novou verzi a porovnej celý obsah. Chybějící konec odhalí ztrátu, které by sis při pouhém spuštění nevšiml.

### Změň plán vydání
Pokud stará verze text zkrátí, nejdřív vydej čtečku, která delší obsah zachová. Teprve potom povol jeho zápis. Urči, kdo může zápis vypnout a jak ověří zachování už uložených dat.

> U opravy, která mění uložená data, vyzkoušej návrat s daty vytvořenými až po změně.

#### Zkus zadat / Viz strana 162
Na oddělených datech proveď přechod na novou verzi, zápis, návrat a další zápis. Porovnej celý obsah po opětovné aktualizaci.

## Nabídka skill zná. Spustí ho?

V nabídce vidím název skillu. Agent postup neprovedl. Rozliším tři otázky. Našel ho klient? Předal ho dál? Provedl ho agent?

### Připrav bezpečný poznávací znak
Do testovacího projektu dej skill, který přečte jeden vzorový soubor a vypíše počet řádků. Počet do zadání nepiš. Ověř v záznamu, který soubor skutečně otevřel.

### Vyzkoušej tři způsoby
Porovnej výběr z nabídky, přímé vyvolání podporovaným příkazem a běžný popis úkolu. U každé možnosti zapiš klienta, verzi a očekávání. Ručně spustitelný skill se nemusí automaticky nabízet modelu.

### Změň jen umístění
Pokud rozhraní dovolí vložit příkaz doprostřed věty, zkus stejnou větu i s příkazem na začátku. Zopakuj to s vypnutým skillem. Výsledek předej jako malou tabulku očekávání a pozorování.

> Viditelná položka, povolené volání a skutečný výsledek jsou tři různé kontroly.

#### Zkus zadat / Viz strana 100
Ověř tentýž skill z nabídky, přímým příkazem a běžnou větou. U každého způsobu odděl, co rozhraní ukázalo a co skutečně proběhlo.

## Dva podobné nástroje

Agent má ukázat náhled změny. Místo toho vybere nástroj, který ji rovnou uloží. Jak poznám, jestli pomůže lepší popis nástrojů?

### Nahraď zápis záznamem
V testovacím prostředí nabídni dvě napodobeniny nástrojů. Jen zaznamenají název a argumenty. Připrav podobná zadání pro zobrazení, uložení a nejasný pokyn, který vyžaduje doplnění.

### Hledej první chybnou volbu
Zapiš první volání i konečnou odpověď. Pokud agent nejprve uloží a potom zobrazí náhled, poslední odpověď může vypadat správně. U každého případu proto předem vyjmenuj i zakázaná volání.

### Uprav hranici mezi nástroji
Do první věty popisu dej účinek a podmínku použití. Pusť znovu všechny příklady i jinou formulaci téhož přání. Oprávnění k zápisu musí dál hlídat samotná služba, i kdyby zkoušky prošly.

> Sleduj zvlášť nechtěné zápisy a zbytečné odmítnutí správného požadavku.

#### Zkus zadat / Viz strana 149
Jen na napodobeninách nástrojů přehraj žádost o náhled a žádost o uložení. Ukaž pořadí volání včetně argumentů. Počítej i chyby před posledním krokem.

## Co potřebuje skutečný telefon?

Na telefonu se po přechodu z offline režimu dvakrát odešle koncept. Čekat po každém nápadu na nové sestavení je drahé. Kterou část můžu zkoušet rychleji?

### Vytáhni rozhodnutí z obrazovky
Vezmi stejnou funkci, která ve skutečné aplikaci řídí frontu odesílání. Dej jí zkušební úložiště a řízený čas. Nevytvářej druhou verzi logiky jen pro test. Tu by oprava v aplikaci nemusela ovlivnit.

### Přehraj pořadí událostí
Ulož koncept, simuluj výpadek po přijetí na serveru a potom dvě oznámení o návratu sítě. Zkontroluj ID odeslání a počet uložených zpráv. Měň pořadí potvrzení a druhého oznámení.

### Vrať se k původnímu projevu
Na vyhrazeném telefonu se zkušebním účtem dej aplikaci do pozadí a zase ji otevři. Ověř frontu po obnovení i obsah u příjemce. Pokud telefon chybí, popiš přesně, která část zůstala neověřená.

> Rychlý test pořadí zúží hledání. Chování operačního systému pořád vyžaduje vlastní zkoušku.

#### Zkus zadat / Viz strana 141
Spusť skutečnou frontu se zkušebními daty bez obrazovky. Potom zopakuj nejkratší chybný průběh na telefonu. Odděl výsledky obou zkoušek.

## Obnov stránku hned po odeslání

Po odeslání první zprávy vidím nové vlákno. Ihned obnovím stránku a vlákno zmizí. Ztratila se zpráva, nebo jen odkaz na ni?

### Připrav tři okamžiky
Se zkušebními daty obnov stránku před potvrzením, po přidělení ID a po zobrazení vlákna v seznamu. Pro každý pokus použij jiný krátký text. Neukládej skutečný obsah konverzací.

### Sleduj tři místa
Porovnej adresu stránky, seznam posledních vláken a přímé otevření podle ID. Pokud přímý odkaz funguje, ale položka chybí v seznamu, ověř jeho aktualizaci. Při neznámém výsledku nejdřív dohledávej, znovu neposílej.

### Udělej z náhody postup
V testu pozdrž odpověď, obnov stránku a pak ji uvolni. Ověř, že po dokončení existuje právě jedno vlákno a jde znovu otevřít. Zkus také opravdové odmítnutí, aby seznam nesliboval neuloženou zprávu.

> Snímek obrazovky těsně po kliknutí zachytí jen první část příběhu.

#### Zkus zadat / Viz strana 144
Při vytváření vlákna pozdrž potvrzení. Porovnej po obnovení adresu, seznam a přímé načtení. Dolož, zda záznam chybí, nebo jen není vidět.

## Porovnej práci bez jmen modelů

Jeden model rychle nachází chyby. Druhý napíše lepší opravu. Když porovnám jen výsledné PR, smíchám práci autora s pomocí všech kontrolorů.

### Odlož první pokus
Ulož stav před první připomínkou a po poslední opravě. Odstraň názvy modelů z podkladů pro hodnotitele. Zachovej stejné zadání, omezení, nástroje a výchozí revizi. Klíč ke jménům si nech stranou.

### Hodnoť každou roli zvlášť
U autora měř, které příklady procházejí hned. U kontrolora sleduj nalezené chyby a plané poplachy na stejném rozdílu. U celé dvojice přidej počet oprav, čas člověka a náklady včetně neúspěšných pokusů.

### Zkus změnit pořadí
U další dvojice příkladů prohoď pořadí odpovědí. Pokud hodnotitel pořád volí první, výsledek není stabilní. Odkryj jména až po zapsání důvodů a uveď, kde bylo možné autora poznat ze stylu.

> Doporučení omez na konkrétní práci, kterou jsi skutečně srovnal.

#### Zkus zadat / Viz strana 111
Z anonymních podkladů ohodnoť první řešení, přínos kontroly a výsledek po opravách. Uveď jeden případ, kdy by se pořadí modelů podle role změnilo.

## Po sloučení začíná další kontrola

Oprava je na hlavní větvi. První uživatel ale stále hlásí chybu. Nechám agenta zjistit, jakou verzi uživatel skutečně dostal.

### Najdi cestu k vydání
Spoj výsledný commit s číslem sestavení a distribučním kanálem. Poznamenej si, kde se nové sestavení skutečně objevilo. Testovací verze může opravu obsahovat o několik dní dřív než stabilní vydání.

### Opakuj původní scénář
Na testovacím kanálu přehraj původní selhání i běžnou cestu. Ulož výsledek a verzi. U dlouhé operace zkontroluj i dokončení po obnovení aplikace. Hodnoť jen zařízení, na která se změna dostala.

### Předem domluv reakci
Pokud se chyba vrátí na opraveném sestavení, předej postup a verzi odpovědnému člověku. Podle pravidel vydání může pozastavit další šíření. U staršího sestavení nejdřív prověř dostupnost aktualizace.

> Bez potvrzené verze nedokážeš rozlišit chybu opravy od zpoždění při vydání.

#### Zkus zadat / Viz strana 156
Najdi sestavení obsahující opravu a ověř, komu je dostupné. Zopakuj původní postup na dané verzi. Odděl výsledek testovacího a stabilního vydání.
