# Zákon č. 338/1992 Sb., o dani z nemovitých věcí

Znění od 1. 1. 2027, Lean 4.19.0, stav k 29. 12. 2026. Shrnutí je v [P5/zprava.html](P5/zprava.html).

| Složka | Co v ní je |
|---|---|
| [`jadro/`](jadro/) | výpočetní model a 76 vět, otisk hlídá `overit.py` |
| [`P0/`](P0/) | `manifest.csv` s adresami a otisky 31 zdrojů, právní předpisy ve `zdroje/` |
| [`P1/`](P1/) | odkazy zákona, modelu a vzoru přiznání, změny 2026/2027, rozpory mezi zdroji |
| [`P2/`](P2/) | výpočty podle zákona, vzoru přiznání a EPO, porovnání s jádrem, matice pokrytí |
| [`P3/`](P3/) | stavy, přechody a průchody řízením |
| [`P4/`](P4/) | 29 vět nad jádrem, z toho 13 protipříkladů |
| [`P5/`](P5/) | zpráva |
| [`P6/`](P6/) | návrh simulátoru, kontrola na výnosech obcí, ukázka na modelových poplatnících |

V `P0/zdroje` nejsou studie PAQ Research, kopie zákona ze zakonyprolidi.cz, metodický pokyn GFŘ, popis struktury EPO a stránka Ministerstva financí. Odkazy na ně jsou v manifestu.

Úplný běh včetně P1 a kalibrace P6 potřebuje tyto soubory ve složce `P0/zdroje`, knihovnu PyMuPDF a data z `P6/kalibrace.json`:

```bash
python -X utf8 overit.py <cesta k lean> <prázdná složka> <složka s daty P6>
```
