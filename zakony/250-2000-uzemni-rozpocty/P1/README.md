<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P1 Odkazy: vede každý odkaz na existující ustanovení?

**Ano, nález tu není. K vědomí: O1.** Popis je v [README zákona](../README.md).

| Znění od | Částí textu | Paragrafů | Poznámek pod čarou | Vnitřních odkazů podle e-Sbírky | Vnitřních odkazů podle vlastního čtení | Označených řádků |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 29. 8. 2026 | 621 | 53 | 32 | 165 | 142 | 2 |
| 1. 1. 2027 | 620 | 53 | 31 | 162 | 142 | 2 |

Odkazy se čtou dvakrát a nezávisle: jednou podle značek a cílů, které uvádí e-Sbírka, podruhé z prostého textu, kde se najde i odkaz bez značky. Vedle toho se kontroluje stavba: dvojí označení, souvislé řady odstavců, písmen a bodů, poznámky pod čarou a přílohy.

Každý označený řádek musí mít závěr v [`posouzeni.csv`](posouzeni.csv), jinak [`odkazy.py`](odkazy.py) skončí chybou. Tabulka závěrů má 2 řádky: pozorování 2×. Jeden nedostatek může mít řádků víc, proto jich bývá víc než nálezů.

## Meze

- Kontrola pozná odkaz bez cíle. Odkaz, který má cíl, ale věcně špatný, nepozná.
- Odkazy na jiné předpisy se neověřovaly, ve znění od 1. 1. 2027 jich je 120.
- Počty odkazů se liší od počtů v životních situacích. Situace počítají jiným programem a v některém případě i jiné znění a odkazy do jiných předpisů.
- Vlastní čtení rozumí paragrafům, odstavcům, písmenům, bodům, výčtům a rozsahům. Slovní odkazy („předchozí věta“) nečte.
- Promítnutí novel do úplného znění a odkazy na místa, která novela přečíslovala, se u tohoto zákona strojově nekontrolují.

---

[Zpět na hodnocení zákona](../README.md)
