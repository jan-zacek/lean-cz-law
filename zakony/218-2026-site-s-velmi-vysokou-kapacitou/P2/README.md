<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P2 Význam: co se v zákoně dá počítat a co je porovnané

**Porovnané je aspoň zčásti 8 z 21 ustanovení.** K výpočtu a významu patří N2, N3, N4, N5.

## V životních situacích

- [výstavba sítě s velmi vysokou kapacitou](../../../situace/vystavba-vhcn/): evidence, vady žádosti, lhůty, povolení uplynutím lhůty a jeho přezkum

## Pokrytí celého zákona

| Stav | Ustanovení |
| --- | ---: |
| porovnáno aspoň zčásti | 8 |
| neporovnáno, obsahuje lhůtu nebo číselnou mez | 5 |
| neporovnáno, posuzuje člověk | 8 |

[`pokryti.csv`](pokryti.csv) má řádek pro každý paragraf a přílohu znění od 3. 12. 2026. Skládá ho [`pokryti.py`](pokryti.py) hledáním v textu.

## Meze

- „Porovnáno“ se týká jen uvedených odstavců, ne celého paragrafu.
- Hledání podle slov přehlédne mez zapsanou slovy a započítá číslo, které mezí není. „Posuzuje člověk“ znamená jen to, že skript lhůtu ani číslo nenašel.

---

[Zpět na hodnocení zákona](../README.md)
