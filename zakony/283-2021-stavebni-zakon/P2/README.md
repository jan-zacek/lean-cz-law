<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P2 Význam: co se v zákoně dá počítat a co je porovnané

**Porovnaných je 5 ustanovení z 346. Zákon vlastní model nemá.** Tento přehled je soupis, ne kontrola správnosti.

| | Ustanovení |
| --- | ---: |
| porovnáno v [situaci výstavba sítí](../../../situace/vystavba-vhcn/P2/) | 5 |
| neporovnáno, obsahuje lhůtu nebo číselnou mez | 91 |
| neporovnáno, posuzuje člověk | 250 |

[`pokryti.csv`](pokryti.csv) má řádek pro každý paragraf a přílohu znění od 1. 1. 2027: kolik obsahuje lhůt, číselných mezí, zmocnění a přestupků a v jakém je stavu. Skládá ho [`pokryti.py`](pokryti.py) hledáním v textu.

V zákoně je 116 číselných mezí (plochy, výšky, výkony), nejvíc v přílohách č. 1 až 3, které určují, co je drobná, jednoduchá a vyhrazená stavba. To je nejvhodnější část pro první vlastní model: vstupem jsou rozměry stavby, výstupem její druh a z něj plynoucí řízení.

## Meze

- Hledání podle slov přehlédne mez zapsanou slovy a započítá číslo, které mezí není.
- „Posuzuje člověk“ znamená jen to, že skript v ustanovení nenašel lhůtu ani číslo.


---

[Zpět na hodnocení zákona](../README.md)
