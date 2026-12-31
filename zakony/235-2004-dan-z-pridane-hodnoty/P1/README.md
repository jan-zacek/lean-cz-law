<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P1 Odkazy: vede každý odkaz na existující ustanovení?

**Ne vždy. K odkazům, číslování a zdrojům patří N1, N7. K vědomí: O1, O2.** Popis je v [README zákona](../README.md).

| Znění od | Částí textu | Paragrafů | Poznámek pod čarou | Vnitřních odkazů podle e-Sbírky | Vnitřních odkazů podle vlastního čtení | Označených řádků |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1. 1. 2026 | 3 972 | 353 | 36 | 1 205 | 1 362 | 15 |
| 1. 1. 2027 | 3 956 | 352 | 35 | 1 183 | 1 350 | 15 |

Odkazy se čtou dvakrát a nezávisle: jednou podle značek a cílů, které uvádí e-Sbírka, podruhé z prostého textu, kde se najde i odkaz bez značky. Vedle toho se kontroluje stavba: dvojí označení, souvislé řady odstavců, písmen a bodů, poznámky pod čarou a přílohy.

Každý označený řádek musí mít závěr v [`posouzeni.csv`](posouzeni.csv), jinak [`odkazy.py`](odkazy.py) skončí chybou. Tabulka závěrů má 15 řádků: nález 1×, pozorování 13×, v pořádku 1×. Jeden nedostatek může mít řádků víc, proto jich bývá víc než nálezů.

## Meze

- Kontrola pozná odkaz bez cíle. Odkaz, který má cíl, ale věcně špatný, nepozná.
- Odkazy na jiné předpisy se neověřovaly, ve znění od 1. 1. 2027 jich je 99.
- Počty odkazů se liší od počtů v životních situacích. Situace počítají jiným programem a v některém případě i jiné znění a odkazy do jiných předpisů.
- Vlastní čtení rozumí paragrafům, odstavcům, písmenům, bodům, výčtům a rozsahům. Slovní odkazy („předchozí věta“) nečte.
- Odkazy na zákon v obou úředních vzorech čte [`formulare.py`](formulare.py): 185 různých ustanovení, 2 bez cíle, posouzení je v [`posouzeni_formularu.csv`](posouzeni_formularu.csv). U 2 odkazů na znění z dřívějších let se cíl neověřoval, znění v archivu není.
- Promítnutí novel ověřuje [`novela.py`](novela.py): 17 bodů, chyb 0. Novely míří na 10 ustanovení a jinde se obě znění neliší. Přesné místo vloženého slova skript nehlídá.
- Věcnou správnost cíle posoudil u odkazů do jiných paragrafů jazykový model podle výpisu odkazu a začátku cílového textu, ne právník. Odkazy uvnitř téhož paragrafu takto prošlé nejsou.

---

[Zpět na hodnocení zákona](../README.md)
