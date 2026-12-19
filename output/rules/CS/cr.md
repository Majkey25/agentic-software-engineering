# Kontrola změny

Porovnej aktuální revizi PR s cílovou větví. Projdi zadání, celý diff a dosavadní diskusi. Při nezávislé kontrole dej každému stejnou verzi a postup bez předchozích verdiktů. Vlastní posudek označ.

U každé výhrady popiš místo, podmínku, dopad a nejmenší opravu. Odliš chybu od otázky. Před odesláním zkontroluj, zda se problém stále projevuje a zda už na něj někdo neupozornil.

## Ukázka frontendu

Ke každému PR na frontendu přidej následující podklady.

- **Před a po.** Otevři stejnou cestu na obou verzích. Zachovej roli, jazyk, data, motiv a měřítko. U webu zkus 390 i 1 440 px. Každou viditelnou změnu na obou snímcích tence orámuj červeně, bez překrytí obsahu. Použij bezpečná data, soubory zkomprimuj a doplň popisek i alternativní text. Vlož obě verze přímo do popisu PR mimo rozbalovací sekce.
- **Demo.** Přidej postup a očekávaný výsledek. U pohybu přilož také GIF nebo video. Po poslední úpravě otevři PR, ověř čitelnost obou snímků a přehraj záznam. Pokud snímek chybí, uveď proč a co ještě zbývá prověřit.
- **Prostředí.** Uveď verzi aplikace, systém a zařízení. Rozliš prohlížeč, emulátor a fyzický telefon. Chybu závislou na zařízení zkus na dotčeném modelu.
- **Ověření.** Kromě obrazu zkontroluj skutečný účinek. Po uložení například obnov stránku a porovnej obsah s odpovědí serveru. Popiš, co zbývá vyzkoušet.

Vzor pro jednu šířku. Doplň vlastní popis a oba odkazy z příloh.

```markdown
| Před opravou | Po opravě |
| --- | --- |
| ![Klávesnice zakrývá tlačítko](BEFORE_URL) | ![Zkusit znovu je nad klávesnicí](AFTER_URL) |

390 px, formulář bez připojení. Uložení lze zopakovat bez zavření klávesnice.
```

## Po review

Po opravě zopakuj původní test na poslední revizi. Ponech uzavření připomínky jejímu autorovi. Zkontroluj dopad na podobná místa.

Aktualizuj stávající záznam. Uveď revizi, příčinu, změnu, test a hranice platnosti. Dohodnuté pravidlo zapracuj do [style.md](style.md). Pokud ho lze vynutit testem, přidej ho. Vyřaď neplatné pokyny.

**Příklad z kontroly souborů.** Dva řádky vypadají na obrazovce stejně, ale export ztratil jeden bajt. Zkontroluj stažená data ještě před dekódováním. Ověř také, že po ruční úpravě už nelze stáhnout výsledek předchozího převodu.

## GitHub

Použij pouze věty, které můžeš doložit. Nahraď údaje v hranatých závorkách. Poznámku nevnořuj do odrážek a zkontroluj formát v náhledu.

**Popis PR**

> [!NOTE]
> Změnu zadal [zadavatel]. [Model nebo agent] upravil [rozsah] a provedl [kontroly]. [Hodnotitel] nezávisle zkontroloval [revizi]. Zbývá [ověření].

**Komentář odeslaný pověřeným agentem**

> [!NOTE]
> Jsem AI agent a odpovídám jménem autora PR v rámci práce více agentů. Na revizi [verze] jsem provedl [postup]. [Skutečný výsledek]. [Zbývající nejistota].

**Odpověď po vlastní kontrole odesílá člověk**

> [!NOTE]
> Návrh připravil AI agent. Odpověď jsem zkontroloval a osobně ověřil [konkrétní výsledek].

Při práci jednoho agenta vynech zmínku o více agentech. Pokud review neproběhlo, vynech větu o hodnotiteli. Vynech soukromé instrukce, interní skóre, neveřejné odkazy a přístupové údaje.
