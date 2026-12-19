# Pravidla pro změny kódu

- Před přidáním funkce vyhledej obdobné řešení. Porovnej pořadí, duplicity, prázdné vstupy, oprávnění a chování při chybě. Shodné chování sdílej. Důležitý rozdíl zachyť v testu.
- Změnu API sleduj od skutečného požadavku přes server až po web a mobil. Na serveru ověř přístup ke každé operaci. Do odpovědi zařaď jen povolená pole. Po úpravě schématu obnov generovaný kód.
- Používej stávající komponenty a překlady. Rozliš načítání, prázdný výsledek a chybu čtení. Chybu ze serveru ponech u pole i po odchodu z něj. Po úpravě obsah znovu ověř.
- Zápis zkus dvakrát, jednou při ztrátě potvrzení. Souběh otestuj dvěma spojeními. Ověř, že opožděná odpověď ani úklid nepřepíšou novější verzi.
- U přenosu po částech zkus přerušení a chybu uprostřed zprávy. Ukonči jen odběr daného uživatele. Ověř, co vidí uživatel, co dostal nástroj a co se zapsalo do logu.
- Každou opravu pokryj testem, který chybu opravdu zachytí. Ověř ho na původní i opravené verzi. Zkontroluj, že ho běžný příkaz projektu skutečně spouští.
