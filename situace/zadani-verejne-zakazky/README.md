# Životní situace: zadání veřejné zakázky

Právní stav od 1. 1. 2027, zpracováno k 30. 12. 2026.

> Pracovní materiál. Neprošel právní kontrolou, není to úřední výklad.

Zadavatel odhadne hodnotu zakázky a podle ní zjistí, jak přísně musí postupovat. Po podpisu smlouvy pak řeší, o kolik ji smí změnit bez nové soutěže. Hranice určuje zákon spolu s nařízením vlády. Tady jsou spojené do jednoho výpočtu.

**Hlavní nález: strop 30 % na vícepráce omezuje cenu, ne rozsah výměny.** Podrobně u [zákona](../../zakony/134-2016-zadavani-verejnych-zakazek/), nález V3.

## Předpisy v této situaci

| Předpis | Role | Hodnocení |
| --- | --- | --- |
| [Zákon č. 134/2016 Sb.](../../zakony/134-2016-zadavani-verejnych-zakazek/), zadávání veřejných zakázek | režim zakázky, změny závazku | 1 nedostatek, 5 vlastností |
| [Nařízení vlády č. 172/2016 Sb.](../../zakony/172-2016-financni-limity-verejnych-zakazek/) | finanční limity a částky | 2 pozorování |
| [Zákon č. 166/2023 Sb.](../../zakony/166-2023-novela-zadavani-verejnych-zakazek/) | novela, která zrušila strop 50 % v § 222 | podklad |
| [Vyhláška č. 345/2023 Sb.](../../zakony/345-2023-uverejnovani-formularu-zakazek/) | uveřejňování formulářů, profil zadavatele | podklad, odkazy ověřené |
| [Vyhláška č. 169/2016 Sb.](../../zakony/169-2016-dokumentace-stavebnich-praci/) | dokumentace stavebních prací | podklad, odkazy ověřené |
| [Vyhláška č. 170/2016 Sb.](../../zakony/170-2016-naklady-rizeni-o-prezkoumani/) | náklady řízení o přezkoumání | podklad |
| [Vyhláška č. 260/2016 Sb.](../../zakony/260-2016-elektronicke-nastroje-zakazek/) | elektronické nástroje | podklad |

## Jak se určí režim

1. Zadavatel stanoví předpokládanou hodnotu bez daně z přidané hodnoty (§ 16). To je vstup.
2. Hodnota do 3 000 000 Kč u dodávek a služeb a do 9 000 000 Kč u stavebních prací je zakázka malého rozsahu (§ 27).
3. Hodnota od limitu z nařízení je nadlimitní zakázka (§ 25). Sociální a jiné zvláštní služby se zadávají ve zjednodušeném režimu bez ohledu na hodnotu (§ 129), jeho postup tu popsaný není. Limit je 3 491 000 Kč pro dodávky a služby státu, 5 386 000 Kč pro obce, kraje a další zadavatele a 134 764 000 Kč pro stavební práce. Zvláštní limity mají sektorové zakázky, obrana a sociální služby.
4. Co je mezi tím, je podlimitní zakázka (§ 26). Zjednodušené podlimitní řízení nelze použít pro stavební práce nad 50 000 000 Kč (§ 52).
5. Část zakázky lze zadat podle její vlastní hodnoty, pokud takové části nepřesáhnou pětinu celku a každá je pod částkou z nařízení (§ 18 odst. 3).

## Jak se posoudí změna smlouvy

1. Malá změna (§ 222 odst. 4): součet změn je pod finančním limitem a pod 10 % původní hodnoty, u stavebních prací pod 15 %.
2. Dodatečné plnění a nepředvídané změny (§ 222 odst. 5 a 6): cenový nárůst po odečtení neprovedeného plnění nepřesáhne 30 % původní hodnoty (§ 222 odst. 9).
3. Zda změna nemění povahu zakázky, zda je nezbytná nebo nepředvídatelná, posuzuje člověk. Model to nepočítá.

## Výsledky

- **P1 Odkazy:** 1 029 odkazů v zákoně a pěti prováděcích předpisech, z toho 1 odkaz bez cíle (§ 273 odst. 6 zákona). Výpis je v [P1/bez_cile.csv](P1/bez_cile.csv), počty v [P1/souhrn.csv](P1/souhrn.csv). Stejné místo ukazují i značky e-Sbírky, které jsou druhou, nezávislou kontrolou ([P1/znacky_esbirky.csv](P1/znacky_esbirky.csv)).
- **P2 Význam:** Model v Leanu a nezávislý výpočet z textu předpisů se shodly ve všech 20 224 případů. Výpočet čte limity, částky a procenta přímo z archivovaného znění.
- **P4 Důkazy:** 19 vět, žádná nepoužívá jiné než standardní axiomy. Nejdůležitější:
  - každá zakázka spadá právě do jedné ze tří skupin podle § 25 až 27,
  - vyšší hodnota nikdy nevede k volnějšímu režimu,
  - vyčleněná část na dodávky nebo služby je vždy zakázkou malého rozsahu,
  - při odečtu neprovedeného plnění lze přidat až 130 % původní hodnoty a strop 30 % dodržet,
  - další změna už nevyhovující součet malých změn nezachrání.

Model je v [P4/VerejneZakazky](P4/VerejneZakazky/), kontrolní výpočet v [P2/kontrola.py](P2/kontrola.py).

## Jak to spustit

```bash
python -X utf8 situace/zadani-verejne-zakazky/overit.py "$(elan which lean)" <prázdná složka>
```

## Meze

- Zpracované jsou dvě části zákona, které se dají spočítat. Lhůty, kvalifikace, hodnocení nabídek, námitky, řízení před Úřadem pro ochranu hospodářské soutěže a přestupky zpracované nejsou, stejně jako koncese, postup ve zjednodušeném režimu a výjimky.
- P3 Proces chybí.
- Kontrolní výpočet psal stejný autor jako model. Je nezávislý v tom, že čísla čte z textu a pravidla jsou zapsaná znovu, ne v tom, kdo je četl.
- Příklady jsou modelové. S daty o skutečných zakázkách nebylo nic porovnáno.
