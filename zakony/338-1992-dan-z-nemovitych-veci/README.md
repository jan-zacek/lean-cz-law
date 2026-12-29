# Zákon č. 338/1992 Sb., o dani z nemovitých věcí

Znění od 1. 1. 2027, stav k 29. 12. 2026. Kontroly běží na Leanu 4.36.0. Jádro vzniklo ve verzi 4.19.0 a od té doby se nezměnilo, výsledky jsou v obou verzích stejné. Údaj o větách bez axiomů v `jadro/` platí pro 4.19, v novější verzi jich více využívá standardní axiomy.

> Pracovní materiál. Neprošel právní kontrolou, není to úřední výklad ani daňové poradenství.

## Co se našlo

| | Nález | Dopad |
|---|---|---|
| N1 | Vzor přiznání pro rok 2027 (vyhláška č. 206/2026 Sb.) uvádí, že se plochy arkýřů započítávají do zastavěné plochy. Stavební zákon je od 1. 1. 2027 nezapočítává. | Pro rok 2027 prakticky žádný. Od období 2028 by vlastník novostavby s arkýřem podle vzoru přiznal víc, než má. |
| N2 | § 11d odst. 1 písm. a) nařizuje zaokrouhlit základ daně „na celé koruny“, základem jsou ale metry čtvereční. | Chyba textu, výpočet je z kontextu jasný. |
| N3 | Zvýšení daně za podnikání (§ 11a) zaokrouhluje vzor přiznání zvlášť, zákon až v součtu. | Před koeficienty nejvýš 1 Kč, vždy v neprospěch poplatníka. Obecně dokázáno. |

Dalších osm nálezů se týká samotného modelu. Všechny jsou v [závěrečné zprávě](zprava.html) (soubor stáhněte a otevřete v prohlížeči).

## Výsledky podle úrovní

| Úroveň | Otázka | Výsledek |
|---|---|---|
| P0 Archiv | Z jakých textů vycházíme? | 31 zdrojů s adresou a otiskem SHA-256 |
| P1 Odkazy | Vede každý odkaz na existující ustanovení? | 75 odkazů zákona a 128 odkazů vzoru přiznání, všechny vnitřní cíle existují |
| P2 Význam a kombinace | Počítá model totéž co zákon, vzor a EPO? | 122 304 případů, žádný rozdíl bez vysvětlení |
| P3 Proces | Vede každý průchod k výsledku? | 44 stavů, 94 průchodů, žádná slepá ulička, jedna chybějící kontrola vstupu |
| P4 Důkazy | Co platí pro všechny vstupy? | 76 + 29 vět, jen standardní axiomy, bez `sorry` a `native_decide` |
| P5 Zpráva | Co z toho plyne? | [zpráva](zprava.html) |
| P6 Dopady | Komu a kolik? | [návrh simulátoru](P6/NAVRH.md) a kontrola na výnosech obcí, **simulátor hotový není** |

Výpočty v P2 a P3 psal podle předpisů jeden jazykový model. U 104 případů se výpočet podle EPO upravil až po neshodě s modelem, shoda tam nic nedokazuje. Neurčité pojmy a právní kvalifikaci vstupů (druh stavby, nárok na osvobození) zadává člověk.

## Složky

| Složka | Co v ní je |
|---|---|
| [`jadro/`](jadro/) | výpočetní model a 76 vět, otisk hlídá `overit.py` |
| [`P0/`](P0/) | `manifest.csv` s adresami a otisky 31 zdrojů, právní předpisy ve `zdroje/` |
| [`P1/`](P1/) | odkazy zákona, modelu a vzoru přiznání, změny 2026/2027, rozpory mezi zdroji |
| [`P2/`](P2/) | výpočty podle zákona, vzoru přiznání a EPO, porovnání s jádrem, matice pokrytí |
| [`P3/`](P3/) | stavy, přechody a průchody řízením |
| [`P4/`](P4/) | 29 vět nad jádrem, z toho 13 protipříkladů |
| [`zprava.html`](zprava.html) | závěrečná zpráva (P5) |
| [`P5/`](P5/) | skript, který zprávu skládá z výsledků |
| [`P6/`](P6/) | návrh simulátoru, kontrola na výnosech obcí, ukázka na modelových poplatnících |

V `P0/zdroje` nejsou studie PAQ Research, kopie zákona ze zakonyprolidi.cz, metodický pokyn GFŘ, popis struktury EPO a stránka Ministerstva financí. Odkazy na ně jsou v manifestu.

## Spuštění

```bash
python -X utf8 overit.py "$(elan which lean)" /tmp/overeni
```

Citáty, na kterých stojí nálezy N1 až N3, ověří `P1/nalezy.py` (potřebuje knihovnu PyMuPDF).

Skript `overit.py` přeskočí úplnou kontrolu odkazů P1 a kalibraci P6. Potřebují podklady třetích stran nebo objemná data, která v repozitáři nejsou. Uložené výsledky obou kontrol pocházejí z úplného běhu 29. 12. 2026, adresy a otisky podkladů jsou v [`P0/manifest.csv`](P0/manifest.csv) a `P6/kalibrace.json`.

Úplný běh včetně P1 a kalibrace P6 potřebuje tyto soubory ve složce `P0/zdroje`, knihovnu PyMuPDF a data z `P6/kalibrace.json`:

```bash
python -X utf8 overit.py <cesta k lean> <prázdná složka> <složka s daty P6>
```
