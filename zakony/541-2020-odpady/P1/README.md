<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P1 Odkazy: vede každý odkaz na existující ustanovení?

**Ne vždy. K odkazům, číslování a zdrojům patří N1, N2, N8, N10, N11, N12. K vědomí: O2.** Popis je v [README zákona](../README.md).

| Znění od | Částí textu | Paragrafů | Poznámek pod čarou | Vnitřních odkazů podle e-Sbírky | Vnitřních odkazů podle vlastního čtení | Označených řádků |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1. 7. 2025 | 2 129 | 157 | 26 | 970 | 909 | 12 |
| 1. 1. 2027 | 2 121 | 157 | 25 | 881 | 901 | 12 |

Odkazy se čtou dvakrát a nezávisle: jednou podle značek a cílů, které uvádí e-Sbírka, podruhé z prostého textu, kde se najde i odkaz bez značky. Vedle toho se kontroluje stavba: dvojí označení, souvislé řady odstavců, písmen a bodů, poznámky pod čarou a přílohy.

Každý označený řádek musí mít závěr v [`posouzeni.csv`](posouzeni.csv), jinak [`odkazy.py`](odkazy.py) skončí chybou. Tabulka závěrů má 9 řádků: nález 6×, pozorování 1×, v pořádku 2×. Jeden nedostatek může mít řádků víc, proto jich bývá víc než nálezů.

## Meze

- Kontrola pozná odkaz bez cíle. Odkaz, který má cíl, ale věcně špatný, nepozná.
- Odkazy na jiné předpisy se neověřovaly, ve znění od 1. 1. 2027 jich je 320.
- Počty odkazů se liší od počtů v životních situacích. Situace počítají jiným programem a v některém případě i jiné znění a odkazy do jiných předpisů.
- Vlastní čtení rozumí paragrafům, odstavcům, písmenům, bodům, výčtům a rozsahům. Slovní odkazy („předchozí věta“) nečte.
- Promítnutí novely ověřuje [`novela.py`](novela.py): 12 bodů, chyb 0. Novela míří na 13 paragrafů a jinde se obě znění neliší. Zákon č. 218/2025 Sb. takto ověřený není, z něj se četl celý článek CXXV a uložené jsou citáty.
- Nálezy N8 a N11 kontrola odkazů sama najít nemohla, vznikly čtením.

---

[Zpět na hodnocení zákona](../README.md)
