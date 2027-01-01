<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P1 Odkazy: vede každý odkaz na existující ustanovení?

**Ne vždy. K odkazům, číslování a zdrojům patří N1, N2, N5, N6, N8, N10, N11.** Popis je v [README zákona](../README.md).

| Znění od | Částí textu | Paragrafů | Poznámek pod čarou | Vnitřních odkazů podle e-Sbírky | Vnitřních odkazů podle vlastního čtení | Označených řádků |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1. 7. 2025 | 1 577 | 145 | 28 | 648 | 701 | 3 |

Odkazy se čtou dvakrát a nezávisle: jednou podle značek a cílů, které uvádí e-Sbírka, podruhé z prostého textu, kde se najde i odkaz bez značky. Vedle toho se kontroluje stavba: dvojí označení, souvislé řady odstavců, písmen a bodů, poznámky pod čarou a přílohy.

Každý označený řádek musí mít závěr v [`posouzeni.csv`](posouzeni.csv), jinak [`odkazy.py`](odkazy.py) skončí chybou. Tabulka závěrů má 3 řádky: v pořádku 3×. Jeden nedostatek může mít řádků víc, proto jich bývá víc než nálezů.

## Meze

- Kontrola pozná odkaz bez cíle. Odkaz, který má cíl, ale věcně špatný, nepozná.
- Odkazy na jiné předpisy se neověřovaly, ve znění od 1. 7. 2025 jich je 144.
- Počty odkazů se liší od počtů v životních situacích. Situace počítají jiným programem a v některém případě i jiné znění a odkazy do jiných předpisů.
- Vlastní čtení rozumí paragrafům, odstavcům, písmenům, bodům, výčtům a rozsahům. Slovní odkazy („předchozí věta“) nečte.
- Promítnutí novel do úplného znění a odkazy na místa, která novela přečíslovala, se u tohoto zákona strojově nekontrolují.
- Nálezy kontrola odkazů sama najít nemohla, vznikly čtením a porovnáním s předpisy EU.
- Tři upozornění na číslování příloh jsou označení sloupců, řádků a kódů činností, ne chyby.

---

[Zpět na hodnocení zákona](../README.md)
