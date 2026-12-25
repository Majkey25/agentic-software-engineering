# Od zadání k výsledku

## Když se vracíš ke starému vláknu

Souhrn z minulého týdne ví, co se stalo. Neví, jestli dnes ještě potřebuješ stejnou opravu.

### Nejdřív čti, neposouvej větev
Zapiš místní větev, neuložené změny a původní příznak. Načti hlavní větev, aktuální PR a případné navazující úkoly. Odděl poslední známý úspěšný test od stavu aktuální revize. Není-li přístup k PR nebo není-li test reprodukovatelný, řekni to. Nevydávej starý výsledek za nový.

### Tři možné závěry
Pokud problém pořád nastává a změna jej řeší, pokračuj malým testem na dnešním mainu. Pokud oprava přibyla jinde, připoj commit a ověř stejný příznak. Když chybí důkaz, nech vlákno otevřené a navrhni jediný krok k jeho získání. Než přesuneš větev, nech si potvrdit práci s neuloženými změnami.

### Předej stav, ne seznam commitů
Napiš jednou větou, o co šlo, jestli je PR ještě potřeba, co teď blokuje a co má následovat. Rozlišuj opraveno na mainu, obsaženo v sestavení a dostupné uživatelům. Vypni hlídání, které už nemá co sledovat, pokud je ve tvé správě.

> Příklad: Oprava je na mainu, ale není v posledním vydání. Další krok je stáhnout první sestavení s tímto commitem a zopakovat export.

## Když koordinátor nestíhá odpovídat

Jeden agent rozděluje práci mezi další vlákna. Zrovna odpovídá na otázku, když do něj začnou přicházet výsledky všech testů.

### Odděl rozhodnutí od hlášení
Koordinátor hlídá závislosti a přiděluje další kroky. Přehled pro člověka čte stručný zápis stavu. Každý pracovník odevzdá revizi, výsledek, důkaz a překážku. Rutinní pokrok nesmí přerušit rozhodnutí o změně rozsahu, vydání nebo riziku.

### Výsledek nemusí čekat na všechny
U každé větve rozlišuj čeká na vstup, běží, ověřeno, zablokováno a odloženo. Nadřazená práce není hotová jen proto, že skončil poslední proces. Zkontroluj, že integrační větev opravdu obsahuje potřebné změny a že prošla jejich společná zkouška.

### Nepouštěj celý roj znovu
Když selže jeden úkol, opakuj jen jeho část a všechno, co na něm závisí. Nesbírej stejný stav z několika vláken. Pokud zobrazení stavu potřebuješ jen při změně, nenastavuj pravidelný dotaz každou minutu. Po předání si ulož odkaz, ne celý kontext.

> Ukázka hlášení: Tři úpravy prošly. U čtvrté chybí test na Windows. Ostatní větve kvůli tomu nemusí znovu sestavovat.

## Strop může mít i GitHub

Více agentů není rychlejší, když všichni každých pár sekund načítají stejný PR. Nejdřív změř, kolik žádostí posílají.

### Jedna kopie na ověřenou revizi
Koordinátor načte potřebná pole a předá ID PR, čas a SHA. Pracovníci používají stejný výsledek a další stránky chtějí jen tehdy, když je potřebují k rozhodnutí. Při novém commitu zneplatni informace o kontrolách. Když je hlava neznámá, použij stav neověřeno místo zelené značky ze včerejška.

### Zpomal podle odpovědi služby
Rozděl hromadné čtení do omezených dávek a neblokuj tím jednotlivé nutné operace. Preferuj událost nebo podmíněný dotaz před opakováním plného výpisu. Na hlášení o limitu reaguj podle pokynů služby včetně Retry-After, je-li přítomen. Nevytvářej další přístupy jen proto, abys limit obešel.

### Zkouška bez skutečných požadavků
Připrav sérii odpovědí: revize A prošla, další žádost je omezená, později je aktuální revize B bez výsledku. Ověř, že žádná úloha během čekání neposílá nové žádosti a že revize B nikdy nedostane výsledek revize A.

> Počet agentů nestačí jako metrika. Měř i počet žádostí na jeden ověřený PR a stáří zobrazeného výsledku.

## Review nemusí vyrůst do přepisu

Posuzovatel našel deset míst, kde by teoreticky mohlo něco selhat. To ještě neznamená deset oprav.

### Každý nález nejprve zařaď
Potvrzená chyba má vstup, výsledek, dopad a konkrétní místo ve změně. U domněnky zapiš nejmenší test, který ji může vyvrátit. Zlepšení bez souvislosti s úkolem dej do dalšího návrhu, ne do aktuálního PR. Před novým testem zkus běžný reprodukční příkaz.

### Zastav růst rozsahu
Před druhým kolem porovnej nové soubory a rozsah změn se zadáním. Když jedna připomínka přidá migraci, zavádí nové rozhraní nebo mění nepříbuzné moduly, zastav se a rozhodni, jestli je to ještě stejný úkol. Neposílej rozrostlý diff dalšímu modelu s pokynem všechno opravit.

### Hodnoť i chybná varování
Při výběru posuzovatele dej vedle správných nálezů i případy, kde chyba není. Sleduj potvrzené vady, falešné poplachy, čas člověka a růst změny. Tři nezávislé recenze pomohou jen tehdy, když autor zjištění ověřuje místo slepého plnění.

> Počet připomínek není skóre. Dobrá recenze se někdy vrátí s jedinou chybou a jedním přesným testem.

## Co patří do dovednosti

Když potřetí dopisuju stejnou větu do zadání, zkusím zjistit, jestli je to pokaždé stejný postup. Jednu opakovanou chybu ale nemusím řešit novým pravidlem pro všechno.

### Vyber správné místo
Krátká projektová instrukce říká, co platí vždy. Dovednost popisuje opakovatelný postup pro konkrétní typ situace. Kontrola, která musí projít pokaždé, patří do testu nebo CI. Jednorázový požadavek nech v zadání. Přístup k nástroji a souhlas s jeho použitím tím nevzniká.

### Popiš spouštěč a výsledek
U dovednosti uveď, kdy ji vybrat, co vyžaduje, co má vrátit a kdy se zastaví. Rozlišuj rutinu, kterou může agent použít sám, a krok, který musí výslovně chtít člověk. Dvě dovednosti kombinuj, jen když jejich oprávnění a podmínky ukončení nejsou v rozporu.

### Ověř, že se vůbec načetla
Na stejném malém úkolu zkus případ, kdy se má použít, a případ, kdy nemá. Tohle zopakuj v každém prostředí, kde na ní záleží. Kopie souboru v adresáři není důkaz, že ji daný nástroj načetl. Zastaralá pravidla oprav vedle testu, který je zachytil.

> Místo povelu piš lepší PR řekni, kdy nezávisle zopakovat test, co přiložit jako důkaz a kdy čekat na rozhodnutí.

## Předem ověř, co agent opravdu vidí

Agent referuje, že několik hodin opravoval aplikaci. Ukáže se, že měl jen sestavení v ZIPu a nedostal žádný zdrojový kód.

### Napiš malé ověření vstupů
Než začne delší práce, ať agent ukáže kořen projektu, revizi, soubor související s úkolem a ověřený příkaz ke spuštění. U grafického problému ať dokáže spustit aplikaci v prostředí, které ho dokáže zobrazit. Když něco chybí, ať se ozve hned místo výkonu náhradní práce.

### Důkaz musí jít otevřít
Při předání zkontroluj, že pod cestou nebo odkazem opravdu leží správná verze, že ji příjemce může otevřít a že výstup není jen náhled. Pro rozdíl v chování předlož stejné kroky před a po. Ukazuj vymyšlená data a nesdílej produkční logy kvůli pohodlí.

### Zkrať šum, ne povinnosti
Při změně modelu nebo prostředí porovnej delší instrukce s kratší variantou. Zachovej bezpečnostní meze, práva a testy. Vedle běžného úspěchu vyzkoušej chybějící vstup. Zkrácená varianta je lepší jen tehdy, když stále včas hlásí překážku, výsledek a potřebné rozhodnutí.

> Hlášení: Co je ověřené? Co chybí? Kde je důkaz? Jaký jediný krok má teď udělat člověk?

## Nech dohled nad PR pracovat po událostech

Autor může opravit chybu a ještě hodinu čekat na test nebo reakci. Není potřeba, aby člověk během té doby sám obnovoval stránku.

### Urči, co smí hlídač udělat
Dohodni, jestli hlídá jen stav, připravuje návrhy odpovědí, nebo smí měnit tuto konkrétní větev. Na komentář reaguje ověřením, ne závazkem, že udělá vše, co v něm stojí. Najde-li jiné zadání, neautorizované nasazení nebo změnu oprávnění, předá ji člověku.

### Každá událost má revizi
Po výsledku CI ulož SHA a stav. Po novém commitu odlož staré hodnocení. Na chybu reaguj konkrétním logem a důkazem toho, co se změnilo. Pokud nejsou události k dispozici, dej dotazům rozumný odstup a konečný termín. Po zavření nebo sloučení ukonči sledování PR.

### Oprava cizího příspěvku
Nejdřív zkus původní případ. Pokud spolupráce na větvi není možná a řešení přebíráš se souhlasem správce, připrav samostatnou malou větev. Uveď původní PR a autorství. Odkaz na pokračování přidej podle pravidel projektu; nemaž užitečný reprodukční případ.

> Zelené CI je vstup do rozhodnutí, ne oprávnění ke sloučení. Urči zvlášť, kdo smí schválit a kdo smí sloučit.

## Nejprve prompt, potom funkce

Někdo požádá o graf využití kontextu. Místo psaní nové obrazovky zkusím jednou sestavit přehled z údajů, které mám povoleno číst.

### Jednorázová analýza
Zadej, pro koho výsledek je, ze kterých údajů se počítá a podle čeho poznáš chybu. Ať agent vypíše zdroj měření i případy, které nevidí. Pokud se odpověď použije jednou, rozhraní pro ni stavět nemusíš.

### Tři kroky diagnostiky
Nejdřív vyber minimální údaje o problému, verzi a platformě. Potom sestav jeden opakovatelný postup s bezpečným výchozím nastavením. Až nakonec dej agentovi úkol vysvětlit výsledek a navrhnout opravu. Soukromé cesty, přístupové údaje a obsah uživatelských dat do diagnostiky nezařazuj.

### Automatizuj jen stabilní část
Po několika bězích ulož do nástroje věci, které lze ověřit bez modelu: sběr povolených metrik, formát a validační příkazy. Variabilní vysvětlení nech agentovi. Když postup rozbíjí kontext nebo oprávnění, oprav vstupní krok místo přidávání dalších pokynů.

> Jeden dobrý prompt je prototyp. Opakované chyby ukážou, jakou nejmenší funkci se vyplatí postavit.
