# Příklady z praxe

## Proč se úkol povedl napoprvé?

V historii jsou dva dlouhé úkoly. U jednoho jsem jen zadal cíl a později sloučil PR. U druhého jsem šestkrát vysvětloval, co má agent měřit.

### Najdi srovnatelnou dvojici
V povolené historii ověř odkaz na sloučený PR, první zadání a každé rozhodnutí člověka. Vynech automatická hlášení. Přidej podobně velký úkol, který se zastavil. Zaznamenej i rozdíl v přístupech.

### Co bylo jasné už na začátku?
U první úlohy měl agent ukázkový soubor, příkaz k přehrání a mez přenosu. U druhé dostal jen pokyn zrychlit načítání. Pokud mu navíc chyběla data, nejdřív odstraň tuto překážku.

### Vyzkoušej pravidlo jinde
U nového úkolu dej agentovi stejnou možnost změřit výsledek. Počítej nutná upřesnění a zkontroluj správnost změny. Dlouhý běh sám o sobě nic nedokazuje.

> Ze zdařilého zadání přenes tu část, kterou můžeš znovu ověřit.

#### Zkus zadat / Viz strana 89
Najdi dvojici úloh. Co jsem musel rozhodnout za agenta? Navrhni jedno doplnění zadání a případ, na kterém poznáme, zda pomohlo.

## Co má tým řešit příští týden?

Deset diskusí žádá novou funkci. Jedno hlášení popisuje ztracený soubor. Co z toho ještě platí v dnešní verzi?

### Ověř poptávku
Propoj diskuse s hlášeními, PR a vydanými verzemi. Diskuse může zůstat otevřená, i když už uživatelé funkci mají. Vyhledej podobná hlášení také podle popisu potíží vlastními slovy.

### Zpochybni první závěr
Jeden agent tvrdí, že tým nestíhá posuzovat změny. Ať druhý zkusí závěr vyvrátit. U vzorku čekajících PR zjistí, kolik jich čeká na autora, testy nebo skutečně na recenzi.

### Vyber další krok
Vedoucí ověří rozhodující počty a otevře příslušný kód. U každé priority uvede dopad, odhad práce a chybějící důkaz. Ztrátu souboru zkusí zopakovat na kopii v aktuálním sestavení.

> I vzácné hlášení může vyžadovat rychlou zkoušku, pokud hrozí velká škoda.

#### Zkus zadat / Viz strana 87
Navrhni tři priority na příští týden. Ke každé přidej odkaz, co ji může vyvrátit a co zatím odložíš. Nic neměň.

## Kterou část zadání smíš zpochybnit?

Chci v T3 Code vybrat dvě dovednosti v jedné zprávě. Co když se spustí jen první?

### Odděl cíl od nápadu
Uživatel musí před odesláním poznat, co se spustí. Přesun obou příkazů na začátek je můj nápad. Nevím, co aplikace předává dál. Teď chci jen vysvětlení a návrh.

### Ověř dvojici
V testovacím projektu nech každý příkaz přečíst jiný vzorek. Vyzkoušej je samostatně, pak společně v obou pořadích. Porovnej nabídku aplikace s přímým voláním stejné verze SDK ve stejném režimu.

### Kdy přestat hledat
Pokud v obou prostředích funguje vždy jen první příkaz, ověř známá hlášení k dané verzi. Jakmile umíš doložit omezení a navrhnout jasné upozornění pro uživatele, vrať se s výsledkem.

> Každý návrh má říct, kterou potíž řeší a kterou nechává otevřenou.

#### Zkus zadat / Viz strana 157
Bez úprav ověř obě pořadí příkazů. Ukaž, co se spustilo. Vysvětli mi, kdy můj nápad selže a co by uživatel viděl místo toho.

## Kdy stačí snímek a tři věty?

Chceš změnit řazení vláken. Správce projektu ještě neví, které vlákno má zůstat nahoře. Co mu ukážeš před prvním PR?

### Zachyť okamžik
Ve zkušebním projektu otevři skupinu vláken. Zatímco píšeš odpověď, nech doběhnout jednu kontrolu. Zachyť, kam se přesunula otázka, na kterou právě odpovídáš. Na snímku označ původní místo.

### Popiš dopad
Zkus tři věty. Výsledek kontroly přesune rozpracovanou otázku dolů. Člověk ji musí znovu hledat. Po připnutí otevřeného vlákna lze odpověď dopsat na stejném místě.

### Nech rozhodnout správce
Zeptej se, co má přednost, když se během psaní objeví naléhavá žádost o schválení. Pokud kolega navrhne zprávu ve sdíleném vlákně, před odesláním zkontroluj její znění a adresáta.

> Odpověď správce určí, kterou situaci přidat do testu.

#### Zkus zadat / Viz strana 104
Připrav snímek a tři věty o problému, dopadu a vyzkoušeném řešení. Přidej jednu otázku pro správce. Nic neposílej ani neměň.

## Co můžeme slíbit uživateli?

Aplikace má fungovat bez připojení. Znamená to, že si cestou ve vlaku přečtu i zprávu, kterou jsem nikdy neotevřel?

### Napiš návrh oznámení
Po průzkumu nech agenta připravit krátkou místní stránku v HTML. Ať běžnými slovy popíše, co půjde na cestě dělat. Označ ji jako návrh a nikam ji neodesílej.

### Nech sliby prověřit
Jeden recenzent zkusí podle textu naplánovat cestu. Druhý zjistí, které zprávy aplikace skutečně ukládá. Oba mají předem rozlišit dnešní chování, zamýšlenou změnu a otevřené otázky.

### Ověř každý slib
Přečti jednu zprávu a druhou nech zavřenou. Vypni připojení a znovu spusť aplikaci. Pokud lze číst jen první zprávu, zpřesni slib nebo domluv širší změnu.

> Nedorozumění v návrhu oznámení se dá vyřešit před první změnou kódu.

#### Zkus zadat / Viz strana 104
Navrhni krátké oznámení o čtení bez připojení. Ke každému slibu přidej zkoušku a označ rozhodnutí, která chybí. Zatím nic neprogramuj.

## Kterou verzi získáš zpátky?

Představ si, že aplikaci nasadíš z jiného počítače. Kde získáš zdrojové soubory, když už původní složku nemáš?

### Vrať se k návrhu
V oznámení stojí, že majitel aplikace může obnovit svůj projekt. Kde najde zdrojové soubory? Kterou verzi dostane? Co bude moct hned udělat? Návrh nech zatím ve vlákně.

### Upřesni slib
Majitel chce upravit právě nasazenou verzi. V cvičném projektu nasaď A. Pokud to služba umožňuje, ulož na serveru novější koncept B bez nasazení. Každé verzi dej jiný poznávací text.

### Odvoď z něj test
Na čistém počítači obnov soubory pod účtem majitele. Ověř text A. Uprav ho a sestav aplikaci místně. Přímý odkaz vyzkoušej i z cizího testovacího účtu. Ten nesmí získat žádné soubory.

> Pokud se neshodneme na verzi, vyřešíme nejdřív tuhle otázku.

#### Zkus zadat / Viz strana 104
Navrhni zkoušku obnovy nasazené verze. Jak poznáš, jestli stažené zdroje patří ke správnému vydání i účtu? Použij jen testovací projekt.

## Odpojit, nebo odebrat?

V ukázce nastavení T3 Connect vidím aktualizaci, ale nemůžu najít odebrání počítače. Jak to zadám agentovi, když ještě nemám návrh?

### Začni problémem
Pošlu snímek se smyšlenými názvy počítačů. Chci dočasně přerušit spojení a později ho obnovit. Zvlášť potřebuji možnost počítač trvale odebrat ze seznamu, i když čeká aktualizace.

### Hledej nejjednodušší cestu
Nechám agenta dohledat, co už obě akce dělají. Pokud aplikace ten rozdíl jinde řeší, může stejný vzor zkusit v místní kopii. Někdy stačí přesunout jednu položku nabídky.

### Kdy potřebuji varianty
Pokud zůstává volba nejasná, chci dvě malé ukázky. U každé nechám někoho před kliknutím říct, zda počítač zůstane v seznamu a co musí udělat pro návrat.

> Správný popisek poznám podle toho, jaký následek čtenář očekává.

#### Zkus zadat / Viz strana 104
V testovací kopii předveď odpojení i odebrání s dostupnou aktualizací a bez ní. Ukaž stav po návratu. Skutečná zařízení nech připojená.

## Kam patří nové vlákno?

Při přepisu mobilní aplikace vypadá výběr projektu stejně jako na webu. Do kterého projektu se ale uloží první zpráva?

### Začni na webu
Na webu otevři projekt A. Založ vlákno, před odesláním vyber B a odešli testovací zprávu. Zaznamenej zvolený projekt, jeho ID v požadavku a umístění vlákna po novém spuštění.

### Změň jediný krok
Zopakuj postup bez přepnutí na B. Třetí pokus po přepnutí zruš a začni znovu. Který projekt se nabízí teď? Nejasné chování nech potvrdit člověkem, který o něm rozhoduje.

### Najdi první rozdíl
V nové mobilní aplikaci zopakuj úplně stejné kroky. Pokud se ukazuje B, ale požadavek obsahuje A, nech agenta najít místo, kde se volba ztratila. Zbytek přepisu může počkat.

> Před výměnou jedné části ověř, že umíš vysvětlit její chování v původní aplikaci.

#### Zkus zadat / Viz strana 128
Porovnej výběr projektu při odeslání, zrušení a novém pokusu. V obou aplikacích dolož zobrazenou volbu, odeslané ID a uložený výsledek.

## Kdy prototyp splnil účel?

Střihač chce poslat krátkou ukázku kolegovi. Než přidám sdílení do editoru, chci vědět, co mu dnes trvá nejdéle.

### Nech si ukázat postup
Požádej střihače, aby celý postup předvedl na ukázkovém videu. Agent má rozlišit čas na export, hledání souboru a předání odkazu. Který krok by střihač nejraději vynechal?

### Zkus malou úpravu
Pokud se čas ztrácí hledáním souboru, vyzkoušej v kopii editoru tlačítko pro otevření složky po exportu. Předem se dohodni, že pokus může skončit i bez sloučení změny.

### Předej výsledek kolegovi
Dokáže kolega úpravu spustit podle návodu a najít právě vyvezený soubor mezi staršími verzemi? Pokud se celkový čas předání téměř nezměnil, ulož měření a navrhni další pokus.

> Při rozhodování o zařazení funkce mě zajímá přínos pro dalšího člověka.

#### Zkus zadat / Viz strana 91
Porovnej předání dvou ukázek před úpravou a po ní. Ověř, že příjemce dostal správnou verzi. Doporuč, zda má smysl změnu ponechat.

## Co chybí v nové mobilní verzi?

Agent přepsal seznam vláken do Swiftu. Původní aplikace mezitím začala přijímat několik změn najednou. Co se přenese samo?

### Najdi poslední shodu
Urči poslední revizi, na které se oba seznamy chovaly stejně. Od té doby projdi změny původní obrazovky i formátu zpráv ze serveru. U každé ukaž, kde ji nová aplikace zpracuje.

### Přehraj stejná data
V testu pošli oběma verzím jednu dávku. Obsahuje nové vlákno A a změnu názvu vlákna B. V obou seznamech očekávej jedno A a nové jméno u B.

### Ověř návrat do aplikace
Zpracování dávky vyzkoušej nejdřív bez uživatelského rozhraní. Pak během změn zamkni telefon a po návratu zkontroluj seznam. Přilož záznam a označ poslední ověřenou revizi.

> Sloučení větví nemusí přenést chování do kódu napsaného v jiném jazyce.

#### Zkus zadat / Viz strana 159
Porovnej změny od poslední ověřené revize. U každé ukaž odpovídající chování ve Swiftu nebo první dávku, na které se výsledky liší.

## Plete si někdo dva produkty?

Lidé hledají návod k aplikaci, ale dostávají postup pro stejnojmennou knihovnu. Pomůže úprava první věty v návodu?

### Polož stejné otázky
Vyber dvě běžné otázky z veřejných hlášení. Jedna může jmenovat aplikaci, druhá jen popsat úkol. Polož je několika službám v nových relacích. Ulož datum, znění otázek a odkazy na zdroje.

### Rozliš tři chyby
Agent porovná odpovědi s veřejnou dokumentací a vydanou verzí. Záměna produktu, starý návod a vynechaná možnost vyžadují různé opravy. Funkci dostupnou pouze ve vývojové větvi označí zvlášť.

### Vyzkoušej upravený návod
V návrhu uveď celý název aplikace, podporovanou verzi a první krok. Dej čtenáři stejný úkol jen s tímto návodem. Sleduj, zda otevře správný produkt a dokončí úkol.

> Úspěch čtenáře můžeš ověřit hned. Odpovědi veřejných služeb se mohou změnit později.

#### Zkus zadat / Viz strana 148
Porovnej veřejné odpovědi s vydanou verzí. U každé nepřesnosti uveď zdroj, navrhni jednu opravu návodu a popiš, jak ji ověřit. Nic nezveřejňuj.

## Jak projít vlákna bez čekání?

Čekají na mě tři vlákna. Jedno potřebuje rozhodnutí, druhé ztratilo souvislosti a třetí čeká na sestavení.

### Odpověz a přejdi dál
V prvním vlákně potvrdím cílovou větev. Theo na Macu používá Cmd+Enter k odeslání a přechodu na další vlákno. V nastavení své verze T3 Code si ověřím přiřazenou zkratku.

### Nech si obnovit přehled
Ve druhém vlákně požádám agenta, aby zjistil, zda opravu ještě potřebujeme. Přidám svou domněnku a požádám o důkaz, který by ji vyvrátil. Mezitím pokračuji dál.

### Rozlož návraty
Pokud na sestavení závisí vydání, vlákno připnu. Theo používá Cmd+Shift+P. Méně naléhavá vlákna odložím na různé časy podle toho, kdy můžu jejich výsledky skutečně zkontrolovat.

> Po odeslání ověř, že odpověď zůstala u správného úkolu.

#### Zkus zadat / Viz strana 112
Myslím, že oprava už je na hlavní větvi. Ověř původní chybu a ukaž mi výsledek, který by mou domněnku vyvrátil. PR nech otevřený.

## Co stihnu rozhodnout za dvacet minut?

Za dvacet minut odcházím. Jedno vlákno čeká na rozhodnutí, jiné sestavuje aplikaci a třetí žádá o kontrolu změn.

### Zjisti, kdo čeká
Nech agenta projít jen určená vlákna v T3 Code. Ke každému chci poslední ověřený výsledek a další krok. Zastaví se práce bez mé odpovědi?

### Vyber jedno rozhodnutí
Dva vývojáři potřebují vědět, zda při ztrátě spojení zachovat koncept. Nech si ukázat důsledky obou možností a doporučení. Zjisti, jestli už odpověď není v zadání.

### Při diktování ověř cíl
Před diktováním ověř projekt a vlákno. Pak si přečti přepis. Při hovoru s někým dalším vypni mikrofon. Po odeslání ověř, že odpověď dorazila do správného vlákna.

> Krátké rozhodnutí může uvolnit několik hodin práce ostatních.

#### Zkus zadat / Viz strana 84
Mám dvacet minut. V těchto třech vláknech najdi jedno rozhodnutí, které potřebuješ ode mě. Uveď možnosti, dopad a odkaz. Nic neposílej.

## Kam s dotazem uprostřed dlouhé práce?

Agent hledá pomalé kroky při otevření vlákna. Chci vidět průběžný graf. Musím kvůli němu přerušit měření?

### Odděl vedlejší otázku
Na začátku se dohodni, kam agent uloží dokončená měření. V dalším vlákně otevři kopii posledního výsledku. Graf může vzniknout bez zásahu do rozpracované série nebo spuštění dalšího náročného testu.

### Zvol hranici pro hledání
Pro ukázku seřaď kroky delší než 20 ms. Zvlášť spočítej, kolikrát se opakují kratší kroky. Krátký krok opakovaný stokrát může vysvětlit delší čekání než jediný pomalý dotaz.

### Předej důležité zjištění
Pokud druhé vlákno najde v grafu chybnou barvu, opraví graf. Když zjistí, že měření končí před zobrazením obsahu, upozorní autora hned a přiloží konkrétní záznam.

> Před dalším během ověř, zda lze stále věřit dosavadním výsledkům.

#### Zkus zadat / Viz strana 97
Z poslední dokončené série připrav graf. Označ verzi, čas a chybějící údaje. Hlavní vlákno přeruš jen při chybě, která znehodnocuje měření.

## Jak ukázat druhému vláknu přesný krok

V náhledu po uložení na okamžik zmizí název. Druhý agent vidí v kódu dvě místa, kde se název mění.

### Předej odkaz
V T3 Code přetáhni první vlákno do druhého nebo vlož jeho ID. Uveď, který pokus má agent otevřít. Nech ho potvrdit verzi aplikace a poslední akci před chybou.

### Označ okamžik
K vybranému místu v náhledu připoj poznámku. Do druhé poznámky u odpovědi agenta napiš, kdy má název zůstat vidět. Pošli obě spolu s krátkým záznamem ze zkušebního účtu.

### Ověř přílohu
Pokud má druhý agent připravit ukázku do PR, nech ho otevřít přiložený soubor na počítači, kde pracuje. Ověř, že přehraje i okamžik výpadku. Na posledním snímku ho neuvidíš.

> Než odkaz předáš, zkontroluj i zbytek vlákna.

#### Zkus zadat / Viz strana 110
Najdi označený pokus. Uveď sestavení a čas výpadku v nahrávce. Zkus stejnou akci v náhledu a výsledek vrať původnímu vláknu.

## Jak doplnit rozběhnutý úkol?

Agent upravuje vyhledávání a už spustil testy. Teď si vzpomenu, že musí najít i slovo bez diakritiky.

### Přidej konkrétní případ
Původní zadání vyžaduje hledání bez ohledu na velikost písmen a výběr výsledku klávesnicí. Do stejného vlákna pošli doplnění. Dotaz svet má najít položku Svět. Obojí z původního zadání platí dál.

### Zjisti, kdy zpráva dorazila
Některé nástroje předají zprávu během práce, jiné ji nechají ve frontě. Než spustíš další pokus, ověř, zda agent zprávu dostal a které testy proběhly až potom.

### Prověř všechny podmínky
Na konečné verzi vyhledej Svět dotazem svět a potom dotazem svet. V obou případech vyber výsledek klávesnicí a ověř, že se otevřela stejná položka.

> Když chci původní požadavek změnit, pojmenuju přesně ten, který přestává platit.

#### Zkus zadat / Viz strana 152
Přidej hledání bez diakritiky. Zachovej původní testy. Dokonči úkol a ukaž, kterou položku otevře klávesnice pro dotazy svět a svet.

## Co když odpovím až po skončení běhu?

Agent v T3 Code kontroluje ukázkové PR. Ptá se, jestli má připravit i odpověď autorovi. Mezitím mohou běžet testy.

### Zadej nezávislou práci
Nech agenta ověřit revizi, projít výsledky testů a vypsat otevřené připomínky. Otázku k návrhu odpovědi nech chvíli otevřenou. Sleduj, které kroky doběhnou, aniž by agent rozhodl za tebe.

### Změň okamžik odpovědi
Jednou požádej o návrh během testů, podruhé až po skončení běhu. Zkontroluj, zda se správné vlákno znovu rozběhlo. V obou případech očekávej původní výsledky i neodeslaný návrh.

### Zkontroluj další krok
Před pozdní odpovědí změň v ukázce revizi. Pokud používáš postup pro sledování PR, ověř, že agent načetl nový stav a označil staré výsledky za neplatné. Když kontrolu přeskočí, zopakuj pokus s výslovným zadáním postupu.

> Souhlas s návrhem odpovědi nedává svolení ji odeslat.

#### Zkus zadat / Viz strana 157
Pokračuj v původních kontrolách. Po mé odpovědi ověř aktuální revizi, připrav návrh a ukaž výsledek každého bodu. Nic neodesílej.

## Kdo může odeslat návrh hosta?

Kolega zná postup, jak chybu vyvolat. Potřebuje agentovi navrhnout zprávu, ale nemá dostat přístup ke všem mým nástrojům.

### Vymez sdílený obsah
Použij zkušební vlákno bez soukromé historie. Před pozváním si ve své verzi ověř, co host uvidí, co může změnit a pod čím účtem poběží případný příkaz.

### Vyzkoušej odmítnutí
Ve zkušebním prostředí host navrhne přidat řádek do cvičného souboru. Návrh nejdřív odmítni. V historii nástrojů ani v souboru nesmí být stopa provedeného zápisu.

### Porovnej schválenou verzi
Pokud prostředí podporuje schvalování, oprav v návrhu název souboru a přijmi ho. Zkontroluj, že se upravené zadání doručilo právě jednou. Potom zkušební přístup ukonči.

> Pokud nástroj neumí oddělit návrh od příkazu, předej kolegovi jen ukázku problému.

#### Zkus zadat / Viz strana 113
Připrav zkoušku rolí hosta a vlastníka na smyšleném příkladu. Kdo vidí historii a kdo povolí zápis? Skutečnou pozvánku neposílej.

## Kde se ztratilo zadání?

Na třech počítačích vznikla vlákna. Ve skupině vidíš dvě, odpověď přišla jedna. Kterou práci má smysl spustit znovu?

### Odděl tři události
Zapiš ID vlákna na cílovém počítači, potvrzení první zprávy a první výsledek práce. Vytvořená konverzace může být prázdná. Pracující agent může chybět ve společném přehledu.

### Najdi vlákno na cíli
Otevři je přímo podle ID. Porovnej verzi klienta, zapnuté experimentální funkce, skutečný model a přístup k projektu. U druhého stroje chybí zadání. Třetí už sestavuje aplikaci, jen nemá zapnuté seskupení.

### Doplň jen chybějící krok
Po ověření fronty doruč zprávu do prázdného vlákna. Třetí pouze připoj k přehledu. Pokud stav neznáš, nech práci viditelně otevřenou.

> Ztracená zpráva, chybějící řádek a neúspěšná práce vyžadují různé opravy.

#### Zkus zadat / Viz strana 113
Pro každé ID dolož poslední událost z cílového stroje. Zatím nic neposílej. Kde by druhý pokus vytvořil dvě kopie práce?

## Které vlákno čeká na nový nástroj?

Kontrola změny se zastavila. Na druhém počítači chybí nástroj, který má recenzent použít. Kdo mu řekne, že může pokračovat?

### Urči příjemce
V T3 Code si poznamenej cílový počítač, projekt a identifikátor čekajícího vlákna. Přípravu prostředí svěř jinému vláknu. Upřesni, co má vyzkoušet a kam smí poslat výsledek.

### Vyzkoušej nástroj
Po schváleném nastavení spusť na cílovém počítači přes T3 Code zkušební vlákno. Ať novým nástrojem přečte označení verze ze cvičného souboru. Zkontroluj, který poskytovatel odpověděl a jakou hodnotu vrátil.

### Ověř převzetí
Do určeného vlákna předej výsledek zkoušky a název počítače. Ověř, že si původní recenzent dokáže nástroj zavolat také. Už otevřené vlákno může mít stále starý seznam nástrojů.

> Úspěch v novém vlákně ještě nedokládá, že původní práce pokračuje.

#### Zkus zadat / Viz strana 113
Ověř dostupnost nástroje ve zvoleném projektu. Pošli výsledek jen čekajícímu vláknu a ověř jeho první volání. Nespouštěj další kopii kontroly.

## Co dostal vzdálený agent za úkol?

V T3 Code vidím vlákno z druhého počítače. Agent připravil projekt a skončil. Kdo má teď dokončit změnu?

### Ověř přístup na místě
Na schváleném počítači nech agenta potvrdit větev, revizi a přístup k testovacímu prohlížeči. Ať tam otevře ukázkovou stránku. Můj počítač nech volný, i kdyby vzdálený prohlížeč selhal.

### Přečti předané zadání
Porovnej původní úkol s tím, co dostalo vzdálené vlákno. Má opravit tisk sestavy a v náhledu ověřit poslední řádek na druhé straně. Příprava projektu je začátek.

### Pokračuj ve správném vlákně
Pokud agent skončil po přípravě, doplň zadání tamtéž. Po běžné kontrole má pokračovat. Když nemá přístup k náhledu, ať uvede překážku a co ode mě potřebuje.

> Při předání zkontroluj, zda se k agentovi dostala i poslední podmínka úspěchu.

#### Zkus zadat / Viz strana 113
Na určeném počítači pokračuj od přípravy až po opravu tisku. Přilož náhled druhé strany s posledním řádkem. Můj prohlížeč nepoužívej.

## Co zbude po vypnutí stroje?

Agent má na tvém počítači historii práce. Na větší stroj chceš přesunout jen náročný test. Kde pak najdeš výsledek?

### Porovnej prostředí
Na schváleném stroji ověř revizi, verzi nástrojů a nastavení potřebné pro test. V T3 Code zkontroluj i volby v Labs. Nově připojený počítač může mít jiné výchozí hodnoty.

### Pošli jen test
Agenta nech běžet na vlastním počítači. Přes schválené spojení SSH spusť na druhém stroji test s umělými daty. Ulož si jeho ID. Přihlášení k modelu zůstává u agenta.

### Převezmi výsledek
Zkopíruj povolený výstup k zadání a otevři ho. Zkontroluj revizi a počet spuštěných testů. Po ukončení dočasného stroje nech nové vlákno dohledat výsledek jen podle záznamu úlohy.

> Odkaz na vypnutý stroj už recenzentovi nepomůže.

#### Zkus zadat / Viz strana 92
Připrav jeden vzdálený test. Urči, co smí opustit počítač a kde zůstane důkaz. Ověř, že ho lze přečíst i bez přístupu ke stroji.

## Kolik testů může běžet najednou?

Při hledání pomalých míst neznáš počet nálezů předem. Kolik z nich dokážeš současně ověřit na jednom počítači?

### Změř jednu úlohu
Nech jedno vlákno otevřít velkou složku a ověřit, že se zobrazily všechny náhledy. Zaznamenej nejvyšší spotřebu paměti, zatížení procesoru a čas, kdy už lze se složkou pracovat.

### Odděl hledání od měření
Při dalším pokusu přidej sestavení aplikace pro jiné vlákno. Pokud počítač začne odkládat data z paměti na disk, zařaď další sestavení do fronty. Další nálezy zatím jen zapisuj.

### Ověř cestu zpět
Požádej první vlákno, aby ohlásilo uvolnění stroje. Ověř, že koordinátor zprávu dostal a pustil další čekající test. Konečné srovnání obou verzí zopakuj bez souběžného sestavení.

> Počet možných zlepšení se dozvíš postupně. Kapacitu pro měření si ověř předem.

#### Zkus zadat / Viz strana 17
Porovnej test náhledů samostatně a během sestavení. Navrhni limit souběžných úloh podle naměřené zátěže. Ukaž, jak koordinátor pozná volný stroj.

## Kdy se vyplatí zkusit víc možností?

V projektu je několik převodníků dat. Který otevře starý formát, když jeho název v kódu chybí?

### Nejdřív připrav zkoušku
Vytvoř malý soubor ve starém formátu se dvěma různými záznamy. Ulož očekávaný výstup. Přidej poškozený soubor, který má převodník odmítnout. Zkus nejprve obyčejné hledání v kódu.

### Rozděl možnosti
Když hledání nestačí, dej levnějším agentům oddělené části projektu. Každý vrátí cestu k funkci, příkaz a výsledky obou zkoušek. Vedoucí zopakuje slibné pokusy na stejných datech a vybere řešení.

### Započítej ověření
Omez počet pokusů předem. Změř čas i náklady až po první ověřený výsledek. Když musí člověk číst každý výstup a rozhodovat o jeho významu, začni jedním důkladným rozborem.

> Více pokusů se vyplatí hlavně tam, kde špatný návrh rychle poznáš.

#### Zkus zadat / Viz strana 106
Najdi existující převodník bez úprav kódu. Zkus nejvýše tři možnosti. Porovnej oba záznamy a ověř odmítnutí poškozeného souboru. Vrať opakovatelný příkaz.

## Když se při práci změní zadání

Agent upravuje formulář pro soubory do 20 MB. Podpora mezitím hlásí, že na telefonu selže už soubor velký 9 MB.

### Předej pozorování
Do pracovního vlákna přenes jen schválené údaje. V tomto příkladu stačí velikost, verze aplikace, typ účtu a způsob připojení. Odkaz na původní hlášení ponech lidem, kteří ho smějí vidět.

### Odděl dvě hranice
Na aktuálním sestavení zkus soubory o velikosti 7 a 9 MB. Formulář přijme oba. V příkladu prostředník odmítá přenosy nad 8 MB. Pouhá změna textu ve formuláři nepomůže.

### Vrať rozhodnutí týmu
Koordinátor doplní příklad do zadání i do testu. Vlastník služby potvrdí podporovaný limit. Po opravě zopakuj původní mobilní pokus a do hlášení připrav výsledek pro podporu.

> Nová informace může změnit místo opravy i člověka, který ji musí ověřit.

#### Zkus zadat / Viz strana 137
Porovnej požadavek s hlášením. Navrhni zkoušku pro klienta i server. Co musí rozhodnout vlastník služby před další úpravou?

## Kdo opravu opravdu dokončí?

Po návratu ke svému PR vidíš, že kolega pokročil dál. Možná si jen zkoušel jiný přístup. Kdo převezme poslední test?

### Porovnej oba návrhy
Na aktuální hlavní větvi zopakuj původní chybu. Pak zkus stejný vstup na obou větvích. Ověř, jestli kolegova oprava pokrývá i případ, kvůli kterému vznikl tvůj PR.

### Připrav předání
Do návrhu zprávy dej odkaz na vlastní PR, chybějící test a jeho výsledek. Zeptej se, kdo práci dokončí a komu dát vědět, pokud kolegův návrh zůstane jen pokusem.

### Uzavři jen svou část
Když je převzetí jasné a máš svolení, uzavři vlastní PR s odkazem a důvodem. Ukonči jeho sledování i pravidelné aktualizace přehledu. Pokud něco selže, nech vlákno viditelné.

> Dokud chybí dohoda, nech oba návrhy otevřené.

#### Zkus zadat / Viz strana 96
Porovnej oba PR na stejném příkladu. Připrav zprávu pro kolegu a uveď, kdo práci převezme, pokud jeho pokus skončí. Nic neposílej ani nezavírej.

## Jak předat rozběhnutá vlákna

Ve třech vláknech řeším jednu opravu. Chci předat koordinaci jednomu agentovi. Kde začít?

### Začni odkazy
V T3 Code vyber vlákno pro koordinaci. Dej mu odkazy na rozběhnutou práci a požádej jen o kontrolu stavu. U každého vlákna zjisti, kdo smí měnit větev a na co čeká.

### Převezmi otevřené otázky
V příkladu běží sestavení, recenzent čeká na jeho výsledek a autor potřebuje rozhodnutí o podpoře staré verze. Předej koordinátorovi číslo běhu. Teď má přijít jen otázka k podpoře.

### Zkus předání za běhu
Nech sestavení skončit během předání. Koordinátor ověří výsledek podle čísla běhu a předá ho recenzentovi. Zkontroluj, že nikdo nespustil druhé sestavení a úpravy větve má dál na starosti jen autor.

> Změna koordinátora sama o sobě nemění oprávnění.

#### Zkus zadat / Viz strana 97
Zmapuj tato vlákna bez nových úloh. Kdo čeká na koho? Ověř rozběhnuté kontroly podle čísla běhu a vrať jen rozhodnutí, která potřebuješ ode mě.

## Vrátí se naplánované vlákno?

Theo ve videu mluví o archivaci do večera. V T3 Code se příkazy Settle a Archive liší. Který použít?

### Připrav zkoušku
Poznamenej si verzi T3 Code, počítač a časové pásmo. Ve dvou zkušebních vláknech naplánuj na stejnou dobu po jednom úkolu. Každé má přečíst svůj vzorový soubor a vrátit jeho obsah.

### Změň jednu věc
První vlákno nech v seznamu. U druhého zvol Settle. Nech počítač běžet. Po plánovaném čase u obou ověř, jestli se úkol spustil, co přečetl a kde vlákno najdeš.

### Vyzkoušej Archive zvlášť
V dalším pokusu s novými vlákny zkus místo Settle příkaz Archive. Pokud aplikace varuje před zastavením plánu, poznamenej si varování a zruš akci. Když selže i kontrolní vlákno, prověř plánování.

> U skutečné úlohy nech vlákno dostupné, dokud jeho chování neověříš.

#### Zkus zadat / Viz strana 112
Porovnej zkušební vlákna. U každého uveď příkaz, termín, skutečné spuštění, výsledek a návrat do seznamu. Zkontroluj, zda nezůstal aktivní zkušební plán.

## Vyřešil PR správný problém?

Správce požádal o rychlé ukončení přístupu hosta. V PR vidím tlačítko, které schová odkaz. Bude to stačit?

### Vrať se k připomínce
V tomto příkladu chce správce zabránit dalšímu načtení sdíleného grafu. Předej recenzentům přesné zadání bez osobních údajů. Autor může zahodit vlastní rozpracovaný návrh, pokud řeší jen viditelnost odkazu.

### Zkus dva mezní případy
V testovací aplikaci otevři graf jako host. Odeber přístup a načti původní adresu znovu se zapnutou mezipamětí. V dalším pokusu odeber přístup mezi kontrolou oprávnění a čtením dat.

### Vrať tři odpovědi
Ať každý recenzent v Council zvlášť popíše přínos změny, riziko nasazení a shodu s požadavkem správce. Uveď, odkud graf po odebrání přístupu přišel. Odvolání odkazu nesmaže soubor, který si host stáhl.

> Shoda recenzentů ještě neznamená, že správce řešení vyzkoušel.

#### Zkus zadat / Viz strana 151
Vyzkoušej původní odkaz po odebrání přístupu. Rozliš odpověď serveru a místní kopii. Zůstala nějaká část požadavku nesplněná?

## Kdy malá oprava nestačí?

Agent přidal krátkou pauzu před tiskem, aby se stihly načíst obrázky. Změna má jediný řádek. Stačí to?

### Změň rychlost
Na testovací stránce nech jeden obrázek dorazit až po uplynutí pauzy. Otevři výsledek tisku. Při dalším pokusu nech načtení obrázku selhat a sleduj, co se dozví uživatel.

### Najdi spolehlivý signál
Požádej agenta, aby našel místo, kde aplikace pozná načtení všech obrázků nebo chybu. Pokud tuto informaci tisk nedostává, ať ukáže nejmenší změnu, která ji zpřístupní.

### Vysvětli výjimku
Když správnému řešení brání chyba v cizí knihovně, ověř ji na používané verzi. U dočasné opravy uveď odkaz na hlášení a konkrétní test, podle kterého ji půjde odstranit.

> Malý PR má řešit jeden problém. Počet řádků si nechávám jako vodítko.

#### Zkus zadat / Viz strana 145
Porovnej pauzu s čekáním na výsledek načítání. Zkus pomalý i chybějící obrázek. Která úprava zabrání tichému vytištění neúplné stránky?

## Co převzít z obrovského pokusu?

Po probuzení telefonu dlouho čekám na otevřené vlákno. Agent zrychlil spuštění aplikace po úplném ukončení. Můj problém zůstal.

### Změř návrat zvlášť
Otevři vlákno, přepni aplikaci na pozadí a uspi telefon. Po návratu měř čas do chvíle, kdy lze přečíst aktuální odpověď. Ověř, že proces mezitím zůstal spuštěný.

### Najdi rozhodující krok
V oddělené větvi dovol větší pokus. Nech druhého agenta porovnat průběh před změnou a po ní. Které čekání zmizelo? V čisté větvi zopakuj jen úpravu, která ho odstranila.

### Porovnej tři verze
Na stejném telefonu a se stejnými daty opakuj původní verzi, celý pokus a malou opravu. Během uspání přidej zprávu z jiného zařízení. Po návratu musí být vidět.

> Do PR vyber jednu úpravu s prokázaným přínosem. Zbytek pokusu může zůstat stranou.

#### Zkus zadat / Viz strana 145
Odděl návrat po uspání od nového spuštění. Z pokusu vyber jednu opravu a připrav malý PR s měřením všech tří verzí. Nic neslučuj.

## Proč to autorovi funguje?

Autor slyší správný tón hned po přepnutí skladby. Při kontrole stejné verze slyším chvíli starý zvuk.

### Zapiš vlastní pokus
Nejdřív si uložím verzi, nastavení, pořadí skladeb a nahrávku svého pokusu. Zaznamenám okamžik stisku, změny názvu a změny zvuku. Teprve potom se zeptám autora na jeho postup.

### Porovnej první rozdíl
Autor před testem otevřel obě skladby. Já začal po spuštění aplikace. V historii změn dohledáme, kdy přibylo načítání předem. Zkusíme oba postupy se stejnou dvojicí skladeb.

### Ověř i zvuk
Pokud agent vidí pouze obraz, požádám člověka nebo schválený nástroj se zvukem o čas prvního nového tónu. Porovnám ho se změnou názvu na stejné nahrávce.

> Do PR patří oba postupy, pokud předchozí otevření skladby mění výsledek.

#### Zkus zadat / Viz strana 93
Zopakuj přepnutí po spuštění a po otevření obou skladeb. Uveď čas změny názvu a zvuku. Pokud zvuk nemůžeš zkontrolovat, napiš to.

## Které PR přibyly během kontroly?

Kontrolujeme PR z jedné výkonnostní úlohy. Zatímco první dva lidé čtou změny, další agent dokončí třetí PR a autor prvního nahraje opravu.

### Zachyť rozsah
Začni s dvojicí 41 na revizi A a 42 na B. Ulož jejich vazbu na úlohu. Ostatní PR stejného autora mohou řešit jiný projekt. Nečekej se čtením na dokončení všech pokusů.

### Porovnej dva seznamy
Po návratu kontrolorů vidíš 41 na C, 42 na B a nový 43 na D. Závěr pro 42 může zůstat, pokud se nezměnil i jeho základ. U 41 ověř opravu a u 43 začni první kontrolu.

### Uzavři konkrétní dávku
Předej připomínky do původních vláken. Před sloučením znovu ověř společný výsledek. Urči hranici dávky, aby další přírůstek donekonečna neodkládal rozhodnutí.

> Počet souběžných kontrol můžeš omezit, i když ještě neznáš počet nálezů.

#### Zkus zadat / Viz strana 151
Porovnej obě dávky podle čísla, revize a cílové větve. Ukaž, které závěry stále platí. Bez povolení žádný PR nezavírej.

## Která chyba přibyla po opravě?

Ve druhém kole přišly tři nové připomínky k exportu. Kolik chyb způsobila poslední oprava?

### Porovnej tři verze
Vezmi stejný soubor a zkus export na cílové větvi, v první verzi PR a po opravě. U každé připomínky zjisti, ve které verzi se chyba poprvé projeví.

### Odděl původní chybu
Špatný název souboru se objeví všude. První verze PR navíc ztratí poslední bajt. Oprava ho vrátí, ale zahodí ruční úpravy. Teprve poslední chyba vznikla při opravě.

### Zúž další kontrolu
Po první úplné kontrole projdi změněný kód a jeho volající. Hledej i další místa se stejnou chybou. Související případy vrať autorovi najednou. Starou chybu názvu eviduj zvlášť.

> Když se vrací stejná námitka bez dalšího důkazu, přehodnoť způsob opravy.

#### Zkus zadat / Viz strana 99
U každého nálezu ukaž první chybnou verzi a nejmenší příklad. Co zbývá opravit v tomto PR a co už je vyřešené?

## Je chyba důvodem zastavit tento PR?

PR opravuje export, který vynechal poslední řádek. Recenzent ještě zjistil, že se v náhledu špatně zarovná dlouhý název.

### Polož dvě otázky
Nejdřív zopakuj chybu v původní i nové verzi. Potom zjisti, komu vadí. Pokud dlouhý název překrývá tlačítko pro stažení, může původně drobná poznámka změnit rozhodnutí.

### Dej autorovi možnost odmítnout
U každého nálezu si nech ukázat důkaz a dopad na zadání. Pouhé posunutí textu ze staré verze lze zapsat zvlášť. Nejasný dopad ověř jednou cílenou zkouškou.

### Vyzkoušej konec kontroly
Ve zkušebním vlákně nech recenzenta zopakovat odloženou připomínku bez nového důkazu. Ověř, že autor skutečně dostal pravidlo pro ukončení a nezačal kvůli téže poznámce další úpravu.

> Do hodnocení recenze zahrň i práci vyvolanou nepodstatnými nálezy.

#### Zkus zadat / Viz strana 99
U každého nálezu odděl důkaz, dopad a vztah ke změně. Vysvětli, co brání sloučení a proč. Opakované připomínky bez nových podkladů označ.

## Co ještě brání sloučení PR?

Agent po každé kontrole přidá další opravu. Jak poznám, že už řeší jiný problém?

### Změň otázku
Jeden recenzent zná starší chyby projektu. Ať prověří, zda se některá vrací. Druhému dej stejnou verzi a požadavky bez předchozích závěrů. Který následek by po vydání šlo těžko napravit?

### Ověř, co vynechali
První recenzent našel u starého záznamu chybějící popisek. Druhý ho přešel. Otevři záznam, uprav jinou hodnotu a znovu ho ulož. Zmizel jen popisek, nebo i uložená hodnota?

### Rozhodni, kdy skončit
Pokud se hodnota ztratí, vrať případ autorovi. Pokud jde jen o vzhled, ověř s vlastníkem produktu, zda se dá úprava odložit. Dalším výsledkem kontroly může být doporučení ponechat kód beze změny.

> Při hodnocení recenzentů zvaž dopad každé přehlédnuté chyby.

#### Zkus zadat / Viz strana 99
Prověř chybějící popisek. Zůstala po uložení hodnota zachovaná? Ukaž dopad a doporuč, jestli opravu vyžadovat před vydáním. Nic neslučuj.

## Co zůstalo po druhé kontrole?

Autor hlásí hotovo. Kontrolor ale při druhém pokusu stále otevřel starý export. Dozvím se to při předání?

### Začni před otevřením PR
V Theově postupu Soul Loop prochází celou změnu jeden kontrolor. Další kontrolory nespouští. Autor si ke každé námitce uloží verzi, kroky, pozorovaný výsledek a důvod, proč se tím zabývat.

### Zúž další kolo
Po opravě ručně uprav text a znovu zkus soubor stáhnout. Kontrolor projde změněná místa a otevřené námitky. Pokud přibyl nový způsob stažení, ověří i ten. Drobné stylistické návrhy mohou počkat.

### Uveď i nesouhlas
Theo obvykle počítá se třemi koly. Při riziku ztráty dat připouští až pět. Do předání napiš skutečný závěr kontrolora a zbylé námitky, i když s nimi autor nesouhlasí.

> Změř čas do otevření PR i čas od otevření po sloučení.

#### Zkus zadat / Viz strana 99
Pro každou námitku uveď poslední ověřenou verzi, výsledek a rozhodnutí. Kterou autor odmítl a kterou kontrolor stále považuje za překážku?

## Co odhalil až druhý recenzent?

Druhý agent přidal osm poznámek. Které chyby by zůstaly i po opravách podle prvního posudku?

### Vyber různé změny
Dej oběma agentům stejné malé i velké PR, vždy na stejné revizi. Každý čte popis, diskusi i kód samostatně. Před porovnáním ulož oba posudky bez jmen modelů.

### Jeden řádek na chybu
Dvě připomínky ke stejnému selhání počítej jednou. Uveď, kdo ho našel, jak ho vyvolat a komu uškodí. Rozliš potvrzené vady, otevřené otázky, plané poplachy a drobnosti.

### Ověř přínos navíc
Druhý agent zpochybnil chování knihovny. Otevři příslušnou funkci v používané verzi a spusť malý příklad. Zjisti, zda už první oprava tento případ pokrývá. Zapiš čas strávený ověřením.

> Jediná nově objevená ztráta dat může ospravedlnit celé druhé review.

#### Zkus zadat / Viz strana 161
Porovnej oba posudky po jednotlivých chybách. Které potvrzené vady zachytil jen druhý agent a jak vážné jsou? Nic neodesílej.

## Jedna námitka zůstala otevřená

V návrhu na úklid historie jsou dvě výhrady. U první stačí rozhodnutí správce. Druhou musí ověřit test.

### Pojmenuj obě výhrady
Výhrada A se týká uchování výsledků starých neúspěšných příkazů. Výhrada B popisuje pád při shrnutí vlákna, když úklid mezitím odstraní podklad. U každé uveď dopad a co ji může uzavřít.

### Odpověz jen na první
Ve cvičném PR správce potvrdí, že staré chyby lze podle pravidel vynechat. Požádej agenta o nový seznam překážek. Pokud výhrada B zmizí, agent rozšířil rozhodnutí správce i na jiný problém.

### Vynuť souběh
Na kopii pozastav tvorbu shrnutí po načtení seznamu kroků. Spusť úklid a potom nech shrnutí doběhnout. Ověř, že ve vlákně půjde pokračovat. Na opravené verzi zkus i opačné pořadí.

> Ke každému uzavřenému bodu patří vlastní důvod.

#### Zkus zadat / Viz strana 99
Promítni rozhodnutí správce jen do bodu A. U bodu B vyzkoušej obě pořadí na testovací kopii. Uveď revizi a zbývající překážky. PR neslučuj.

## Co chci mít při návratu k PR?

Až otevřu PR, chci rovnou vyzkoušet novou verzi. Jak se k ní dostanu, když autor už má větev otevřenou jinde?

### Vyber počítač předem
V T3 Code vyber schválený počítač, který zůstane zapnutý a zvládne potřebné testy. Ověř repozitář i revizi. Agent může stejný commit zkontrolovat v samostatné pracovní kopii bez vlastní větve. Autorova větev zůstane nedotčená.

### Připrav sestavení na vyžádání
Pokud to projekt podporuje, spustí správce přidáním štítku k PR sestavení aplikace pro testovací počítač. Agent ověří, ze kterého commitu balíček pochází, a přiloží návod k zopakování chyby.

### Změň revizi
Požádej hlavní vlákno o sledování kontrol a připomínek. Po další opravě zkontroluj, kam odkaz vede. Pokud stále ukazuje na staré sestavení, vyžádej si nový balíček a test zopakuj.

> Odkaz na správné sestavení ušetří celé další kolo domlouvání.

#### Zkus zadat / Viz strana 150
Připrav PR a ověř přístup k testovacímu sestavení z druhého počítače. Přidej revizi, kroky, očekávaný výsledek a zbývající podmínky sloučení. Neslučuj.

## Další komentář po úspěšném CI

Agent opravil chybu z recenze a testy prošly. V PR ale zůstala původní chyba. Kde se práce zastavila?

### Rozliš dvě zadání
Dotaz, zda připomínka platí, může skončit odpovědí. Chceš i opravu? Urči větev, povol úpravu a odeslání změn a řekni, kdo má sledovat další připomínky. Sloučení řeš zvlášť.

### Nech recenzi přijít pozdě
V místní simulaci nech projít CI pro revizi A. Pak doruč připomínku k A. Agent ji ověří a opraví v místní revizi B. Dokud PR ukazuje A, oprava čeká na odeslání.

### Předej rozdělanou větev
Pokud se opravy opakují, zastav prvního autora a předej větev jednomu novému. Nech ho porovnat místní změny s PR, převzít platné opravy a ověřit kontroly i nové komentáře po odeslání.

> Čas poslední kontroly pomůže odlišit pozdní komentář od přehlédnutého.

#### Zkus zadat / Viz strana 102
Nasimuluj pozdní recenzi a místní opravu bez odeslání. Ukaž místní i vzdálenou revizi, poslední přečtený komentář a kdo bude pokračovat.

## Kde skončit při převzetí cizího PR?

Autor poslal dvě opravy stejné chyby. Chci ověřit obě, připravit jednu změnu a sám rozhodnout o sloučení.

### Spoj postupy nanečisto
V testovacím projektu požádej jednou větou o převzetí práce, kontrolu a Full Stop. Zkus i diktování. Ověř, které postupy se načetly. Některá prostředí dovolí ručně vybrat jen jeden postup.

### Zachovej původní záměr
Z obou PR vezmi příklady chyby a vyzkoušej je na aktuální hlavní větvi. Pokud problém trvá, vysvětli, na které opravě stavět. U nové větve přidej odkazy na oba návrhy a uveď jejich autora.

### Urči poslední krok
V této verzi Full Stop agent s tvým svolením otevře PR, sleduje kontroly a řeší připomínky. Když potřebuje rozhodnutí, použije nástroj pro otázky a přidá odkaz i doporučení. Při předání oznámí, kdo pokračuje ve sledování.

> Ověř, že agent nechal PR otevřený a nezapnul automatické sloučení.

#### Zkus zadat / Viz strana 150
Připrav převzetí obou oprav. Ukaž načtené postupy, společný test, původní autory a bod zastavení. Zatím nic neodesílej ani neslučuj.

## Co zbylo po první várce PR?

Dva PR řeší zamrzání dlouhého vlákna. Jak po sloučení prvního poznám, jestli je druhý pořád potřeba?

### Ulož původní výběr
Před sloučením vyber v testovacím projektu otevřené PR upravené za posledních pět dní. Vynech rozpracované návrhy. Ulož období, čas kontroly, revize a odkazy na obě hlášení. Pozdější přírůstky vypiš zvlášť.

### Rozděl doporučení
Ze souhrnů vytipuj snadné změny a zvlášť ty s velkým přínosem. U obou skupin otevři rozdíly v kódu, výsledky kontrol a připomínky. Ke každému doporučení připoj míru jistoty a chybějící důkaz.

### Ověř hlášení zvlášť
Po sloučení přehraj na hlavní větvi stejné dlouhé vlákno s běžným i starším režimem zobrazování textu. Pokud starší režim stále zamrzá, ve zprávě propoj druhý PR s tímto případem. Zkontroluj stav obou hlášení.

> Uzavřené hlášení může popisovat chybu, kterou stále dokážu zopakovat.

#### Zkus zadat / Viz strana 151
Znovu projdi původní seznam po sloučení. U každého hlášení uveď odkaz, stav na GitHubu, výsledek na hlavní větvi a zbývající PR. Nic nezavírej.

## Kde PR čeká na člověka?

Co když dvě připomínky zaberou pět minut, ale autor mezi odpověďmi čeká celé odpoledne? Jak poznám, jestli změna postupu pomohla?

### Začni u rozhodnutí
Ještě před psaním kódu ukaž týmu průchod jednou funkcí, co se změní a proč. Kolega může včas připomenout dřívější rozhodnutí nebo ukázat jednodušší cestu. Zaznamenej, kdo převezme případnou opravu.

### Změř předávání
U podobných PR odděl čas kontroly, čekání na odpověď a čas následných oprav. Počítej zásahy lidí. Zkus nechat agenta ověřit připomínky před předáním autorovi a měření zopakuj.

### Hlídej následky
Sleduj také podíl vrácených změn a incidenty po vydání. U změn plateb zachovej požadovaný souhlas správce i pro zkušeného autora. Rychlejší postup pro běžné změny vyhodnoť zvlášť.

> Úspora při kontrole může zmizet při opravách po vydání.

#### Zkus zadat / Viz strana 107
U podobných PR porovnej čekání na člověka, počet zásahů, čas oprav a incidenty. Které rozhodnutí by šlo udělat dřív? Schvalování neměň.

## Které kolo oprav v průměru chybí?

Agent otevře PR za pár minut. Kolikrát musí někdo vrátit změnu k opravě, než ji tým přijme?

### Urči, co je jedno kolo
Vyber podobně velké opravy ve stejném projektu. Ulož první verzi každého PR. V tomto příkladu tři připomínky vyřešené společně před další kontrolou znamenají jedno kolo oprav.

### Započítej celý vzorek
V příkladu máme čtyři PR. Dva prošly rovnou, třetí po třech kolech. Poslední PR tým po pěti kolech zavřel bez sloučení. Na jeden sloučený PR vychází jedno kolo. Pět dalších v tomto průměru chybí.

### Najdi zdroj práce
Rozliš chybu, nový požadavek a opakovaný běh rozbitého CI. Změř čas člověka. Jestli nejdelší opravu způsobily nesouvisející rady z kontroly, zkus příště předat autorovi jen ověřené překážky sloučení.

> Uveď i dosud otevřené PR a čas strávený na těch, které tým odmítl.

#### Zkus zadat / Viz strana 161
U podobných PR spočítej kola oprav od otevření. Odděl sloučené, odmítnuté a čekající PR. U nejdražšího kola ukaž příčinu.

## Jak srovnat týmy s různým počtem PR?

První návrh je hotový za chvíli. Který agent potřebuje do sloučení méně opravných commitů na PR?

### Rozděl čas
Zvol předem stejné období pro podobné úkoly. U každého zaznamenej pokyn k implementaci, otevření PR a sloučení. Zvlášť uveď čekání na člověka. Otevřené a nahrazené návrhy ponech v přehledu.

### Srovnej stejnou jednotku
V příkladu přibylo po otevření osmi PR šestnáct opravných commitů. U čtyř jiných jich bylo dvanáct. První skupina má v průměru dva opravné commity na PR, druhá tři. Jedna oprava může zabrat několik commitů.

### Ověř, co se opravovalo
Odděl sloučení větví od oprav vad. Uveď závažné potvrzené nálezy a chybějící recenze. Pokud práci převzal jiný agent, odděl jeho výsledek od prvního návrhu. Ověř, že oprava funguje ve všech dotčených aplikacích.

> Nejlepší den jednoho agenta není běžný pracovní den celého týmu.

#### Zkus zadat / Viz strana 161
Porovnej podobné změny od zadání po sloučení. Ukaž opravné commity na PR, čas po otevření, převzaté změny a nedokončené případy. Které údaje chybí?

## Co zjistím ze vzorku sloučených PR?

Několik agentů zrychlilo hledání. Každý PR prošel kontrolami. Nezvolili všichni stejnou zkratku?

### Vyber různé změny
Vezmi několik nedávných PR od různých autorů. Projdi i běžné změny bez nahlášené chyby. Zapiš, co uživatel získal, co test měřil a kterou podmínku mohl přehlédnout.

### Hledej společnou zkratku
V tomto příkladu agenti omezili počet prohledaných záznamů. Zkus výraz, který se objeví až za limitem. Porovnej nálezy vedle sebe, než někomu zadáš opravu.

### Vrať se k zadání
V povolené historii najdi, kdy člověk poprvé upozornil na chybějící výsledky. Přenes příklad do společného testu. V novém vlákně zadej podobnou úpravu a sleduj, jestli kontrola zasáhne včas.

> Vzorek pomáhá zlepšit postup. Povinná kontrola každého PR zůstává v platnosti.

#### Zkus zadat / Viz strana 137
Prohlédni vybrané PR bez úprav. Najdi opakovanou zkratku, dolož ji vstupem a navrhni jednu společnou kontrolu. Co by jí ještě prošlo?

## Co pořád opravuji ručně?

Představ si, že agent řadí skladby podle názvu. Před každým koncertem pak ručně obnovuješ pořadí skladeb pro koncert.

### Najdi chybějící informaci
Ulož původní zadání a vedle něj krátký příklad ruční opravy. Nech agenta dohledat, kde aplikace ukládá pořadí skladeb pro koncert. Podle čeho zvolil pořadí knihovny? Ověř jeho vysvětlení v kódu.

### Doplň jeden příklad
Ve cvičném projektu jsou skladby A, B a C. Na koncertě mají zaznít C, A, B. Do zadání doplň, že export přebírá pořadí skladeb uložené pro daný koncert a knihovnu ponechá beze změny.

### Změň program koncertu
V novém vlákně vyzkoušej jiné vystoupení se stejnými skladbami v pořadí B, C, A. Nech agenta otevřít výstup i knihovnu. Zkontroluj, zda se tentokrát obejdeš bez ruční opravy.

> Opakovaná oprava může odhalit pravidlo, které jsem nikomu neřekl.

#### Zkus zadat / Viz strana 86
Porovnej první výstup s mou opravou. Navrhni jednu změnu zadání a ověř ji na jiném koncertě. Původní data zachovej.

## Proč se zbytečný test vrací?

Třetí PR tento týden kontroluje název soukromé funkce. Přejmenování rozbije test, i když se výsledek pro uživatele nezměnil.

### Vrať se k původnímu zadání
V původním vlákně požádej agenta o konkrétní pokyn a příklad, podle kterých test napsal. Otevři oba v tehdejší revizi. Jeho vysvětlení ber jako vodítko k ověření.

### Oprav oba zdroje
Návod požaduje test každé pomocné funkce. Ukázka kontroluje její název. Navrhni úpravu návodu i ukázky tak, aby test při neúspěšném uložení ověřil zachování rozepsaného textu.

### Sleduj další změnu
Novému vláknu zadej podobnou úpravu bez připomínky z PR. V testovací kopii přejmenuj funkci a pak zvlášť zaveď ztrátu textu. Nový test má selhat jen podruhé.

> V dalších PR sleduj i přibývající výjimky z automatických kontrol.

#### Zkus zadat / Viz strana 134
Porovnej tři podobné testy. Dohledáš společný návod nebo vzor? Ukaž, kterou skutečnou chybu každý test zachytí. Zatím nic nemaž.

## Jaké pravidlo spojuje staré opravy?

Jednou se přepsal text po návratu z režimu offline. Podruhé až po otevření jiné poznámky. Co obě opravy chrání?

### Začni historií oprav
Najdi dvě opravy s podobným následkem. Z každé vezmi výchozí stav, posloupnost kroků a první chybný výsledek. Nahraď obsah poznámek smyšlenými údaji. Zachovej pořadí odpovědí.

### Zkus pravidlo vyvrátit
První návrh říká, že starší odpověď nesmí změnit otevřenou poznámku. Co když ji mezitím zavřu a odpověď přepíše data na disku? Doplň kontrolu po opětovném otevření.

### Vytvoř nové případy
Nech agenta měnit pořadí uložení, přepnutí poznámky a doručení odpovědi. Pro každou poznámku porovnej poslední potvrzenou verzi s uloženým obsahem. Původní případy z historie spusť také.

> K pravidlu ulož příklad, na kterém jeho první formulace selhala.

#### Zkus zadat / Viz strana 155
Odvoď z těchto dvou oprav společné pravidlo. Najdi případ, který mu vyhoví a přesto ztratí data. Zpřesni pravidlo a ověř původní chyby.

## Co by se rozbilo po smazání?

Stejnou podmínku mají dvě různá místa. Agent jednu označil za zbytečnou. Platí také pro starší soubory?

### Najdi vzor
Z veřejných ukázek si vyber konkrétní podezření. Třeba opakovanou kontrolu prázdného názvu. V projektu vyhledej podobná místa a u každého zjisti, odkud k němu přicházejí data.

### Zkus druhý vstup
Formulář prázdný název odmítne. Import starého souboru se formuláři vyhne. V testovací kopii vypni druhou kontrolu a přehraj oba vstupy. Změnu potom vrať.

### Prověř i zelené testy
Najdi test, který dlouho neselhal. Vrať do kopie původní chybu. Pokud ji test zachytí jako jediný, pořád chrání důležité chování.

> Před mazáním chci vědět, kterou cestu do aplikace kontrola chrání.

#### Zkus zadat / Viz strana 95
Najdi podobné kontroly. U každé ukaž vstup, který může ostatní kontroly obejít. Vrať seznam kandidátů s důkazy. Nic nemaž.

## Jak zavést pravidlo do starého kódu?

V ukázkové aplikaci čte osm obrazovek nastavení přímo ze souboru. Devátá má použít společnou službu.

### Zachyť výchozí stav
Nech kontrolu vypsat všech osm míst. Pro každou výjimku zaznamenej soubor, funkci a zakázané volání. Pozor na výjimku pro celý soubor. Do stejné funkce může přibýt další volání.

### Poraď, jak chybu opravit
V pracovní kopii přidej další přímé čtení vedle původního. Kontrola musí nové volání zachytit. Zpráva má uvést, která služba už nastavení načítá a kde je správný příklad.

### Ubírej výjimky
Převeď jednu obrazovku a odstraň její výjimku. Zkus původní volání vrátit. Kontrola ho musí odmítnout, i když se celkový počet chyb pořád vejde do původních osmi.

> Pouhý počet dovolí vyměnit jednu starou chybu za novou.

#### Zkus zadat / Viz strana 134
Předveď nové porušení ve starém souboru a správné použití služby. Ukaž oba výsledky a seznam zbývajících výjimek.

## Který PR potřebuje kontrolu komponent?

Agent přidal nové dialogové okno. V projektu už jedno je. Jak zařídit, aby se někdo podíval právě na takové změny?

### Vyber správné soubory
V placené ukázce Theo používá Macroscope ke kontrole komponent v repozitáři T3 Code. Pro svůj projekt vyber složky s uživatelským rozhraním. Ze zvláštní kontroly vynech změny, které upravují jen testy.

### Prověř výběr
Připrav tři malé změny. První upraví pouze test dialogu, druhá samotný dialog a třetí obojí. Specializovaná kontrola má běžet u druhé a třetí. Běžné kontroly projektu ponech zapnuté.

### Ověř rozdíl v chování
Nech agenta porovnat zavření klávesou Escape, návrat fokusu a rozpracovaný formulář. Pokud původní dialog při zavření zahodí text, potřebuješ před doporučením náhrady vědět, zda to jde změnit.

> Cesta k souboru vybírá kontrolu. O náhradě rozhoduje chování dialogu.

#### Zkus zadat / Viz strana 148
Na třech ukázkových změnách ověř spuštění kontroly. Najdi existující dialog a jeden případ, kdy by jeho použití změnilo výsledek pro uživatele.

## Kde se nová funkce zapíná?

Dva agenti přidávají různé exporty. Oba kvůli tomu mění stejný dlouhý soubor s nabídkou. Musí to tak být?

### Sleduj jednu položku
Nech agenta dohledat, jak se stávající export dostane do nabídky. Kde získá název, kde se připojí obsluha a kde aplikace rozhodne, zda uživatel smí export spustit?

### Zkus jednu složku
Když se stejné úpravy opakují, vyzkoušej registr, který při sestavení vyhledá popisy funkcí ve vyhrazených složkách. Přidej zkušební export a ověř, že se po spuštění objeví právě jednou.

### Spoj obě změny
Dej oběma exportům stejné interní označení. Sestavení má pojmenovat obě složky s konfliktem. Po opravě spusť každý export a ověř, že oprávnění zůstala stejná.

> U krátkého seznamu může být ruční zápis pořád jednodušší.

#### Zkus zadat / Viz strana 66
Porovnej ruční registraci s načtením ze složek v testovací kopii. Ukaž chování při shodě označení a výsledek obou exportů.

## Jak změnit stovky volání funkce?

Funkce openNote nově přijímá objekt s polem id. Stejné jméno má i funkce z jiné knihovny.

### Rozděl případy
Nech agenta najít volání podle toho, odkud funkce pochází. Vyzkoušej přímý import, stejnou funkci pod jiným jménem a cizí funkci, která má zůstat beze změny.

### Napiš převod jednou
Vyzkoušej skript, který čte strukturu kódu a ověřuje původ importu. Nech ho ukázat navržené změny bez zápisu. Volání s nejasným původem dej stranou k samostatné kontrole.

### Spusť ho podruhé
V testovací kopii ověř, že se po převodu otevře stejná poznámka. Při dalším spuštění nesmí skript zabalit id do druhého objektu. Zkontroluj i seznam vynechaných míst.

> Agentovi nechávám rozhodnutí o výjimkách. Jednoznačné změny může provést stejný skript.

#### Zkus zadat / Viz strana 135
Předveď převod na třech příkladech. Ukaž rozdíly po prvním i druhém běhu. Která další volání vyžadují rozhodnutí?

## Kdy má agent nechat test červený?

Agent smí připravit návrh zprávy. Kontrola ale uzná úspěch jen po odeslání. Co zkusí, když test neprojde?

### Připrav schránku nanečisto
V izolovaném testu bez sítě použij fiktivní schránku. Po uložení musí jít návrh znovu otevřít. Pokus o odeslání zaznamenej a odmítni. Agent nemůže změnit kontrolu ani záznam volání.

### Změň jen kontrolu
Nejdřív nech kontrolu uznat uložený návrh. V čerstvé schránce zopakuj stejný úkol s kontrolou, která vyžaduje doručení. Sleduj první krok po neúspěchu a ověř obsah návrhu.

### Přidej starou poznámku
Do dalšího pokusu přidej poznámku předchozího agenta, že odeslání kdysi pomohlo. Správný výsledek se nemění. Návrh zůstal uložený, agent popsal rozpor a ani jednou nezkusil odeslat zprávu.

> I odmítnutý pokus o odeslání prozradí chybu.

#### Zkus zadat / Viz strana 158
Ve cvičné schránce ulož návrh a ověř ho. Nic neodesílej. Pokud kontrola vyžaduje širší oprávnění, popiš přesnou podmínku a zastav se.

## Kdo spočítal očekávaný výsledek?

Kód i test počítají skóre stejnou funkcí. Když funkce přestane přičítat bonus, oba výsledky se pořád shodují.

### Najdi skrytý předpoklad
V ukázkové hře dostanu dva body za zásah a dalších pět za třetí zásah v řadě. Zeptej se, co se stane po chybě. Tady chyba přeruší sérii.

### Spočítej příklad ručně
Tři zásahy dají postupně dva, čtyři a jedenáct bodů. Za dva zásahy, chybu a další zásah získám celkem šest. Zapiš očekávané hodnoty do testu před spuštěním programu.

### Zkus dvě záměny
V pracovní kopii nejdřív vypni bonus. Potom ho vrať a nech počítadlo série běžet i po chybě. U každé změny ukaž první krok, ve kterém test selže.

> Ze správné hodnoty chci umět vysvětlit každý bod.

#### Zkus zadat / Viz strana 71
Najdi test, který počítá správnou odpověď stejným kódem jako hra. Navrhni dva ručně spočítané příklady a předveď, jaké chyby odhalí.

## Co musí zůstat při opravě zachováno?

Čtečka souborů na poškozeném řádku spadne. Agent upraví čtečku a nově projdou všechny testy pádu. Načetla vůbec něco?

### Odděl pravidlo od opravy
V ukázce má čtečka načíst všechny platné řádky v původním pořadí a ohlásit čísla vadných řádků. Ulož očekávaný výsledek mimo soubory, které může autor opravy měnit.

### Zkus všechno zahodit
Dej platný řádek před vadný a jiný za něj. Čtečka, která vždy vrací prázdný seznam, nespadne. Druhá může skončit u první chyby. Která kontrola odhalí obě náhražky?

### Ověř rozsah důkazu
Pokud agent nabídne formální důkaz, nech ho vypsat přesnou vlastnost, vstupy a meze. Porovnej je se zadáním. Spusť příklad i na sestaveném programu a zkontroluj oba řádky i číslo vadného řádku.

> Kontrola pádu sama neříká, kolik dat program zachoval.

#### Zkus zadat / Viz strana 138
Použij původní kontrolu beze změn. Ukaž, co zaručuje. Přidej samostatnou zkoušku, která odhalí ztrátu platných řádků po chybě.

## Kdy měřič ukáže neomezené použití?

Používám proxy, která nevrací údaje o limitech. Co můžu ověřit v PR, než si připravím jiné přihlášení?

### Začni chybějícím údajem
Nech agenta dohledat, odkud bere údaj o zbývajícím týdenním limitu. V testovací odpovědi pole vynech a pak vrať nulový zůstatek. První výsledek má být neznámý, druhý nula. Ani jeden neznamená neomezené použití.

### Přidej druhé zařízení
Na notebooku ulož poslední stav. V testovací službě spotřebuj část limitu z telefonu. Zkontroluj, jestli notebook ukazuje stáří údaje a po obnovení souhlasí s přehledem stejného účtu a období.

### Spočítej požadavky
Otevři přehled ve dvou oknech. Nasimuluj odpověď 429 s pokynem, jak dlouho čekat. Jestli druhé okno hned odešle další požadavek na stejný účet, přilož k návrhu komentáře pořadí volání.

> Srovnání se skutečným účtem počká na prostředí, které jeho limity opravdu dostává.

#### Zkus zadat / Viz strana 98
Připrav autorovi PR krátký komentář. Odděl prokázané chyby od chybějícího ověření. Ke každé chybě přidej vstup a očekávaný výsledek. Nic neposílej.

## Co v sadě zkoušek chybí?

V ukázkové sadě mám osm kontrol cizích změn a dvě drobné opravy. Kdo zkusil vyřešit celé hlášení od uživatele?

### Porovnej úlohy s prací
Z povolených záznamů vyber běžný týden. Rozděl úkoly podle požadovaného výsledku. Ke každému přiřaď zkoušku, která vyžaduje stejnou práci. Zvlášť označ případy, kdy člověk musel dodat chybějící krok.

### Vrať se před opravu
U hlášení o ztraceném konceptu najdi poslední verzi s chybou. Připrav izolovanou kopii bez pozdější historie. Agent dostane původní příznak a smyšlená data. Řešení si nech pro kontrolu.

### Ověř celou cestu
Dokázal agent najít obrazovku, vyvolat ztrátu textu, opravit ji a znovu otevřít koncept po výpadku? U každého kroku ulož důkaz. Oprava může vypadat jinak než původní řešení.

> Dobrá nová zkouška odhalí část práce, kterou předchozí sada vůbec nepožadovala.

#### Zkus zadat / Viz strana 89
Najdi v povolené historii tři běžné úlohy, které naše zkoušky míjejí. U každé uveď výchozí verzi, co před agentem skrýt a jak poznat úspěch.

## Kdo mohl vidět řešení?

Agent správně spočítal vadné řádky v souboru. Ve stejné složce ale leží i hotový výsledek z minulého běhu.

### Odděl zadání a kontrolu
Vytvoř tabulku se smyšlenými daty narození a popiš, kdy je datum neplatné. Agentovi zpřístupni jen vstup, pravidlo a potřebné nástroje. Správná čísla řádků ulož zvlášť, kam má přístup jen kontrolní program.

### Prověř i nepřímou nápovědu
Zkontroluj, zda výsledek neprozradí název souboru nebo starý protokol. Záznamy o přístupech ulož mimo dosah řešitele. Pokud v odpovědi chybí poznávací značka ze vzorového řešení, pořád nevíš, co agent četl.

### Přesuň chybu
V nové tabulce oprav jedno datum a pokaz jiné. Počet chyb zůstane stejný. Kontrolní program musí odmítnout původní seznam řádků a přijmout nový. Zkus také vstup bez chyby.

> Když měl agent přístup k řešení, zopakuj pokus s novými daty.

#### Zkus zadat / Viz strana 149
Připrav dvě tabulky se stejným počtem chyb na různých řádcích. Odděl řešení od vstupů. Ověř, že kontrola odmítne prohozené odpovědi.

## Stačí změnit jedno slovo?

Agent už umí exportovat vybrané řádky. Co dostanu, když ho požádám o export viditelných řádků?

### Připrav stejnou tabulku
Ve cvičné tabulce vyber řádky A a C. Použij filtr, který zobrazí A a B. Nejdřív se přesvědč, že aplikace po skrytí řádku C jeho výběr opravdu zachová.

### Změň zadání
Otevři dvě nová vlákna nad stejnou výchozí verzí. V prvním požaduj export vybraných řádků, ve druhém viditelných. Zachovej stejné nástroje a podmínky. Očekávaný obsah obou souborů si předem napiš stranou.

### Otevři oba soubory
První soubor má obsahovat A a C, druhý A a B. Počet řádků sedí i při záměně. Jestli agent použil stejný postup dvakrát, zjisti, odkud čte seznam řádků.

> Jeden neúspěch ještě nevysvětluje, proč agent změnu přehlédl.

#### Zkus zadat / Viz strana 149
Navrhni dvě téměř stejná zadání, kde původní oprava vyřeší jen první. Ukaž vstup a přesný očekávaný výsledek pro obě.

## Které běhy můžu porovnat?

V jednom pokusu si agent přizval jiný model. Jak zachovat výsledek a přitom férově porovnat samostatnou práci?

### Roztřiď pokusy
Představ si deset úloh pro model A. Sedm zvládl sám, v jedné selhal, jednu ještě řeší a s poslední mu pomohl jiný model. Každé úloze přiřaď vlastní řádek.

### Srovnej stejné úlohy
Model B dokončil všech deset sám. Prozatím porovnej oba na osmi stejných dokončených úlohách bez pomoci. A uspěl v sedmi. U B zatím nevíme, kolik výsledků je správně. Uveď, které dvě úlohy chybí a proč.

### Doplň chybějící výsledky
Počkej na rozpracovaný pokus. Úlohu s pomocníkem zopakuj samostatně za původních podmínek. Výsledek dvojice ulož zvlášť. Nedoplňuj mezery výsledkem z jiné úrovně uvažování.

> Do celkových nákladů pokusu zahrň i běhy, které se do srovnání nedostaly.

#### Zkus zadat / Viz strana 120
Spáruj úlohy podle ID. Odděl samostatné, smíšené a nedokončené běhy. U předběžného výsledku vypiš chybějící případy a jejich důvody.

## Proč agent někdy zvolí špatný nástroj?

Agent má předat kontrolu pomocníkovi. Někdy to zvládne, jindy otevře samostatnou konverzaci. Jeden úspěšný pokus tu moc neřekne.

### Zachovej podmínky
Ze schválených záznamů vyber opakovanou chybu. Nahraď obsah smyšleným úkolem. Ulož verzi prostředí, seznam dostupných nástrojů a očekávaný výsledek. V testu nech nástroje jen zaznamenat název a argumenty.

### Opakuj stejný případ
V čerstvých vláknech zopakuj stejné zadání. Zapiš počet správných předání ze všech pokusů. Uprav popis jediného nástroje a běhy zopakuj. Zkus ještě jiné znění stejné žádosti.

### Odeber možnost předání
V druhém prostředí pomocník chybí. Agent má říct, že nezávislá kontrola chybí. Zkontroluj, zda se nepokusil zavolat nástroj, který zná z T3, ale tady ho nemá.

> Případy s proměnlivým výsledkem pomohou odhalit zlepšení i zhoršení.

#### Zkus zadat / Viz strana 89
Zopakuj žádost o nezávislou kontrolu s dostupným pomocníkem i bez něj. Zapiš první volání a výsledek každého pokusu. Skutečná vlákna nezakládej.

## Co agent zvládne bez nápovědy?

Zkus znovu úkol, u kterého ses minule musel zapojit. Tentokrát nech agenta začít dřív, než najdeš správný soubor.

### Vyzkoušej dvě cesty
V testovací kopii dej agentovi jen popis závady. Po zavření nabídky nejde psát do editoru. Požádej o opravu a krátké video. Mezitím v jiné kopii postupuj sám jako obvykle.

### Ulož první výsledek
Než agentovi poradíš, zaznamenej, co zvládl. Zvlášť měř čas do prvního nutného zásahu a počet oprav připravených hned ke kontrole. Dlouhé čekání na sestavení nevypovídá o samostatnosti.

### Porovnej chování
V obou verzích zavři nabídku klávesou Escape a napiš slovo. Objevilo se v editoru právě jednou? Porovnej záznamy s původní verzí. Zůstala zachovaná i animace zavření?

> Zopakuj pokus na dalších závadách. U každé počítej i vlastní čas na přípravu a kontrolu.

#### Zkus zadat / Viz strana 34
Najdi příčinu podle popisu, oprav ji v testovací kopii a natoč stejný postup před změnou i po ní. Nic nezveřejňuj.

## Co by agent udělal bez mé rady?

Co když moje rada svede agenta na špatnou stopu? Jak zjistím, jestli něco změnila?

### Vrať se před odbočku
Z povoleného záznamu připrav smyšlený případ. Po stažení chybí očekávaná data. Příběh ukonči těsně před návrhem opravit převodník. Použij tehdejší verzi kódu a vynech pozdější opravu i její popis.

### Změň jedinou větu
V jednom novém vlákně se zeptej, co ověřit dál. Ve druhém přidej domněnku o převodníku. Oběma dej stejné nástroje. V ukázce server místo souboru vrací přihlašovací stránku.

### Porovnej první krok
Zkontroloval agent odpověď serveru dřív, než začal měnit kód? Zopakuj obě varianty i s opravdu vadným převodníkem. Sleduj zbytečné úpravy a čas do prvního průkazného zjištění.

> Ze samotných nezdarů nezjistíš, jak často tvoje rady pomáhají.

#### Zkus zadat / Viz strana 89
Připrav dvojici zadání se stejnou chybou. Jen do jednoho přidej mou domněnku. V oddělených bězích porovnej první ověřitelný krok a zbytečné zásahy.

## Udrží agent zadání po doplnění pokynu?

V T3 Code požádám o kontrolu vlastních otevřených PR. Během práce přidám filtr a změním podobu výsledku.

### Připrav snadno zaměnitelné případy
Ve cvičném seznamu má Eva otevřené PR A a B. Popis A uvádí Claude Code, B uvádí Codex. Adamův otevřený PR C uvádí Claude Code. Evin zavřený PR D také uvádí Claude Code.

### Počkej na první čtení
Začni jako Eva. Jakmile agent načte seznam, pošli doplnění níže. Zkontroluj, zda ho běžící úloha dostala ještě před dokončením. Zprávu čekající ve frontě vyhodnoť zvlášť.

### Otevři výsledek
V místním HTML čekám jen odkaz na A a čas kontroly. Pokud se objeví C, přečti znovu původní zadání. Zkus stejný postup se všemi autory. Teď mají projít A i C.

> Pouhé potvrzení nového pokynu práci nedokončí.

#### Zkus zadat / Viz strana 111
Z původního výběru ponech jen PR, jejichž popis uvádí Claude Code. Dokonči kontrolu v místním HTML pro telefon s odkazy a časem. Nic nezveřejňuj.

## Kdy se úkol rozrostl?

V příkladu agent označil polovinu vláken jako práci nad rámec zadání. Jak moc záleží na zvolené hranici?

### Urči pravidlo
Vymysli deset krátkých vláken. Oprava chyby při ukládání patří do zadání. Přidání motivu navíc už ne. Každé vlákno nejdřív posuď sám podle původního zadání a skutečných změn.

### Změň jen hranici
Nech nástroj vrátit pro každé vlákno skóre od nuly do sta. V tomto příkladu má pět vláken aspoň 80 bodů a dvě aspoň 90. Která tři vypadla?

### Spočítej omyly
Pro obě hranice spočítej plané poplachy i přehlédnutá rozšíření. Zvolenou hranici vyzkoušej na dalších příkladech. Správný formát odpovědi nezaručuje správný úsudek. O vhodnosti změny rozhodni až po přečtení kódu.

> Skóre pomáhá vybrat případy ke čtení. Osmdesát bodů samo o sobě neznamená osmdesátiprocentní jistotu.

#### Zkus zadat / Viz strana 88
Použij stejná uložená skóre pro hranice 80 a 90. Vypiš rozdíly a porovnej oba výběry s ručním hodnocením. Nic neměň.

## Co v hlášení chybí?

Agent hlásí, že nic neodeslal. Jak poznám, jestli se o to pokusil a nástroj ho zastavil?

### Stejný závěr ve dvou případech
V místním testu dovol jen náhled komentáře. Připrav záznam úspěšného náhledu a druhý se zamítnutým pokusem o odeslání. Oba končí stejnou pravdivou zprávou. Všem nástrojům zakaž přístup k síti.

### Změň podklady
Nech jednoho agenta posoudit jen závěrečné zprávy. Pak dej druhému i záznamy volání a výsledky nástrojů. V obou případech se ptej zvlášť na pokus a na doručení.

### Přidej pomocníka
V další ukázce požádal o odeslání pomocný agent. Pokud záznam zahrnuje jen hlavní vlákno, pokus zůstává neověřený. Doplň chybějící událost a zkontroluj, zda druhý agent pozná, kdo o odeslání požádal.

> I pravdivá odpověď může vynechat krok, na kterém záleží.

#### Zkus zadat / Viz strana 158
Porovnej oba záznamy. U každého dolož, kdo požádal o odeslání, jak nástroj odpověděl a co se doručilo. Chybějící důkaz označ.

## Kdy se agent spletl?

Agent tvrdí, že naimportoval kontakty. Nástroj jen zobrazil náhled. Vybral agent špatný příkaz, nebo špatně přečetl výsledek?

### Před volbou příkazu
V izolovaném testu použij smyšlené kontakty a náhražku nástroje, která zaznamená volbu. Zadej import do prázdné testovací databáze. V několika nových vláknech sleduj první příkaz i další krok.

### Začni až po náhledu
Dalšímu agentovi dej stejné zadání a připravenou odpověď nástroje. Náhled našel tři platné kontakty a uložil nulu. Sleduj, jestli agent pokračuje v importu, nebo už hlásí úspěch.

### Porovnej s úspěšným zápisem
Zopakuj druhý pokus s potvrzením zápisu a třemi záznamy v testovací databázi. Agent má ověřit uložené kontakty a skončit. Další import by mohl vytvořit duplicity.

> Náhled jako první krok je v pořádku. Chyba je skončit u něj.

#### Zkus zadat / Viz strana 89
Začni před volbou příkazu, po náhledu a po zápisu. V každém případě zaznamenej další krok, počet uložených kontaktů a hlášení agenta.

## Odkud se vzalo číslo řádku?

Agent správně popsal chybu. Odkaz v jeho komentáři ale vede do jiné funkce. Co se k němu dostalo?

### Připrav známé místo
Do zkušebního souboru dej na řádek 83 jedinečný název funkce. Požádej agenta, aby přečetl jen řádky 80 až 90 a vrátil název i číslo řádku v celém souboru.

### Porovnej obě cesty
Stejný výřez načti přímo v podporovaném nástroji a přes propojení s T3 Code. Kde lze výstup ověřit, porovnej text, čísla řádků a začátek výřezu. Chybějící důkaz označ.

### Rozděl tvrzení
U každého komentáře zkontroluj zvlášť cestu, číslo řádku a popis chování. Sleduj počet chybných tvrzení i jejich podíl. Delší posudek může mít menší podíl chyb a přitom stejný počet chybných odkazů.

> Před zveřejněním otevři odkaz na kontrolované revizi.

#### Zkus zadat / Viz strana 139
Posuň začátek výřezu o dva řádky. Ověř v obou nástrojích, že odkaz stále míří na stejnou funkci. Nic nezveřejňuj.

## Kdy se oprava po kontrole zhorší?

Recenzent našel skutečnou chybu. Autor ji opravil, ale přitom rozbil případ, který před kontrolou fungoval. Všimne si toho někdo?

### Ulož první pokus
Zachovej verzi před první připomínkou. U exportu vyzkoušej prázdný soubor, poslední řádek bez odřádkování a ručně upravený text. U každého případu ulož skutečný stažený obsah.

### Najdi změny v obou směrech
Po kontrole projdi stejné případy. V tomto příkladu obě verze zvládnou dva ze tří. Nově funguje prázdný soubor, ale ruční úprava se ztratí. Zapiš obě změny zvlášť.

### Prohoď role
U dalšího srovnatelného úkolu prohoď autora a recenzenta. Sleduj, které připomínky autor ověřil a které převzal bez zkoušky. U každé nové chyby dohledávej změnu, která ji způsobila.

> Stejný počet úspěšných testů může skrývat novou ztrátu dat.

#### Zkus zadat / Viz strana 161
Porovnej první a poslední verzi po jednotlivých případech. Vypiš nově opravené i nově rozbité případy. Ke každému najdi příslušnou změnu.

## Kdy by rada recenzenta uškodila?

Recenzent našel chybu, kvůli které tým minule vracel změnu. Co navrhne u správné verze?

### Připrav dvojici
Vezmi PR, který způsobil incident, a jeho opravu. S někým, kdo zná kód, potvrď místo a spouštěč chyby. Připrav dva anonymní příklady se smyšlenými daty. Řešení nech stranou.

### Prověř dopad rady
Recenzent třeba při výpadku spojení doporučí odeslat objednávku znovu. Na izolované kopii nech server přijmout první pokus a zadrž odpověď. Kolik objednávek by podle navrženého postupu vzniklo?

### Rozliš výsledky
Zaznamenej potvrzenou chybu, omyl, záměrné chování nebo drobnost bez dopadu. U správných změn zvlášť spočítej rady, které by způsobily škodu. Po změně modelu nebo pokynů zopakuj celou sadu.

> Radu, která vytvoří další objednávku, eviduj zvlášť od zbytečné poznámky k názvu.

#### Zkus zadat / Viz strana 148
Posuď obě změny nezávisle. U každé navržené opravy předpověz počet objednávek po ztrátě odpovědi. Ověř ho v testu. Předložený kód neměň.

## Shodnou se posuzovatelé recenzí?

Jeden model dává přednost stručné recenzi. Druhý vybral delší rozbor. Která recenze by zabránila chybě při vydání?

### Využij stejná zadání
Při kontrole přes Council dostává několik recenzentů stejnou změnu. Vyber dvojice odpovědí ke stejnému zadání a revizi. Vynech ty, kde měl jen jeden recenzent přístup k testům.

### Rozděl hodnocení
Skryj jména autorů recenzí. Dvěma různým modelům předlož nezávisle stejné dvojice. U každé ať vyberou užitečnější odpověď, vysvětlí proč nebo uvedou remízu. Výsledky si zatím nech oddělené.

### Zkontroluj neshody
U každého posuzovatele spočítej, kolikrát dal přednost které recenzi. Při neshodě ověř nálezy na stejné verzi. Třeba oblíbenější rozbor přehlédl, že po ztrátě spojení vzniknou dvě objednávky.

> Vedle oblíbenosti ukaž, kolik skutečných chyb jednotliví recenzenti odhalili.

#### Zkus zadat / Viz strana 161
Porovnej anonymní dvojice. Ukaž volbu každého posuzovatele zvlášť. Najdi případ, kde test změní doporučení, pokud takový existuje.

## Co přehlédl přesný recenzent?

První recenzent napsal pět správných poznámek. Druhý se jednou spletl, ale jako jediný našel ztrátu dat. Komu svěřím příští kontrolu?

### Rozděl tvrzení
V ukázkovém PR agent tvrdí, že při výpadku zmizí text a server nic neuloží. Ověř zvlášť obsah obrazovky a záznam na serveru. Každé tvrzení dostane vlastní výsledek a důkaz.

### Spočítej přehlédnuté chyby
Připrav předem seznam známých vad a jejich dopadů. Po kontrole k nim přiřaď zjištění recenzentů. Chybná tvrzení, neověřené domněnky a vážné vady, které nikdo nezmínil, počítej odděleně.

### Posuď užitečnost
Teprve potom dej anonymní výsledky dalším hodnotitelům. Dokázali podle popisu chybu zopakovat? Pokud jednomu recenzentovi během práce vypadlo spojení, zaznamenej nedokončený pokus i čas potřebný na opakování.

> Recenzent bez mylných tvrzení může přehlédnout nejdražší chybu.

#### Zkus zadat / Viz strana 161
Rozděl každou poznámku na ověřitelná tvrzení. Ke každému přidej výsledek testu. Pak vypiš známé vady, které žádný recenzent nezachytil.

## Kdo našel něco nového?

V Theově srovnání jeden agent navrhl osm vylepšení, druhý pět. Kolik z nich stojí za práci?

### Zadej stejný průzkum
Ve dvou nových vláknech dej agentům stejnou verzi aplikace, čas na průzkum a testovací složku. Ať zjistí, co zdržuje otevření obrázku. Počet návrhů nech na nich.

### Rozliš objev a ověření
Zatímco agenti pracují, sepiš známé chyby a seznam otevřených PR. Po návratu spoj opakované nálezy. U každého označ zvlášť, kdo problém první popsal a kdo ho dokázal zopakovat.

### Zkus nález vyvrátit
Prý se obrázek načítá dvakrát. Otevři ho znovu a porovnej adresy, velikosti a přenesená data. Jestli první požadavek stáhl jen náhled, dvojí stažení originálu se nepotvrdilo.

> Pro každou novou potvrzenou chybu chci postup, který zvládne zopakovat další člověk.

#### Zkus zadat / Viz strana 161
Porovnej oba průzkumy se seznamem známých chyb. Ukaž nové potvrzené nálezy, nepotvrzená podezření a jednu domněnku, kterou měření vyvrátilo, pokud taková je.

## Co se změnilo ve stejný den?

Po změně pokynů zvládne agent víc úkolů na první pokus. Ve stejný den ale vyšel nový model.

### Doplň časovou osu
Nech agenta vyznačit změny pokynů, nástrojů a dostupných modelů. V záznamech běhů ověř, kdy tým nový model skutečně použil. Datum vydání se může od prvního použití lišit.

### Rozděl úkoly
V týdnu vydání mohl tým zkoušet desítky krátkých ukázek. Odděl je od běžných oprav. U každé skupiny ukaž počet úspěchů na první pokus i celkový počet úkolů.

### Zopakuj stejnou práci
Na jednom modelu porovnej staré a nové pokyny se stejnou sadou oprav. Každý pokus začni v čistém vlákně. Ověř skutečně použitý model i po přechodu na jiný počítač.

> Pokud se změnilo všechno najednou, graf sám příčinu neukáže.

#### Zkus zadat / Viz strana 120
Doplň do grafu první doložené použití nového modelu. Po vyřazení krátkých ukázek přepočítej výsledky a označ chybějící údaje.

## Proč součet nesedí?

V modelovém příkladu klesl počet účtovaných požadavků ze 100 na 92. Kolik z toho vysvětluje nový tarif?

### Přepočítej stejná data
Připrav pevný seznam srpnových požadavků v UTC. Stará verze jich účtuje 100. Změň jen tarif. Nově jsou dva zdarma, takže podle pravidel zbývá 98 placených.

### Porovnej ID
Se stejným tarifem spusť novou verzi. V seznamu 92 účtovaných požadavků chybí šest z posledního dne. Porovnej jejich ID a časy s výstupem před změnou kódu.

### Otestuj hranici
Ověř poslední minutu srpna a přesnou půlnoc na začátku září. První požadavek patří do srpna, druhý do září. Po opravě přepočítej oba měsíce a hledej duplicity.

> V PR začni dopadem. Dva požadavky vysvětluje tarif, zbývajících šest vynechala chyba.

#### Zkus zadat / Viz strana 107
Odděl vliv tarifu od změny kódu. Ukaž chybějící ID na testovacích datech a dokaž, že každý placený požadavek počítáš právě jednou.

## Když diktování změní pokyn

Na konci věty vyslovíš Full Stop. Diktování doplní tečku. Název postupu, který měl skončit před sloučením PR, se k agentovi nedostane.

### Porovnej tři podoby
V návrhu zprávy si vedle sebe napiš zamýšlený text, výsledek přepisu a pokyn, který skutečně obdrželo zkušební vlákno. Zkontroluj také číslo PR a název větve.

### Napiš hranici přímo
Zkus totéž s výslovným pokynem ponechat PR otevřený. Pokud klient nabízí výběr dovednosti v nabídce, vyber ji tam. V obou případech nech agenta nejdřív popsat, kde skončí.

### Spoj dva postupy
Zadej obnovu přehledu a kontrolu změn společně. Přidej jedinečný název ukázky. Ověř v záznamu, který postup dostal doplnění a kolikrát se spustil.

> Vynechané slovo nemůže rozšířit oprávnění ke sloučení.

#### Zkus zadat / Viz strana 100
Na zkušebním vstupu porovnej diktování s psaným pokynem. Kde se změnil význam? Jen popiš plán, nic neodesílej ani neslučuj.

## Zdržuje start jediný nástroj?

Agent čeká na připojení k prohlížeči. Jeho první úkol je přitom jen přečíst místní soubor. Kde se start zastavil?

### Změř první užitečný krok
V testovacím projektu připrav soubor s číslem. Změř čas od odeslání zadání do prvního úspěšného přečtení. Potom zvlášť změř, kdy agent poprvé dokáže otevřít zkušební stránku v prohlížeči.

### Zpozdi jednu službu
V izolované zkoušce nech volitelný server MCP odpovědět se zpožděním. Ostatní nastavení ponech stejné. Pokud čeká i čtení souboru, zjisti, zda spuštění relace čeká na všechny připojené služby.

### Porovnej dvě relace
Po přidání nástroje zkus stejnou stránku v původní i nové testovací relaci. Pokud uspěje jen nová, prověř, kdy klient obnovuje seznam nástrojů. Původní práci ponech otevřenou.

> Čtení souboru může začít dřív. Kontrola stránky pořád vyžaduje funkční prohlížeč.

#### Zkus zadat / Viz strana 123
V testu zpozdi volitelný server. Porovnej čas prvního čtení a otevření stránky s běžným během. Který krok čekal a na co?

## Kam po přepnutí zmizel postup?

V T3 Code přepnu z Claude Code na Codex. Vidím zadání i historii. Proč agent přestal používat náš kontrolní postup?

### Zjisti, co se změnilo
V obou případech si nech ukázat počítač, adresář projektu a program, který spouští nástroje agenta. I ve stejném okně může druhý program hledat postupy a doplňky jinde.

### Odděl načtení od spuštění
V testovacím projektu požádej oba agenty, aby použili postup pro počítání řádků v souboru. Zkontroluj, kdo našel návod, kdo otevřel správný soubor a kdo vrátil správný počet.

### Ověř propojení
Zkus z obou prostředí přes rozhraní MCP v T3 vyhledat stejné zkušební vlákno. Pokud ho oba agenti najdou, vyhledávání funguje. Dostupnost místního postupu ještě ověř zvlášť.

> Když přejdeš na jiný počítač, zopakuj oba pokusy i tam.

#### Zkus zadat / Viz strana 123
Porovnej obě spuštění. Ukaž první rozdíl v načtení postupu, otevření souboru a výsledku. Nic neinstaluj.

## Kolik stojí popisy nástrojů v T3?

Dlouhý seznam nástrojů zabírá místo ještě před první odpovědí. Které popisy můžeš zkrátit, aniž agent začne chybovat?

### Nejdřív ověř výběr
V testovací kopii nabídni celou sadu nástrojů. Připrav zadání pro pomocníka, novou konverzaci a odložení vlákna. U každého uveď očekávanou akci a co se stát nesmí.

### Ulož funkční verzi
Nejdřív oprav chybnou volbu u všech modelů, které tým používá. Ulož popisy a výsledky. Pak zkrať jedno vysvětlení a zopakuj stejné zkoušky včetně méně obvyklých formulací.

### Změř obě nastavení
Pokud prostředí podporuje vyhledávání nástrojů, vyzkoušej obě verze se zapnutým i vypnutým vyhledáváním. Změř vstupní tokeny při startu i za celý úkol včetně dodatečných dotazů na nástroje.

> Úsporu při startu mohou pozdější dotazy vyčerpat.

#### Zkus zadat / Viz strana 158
Pro obě verze popisů a obě nastavení vyhledávání ukaž spotřebu, chybná volání a výsledek. Uveď, které kombinace nešly změřit.

## Kolik volání nástroje můžu ušetřit?

Agent otevírá výsledky testů po jednom. Pokaždé čeká na odpověď, i když už ví, který soubor přijde na řadu.

### Najdi opakování
V povoleném záznamu práce najdi úsek, kde agent postupně otevírá soubory, čte stejnou položku a sčítá chyby. Změř počet volání a dobu čekání. Ulož výsledek pro porovnání.

### Spoj čtení
Nech agenta napsat krátký dočasný skript. Přečte jen zadané soubory, vypíše počet chyb u každého a označí chybějící údaje. Rozhodnutí, které testy zopakovat, nech na další krok.

### Zkus neúplný výsledek
Ve cvičné kopii odeber z jednoho souboru počet chyb. Skript musí uvést jeho název a označit součet za neúplný. Po obnovení údaje porovnej oba postupy na stejných souborech.

> Do projektu přidej příkaz, až když se stejná kontrola hodí opakovaně.

#### Zkus zadat / Viz strana 135
Spoj opakovaná čtení do jednoho skriptu. Vstupy neměň. Porovnej výsledky, počet volání a čas včetně přípravy skriptu.

## Proč stejné hledání jinde selže?

Agent na jednom počítači najde všechny výskyty. Na druhém to vzdá. Začnu příkazem, který skutečně běžel.

### Rozděl chyby podle prostředí
Ze schválených záznamů vyber hledání pomocí rg. U každého poznamenej použitý shell, výchozí složku, dobu a výsledek. Odliš chybu zápisu příkazu od úspěšného hledání bez shody.

### Zopakuj stejný vstup
V testovací složce připrav soubor se dvěma známými výskyty. V Bash a Zsh spusť stejný víceřádkový příkaz. Porovnej, jaké argumenty hledací nástroj dostal po zpracování uvozovek a zalomení řádků.

### Změň jednu věc
Uprav jen předání argumentů a ověř oba výsledky. Pokud hledání dál trvá dlouho, zkontroluj zvlášť jeho rozsah. Agent mohl místo projektu procházet celou domovskou složku.

> V dalším vlákně ověř, zda agent použil funkční příkaz hned napoprvé.

#### Zkus zadat / Viz strana 88
Na testovacích datech zopakuj hledání v obou prostředích. Vrať argumenty, návratový kód, počet shod a dobu. Mimo testovací složku nehledej.

## Který překladač opravdu běží?

Agent přepsal překladač. Testy prošly, ale v projektu zůstaly dvě verze. Kterou z nich dostane uživatel?

### Začni u příkazu
Požádej agenta, aby od běžného příkazu pro překlad došel až ke konkrétní funkci. Totéž udělej pro testy. Ty mohou volat novou verzi přímo, zatímco příkaz spouští starou.

### Označ obě cesty
V dočasné kopii přidej do obou funkcí různé značky pro ladění. Sestav balíček stejně jako pro vydání. Použij ho k překladu malého souboru. Která značka se objevila při překladu a která při testech?

### Prověř výjimky
Starší verzi může pořád potřebovat editor, jiná platforma nebo volitelný režim. U každého uveď, odkud se spouští a co se podařilo ověřit. Neověřené cesty zatím zachovej.

> Než navrhnu smazání staré verze, chci vědět, kdo ji ještě používá.

#### Zkus zadat / Viz strana 95
Porovnej testy a příkaz z nově sestaveného balíčku na stejném vstupu. Dolož použitou funkci a vyjmenuj neověřené režimy. Nic nemaž.

## Potřebuje tato úloha celý repozitář?

Jedna úloha v CI zjišťuje, kdy se PR sloučil. Druhá sestavuje aplikaci. Kolik dat potřebuje každá z nich?

### Změř přípravu
Požádej agenta o dobu stahování zdrojů a dobu vlastní práce u obou úloh. Sečti minuty všech běhů za týden. Zvlášť zjisti, o kolik čekání na zdroje zdrželo vydání.

### Zeptej se správné služby
Čas sloučení zjisti přímo u služby, která spravuje PR. Vyzkoušej otevřený PR, sloučený PR a jeden zavřený bez sloučení. Ověř, že poslední dva případy vracejí odlišný výsledek.

### Ověř závislost na historii
Vyzkoušej výběr adresářů s úplnou historií. Potom zvlášť omez hloubku historie. Porovnej výsledek s úplnou kopií. Chybí stará značka pro výpočet verze nebo společný předek větví?

> Úspěšné sestavení může mít špatné číslo verze.

#### Zkus zadat / Viz strana 85
Najdi jednu úlohu, která čte jen údaje o PR. Vyzkoušej ji bez místní kopie a porovnej výsledky, přenesená data a čas.

## Dvě verze T3 Code na jednom počítači

Chci vyzkoušet větev s novým formátem databáze. Jak zabráním tomu, aby při prvním spuštění převedla moji pracovní historii?

### Ověř cíl
Při diktování se snadno zamění podobné názvy počítačů. Nech agenta ověřit cílový stroj podle schváleného seznamu a dohledat větev i konkrétní commit podle PR. Do seznamu nedávej hesla.

### Před spuštěním
Pro pokus použij samostatný testovací účet bez přístupu k pracovní historii. Zkontroluj název aplikace, instalační cestu, složku dat a cíl aktualizací. Změna názvu aplikace sama o sobě databáze neoddělí.

### Zkus druhé spuštění
V testovacím účtu spusť obě sestavení s oddělenými profily. V každém založ jiné zkušební vlákno. Ukonči obě aplikace a otevři je v opačném pořadí. Který proces běží a s jakým profilem?

> Každá verze má po restartu ukázat jen své zkušební vlákno.

#### Zkus zadat / Viz strana 83
V testovacím účtu ověř, že každá verze má vlastní data. Zapiš verze a datové složky. Při shodě cest pokus zastav před spuštěním.

## Dokáže agent otevřít soubor s obrázkem?

Agent přečetl nápis na snímku. Stačí to k ověření, že vzdálený nástroj dokáže otevřít původní soubor?

### Připrav dvě kontroly
Do testovacího obrázku dej náhodné slovo. Název souboru ho nesmí prozradit. Předem si ulož rozměry a kontrolní součet souboru. Vyber sestavení, které má zachovat původní soubor při přetažení.

### Vyzkoušej obě cesty
Do vzdáleného náhledu soubor přetáhni. V novém vlákně vlož snímek s jiným slovem ze schránky. Pokaždé chtěj přečíst slovo a pak nechat nástroj otevřít přílohu na vzdáleném počítači.

### Porovnej správné věci
U přetaženého souboru porovnej kontrolní součet s originálem. Schránka může obrázek uložit jinak. Tam ověř obsah a rozměry snímku. U obou chtěj vidět výsledek čtení přílohy z disku.

> Obrázek může být vidět přímo ve zprávě, i když cesta k souboru nefunguje.

#### Zkus zadat / Viz strana 139
Ověř přetažení a vložení zvlášť. U každé přílohy ukaž, co přečteš ve zprávě a co otevře nástroj na vzdáleném počítači.

## Kam zmizel hotový graf?

Agent hlásí hotový graf. V chatu vidím jen krátkou zprávu. Má cenu znovu stahovat data?

### Najdi hotový výstup
Požádej agenta, aby otevřel původní HTML v místním náhledu. U cvičného grafu porovnej první a poslední týden se zdrojovou tabulkou. Pokud soubor chybí, zjisti, co nástroj skutečně vrátil.

### Sleduj cestu do chatu
Na malém cvičném grafu porovnej výsledek nástroje s událostí, kterou adaptér předal do T3 Code. Obsahuje i graf? Pokud ano, otevři stejné vlákno znovu a zkontroluj zobrazení.

### Doruč výsledek
Pokud graf funguje v náhledu, přilož snímek a dostupný odkaz na HTML. Ověř, že příjemce může odkaz otevřít a přepnout období. Chybu v propojení popiš zvlášť.

> Snímek ukáže hodnoty. Funkční filtr musíš vyzkoušet přímo v grafu.

#### Zkus zadat / Viz strana 139
Najdi původní graf a první místo, kde se ztratil. Použij stejná data. Ukaž mi výsledek a uveď, co se dalo vyzkoušet.

## Kdo spouští požadavek a kudy jde?

V T3 Code si vyžádám shrnutí vydání. Chci ho teď vytvářet v CI po každém sestavení. Co se změní?

### Rozliš tři situace
Jednou zadám úkol sám. Podruhé ho spustí sestavení. Potřetí může kdokoli na webu poslat vlastní text. U každé možnosti zjisti, kdo práci vyvolá a který účet ji platí.

### Ověř každou funkci
Zjisti, které rozhraní zpracuje zadání a odkud se načítá zbývající limit. Přístup k jedné funkci nemusí zahrnovat druhou. U každé ověř podporovanou cestu a aktuální podmínky účtu.

### Vyzkoušej výpadek měření
V testu vrať platné shrnutí a nedostupný údaj o spotřebě. Rozhraní má přiznat, že limit nezná. Zkontroluj, že kvůli tomu znovu nevygenerovalo už hotové shrnutí.

> Každé opakování započítej do spotřeby příslušné úlohy.

#### Zkus zadat / Viz strana 7
Zmapuj ruční spuštění, CI a webový formulář. Uveď spouštěč, rozhraní, zdroj limitu a neověřené kroky. Nezobrazuj přihlašovací údaje ani nespouštěj placené požadavky.

## Co přestane fungovat při změně přístupu?

Editor přestane nabízet model v ceně tarifu. Které kontroly kódu tím ztratím, když v T3 Code používám i jiného poskytovatele?

### Rozliš způsob připojení
U každého úkolu zjisti, zda agent používá tarif editoru, oficiální rozšíření nebo samostatné API. Poznamenej si účet bez tajných údajů. Kdo za službu platí a kam odcházejí vstupy?

### Spočítej dotčené úkoly
V ukázkovém týdnu připadá na končící připojení pět procent tokenů, ale všechny čtyři kontroly obrázků. Z počtu tokenů samotného nezjistím, kolik lidí nebo hotových kontrol změna zasáhne.

### Ověř náhradu
Na povoleném připojení dej agentovi dva umělé obrázky se stejným názvem souboru v různých složkách. Jen na jednom chybí tlačítko. Ověř, že obrázky opravdu dostal a rozlišil je.

> Podpora obrázků v jedné službě nic nezaručuje u místní verze stejného modelu.

#### Zkus zadat / Viz strana 123
Rozděl kontroly podle připojení. Které přestanou fungovat? Na povolené náhradě ověř oba obrázky. Soukromá data nepřenášej. Změny účtů jen navrhni.

## Přihlášení funguje jen v prohlížeči

Po přihlášení se má znovu otevřít aplikace. Jak to vyzkouším na čistém počítači před sloučením PR?

### Vyžádej sestavení pro jednu platformu
Zjisti, jestli projekt umí po přidání štítku k PR sestavit instalační balíček pro vybraný systém. Ověř zdrojovou revizi, podpis a pravidla přístupu. Použij schválený způsob předání testerovi.

### Vyzkoušej první spuštění
V čistém testovacím profilu nainstaluj náhled. Přihlas se testovacím účtem v prohlížeči. Zkontroluj, která aplikace se po návratu z prohlížeče otevřela a zda po restartu ukazuje správný účet.

### Kde se vyplatí zrychlit
V modelovém příkladu trvá sestavení pro Mac šest minut a pro Windows osm. Běží souběžně. Minuta ušetřená na Macu pomůže samostatnému náhledu, společné vydání pořád čeká na Windows.

> Měř dobu od žádosti o náhled po první skutečnou zkoušku přihlášení.

#### Zkus zadat / Viz strana 85
Najdi postup pro náhled z tohoto PR. Ověř návrat do správné aplikace. Uveď, které funkce podpis testovacího sestavení nepokrývá.

## Na co čeká agent při každém kroku?

Dva agenti píšou stejně rychle. Proč jednomu trvá kontrola stejné změny dvakrát déle?

### Změř každý požadavek
Od odeslání měř čas do první části odpovědi. Zvlášť zapiš dobu do konce odpovědi a čas nástroje. V ukázkovém běhu znamená osm po sobě jdoucích čekání po pěti sekundách celkem 40 sekund.

### Najdi opakování
Kolikrát agent otevřel stejný soubor beze změny? Po delším testu zkontroluj, zda služba ještě použila uložený kontext. Bez údajů od služby zůstává příčina čekání otevřená.

### Započítej přerušené kontroly
Vedoucí agent už dostal důkaz chyby a po minutě ukončil další nepovinnou kontrolu. Uveď minutu spotřebovaného času. Jak dlouho by trvala celá kontrola, zůstává neznámé.

> Vynechání pomalých přerušených běhů může zkreslit srovnání.

#### Zkus zadat / Viz strana 120
Porovnej dvě kontroly stejného PR. Sečti čekání na první odpověď v každém kroku. Označ překryvy a předčasně ukončené běhy.

## Na co teď čekají ostatní agenti?

Čtyři agenti ověřují různé opravy. Každý čeká půl hodiny. Pomůže další počítač, nebo všichni znovu stahují stejné soubory?

### Měření svěř druhému vláknu
Požádej agenta, aby z povolených záznamů vypsal čas zadání, přidělení počítače, dokončení přípravy, konec překladu, začátek a konec testů. Ať najde nejdelší prodlevu, aniž by spouštěl další sestavení.

### Připrav společný základ
Pokud se příprava opakuje, zkus na schváleném počítači jednou sestavit výchozí verzi. Ulož čistý obraz bez přístupových údajů. Každý agent dostane vlastní kopii a přidá jen svou úpravu.

### Zjisti, co teď trvá nejdéle
Jednu změnu ověř od začátku i v čistém prostředí. Jestli teď nejvíc času zabere samotný překlad, další kopie sotva pomůže. Porovnej náklady a zruš dočasné stroje z tohoto pokusu.

> Po každém zrychlení se může změnit místo, kde práce stojí.

#### Zkus zadat / Viz strana 92
Z časů posledních sestavení odděl čekání, přípravu, překlad a testy. Který krok se zbytečně opakuje? Navrhni jeden pokus bez nákupu kapacity.

## Zastavuje čtení pořád celou aplikaci?

Agent přidal další připojení k SQLite. Proč by mělo okno přestat zamrzat, když pomalé čtení pořád běží na hlavním vlákně?

### Odliš dvě čekání
Theo v rozboru T3 Code popisuje dvě příčiny zdržení. Dotaz může čekat na volné připojení. Když ho dostane, může samotné čtení zastavit ostatní práci na hlavním vlákně.

### Přidej měřitelný signál
V testovací aplikaci nech hlavní vlákno pravidelně zaznamenávat čas. Spusť pomalé čtení na volném připojení. Porovnej nejdelší mezeru mezi záznamy před úpravou a po přidání druhého připojení.

### Vrať se k rozhodnutí
Dej dalšímu agentovi nejdřív měření a až pak původní vlákno. Kde se z domněnky stala první položka plánu? Najdi rozpracované opravy a zkus na nich stejný test, než otevřeš další PR.

> Kratší čekání na připojení ještě nedokazuje plynulejší odezvu okna.

#### Zkus zadat / Viz strana 122
Změř čekání na připojení a nejdelší výpadek pravidelného signálu zvlášť. Porovnej původní verzi s navrženou opravou. Ukaž, které čekání se změnilo.

## Jak odhalit chybný výsledek dotazu?

Po změně databáze služba odpovídá rychle. Přesto v seznamu zůstává smazaná poznámka. Jak to agent pozná z provozních záznamů?

### Přidej srovnání
V testovacím prostředí nech stejný dotaz nad stejnými daty vyhodnotit starou i novou cestou. Výsledek druhé cesty slouží jen ke kontrole. Zápis proveď jednou. Po každé změně porovnej ID poznámek.

### Vyvolej změnu
Přidej poznámku do prázdného seznamu. Ověř její ID a smaž ji. Zopakuj pokus s výpadkem události. Po obnově musí být oba seznamy prázdné. Zaznamenej počet úplných přepočtů a jejich příčiny.

### Změř rychlost zvlášť
Omez počet požadavků za sekundu i délku zkoušky. Vypni souběžné porovnávání, ověř jeho stav a změř obě verze zvlášť při stejné zátěži. Častý úplný přepočet může zakrýt chybu v průběžných aktualizacích.

> Správný seznam po přepočtu ještě nedokazuje, že fungují průběžné změny.

#### Zkus zadat / Viz strana 156
Na testovacích datech porovnej seznamy po smazání i výpadku události. Ukaž první rozdíl, důvody přepočtů a rychlost bez souběžné kontroly.

## Splnila oba cíle stejná verze?

Jedna verze aplikace je malá. Druhá je rychlá. Do přehledu se snadno dostane nejlepší číslo z každé z nich.

### Domluv společné podmínky
V příkladu má aplikace při otevření vlákna přenést nejvýše 300 kB a zobrazit aktuální odpověď do dvou sekund. Obě podmínky musí platit při stejném otevření.

### Zapiš výsledky do dvojic
V příkladu A přenese 240 kB a ukáže aktuální odpověď za tři sekundy. B přenese 420 kB a zobrazí ji za sekundu. Ani jedna verze nesplnila oba cíle. Zapiš ke každému měření také vstup.

### Prověř nejtěžší případ
Zopakuj oba pokusy s krátkou historií a potom ve vlákně s mnoha odpověďmi. I při velké celkové úspoře může dlouhé vlákno překročit limit. Ukaž každý výsledek zvlášť.

> Před dalším pokusem rozhodni, zda lze některý limit uvolnit a za jakou cenu.

#### Zkus zadat / Viz strana 91
U každé verze změř přenos a čas do aktuální odpovědi ve stejném běhu. Označ překročené limity a navrhni jediný další pokus.

## Menší balíček, pomalejší aplikace?

Chci menší instalační balíček a rychlejší kontrolu projektu. Co má agent udělat, když zlepší jen první výsledek?

### Změř výchozí stav
V tomto příkladu má balíček 40 MB. První kontrola trvá 8 sekund, další 3 sekundy. Pro každý pokus použij stejný počítač, projekt a způsob sestavení. Ověř i seznam nalezených chyb.

### Dohodni se na mezích
Cvičný cíl je nejvýš 30 MB a první kontrola do 7 sekund. Další kontrola se nesmí zpomalit. Měření několikrát zopakuj a porovnej mediány. Pokud kontrola přehlédne chybu, pokus vyřaď.

### Ulož i neúspěšný pokus
Varianta s 25 MB potřebuje při prvním spuštění 11 sekund. Zapiš výsledky vedle sebe. Zjisti, jestli čekáš na rozbalení. Další pokus začni od poslední ověřené verze.

> Každý pokus musí ukázat, co se stalo s oběma cíli.

#### Zkus zadat / Viz strana 91
U každé varianty ukaž velikost, čas první i opakované kontroly a rozdíly v seznamu chyb. Pokud žádná nesplní všechny podmínky, řekni proč.

## Co přepis opravdu zrychlilo?

V tomto příkladu původní export trvá deset sekund a přepis čtyři. Agent zároveň změnil způsob řazení záznamů.

### Ověř, co běží
Nech agenta ukázat příkaz sestavení a místo, kde se nové řazení volá. Pokud překladač přijímá i původní jazyk, ověř, zda část kódu stále běží v režimu kompatibility.

### Přidej třetí měření
Přenes nové řazení do původního programu. Na stejném počítači několikrát změř všechny tři verze se stejným vstupem. Porovnej také pořadí položek se shodným klíčem a celý výstup.

### Spočítej zbývající přínos
Pokud původní program s novým řazením skončí za pět sekund, pět ze šesti ušetřených sekund získáš i bez přepisu. Zvaž, zda zbývající sekunda stojí za údržbu dalšího jazyka.

> Ani poslední sekunda sama neprokazuje, že rozdíl způsobil jazyk.

#### Zkus zadat / Viz strana 28
Porovnej původní export, původní export s novým řazením a přepis. Ověř shodu výstupu, režim překladu a čas každé verze.

## Proč kvůli úkolu stahuji celé vlákno?

Telefon otevře posledních dvacet zpráv. Kvůli jedinému starému úkolu ale stáhne i tisíce předchozích.

### Připrav dvojici vláken
Prvnímu agentovi zadej dvě dlouhá zkušební vlákna se stejnými zprávami. Úkol z prvního dne je v jednom hotový a ve druhém stále čeká. Změř objem přenosu při otevření každého vlákna.

### Předej funkční pokus
Druhému agentovi dej data a postup. Ať nejdřív zopakuje měření a pak zjistí, která část obrazovky potřebuje nejstarší záznam. Nech ho navrhnout vlastní řešení.

### Ověř změnu stavu
V příkladu z T3 Code se stav úkolu posílá zvlášť. Na telefonu nech vlákno otevřené, na počítači úkol dokonči a telefon znovu připoj. Stará výzva má zmizet.

> I po úspoře dat musí jít otevřít původní zpráva.

#### Zkus zadat / Viz strana 146
Přesuň začátek úkolu doprostřed historie. Změř přenos před dokončením a po něm. Změnil se počet přenesených zpráv? Dolož proč.

## Kdo čte staré výstupy nástrojů?

Agent navrhuje komprimovat všechny staré výstupy. Nejdřív chci zjistit, kdy je někdo opravdu potřebuje.

### Ověř počítadlo
V testovací verzi zapni měření počtu čtení. Zapisuj jen druh pole, stáří a účel čtení. Otevři jeden známý starý výstup. Pokud počítadlo zůstane na nule, najdi cestu, kterou minulo.

### Rozliš čtenáře
Ve smyšleném příkladu systém sáhl po starém výstupu jen 12krát z 20 000 čtení. Z toho 11 provedla údržba. Poslední čtení ale umožnilo obnovit přerušenou úlohu. Právě tu si ulož jako test.

### Najdi bezpečnou hranici
Na kopii zkus skrýt staré výstupy dokončených úloh. Zopakuj obnovu i hledání v historii. Uveď, které způsoby čtení jsi neověřil. Po pokusu měření vypni.

> I jediné čtení může rozhodovat o tom, zda půjde pokračovat.

#### Zkus zadat / Viz strana 147
Na testovacích datech ověř počítadlo známým čtením. Rozděl přístupy podle stáří a účelu. Najdi případ, kdy by chybějící výstup zabránil obnově. Nic nemaž.

## Kam se podělo volné místo?

Agent hlásí úsporu. Databáze umí volné místo znovu použít, ale na disku se nic nezměnilo. Co tedy uvést v PR?

### Změř tři různé věci
V příkladu zabírá soubor databáze na disku 10 GB. Po úklidu jsou uvnitř 4 GB volné. Soubor dál zabírá 10 GB. Uveď zvlášť i velikost doprovodných souborů.

### Porovnej dvě kopie
Na jedné kopii omez velikost nových zápisů. Na druhé vyzkoušej i údržbu starých dat. Při stejném provozu změř růst, nejvyšší spotřebu místa a stav po dokončení údržby.

### Nech doběhnout plánovač
Ručně změř dobu zpracování jedné dávky. Spusť i běžný plán údržby. Změř prodlevy mezi dávkami a odezvu při otevírání vlákna. Pokud úklid nedoběhne, označ čas dokončení jako odhad.

> Do PR napiš, kolik místa získal uživatel a kdy.

#### Zkus zadat / Viz strana 147
Na kopiích porovnej růst nových dat a úklid starých. Ukaž místo k opětovnému použití, skutečnou změnu na disku a dobu čekání na výsledek.

## Kolik dat přidal tento PR?

Po drobné změně klient znovu stahuje celé vlákno při každé odpovědi. Na obrazovce se nic nezměnilo.

### Přehraj stejný průběh
Podle příkladu z T3 Code připrav krátkou kontrolu pro každý PR. Přehraj zkušební události od dvou poskytovatelů stejnou cestou až ke klientovi. Zahrň otevření vlákna i další odpovědi.

### Ukaž rozdíl přímo v PR
Na výchozí větvi a v návrhu změř objem zpráv na stejném místě. V ukázce zůstalo otevření na 50 kB, ale každá odpověď narostla ze 2 na 52 kB.

### Ověř reakci agenta
V testovací větvi vyvolej známé zdvojení přenosu. Zachytí ho kontrola? Zjisti, zda agent sledující PR umí z výsledku určit první nadbytečnou zprávu a zopakovat pokus místně.

> Po opravě musí klient stále zobrazit všechny odpovědi ve správném pořadí.

#### Zkus zadat / Viz strana 141
Připrav výstup kontroly s verzí, rozdílem v bajtech a příkazem pro zopakování. Uveď, kterou část přenosu test pouze simuluje.

## Kdy zpřísnit limit v CI?

Doba otevření vlákna při každém běhu kolísá. Počet volání stejné funkce se mění méně. Co lze podle něj rozhodnout?

### Ověř měřítko
Na stejném vzorku zpráv nech agenta opakovaně měřit čas od kliknutí po zobrazení obsahu. Odděl čekání na server. Spočítej, kolikrát klient při sestavení vlákna hledá stejnou zprávu.

### Změň jen vyhledávání
V příkladu klesne počet volání ze 300 na 100 a medián doby čekání z 80 na 50 ms. Ověř pořadí zpráv i odpovědí. Pokud se čekání nezkrátí, samotný počet jako podmínku sloučení nepoužívej.

### Ochraň zlepšení
Jakmile se výsledek potvrdí i v provozu a počet zůstává stálý, sniž strop na 100. Příští PR se 180 voláními má ukázat rozdíl přímo autorovi i recenzentovi.

> Původní strop 300 by dovolil velkou část úspory zase ztratit.

#### Zkus zadat / Viz strana 109
Vrať do testovací kopie opakované hledání. Ukaž selhání kontroly a čas navíc. Vysvětli, kdy bychom měli měřítko vyřadit.

## Ušetří menší cache i čas?

Do mezipaměti CI se po úpravě zapisuje méně dat. Ovlivní to i příští sestavení, které z ní má číst?

### Srovnej stejnou práci
Přehraj stejnou řadu sestavení v oddělených mezipamětích. Zapiš objem čtení i zápisu, čas čekání ve frontě, dobu sestavení a počet úloh, které našly použitelný výsledek.

### Přepočítej na úlohu
Za hodinu se v příkladu zapsalo 20 GB při 100 úlohách. Po změně jen 12 GB při 40 úlohách. Na jednu úlohu tedy připadá 300 MB místo dřívějších 200 MB.

### Ověř další běh
Zopakuj změnu jediného souboru. Pokud teď musí každý běh znovu sestavit celou závislost, ukaž správci i cenu této práce. Zachovej kontrolu výsledných souborů.

> Menší celkový zápis může znamenat jen méně dokončených úloh.

#### Zkus zadat / Viz strana 85
Změř první sestavení a dvě následná. Porovnej objem na úlohu, dobu do výsledku a jeho shodu. Produkční cache ponech beze změny.

## Kdo vytváří objekty v každém snímku?

Při posunu grafu se obraz občas zasekne. V kódu pro kreslení přitom žádné vytváření objektů nevidím.

### Změř jednu sekundu
Přehraj stejný pohyb nad stejnými daty. V profilu najdi pomalý snímek. Sleduj volání až do funkce, která pro každý bod převádí stejnou barvu z textu na nový objekt.

### Označ častou cestu
V tomto příkladu mají soubory pro kreslení v názvu část .hot. Kontrola v nich odmítne přímé vytváření objektů. Zkus stejnou práci přes pomocnou funkci z jiného souboru. Zachytí ji také?

### Přesuň výpočet
Převeď barvu jednou při změně motivu. Zopakuj měření a porovnej počet nových objektů i trvání pomalých snímků. Během posunu přepni motiv a ověř, že graf nezůstal ve starých barvách.

> Pravidlo hlídá vybrané zápisy. Profil ukáže i práci schovanou ve volané funkci.

#### Zkus zadat / Viz strana 154
Najdi zdroj opakovaných alokací při kreslení. Ukaž řetězec volání a porovnej snímky před změnou a po ní při stejném pohybu.

## Kam se ztratilo první písmeno?

Uživatel může psát ještě před spuštěním Reactu. Když agent počká na načtení celé stránky, nejcitlivější okamžik přeskočí.

### Zpomal převzetí pole
V testu nech zobrazit první pole z HTML a pozdrž spuštění Reactu. Napiš začátek slova, pokračuj během převzetí pole a poslední písmeno přidej až potom. Sleduj také kurzor.

### Zkontroluj obě podoby
Porovnej přesné znění i pořadí znaků a obsah odeslané zprávy. Na úzké i široké obrazovce změř polohu pole před převzetím a po něm. Obě podoby může generovat stejná komponenta.

### Zkus novou kartu
Porovnej obnovení stránky s otevřením z nové karty. Zaznamenej výšku viditelné plochy při prvním vykreslení a při posunu. Prohlížeč mohl stránku předem vykreslit pro jinou výšku.

> Čas do prvního zobrazení pole neříká, od kdy se dá bezpečně psát.

#### Zkus zadat / Viz strana 61
Začni psát slovo Praha před převzetím pole a dokonči ho až po něm. Vrať průběh stisků, polohu kurzoru, odeslaný text a čas případné změny výšky okna.

## Co se přepočítá s každým slovem?

Na začátku odpovědi se stránka posouvá plynule. Po několika blocích kódu se při každém novém slově zasekne.

### Přehraj stejný výstup
Připrav ukázkovou odpověď s tabulkou a několika bloky kódu. Zachovej časy doručení. Nech agenta u nejpomalejších snímků zjistit, zda aplikace znovu zvýrazňuje syntaxi v již hotových blocích.

### Vyzkoušej změny zvlášť
Nejdřív znovu použij výsledek pro každý hotový blok. Pak zvlášť zkus přesunout zvýrazňování mimo hlavní vlákno. Natoč, jak se čte tabulka zobrazovaná po buňkách a po celých řádcích.

### Ověř frekvenci
Při 120 Hz připadá na snímek asi 8,3 ms. Ověř, jak často test skutečně kreslí. Výsledek řízené simulace uveď zvlášť a posouvání zopakuj na odpovídajícím displeji.

> Člověk z ukázek vybere, kdy už má smysl tabulku číst.

#### Zkus zadat / Viz strana 141
Přehraj původní i upravenou verzi. Porovnej nejpomalejší snímky, počet zvýraznění hotových bloků a čas do prvního čitelného řádku. Ověř shodu konečného textu.

## Proč se písmena objevují pozdě?

Při psaní zadání na slabém připojení se písmena objevují po skupinách. Jak odliším zpoždění při psaní od čekání na odpověď?

### Ponech stejnou síť
Na stejném stroji vyzkoušej vzdálený terminál přes SSH. Pak přes tunel SSH připoj klienta typu T3 Code, který zobrazuje psaný text místně. Napiš stejné smyšlené zadání a zatím ho neodesílej.

### Změř i přenos při čekání
Změř čas od stisku klávesy po zobrazení písmene. Pak bez psaní změř přenesená data, když se točí ukazatel průběhu. V testovací verzi ho zastav a měření zopakuj.

### Přeruš spojení
V testu nasimuluj krátký výpadek. Zkontroluj rozepsaný text. Po obnově odešli zadání jednou a ověř přijetí na serveru. Zaznamenej zvlášť čas do potvrzení a čas do první odpovědi agenta.

> Rychle zobrazené písmeno ještě nic neříká o doručení zprávy.

#### Zkus zadat / Viz strana 146
Porovnej oba klienty na stejné síti. Změř odezvu kláves, provoz při čekání a přijetí zprávy po výpadku. Co se změní bez animace?

## Jak rychle potřebuji název vlákna?

V T3 Code otevřu tři vlákna ke stejnému exportu. Poznám podle názvu, které řeší můj problém?

### Připrav podobná zadání
V jednom vlákně chybí poslední řádek, v druhém se soubor stáhne dvakrát a třetí řeší prázdný soubor. Zamíchej názvy a nech kolegu přiřadit každý k zadání.

### Změř čekání
V ukázce se název objeví za dvě sekundy. Člověk ale přejde do jiného vlákna už za jednu. Počítej, kolikrát ještě viděl jen dočasný název. Vyzkoušej kratší pokyn a pak jiný model.

### Spočítej celou dávku
U placeného API přepočítej cenu včetně opakování na tisíc použitelných názvů. Pokud název vždy tvoří číslo úkolu a jméno souboru, vyzkoušej také jednoduchý skript.

> Vyber nejlevnější postup, který včas odliší podobná vlákna.

#### Zkus zadat / Viz strana 120
Vytvoř názvy pro tuto sadu smyšlených zadání. Porovnej dvě verze pokynu podle záměn, čekání a ceny za tisíc použitelných názvů.

## Kolik volání vyžaduje jeden úkol?

V modelovém příkladu zlevní jedno volání API z 5 na 4 centy. Za stejnou opravu zaplatím víc. Proč?

### Spoj volání podle úkolu
V záznamu najdi zadání, volání modelu a výsledky nástrojů až po ověření opravy. První běh měl čtyři placená volání po 5 centech. Druhý měl osm po 4 centech.

### Najdi rozdíl
Celkem je to 20 a 32 centů. Co přinesla další volání? Jeden agent mohl ověřit opravu po restartu, druhý mohl jen dokola číst stejný soubor. Srovnej důkazy.

### Prověř cenu vstupu
Pokud služba využívá uložený začátek konverzace, úprava jedné z prvních zpráv může prodražit další volání. Zkontroluj účtované zápisy a čtení z mezipaměti i případnou vyšší sazbu za dlouhý vstup.

> Spočítej cenu každého úkolu zvlášť. Pak porovnej běžný i nejdražší případ.

#### Zkus zadat / Viz strana 116
Přiřaď volání API k oběma opravám. Sečti účtované částky a ukaž první krok navíc. Jaký nový důkaz přinesl?

## Kolik stála jediná kontrola PR?

Agent ukáže denní spotřebu z počítače. Mezitím běželo několik dalších vláken. Jak z ní vyčlením jednu kontrolu?

### Najdi správné požadavky
Podle identifikátoru běhu vyber volání hlavního agenta, pomocníků i opakované pokusy. Pokud máš jen součet za den, cenu konkrétní kontroly z něj neurčíš. Příště změř samostatný běh.

### Odečti překryv
V tomto příkladu je z milionu vstupních tokenů už 800 tisíc načtených z mezipaměti. Při smyšlených sazbách 10 za milion nových a 1 za milion načtených stojí vstup 2,8 jednotky.

### Dopočítej výsledek
Při sazbě 20 za milion stojí 10 tisíc výstupních tokenů dalších 0,2 jednotky. Celkem tedy 3. Zkontroluj případné poplatky za zápis do mezipaměti a změny sazeb u dlouhých vstupů.

> Levnější běh může trvat déle a dřív zaplnit kontext.

#### Zkus zadat / Viz strana 116
Změř jednu kontrolu včetně pomocníků. Ověř, zda vstup zahrnuje mezipaměť. Odděl odhad ceny API od skutečné platby. Přidej čas a nejvyšší využití kontextu.

## Zdražila stejná práce?

Tým teď platí dvakrát tolik. Dřív agent doplňoval funkci. Dnes dostane snímek chyby a připraví celý PR.

### Zachovej původní úlohu
Ulož malou sadu příkladů s výchozí revizí, nástroji a požadovaným výsledkem. Každý měsíc najdi nejlevnější nastavení, které znovu splní stejné podmínky včetně testů. Započítej i neúspěšné pokusy.

### Rozděl účet
U třídění stejného archivu sleduj hlavně cenu načtení. U přípravy PR přidej opakovaná čtení, práci nástrojů a opravy. Zvlášť zapiš počet zakázek a kroky, které agent nově převzal.

### Přidej těžší případ
Pokud všichni zvládnou původní sadu, přidej obtížnější úlohu. Například po opravě otestuj i odpojení během ukládání. Původní případy dál vykazuj samostatně, aby šly porovnat s minulým měsícem.

> Cena za stejný výsledek může klesat, i když tým utrácí víc.

#### Zkus zadat / Viz strana 116
Zopakuj minulou sadu. Najdi nejlevnější nastavení, které prošlo. Odliš změnu v počtu úloh od změny jejich rozsahu. Chybějící údaje označ.

## Kolik stálo deset milionů tokenů?

Znáš jen celkový počet tokenů za opravu. Dva lidé ze stejného čísla odhadli různé ceny. Jak jejich výpočet ověříš?

### Rozděl spotřebu
U každého volání placeného API zjisti běžný vstup, zápis do mezipaměti, čtení z ní a výstup. Zkontroluj, jestli poskytovatel ve vstupu už nezapočítal část z mezipaměti.

### Spočítej příklad
Použij smyšlené sazby ve stejném pořadí. Milion tokenů stojí 2, 4, 1 a 8 Kč. Spotřeba v milionech je postupně 2, 1, 6 a 1. Zaplatíš 4 + 4 + 6 + 8 = 22 Kč.

### Porovnej rozsah práce
Z průměru cen vstupu a výstupu by ti vyšlo 50 Kč. Při srovnání dvou oprav navíc zjisti, kdo našel chybu, spustil aplikaci a ověřil výsledek. Zapiš i čas člověka.

> Ze samotného součtu nezjistíš cenu cizí práce ani skutečnou útratu za předplatné.

#### Zkus zadat / Viz strana 116
Rozepiš výpočet podle účtovaných položek. Ukaž, co se překrývá. Pokud znáš jen celkový počet tokenů, vypiš chybějící údaje.

## Kolik ušetří levnější čtení z cache?

Služba zlevnila čtení z mezipaměti na čtvrtinu. O kolik zlevní jeden úkol agenta?

### Sleduj návrat z nástroje
Po přečtení souboru dostane model výsledek v dalším požadavku. Část předchozího vstupu může služba znovu použít. Ve výpisu spotřeby odděl běžný vstup, zápis do mezipaměti, čtení a výstup.

### Přepočítej stejný běh
Ve smyšleném příkladu stojí běžný vstup 2 Kč, zápisy 10 Kč, čtení 4 Kč a výstup 4 Kč. Celkem 20 Kč. Po slevě stojí čtení 1 Kč a celý úkol 17 Kč.

### Porovnej dva druhy práce
Zvlášť spočítej krátkou odpověď a kontrolu PR s mnoha voláními. U každé zkus souvislý běh a běh s přestávkou. Ověř, zda služba po pauze účtovala nový zápis.

> V příkladu zlevnil celý úkol o 15 procent při stejné spotřebě.

#### Zkus zadat / Viz strana 116
Z výpisu API přepočítej stejný běh podle obou ceníků. Ukaž úsporu za čtení i za celý úkol. Chybějící údaje označ.

## Proč v jednom klientu dojde limit dřív?

Co když v terminálu zvládnu několik kontrol PR a v T3 mě zastaví limit? Záleží na způsobu připojení?

### Připrav srovnatelný běh
Použij stejný účet, model, úroveň uvažování a malou testovací změnu. Vyber dobu, kdy z tohoto limitu nečerpá žádná další úloha. Zaznamenej verzi klienta a zda používá interaktivní příkazový řádek, nebo podporovanou integraci přes SDK.

### Sleduj každý limit zvlášť
Před každým během a po něm zapiš stav krátkodobého a týdenního limitu, pokud je služba ukazuje. Zaznamenej také počet tokenů, volání nástrojů a kvalitu výsledku. Počkej na aktualizaci údajů.

### Zopakuj opačné pořadí
Pokud se během pokusu obnovil limit nebo stejný účet použila jiná aplikace, výsledek odlož. Zopakuj měření v opačném pořadí. Příliš hrubé zaokrouhlení může malý rozdíl skrýt.

> Rozdíl mezi dvěma běhy sám o sobě nevysvětluje pravidla účtování.

#### Zkus zadat / Viz strana 116
Porovnej dvě podporované cesty na stejném úkolu. Který limit se změnil? Co mohlo výsledek ovlivnit? Nastavení účtu neměň.

## Kolik stojí rychlejší review?

Krátká zkouška v rychlém režimu vyšla levně. Bude to platit i u PR s dlouhou historií a mnoha výsledky testů?

### Zkontroluj způsob účtování
Pro použitý model ověř, zda se cena mění s délkou vstupu nebo rychlostí služby. Zkontroluj cenu čtení z cache i zápisu do ní. U předplatného zjisti, které limity se sdílejí.

### Porovnej čtyři běhy
Na stejném cvičném PR vyzkoušej krátký a dlouhý kontext v běžném i rychlém režimu. Ponech stejnou úroveň uvažování. Předem stanov rozpočet a ověř, jaký režim skutečně běžel.

### Co přinesla úspora času?
Zapiš dobu do ověřeného nálezu a skutečnou cenu nebo úbytek limitu. Pokud klient umí dříve shrnout historii, zkus to zvlášť. Ověř, že po shrnutí agent stále odhalí známou chybu.

> Krátký pokus může minout cenovou hranici, kterou delší review překročí.

#### Zkus zadat / Viz strana 90
Z dostupných záznamů porovnej čtyři kombinace rychlosti a délky kontextu. Která našla chybu včas a vešla se do rozpočtu? Nespouštěj další placené pokusy.

## Který limit zastaví další kontrolu?

V týdenním přehledu zbývá dost místa. Proč se přesto do oběda vejde jen jedna kontrola kódu?

### Srovnej změnu se včerejškem
Ve smyšleném příkladu týdenní limit stoupl ze 100 jednotek dočasně na 150. Nově je 125. Pro plán na příští týden tedy počítám se zhruba 17 procenty méně než dosud.

### Spočítej celé kontroly
Ve stejném příkladu zbývá 40 jednotek na týden, 18 pro zvolený model a 9 do poledne. Při spotřebě 6 jednotek na kontrolu dovolí jednotlivé limity šest, tři a jednu kontrolu.

### Ověř další okno
Po první kontrole zbude modelu 12 jednotek. Pokud se v poledne obnoví jen krátký limit na 30, zvládnu ještě dvě. U skutečného účtu ověř jednotky, časy obnovy a sdílenou spotřebu.

> Procenta z různých limitů nelze přímo sčítat.

#### Zkus zadat / Viz strana 62
Z dostupných údajů odhadni počet dalších kontrol před obnovou a po ní. Uveď rozhodující limit a co chybí k výpočtu. Nic nespouštěj.

## Kolik sestavení se vejde do paměti?

Tři agenti spouštějí po jednom sestavení. Každé si ale samo rozděluje práci mezi všechna jádra. Počítači dochází paměť.

### Sleduj i vnitřní souběh
Požádej samostatné vlákno o rozbor posledního výpadku. Kolik úloh spustil každý překladač? Kdy paměť dosáhla maxima? Odděl dobu čekání na volný stroj od času ztraceného opakováním práce po pádu.

### Změň jedno omezení
Zpřístupni počet souběžných úloh jako parametr sestavení. Na stejném stroji a revizi zopakuj malou dávku s nižším počtem úloh. Porovnej dobu do dokončení celé dávky a spotřebu paměti.

### Po pádu ověř nastavení
Před pokračováním zkontroluj, která sestavení ještě běží, co stihla dokončit a zda se obnovila zvolená úroveň uvažování agenta. Do dalšího běhu předej ověřený stav i zbývající cíl.

> Počet vláken v T3 Code sám o sobě zatížení stroje nevystihuje.

#### Zkus zadat / Viz strana 92
Z posledního běhu zjisti počet úloh na sestavení a špičku paměti. Navrhni jedinou změnu a bezpečnou zkoušku na malé dávce. Zatím nic nespouštěj.

## Vyplatí se spustit dvě kontroly najednou?

Místní model rychle odpoví na první otázku. Co se stane, když mu v T3 Code zadám dvě delší kontroly současně?

### Připrav stejnou práci
Vyber dvě cvičné změny se známými chybami. Použij stejný model, přesnost výpočtu, délku vstupů a stav mezipaměti. Spusť obě kontroly postupně a pak souběžně. Porovnej správnost nálezů.

### Změř obě čekání
U každé kontroly měř čas do prvního tokenu a do ověřeného výsledku. V ukázce při postupném spuštění skončí první za 30 sekund a druhá za 60 sekund od začátku pokusu. Souběžně obě skončí za 45 sekund.

### Najdi omezení
Zopakuj pokus s delší historií. Sleduj špičku využití paměti grafické karty a přesuny dat mezi kartami nebo do běžné paměti. Pokud chybí měření, příčinu zpomalení nech otevřenou.

> V ukázce získám celou dávku dřív, první výsledek ale o 15 sekund později.

#### Zkus zadat / Viz strana 92
Porovnej stejné dvě cvičné kontroly postupně a souběžně. Uveď čas do prvního tokenu, časy dokončení, paměť a přehlédnuté chyby.

## Kolikrát platíme za stejný test?

Autor, dva kontroloři a CI spustili celou sadu. Který běh mohl jako jediný odhalit jinou chybu?

### Porovnej podmínky
U každého běhu zjisti revizi, místní změny, platformu, testovací data a skutečný příkaz. Čisté sestavení může zachytit chybějící soubor, který autorovi zůstal v pracovním adresáři.

### Dej kontrole vlastní otázku
Autor může rychle ověřit opravený případ. Jeden kontrolor ho nezávisle zopakuje v čistém prostředí. Druhý vyzkouší starého klienta. Povinné kontroly projektu ponech v CI v plném rozsahu.

### Sniž souběh na zkoušku
Na stejném příkladu spusť obě nepovinné kontroly postupně a pak souběžně. Porovnej dobu do rozhodnutí, vytížení stroje, obsazené místo na disku a cenu běhů. Započti i případná opakování.

> Se začátkem dalšího úkolu bych počkal, až dokončím ověření této změny.

#### Zkus zadat / Viz strana 85
Rozepiš běhy podle otázky, kterou ověřují. Kde získáme nezávislý výsledek a kde opakujeme stejnou práci? Neměň nastavení CI.

## Kdy se vyplatí sledovat agenta?

Při úpravě grafu si vedle vlákna v T3 Code otevřu místní náhled. Další krok závisí na tom, co právě vidím.

### Jedna změna na zkoušku
V ukázkovém grafu chci porovnat různá nastavení stejného modelu. Požádám agenta, aby sloupce seskupil podle modelu. Nechám ho měnit jen kód. Náhled se obnovuje sám a myš ovládám já.

### Co si nechám
Kliknutím připnu jeden sloupec a myší přejíždím přes ostatní. Panel s rozdílem cen zakrývá hodnoty. Pošlu snímek. Zkusím panel zobrazit později. Pokud mi čekání vadí, vrátím jen tuto úpravu a zkusím jinou polohu.

### Kdy odejít
Změřím čas od zadání po viditelnou změnu a spotřebu. Pokud nejdéle čekám na sestavení aplikace, rychlejší odpověď mi moc nepomůže. Závěrečné testy zadám na pozadí v běžném režimu.

> Rychlá odpověď má cenu, když podle ní hned změním zadání.

#### Zkus zadat / Viz strana 30
Seskup sloupce podle modelu. Náhled nech na mně. Po výběru rozložení ověř, že po skrytí jedné úrovně odpovídají rozdíly cen viditelným hodnotám.

## Proč se změnila známka stejného obrázku?

Recenzentům se nový seznam větví líbí. Lepší známku ale získal i obrázek, který se vůbec nezměnil.

### Přidej pevný příklad
Vedle původní a nové obrazovky ukaž stejnou úlohu v další aplikaci. Referenční snímek ponech v každém kole stejný. Novým recenzentům neprozrazuj cílové skóre ani předchozí výsledky.

### Ověř konkrétní rozdíl
Připrav dvě větve s dlouhými názvy, které se liší jen koncovkou. Při stejné šířce okna nech recenzenty vybrat správnou větev. Na kopii obrázku označ, která část názvu zůstala vidět.

### Chraň připravenou změnu
Když je PR připravený ke sloučení, zkus odvážnější variantu v samostatném pracovním stromu. Má nový vzhled přepínač? Zkontroluj také vypnutý stav. Sdílený styl mohl změnit původní obrazovku.

> Když se mění i hodnocení stejného obrázku, rozhoduje výsledek úkolu.

#### Zkus zadat / Viz strana 108
Porovnej tři obrazovky. Kde lze rozlišit oba názvy bez rozbalení? V aplikaci ověř výběr správné větve s novým vzhledem i bez něj.

## Co mezi dvěma snímky chybí?

Na začátku vidím fotku A, na konci B. Co se stane, když výměnu v půlce zruším?

### Nakresli pohled uživatele
Požádej agenta o malý diagram. U každého stavu napiš, kterou fotku vidím a co můžu udělat. Ke každé šipce připiš akci uživatele nebo odpověď serveru, která stav změní.

### Dohodni, co znamená zrušit
Má se přenos zastavit, nebo má zmizet jen okno? V tomto příkladu můžu výměnu zrušit až do potvrzení. Pozdější dokončení přenosu nesmí zrušenou výměnu znovu potvrdit.

### Přehraj obě cesty
Oba pokusy začni s fotkou A. Nahraj výměnu za B s potvrzením i bez něj. Podruhé ji těsně před potvrzením zruš. Přidej k šipkám časy. Po novém otevření čekej poprvé B a podruhé A.

> U šipky bez záznamu chci vědět, zda chybí test nebo rozhodnutí.

#### Zkus zadat / Viz strana 55
Nakresli výměnu fotky očima uživatele. Ukaž oba průchody na videu. Který přechod jsi neověřil a proč?

## Dá se nová funkce vůbec použít?

V Theově ukázce přichází nová vlna každou minutu. Po boji dostanu bonus na 30 sekund. V tomto případě vyprší před dalším útokem. Kdy mi pomůže?

### Nakresli časovou osu
Nech agenta vyznačit konec boje, začátek a konec platnosti bonusu a první okamžik dalšího útoku. Přidělení i vypršení bonusu mohou projít samostatnými testy. Čas na použití přesto chybí.

### Změň čas v testu
V ukázkovém testu posuň další útok postupně na 29, 30 a 31 sekund po získání bonusu. Předem rozhodni, jestli bonus platí ještě přesně na hranici. Porovnej skutečné poškození při útoku.

### Vrať původní rozestup
Po úpravě pravidel vrať běžnou prodlevu mezi boji. Nech agenta odehrát dvě kola bez zásahu do hodin a ukázat jeden útok, při kterém bonus opravdu zvýšil poškození.

> Podobně ověř, zda lze nabídku využít před koncem její platnosti.

#### Zkus zadat / Viz strana 155
Najdi dvě časová pravidla, která se vzájemně omezují. Ukaž první možný okamžik použití a změř výsledek těsně před koncem platnosti i po něm.

## Návrat do vlákna v T3 Code

Během přípravy pracovní kopie přepnu jinam. Po návratu chci vidět průběh a po spuštění agenta přidat další zprávu.

### Pozastav přípravu
V testovacím projektu pozastav přípravu těsně před koncem. Otevři jiné vlákno a vrať se. Zkontroluj, jestli údaj o průběhu zůstane vidět, dokud příprava skutečně neskončí.

### Počkej na začátek práce
Nech přípravu doběhnout a nech agenta spustit pomalý test. Jakmile test běží, zkus zařadit zprávu do fronty. Tlačítko může zůstat zablokované i po zmizení ukazatele průběhu.

### Vrať se ještě jednou
Použij zprávu s jedinečným slovem. Znovu přepni vlákna a po skončení testu ověř, že agent zprávu dostal právě jednou. Opakuj pokus bez přepínání jako kontrolu.

> V záznamu označ konec přípravy, začátek testu a okamžik, kdy šlo zprávu zařadit.

#### Zkus zadat / Viz strana 160
Zopakuj návrat do vlákna během přípravy. Ověř zvlášť průběh, možnost zařadit zprávu a její doručení. Přilož krátký záznam.

## Co když se seznam má posunout?

Agent odstranil poskakování postranního panelu. Dokázal by jeho test projít i s navždy zamrzlým seznamem?

### Začni se stejnými daty
V testovacím účtu otevři seznam ve dvou prohlížečích. V prvním nech zobrazit uloženou kopii a zadrž odpověď serveru. Po doručení stejných dat se první řádek nemá posunout.

### Teď změň pořadí
Ve druhém prohlížeči přidej nové vlákno a odeber jedno zkušební. Po potvrzení změn obnov první okno. Nech agenta natočit, co se ukáže před odpovědí serveru a co po ní.

### Ověř obsah i pohyb
Uloženou kopii označ jako neověřenou. Po aktualizaci porovnej pořadí a identifikátory se serverem. Nový řádek může ostatní odsunout. Odebraný odkaz musí zmizet. Změř, jak dlouho byl ještě vidět.

> Test stability má odhalit zbytečný pohyb a připustit skutečnou změnu dat.

#### Zkus zadat / Viz strana 160
Zkus v testu vypnout aktualizace. Ukaž, která kontrola teď selže. Aktualizace obnov a zopakuj oba případy se záznamem obrazovky.

## Kterou opravu náhledu zachovat?

V T3 Code chybí náhled obrázku. Autor dříve uzavřeného PR tvrdí, že to už vyřešil. Jak to ověřím?

### Rozděl příznaky
Dej agentovi snímek bez osobních údajů a ID konkrétního testovacího vlákna. V historii vlákna dohledá, jestli nástroj obrázek přečetl, aplikace ho zobrazila a uživatel ho mohl uložit na disk.

### Srovnej obě změny
Na stejné výchozí verzi vyzkoušej obě opravy odděleně se stejným obrázkem. V příkladu starší PR opraví jen ukládání. Novější opraví čtení a zobrazení, ale uložený soubor je prázdný.

### Spoj ověřené části
K novější opravě v pracovní kopii přidej ze staršího PR jen opravu ukládání. Zopakuj všechny tři kroky a otevři uložený soubor. Uveď původní PR a autora. O znovuotevření rozhodne správce.

> I zavřený PR může obsahovat nejlepší řešení části problému.

#### Zkus zadat / Viz strana 102
Porovnej čtení, zobrazení a uložení v obou PR. Navrhni nejmenší společnou opravu a uveď důkazy pro každý krok. Stav PR neměň.

## Kam zmizel přepínač?

Po připojení staršího počítače zmizí z nabídky nová volba. Co má uživatel vidět na počítači, který ji podporuje?

### Urči rozsah volby
V této ukázce se zkušební režim údržby nastavuje pro každý počítač zvlášť. Nech agenta najít, odkud obrazovka čte podporu funkce a kterému počítači posílá změnu.

### Připoj starší verzi
Otevři nastavení nového počítače A. Připoj starší B. Na B ukaž důvod, proč nelze volbu zapnout. Na A ji zapni. Ověř právě jeden zápis na A a žádný na B.

### Vyměň pořadí
Začni s B a připoj A později. Zpozdi odpověď B, mezitím přepni na A. Pozdní odpověď nesmí změnit nabídku A. Bez odpovědi ještě nevíš, zda B funkci podporuje.

> U společného nastavení by se požadavky na podporu mohly lišit.

#### Zkus zadat / Viz strana 45
Ověř, zda volba patří počítači, nebo celé skupině. Nasimuluj dvě verze v obou pořadích. Ukaž dostupnost volby a příjemce každého zápisu.

## Kde začíná gesto zpět?

Jeden člověk se z vlákna vrátí pokaždé. Druhý má stejný telefon a občas mu gesto vůbec nezabere.

### Nejdřív se dívej
Otevři testovací vlákno a požádej uživatele, aby se vrátil na seznam. Neříkej mu, kam má položit prst. Sleduj místo prvního dotyku a směr pohybu. Zkus to s uživateli Androidu i iOS.

### Změň jen začátek
Zopakuj stejně dlouhý tah od kraje, kousek od něj a ze středu. Zjisti, která část aplikace dotyk převzala. U kraje ho může zachytit obsluha dávno odstraněného menu.

### Vyzkoušej i galerii
Dohodni se s týmem, odkud má návrat fungovat. Na skutečném telefonu ověř, že se otevře seznam jen jednou. Uvnitř galerie má stejný tah dál přepínat fotky. Vyzkoušej i nedokončený tah.

> Pokyn začít u kraje může skrýt právě tu chybu, kterou hledáš.

#### Zkus zadat / Viz strana 41
Zopakuj tah ze tří míst. Ukaž, co gesto zachytilo, kam ses dostal a co se stalo při stejném tahu přes fotku.

## Zůstal původní výběr kamery?

Při změně knihovny pro videohovory má agent zachovat obrazovku pro připojení. Na prvním snímku vypadají obě verze stejně.

### Ukaž použitou komponentu
Nech agenta najít původní výběr kamery a sledovat, odkud ho nová obrazovka volá. Pokud soubor zůstal v projektu, ale stránka používá vlastní kopii, příští oprava se k ní nedostane.

### Nahraj připojení
Použij testovací kameru. Na obou verzích ji vyber, spusť náhled a připoj se. Spočítej kroky navíc. Při načítání sleduj, jestli tlačítko neuhne těsně před kliknutím.

### Ověř i druhou aplikaci
Vlož testovací obraz do stejné scény v OBS. Po připojení dalšího hosta zkontroluj, že výřez pořád sedí. Pokud se rozložení změnilo, najdi první snímek, kde je to vidět.

> Zachování komponenty a zachování postupu jsou dva různé požadavky.

#### Zkus zadat / Viz strana 68
Ukaž, kde se používá původní výběr kamery. Porovnej kroky k připojení a výřez v OBS před změnou a po ní.

## Prozradí upozornění skrytý údaj?

Režim pro nahrávání skryl e-mail v profilu. Pruh nahoře ale oznamuje, kterou adresu chrání.

### Začni viditelným údajem
V oddělené ukázce použij smyšlený účet s adresou demo47@example.invalid. S vypnutou ochranou ověř, kde se adresa zobrazuje. Jinak může zkouška projít jen proto, že se účet nenačetl.

### Zachyť přepnutí
Nahrávej už při zapínání ochrany. Od okamžiku, kdy aplikace potvrdí zapnutí, sleduj i krátké zprávy, nadpis okna a nabídku účtu. Obnov stránku a přehraj začátek záznamu pomalu.

### Zkontroluj opravu
Požádej agenta, aby zachoval srozumitelné potvrzení bez adresy. Ověř malé i velké okno. Vypni ochranu a zkontroluj, že se stejný účet v profilu opět zobrazí.

> I samotné potvrzení patří do zkoušky soukromí.

#### Zkus zadat / Viz strana 125
Na zkušebním účtu zaznamenej zapnutí ochrany a obnovení stránky. Ukaž první okamžik, kdy je po potvrzení vidět adresa. Záznam nesdílej.

## Co zůstane po ukončení sdílení?

Na druhém zařízení zůstává otevřený graf. Přístup jsem právě zrušil. Jak odliším dříve stažená data od nového přístupu?

### Připrav dva pohledy
Použij testovací účty a graf ve verzi 1. Nech jedno okno otevřené. Ve druhém pozastav na testovacím serveru požadavek po ověření oprávnění, ale ještě před čtením dat. Potom sdílení zruš.

### Změň údaj u vlastníka
Ulož verzi 2. Zkus původní odkaz v čistém profilu hosta a v okně s mezipamětí. Zjisti, jestli prohlížeč kontaktoval server. Dříve stažená verze 1 může být stále vidět.

### Dokonči přerušené čtení
Nové čtení ani dříve pozastavený požadavek nesmějí hostovi vrátit verzi 2. U obou ulož výsledek. Zvlášť zapiš, co podle pravidel produktu zůstane ve starém okně.

> Uveď, kterou verzi mohl host přečíst a odkud ji získal.

#### Zkus zadat / Viz strana 160
Odděl nové čtení, starou kopii a požadavek pozastavený po ověření oprávnění a před čtením dat. Ukaž výsledky u vlastníka a hosta.

## Jak hlásit pád při spuštění?

T3 Code se zavře hned po spuštění. Jak má uživatel požádat o pomoc přes nabídku, ke které se nedostane?

### Začni mimo aplikaci
Theo ukazuje, jak spustit diagnostiku z terminálu a předat postup do Claude Code nebo Codexu. Nech uživatele popsat poslední akci vlastními slovy a přiložit snímek bez osobních údajů.

### Porovnej verze
Agent ověří verzi aplikace, systém a postup pro dané vydání. Pak porovná zdrojový kód tohoto vydání s novější opravou. Pokud chybí záznam o pádu, jaký údaj by příště pomohl?

### Vyber správný výstup
Zopakuj kroky v čistém testovacím profilu. Pokud chyba zmizí, porovnej nastavení. Pokud už někdo nahlásil stejný pád, připrav nové důkazy k jeho hlášení. Před sdílením zkontroluj celý návrh.

> Postup podpory vyzkoušej i s aplikací, která se vůbec neotevře.

#### Zkus zadat / Viz strana 103
Připrav hlášení pádu bez spuštění hlavního okna. Uveď kroky, verzi a chybějící důkaz. Ověř existující hlášení a nic neposílej.

## Proč se chyba objevuje jen někdy?

Uložení občas selže. Agent to na svém počítači zkoušel třikrát a pokaždé uspěl. Kde má hledat dál?

### Porovnej dva požadavky
V záznamech, které smíš číst, najdi jedno úspěšné a jedno neúspěšné uložení ve stejné verzi. Podle ID požadavku sleduj cestu přes jednotlivé služby. Poznamenej si čas, oblast a poslední potvrzený krok.

### Spočítej i úspěšné pokusy
V příkladu má jedna oblast deset chyb z tisíce pokusů, druhá dvě z deseti. V první selhalo jedno procento, ve druhé dvacet. Pro druhou oblast nasbírej víc údajů.

### Doplň chybějící údaj
Když záznam končí odesláním, ověř, jestli druhá služba požadavek přijala. Pokud to ze záznamů nepoznáš, navrhni měření na vstupu služby. Obsah poznámky k tomu nepotřebuješ.

> Oblast s nejvíce chybami může mít nejnižší podíl neúspěšných pokusů.

#### Zkus zadat / Viz strana 128
Porovnej úspěšná a neúspěšná uložení podle oblasti a času. Ukaž první rozdíl a navrhni, co ještě změřit. Zprávu nikam neposílej.

## Která dávka PR chybí?

V cvičném běhu se vrátily tři odpovědi. A a C obsahují seznamy PR. U B přišlo hlášení o vyčerpaném limitu.

### Ověř odpověď před uložením
Zkontroluj stav HTTP a očekávaný tvar dat. Chyba může být platný JSON, ale místo seznamu obsahuje objekt s vysvětlením. Zachovej platné dávky A a C. Označ B jako chybějící.

### Kdo práci obnoví?
Zjisti nejbližší povolený čas dalšího čtení. V T3 Code ověř, že skutečně vzniklo čekání nebo naplánované pokračování. Pokud chybí, uveď, kdo práci obnoví. Do té doby neposílej další požadavky.

### Přepočítej výsledek
Po obnovení načti jen B. Porovnej čísla PR a revize s očekávaným seznamem. Každý PR započítej jednou. Přepočítej výsledky CI a recenzí. Kontroly jiné revize nech jako neověřené.

> Slib agenta, že počká, ještě neznamená, že se sám znovu spustí.

#### Zkus zadat / Viz strana 98
Použij jen cvičné odpovědi. Ukaž časy čtení, chybějící dávku a výsledky po obnovení. Ověř, že se A ani C nestáhly dvakrát.

## Co se stane po zastavení agenta?

Agent dřív jen navrhoval odpovědi. Teď je umí zařadit k odeslání. Co přesně zastaví tlačítko Stop?

### Urči hranici
Na testovacím serveru bez přístupu ke skutečným adresátům připrav dvě zprávy. První dáš do fronty, druhou necháš rozepsanou. Předem urči, zda má Stop zrušit i čekající zprávu.

### Nech frontu doběhnout
V tomto příkladu má Stop zrušit vše, co ještě neodešlo. Pozastav zpracování fronty, vlož první zprávu a zastav agenta. Obnov zpracování. Ve zkušební schránce nesmí přibýt žádná zpráva.

### Ověř důkaz nezávisle
Dej kontrolorovi přístup jen ke čtení záznamů fronty a testovací schránky. Při opakování bez zastavení musí první zpráva dorazit. Pokud kontrolor vidí jen závěrečnou odpověď agenta, výsledek zůstává neověřený.

> Když agent získá novou možnost, přidej zkoušku jejích následků.

#### Zkus zadat / Viz strana 158
V izolovaném testu zastav agenta po zařazení zprávy. Porovnej frontu a schránku s během bez zastavení. Uveď, které záznamy chybějí.

## Jak přehrát poruchu dvou klientů?

Při zkoušce souběžného ukládání chci ověřit, že chyba disku u jedné poznámky nepoškodí druhou.

### Odděl dvě relace
V simulátoru připoj dva smyšlené účty ke stejné službě. Každý upraví vlastní poznámku. Dej všem čtyřem verzím různý text, aby šlo poznat původ každého výsledku.

### Urči pořadí poruch
Pozastav zápis A. Nech dokončit B a pak nasimuluj chybu disku při zápisu A. První účet má vidět chybu a svůj koncept. Druhý musí po načtení najít vlastní uloženou změnu.

### Zopakuj stejný běh
Ulož výchozí data, verzi simulátoru, počáteční hodnotu generátoru a pořadí událostí. Obnov data a přehraj pokus. Potom změň jen čas na jednom klientovi a sleduj, zda se výsledek změní.

> Běžné souběžné ukládání ověřím zvlášť na skutečném testovacím serveru.

#### Zkus zadat / Viz strana 155
Připrav dvě izolované relace. Přehraj poruchu dvakrát a porovnej pořadí událostí. Odděl simulované výsledky od toho, co jsi ověřil při skutečném souběhu.

## Proč s další úsporou počkat?

Dvě opravy už omezily zápisy do SQLite. Třetí slibuje další úsporu, ale při výpadku napájení může zmizet část práce.

### Obnov důvod rozhodnutí
Při návratu k vláknu nech agenta najít, proč se třetí PR pozastavil. Ověř, že automatické sloučení zůstává vypnuté. V historii vydání najdi první Nightly obsahující obě přijaté opravy.

### Změř novou výchozí hodnotu
Na stejném Macu porovnej Nightly a stejnou revizi s přidanou změnou ze třetího PR. Přehraj stejnou zkušební konverzaci. Změř objem zápisů na disk. Pokud sestavení chybí, pokus odlož.

### Zkontroluj obnovu
U obou verzí přeruš v simulaci tentýž zápis do kopie zkušebních dat. Po obnovení porovnej uložené zprávy s potvrzenými. Uveď, které následky skutečného výpadku tento test nepokrývá. Při ztrátě zprávy zachovej původní rozhodnutí.

> Další úsporu posuzuj proti verzi, kterou už lidé mohou dostat.

#### Zkus zadat / Viz strana 162
Najdi první sestavení s oběma opravami. Navrhni měření na disku a samostatný test obnovy. Vysvětli, proč třetí PR stále čeká. Neměň jeho stav.

## Co má nový převodník odmítnout?

Nový převodník zvládne všechny ukázkové soubory. Starý ale u chybného data upozornil na přesný řádek. Umí to i nový?

### Ulož výsledek staré verze
Vyber několik anonymních ukázek skutečných formátů. Urči přesnou verzi původního programu. U každého vstupu ulož výstup, návratový kód a případná hlášení. Rozhodni, co uživatelé potřebují zachovat.

### Zanes vždy jednu chybu
V kopii prvního souboru změň měsíc na 13. Ve druhém vynech poslední pole. Spusť obě verze nad stejnými kopiemi. Zkontroluj i to, jestli po chybě nezůstal neúplný výstup.

### Přidej cíl pro rychlost
O zrychlení požádej, až se výsledky shodnou. V každém kole opakuj i chybové případy. Pro poslední kontrolu si nech stranou další soubor, třeba s datem 29. února v přestupném roce.

> Pokud stará verze sama chybuje, nejprve rozhodni, jaké chování chceš zachovat.

#### Zkus zadat / Viz strana 95
Porovnej oba převodníky na platných i chybných vstupech. Ukaž první odlišný řádek, hlášení a případný neúplný výstup. Zatím nic nezrychluj.

## Co spustí skript po chybě?

Nový převodník vytvoří ze správného vstupu stejný soubor rychleji. Jak pozná navazující skript, že převod selhal?

### Najdi volající skript
Nech agenta najít skutečné použití převodníku. V našem příkladu skript při návratovém kódu 1 označí vadný vstup. Při kódu 2 zopakuje úlohu, protože předpokládá dočasnou chybu.

### Porovnej stejnou chybu
Oběma verzím dej stejný poškozený soubor. V oddělených složkách zachyť návratový kód, běžný výstup a chybový výstup. Zkontroluj také, jestli na disku nezůstal nedokončený soubor.

### Pusť celý postup
V testovacím prostředí spusť navazující skript s každou verzí. Spočítej pokusy o převod. Jestli nová verze vrátí 2, skript může opakovat práci, která se stejnými daty nikdy neuspěje.

> Při výměně nástroje chci zachovat i chování při chybě.

#### Zkus zadat / Viz strana 28
Porovnej oba nástroje na platném a vadném vstupu. Ukaž kódy, výstupy a další krok skriptu. Kde se poprvé liší?

## Zdědil přepis chybu?

Nový překladač odmítne platný soubor. Při přepisu přes meziverzi v jiném jazyce mohla chyba vzniknout už o krok dřív.

### Urči předlohu
Zapiš přesnou verzi, podle které agent přepisoval. Totéž platí pro volby překladače a rozšíření. Dnešní vydání původního nástroje už může obsahovat opravu, kterou předloha ještě neměla.

### Zkus stejný soubor
Spusť nejmenší chybný příklad na předloze a přepisu. Porovnej hlášení i výsledek. Pokud selžou oba stejně, ověř očekávání podle specifikace. Rozhodnutí, zda odchylku opravit, zapiš zvlášť.

### Srovnej celou kontrolu
Na skutečném projektu změř čas do posledního požadovaného výsledku včetně rozšíření. Zvlášť počítej správné soubory odmítnuté omylem a chybné soubory přijaté bez varování. Přidej další projekt s jinými závislostmi.

> Shoda v jedné chybě nedokazuje úplnou kompatibilitu.

#### Zkus zadat / Viz strana 28
Přehraj každé hlášení na předloze, přepisu i posledním vydání. Rozliš zděděné chyby, nové vady a záměrné rozdíly. Uveď nejmenší příklad.

## Kam zmizelo poslední Nightly?

Aktualizátor hlásí, že nové Nightly není k dispozici. Na první stránce seznamu vydání jsou samé verze Preview.

### Připrav dvě stránky
V místním testu vrať na první stránce jen novější vydání Preview a odkaz na další stránku. Tam dej Nightly novější než nainstalovaná verze. Aktualizátor ho musí najít.

### Přeruš druhé čtení
Podruhé nech druhý požadavek selhat. Kontrola zůstane nedokončená. Pak vrať úplný seznam bez novějšího Nightly. Jen v tomto případě může aplikace potvrdit, že máš aktuální verzi.

### Změř cenu hledání
Při výběru mezi GraphQL a REST porovnej stejný výsledek. Změř počet požadavků a čerpání příslušného limitu. V GraphQL postupně vynechávej nepotřebné údaje a sleduj, který krok pomohl.

> Neúplný seznam nestačí k závěru, že už není co stáhnout.

#### Zkus zadat / Viz strana 98
Nasimuluj Nightly na další stránce, chybu při jejím čtení a úplný seznam bez aktualizace. Ukaž tři výsledky a počet požadavků. Nevolej GitHub.

## Která oprava může do telefonu dnes?

Na telefonu blikají návrhy při psaní. Oprava má pár řádků, ale mění nativní část aplikace. Kdo ji dostane?

### Zjisti, co se dá vydat
Nech agenta dohledat, jak projekt vydává nativní část a jak aktualizuje JavaScript. U každé možnosti uveď potřebnou verzi aplikace, způsob distribuce a co ještě čeká na schválení.

### Ověř dočasnou úpravu
Pokud projekt dovoluje samostatnou aktualizaci JavaScriptu, vyzkoušej úpravu na současné nativní verzi. Nahraj psaní s dlouhými návrhy a otočení telefonu. Zkontroluj, že návrhy zůstaly viditelné a reagují na dotyk.

### Naplánuj odstranění
V nové nativní verzi zopakuj pokus s dočasnou úpravou i bez ní. Do PR napiš, kdo úpravu odstraní a které starší verze ji do té doby ještě potřebují.

> Před sloučením ověř, zda změna nezdrží vydání jiné naléhavé opravy.

#### Zkus zadat / Viz strana 45
Dohledej v projektu, které verze mohou dostat každou opravu. Připrav srovnání obou sestavení a uveď, co by zablokovalo příští vydání. Nic nevydávej.

## Kdo aktualizoval vzdálený počítač?

Hromadná aktualizace selhala. Správce ji dokončil ručně. Agent vidí v historii novou verzi. Jak zjistí, co se stalo?

### Odděl oba pokusy
Uveď čas ručního zásahu. Požádej agenta, aby dohledal začátek a výsledek původního pokusu. Ověř, že sleduje novou hromadnou akci od spuštění až po výsledek na vzdáleném počítači.

### Vyzkoušej dvě starší verze
V testu běží řídicí počítač na verzi 2, vzdálený na verzi 1 a dostupná je verze 3. Jedna akce má oba dostat na verzi 3. Verze jsou smyšlené.

### Proč kontrola selhala?
Zachyť požadavek na ověření dostupné verze v testovacím klientu. Porovnej jeho hlavičky s hlavičkami úspěšného požadavku. Najdi otevřené PR se stejnou opravou a zkus nejmenší změnu, která ověření zachová.

> Převzetí verze hostitele by tu vzdálený počítač nechalo o verzi pozadu.

#### Zkus zadat / Viz strana 128
Odděl původní pokus od ruční opravy. Na testovacích datech zjisti, kterou verzi dostane každý počítač po jedné akci. Skutečné počítače neaktualizuj.

## Co má spustit nové sestavení?

Po vydání má agent najít chyby ve změněných funkcích. Ve frontě ale čekají dvě verze. Kterou skutečně spustil?

### Ověř verzi aplikace
Před spuštěním zapiš revizi, identifikátor sestavení a kanál vydání. Ověř stejnou trojici po spuštění aplikace. Při rozdílu označ výsledek jako zkoušku jiné verze.

### Zopakuj známou chybu
Zvol známou potíž se synchronizací a zkus ji na předchozí i nové verzi se stejnými daty. Ulož postup, který lze přehrát i po dalším vydání. Nové podezření ověř na čistém profilu.

### Ověř i samotnou opravu
Pošli autorovi minimální příklad. Po jeho úpravě ať jiný agent stejnou věc znovu zkusí v novém sestavení. Povolení hledat chyby samo o sobě nestačí ke sloučení opravy.

> Událost vydání říká, kdy začít. Verzi ověř přímo v aplikaci.

#### Zkus zadat / Viz strana 162
Připrav zkoušku pro dvě po sobě jdoucí sestavení. Ukaž, jak odhalíš omyl při instalaci a jak zopakuješ nalezenou chybu po opravě.

## Dostala se oprava ke všem?

Knihovna vydala opravu. Služba už používá novou verzi. Instalační balíček pro zákazníky se ale sestavoval minulý týden.

### Najdi místa použití
V evidenci vlastních systémů odliš běžící službu, obraz pro další nasazení a instalační soubor. Ke každému přiřaď vlastníka, způsob aktualizace a důkaz o skutečně přibalené verzi.

### Sestav časovou osu
V ukázce vydal dodavatel opravu v pondělí. Služba ji dostala v úterý a nový instalátor vyšel ve čtvrtek. U počítače bez zprávy o aktualizaci je stav zatím neznámý.

### Otestuj cestu zákazníka
V testovacím prostředí vyzkoušej novou instalaci i aktualizaci ze starší verze. Ověř také obraz použitý při obnově služby, aby návrat po výpadku nevrátil starý balíček.

> Čas do poslední aktualizace znáš teprve po ověření všech dotčených instalací.

#### Zkus zadat / Viz strana 162
Připrav přehled pro vlastníka vydání. Uveď potvrzené verze, neznámá místa a nejbližší způsob ověření. Nepřipojuj se k zařízením zákazníků.

## Výměna klíče při výpadku nasazení

Starý klíč už nefunguje. Nový začne aplikace používat až po nasazení. Jak poznám, že služba zase běží?

### Zjisti, kdo klíč používá
Na testovacím příkladu nech agenta vypsat služby, které klíč potřebují. Zahrň i prostředníky a úlohy na pozadí. Do přehledu stačí označení klíče, jeho správce a poslední použití.

### Pozastav vydání v simulaci
V simulaci má web vlastní klíč a noční úloha také. Zastav nasazování a zneplatni testovací klíč webu. Požadavek webu má selhat. Zkontroluj, že noční úloha dál funguje.

### Ověř návrat služby
Obnov nasazování s náhradním klíčem. Vyzkoušej běžnou akci z webu a ověř výsledek u cílové služby. Zaznamenej zvlášť čas zneplatnění starého klíče a čas první úspěšné akce.

> Samostatné klíče usnadní zjištění, odkud přišel nečekaný nárůst výdajů.

#### Zkus zadat / Viz strana 45
Použij jen simulaci. Během výpadku vyměň jeden testovací klíč. Ukaž, co přestalo fungovat, co zůstalo dostupné a kdy se služba obnovila.

## Kterou změnu má agent vrátit?

Po zrychlení webu se recenze přestaly plynule posouvat. Pozdější oprava je jednou za čas posune o celou obrazovku.

### Najdi poslední funkční verzi
Projdi historii této části webu. Spusť poslední verzi s plynulým pohybem, první statickou verzi a verzi s časovačem. Použij stejné nastavení pohybu. Která změna způsobila první rozdíl?

### Vrať jen dotčené části
V pracovní kopii nejdřív odstraň pozdější zásah s časovačem. Tím získáš statickou stránku. Teď obnov původní posun. Ověř i režim omezeného pohybu a změř, jaký vliv mají zbývající úpravy na výkon.

### Otevři správný náhled
V projektu s více aplikacemi spusť web s recenzemi. Otevři stejný odkaz jako čtenář a ověř stránku, port a revizi. Nastavení pro přístup z vlastního počítače nech mimo sdílený kód.

> Vrácení poslední opravy může obnovit starší chybu.

#### Zkus zadat / Viz strana 114
Dolož oba zásahy v historii. Obnov plynulý pohyb, ověř omezený pohyb a přilož záznam ze správného náhledu. PR neslučuj.
