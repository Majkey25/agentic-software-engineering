# Jak se dostat ze slepé uličky

## Dej druhému agentovi jinou práci

Když agent pořád zkouší stejnou opravu, nechci, aby ji jen převzal jiný model. Chci, aby zpochybnil postup.

### Předej projev chyby, ne závěr
Dej mu aktuální revizi, selhávající scénář a poslední užitečný výstup. Přidej, co jsme už zkusili a co tím odpadlo. Původní diagnózu neber jako fakt. Hledej nejlevnější zkoušku, která odliší dvě nejpravděpodobnější příčiny.

### Rozliš podmínku od preference
Řekni, co se změnit nesmí a kde je prostor ustoupit. Pokud nepovinný refaktor brání opravě, zkus postup bez něj. Jestli první agent změnil pět modulů, ověř, že se chyba projeví i na čisté větvi. Nepřenášej starý diff jen proto, že už existuje.

### Vyber další krok
Chtěj jeden ze tří výsledků: zkusit jednu rozhodující kontrolu, vzít menší cestu, nebo zastavit a říct, co chybí. Původnímu agentovi pošli volbu a důkaz, ne celý druhý rozhovor. Další kolo nezačínej jen proto, že máš další model.

> Druhý agent má změnit, co o problému víš. Ne zopakovat, co už jsi zkusil.

## Nejdřív prověř prostředí

Stejný model ve dvou aplikacích nemusí zvládnout stejnou práci. Nejdřív se podívám, co se mezi rozhraním a agentem skutečně spustilo.

### Zapiš skutečné nastavení
Zaznamenej klienta, běhové prostředí agenta a jeho verzi. Běží na tvém počítači, nebo na jiném stroji? Zapiš typ účtu a nastavení uvažování, ne přihlašovací údaje. Klient může spustit nástroj poskytovatele, nebo použít vlastní napojení. Ověř, která cesta se použila.

### Zkus konkrétní krok
Pokud jedna varianta nefunguje, ověř na malém příkladu přímo ten krok: načtení pravidla projektu, spuštění testu, delegování úlohy nebo žádost o schválení. Zkontroluj, kde se výsledek projeví. Položka v nabídce není důkaz, že celý postup funguje.

### Měň jednu vrstvu
Zachovej stejnou revizi i zadání. Pokud dvě aplikace používají stejné běhové prostředí, vyměň napřed jen aplikaci. Jiné napojení zkus zvlášť. Chybějící schopnost si poznamenej jako nedostupnou, ne jako špatnou odpověď modelu. Používej jen cestu podporovanou pro daný účet.

> Když nástroj k agentovi vůbec nedorazil, nový prompt ho nezpřístupní.

## Nejdřív náhled hromadné změny

„Archivuj staré projekty“ zní jednoduše, dokud není jasné, co je staré. Než se něco pohne, nechám vypsat konkrétní seznam.

### Pravidlo patří do náhledu
Urči pracovní prostor, datum poslední aktivity a výjimky. U každého projektu si nech vypsat trvalé ID, název, poslední aktivitu a důvod. Připnuté, rozpracované nebo nedostupné projekty vynech, pokud je zadání výslovně nezahrnuje.

### Měň jen schválené položky
Vynech řádky s nejasnou identitou nebo neověřeným datem. Schval konkrétní seznam, ne pokyn „archivuj zbytek“. Před změnou znovu ověř ID a stav. Pokud přibylo aktivní vlákno, projekt přeskoč a napiš proč. Použij běžnou funkci archivace, ne přímý zásah do databáze.

### Ověř i to, co se nezměnilo
Začni jedním vratným případem. Zkontroluj, že vybraný projekt je archivovaný a výjimky zůstaly beze změny. U větší dávky odděl provedené, přeskočené a neúspěšné položky. Přidej postup vrácení. Když opravuješ chybu v dávce, neopakuj už hotové kroky.

> Náhled má smysl jen tehdy, když odpovídá tomu, co agent opravdu změní.

## Dej agentovi čistou plochu

Agent může otevřít nesprávné okno dřív, než to stihnu zastavit. Samotné upozornění v promptu mi proto nestačí.

### Připrav prostředí pro ukázku
Pro nahrávku nebo sdílení obrazovky použij zvláštní profil prohlížeče nebo testovací plochu s fiktivním účtem a soubory. Zavři nesouvisející karty a vypni oznámení. Vzdálený počítač sám o sobě nic neschová. Také na něm musí být čisté prostředí.

### Před akcí urči cíl
Zadej konkrétní stránku, okno nebo projekt a popiš, co tam má být vidět. Pokud nesedí název nebo účet, má agent zastavit. Nepoužívej zkratky, které mohou otevřít jinou aplikaci. U důležité akce zkontroluj vybranou položku i účinek před kliknutím.

### Projdi výsledek i nahrávku
Před zveřejněním zkus postup bez publika. V nahrávce zkontroluj postranní panely, názvy účtů, cesty v terminálu a oznámení. Pokud se otevře něco nečekaného, zastav ukázku a vrať se do testovacího prostředí. Náhled videa na kontrolu nestačí.

> I čtení může ukázat soukromé údaje. Omez nejen to, co agent mění, ale i to, co vidí.
