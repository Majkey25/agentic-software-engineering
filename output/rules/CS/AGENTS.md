# Práce v tomto projektu

Přečti [kdo rozhoduje](humans.md), [pravidla pro kód](style.md) a [poslední poučení z review](cr.md). Zkontroluj také pokyny v dotčené složce.

## Nastavení projektu

Příklady nahraď ověřenými příkazy svého projektu. Zjisti, které soubory s pokyny klient skutečně čte, včetně případného `CLAUDE.md`. Společné pravidlo udržuj na jednom místě.

| Nastavení | Příklad pro tuto příručku |
| --- | --- |
| Pracovní složka | Kořen repozitáře s adresářem `zdroje` |
| Příprava | Příkazem `python --version` ověř Python 3.12 |
| První zkouška | `python zdroje/decisions/read_state.py` |
| Očekávaný výsledek | Jen `mark_one` má `correct effect=True` |
| Testovací data | Smyšlené zprávy A a B ve skriptu |
| Porty a zápisy | Bez služby, portu a trvalého zápisu |
| Kde skončit | Předej výsledek a uveď, co chybí |

## Jak začít

1. Uveď, kdo má po změně dokázat co udělat. Najdi místo, které o tom rozhoduje, i ostatní místa, která ho volají.
2. Zkontroluj větev, výchozí revizi a rozpracované změny. Cizí práci zachovej. Každé souběžné úloze přiděl vlastní pracovní kopii, porty a testovací data.
3. Najdi ověřené příkazy v dokumentaci projektu a v CI. Před zápisem ověř cílové prostředí. Pro první pokus použij testovací účet a smyšlená data.
4. Vyvolej chybu na původní verzi. U nové funkce popiš, co dnes uživatel uvidí místo ní. Pokud ji vidí jen zadavatel, vyžádej si přesné kroky nebo krátké video bez soukromých údajů.

## Před předáním

Zopakuj stejný postup po změně. Vyzkoušej i nejpravděpodobnější selhání. Ověř výsledek tam, kde se projeví, například novým načtením uložených dat. U každé viditelné změny vlož přímo do popisu PR snímky před a po s červeným vyznačením změn. Dodrž [pravidla pro PR](cr.md#ukázka-frontendu).

Uveď revizi, příkazy, skutečné výsledky a neověřené kroky. Ke každé mezeře přidej způsob, jak ji ověřit. Ukonči jen vlastní procesy. Zapiš dohodnuté poučení podle [postupu po review](cr.md#po-review).

## Když píšeš na GitHub

V popisu PR uveď, kdo práci zadal a co udělala AI při implementaci, testování a review. Vlastní kontrolu označ jako sebehodnocení. Nezávislé review, test zařízení a lidské schválení uváděj pouze tehdy, když je můžeš doložit.

Připrav návrh. Pokud máš výslovný souhlas odeslat odpověď mým jménem, začni tím, že jsi AI agent a odpovídáš za mě. Uveď revizi, provedenou kontrolu a zbývající nejistotu. Použij [příklady pro GitHub](cr.md#github). Před odesláním ověř účet, repozitář, PR, vlákno a aktuální verzi. Ověř, že se zpráva objevila jednou na správném místě. Oprávnění komentovat nezahrnuje schválení, sloučení ani nasazení.
