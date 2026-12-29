# Lean CZ Law

**České zákony přepsané do Lean 4 a prověřené od úředního textu přes formulář až po dopad na rozpočty.**

Zákon, vzor přiznání a elektronický formulář mají říkat totéž. Tento repozitář to kontroluje: výpočet ze zákona je zapsaný jako program, jeho vlastnosti dokazuje jádro Leanu a výsledky se porovnávají s úředními předlohami. Kde se rozcházejí, je to popsané jako nález s odkazem na zdroj.

Prvním zpracovaným předpisem je **zákon č. 338/1992 Sb., o dani z nemovitých věcí**, ve znění od 1. 1. 2027.

> Pracovní materiál, stav k 29. 12. 2026. Neprošel právní kontrolou, není to úřední výklad ani daňové poradenství.

## Co se našlo

| | Nález | Dopad |
|---|---|---|
| N1 | Vzor přiznání pro rok 2027 (vyhláška č. 206/2026 Sb.) uvádí, že se plochy arkýřů započítávají do zastavěné plochy. Stavební zákon je od 1. 1. 2027 nezapočítává. | Pro rok 2027 prakticky žádný. Od období 2028 by vlastník novostavby s arkýřem podle vzoru přiznal víc, než má. |
| N2 | § 11d odst. 1 písm. a) nařizuje zaokrouhlit základ daně „na celé koruny“, základem jsou ale metry čtvereční. | Chyba textu, výpočet je z kontextu jasný. |
| N3 | Zvýšení daně za podnikání (§ 11a) zaokrouhluje vzor přiznání zvlášť, zákon až v součtu. | Před koeficienty nejvýš 1 Kč, vždy v neprospěch poplatníka. Obecně dokázáno. |

Dalších osm nálezů se týká samotného modelu. Všechny jsou v [závěrečné zprávě](zakony/338-1992-dan-z-nemovitych-veci/P5/zprava.html) (soubor stáhněte a otevřete v prohlížeči).

## Jak se zákon prověřuje

| Úroveň | Otázka | Výsledek u daně z nemovitých věcí |
|---|---|---|
| P0 Archiv | Z jakých textů vycházíme? | 31 zdrojů s adresou a otiskem SHA-256 |
| P1 Odkazy | Vede každý odkaz na existující ustanovení? | 75 odkazů zákona a 128 odkazů vzoru přiznání, všechny vnitřní cíle existují |
| P2 Význam a kombinace | Počítá model totéž co zákon, vzor a EPO? | 122 304 případů, žádný rozdíl bez vysvětlení |
| P3 Proces | Vede každý průchod k výsledku? | 44 stavů, 94 průchodů, žádná slepá ulička, jedna chybějící kontrola vstupu |
| P4 Důkazy | Co platí pro všechny vstupy? | 76 + 29 vět, jen standardní axiomy, bez `sorry` a `native_decide` |
| P5 Zpráva | Co z toho plyne? | [zpráva](zakony/338-1992-dan-z-nemovitych-veci/P5/zprava.html) |
| P6 Dopady | Komu a kolik? | [návrh simulátoru](zakony/338-1992-dan-z-nemovitych-veci/P6/NAVRH.md) a kontrola na výnosech obcí, **simulátor hotový není** |

## Spuštění

Důkazy ověří [elan](https://github.com/leanprover/elan), verzi Leanu si vezme ze souboru `lean-toolchain`:

```bash
lake build --wfail
```

Porovnávací kontroly (jedna až dvě minuty, Python 3.12 bez dalších knihoven):

```bash
python -X utf8 zakony/338-1992-dan-z-nemovitych-veci/overit.py "$(elan which lean)" /tmp/overeni
```

Citáty, na kterých stojí nálezy N1 až N3, ověří `P1/nalezy.py` (potřebuje knihovnu PyMuPDF).

Skript `overit.py` přeskočí úplnou kontrolu odkazů P1 a kalibraci P6. Potřebují podklady třetích stran nebo objemná data, která v repozitáři nejsou. Uložené výsledky obou kontrol pocházejí z úplného běhu 29. 12. 2026, adresy a otisky podkladů jsou v [`P0/manifest.csv`](zakony/338-1992-dan-z-nemovitych-veci/P0/manifest.csv) a `P6/kalibrace.json`.

## Co důkaz znamená a co ne

Jádro Leanu zaručuje, že věta plyne z definic modelu. Nezaručuje, že model správně vykládá zákon. Mezera mezi textem zákona a kódem je hlavní riziko celé metody, proto jsou vedle důkazů úrovně P1 až P3.

- Model, důkazy i porovnávací výpočty vznikly s pomocí jazykových modelů. Výpočty v P2 a P3 psal podle předpisů jeden model, společnou chybu ve výkladu neodhalí. U 104 případů se výpočet podle EPO upravil až po neshodě s modelem, shoda tam nic nedokazuje.
- Počty případů popisují testovací mřížku, ne četnost ve skutečnosti.
- Neurčité pojmy a právní kvalifikace vstupů (druh stavby, nárok na osvobození) model nerozhoduje, zadává je člověk.

Podrobněji: [Proč Lean 4 v legislativě](docs/proc-lean-v-legislative.md).

## Další projekty

Projekt navazuje na myšlenku [lexifina/lean-us-law](https://github.com/lexifina/lean-us-law), kód z něj nepřebírá. České právo v Leanu zpracovávají i další: [darwin/lean-cz-taxes](https://github.com/darwin/lean-cz-taxes) (daně a pojistné včetně daně z nemovitých věcí), [thewulf7/lean-cz-law](https://github.com/thewulf7/lean-cz-law) (stejnojmenný, na tomto nezávislý projekt), [pavelkudrna83/lean-czech-law](https://github.com/pavelkudrna83/lean-czech-law) a [cepice/lawcheck-cz](https://github.com/cepice/lawcheck-cz) (odkazy a konzistence předpisů). Srovnání: [Přehled projektů](docs/prehled-projektu.md).

## Chyba nebo jiný výklad?

Založte prosím issue. Nejvíc pomůže ustanovení, konkrétní vstup, očekávaná částka a zdroj.

## Licence

Kód a dokumentace mají licenci [MIT](LICENSE). Texty předpisů v [`P0/zdroje`](zakony/338-1992-dan-z-nemovitych-veci/P0/zdroje/) pocházejí z [e-Sbírky](https://e-sbirka.gov.cz/) a pražské vyhlášky ze [Sbírky právních předpisů územních samosprávných celků](https://sbirkapp.gov.cz/). Právní předpisy jsou úředními díly a autorskoprávní ochraně nepodléhají (§ 3 písm. a) zákona č. 121/2000 Sb.), licence MIT se na ně proto nevztahuje.

## In English

Czech statutes in Lean 4, checked from the official text through the tax form to the fiscal impact. The first act is the Real Estate Tax Act (No. 338/1992 Coll.) as in force from 1 January 2027: an executable model with 105 kernel-checked theorems, compared with separately written calculations following the statute, the official form and the electronic filing specification on 122,304 test cases. Main finding: the official 2027 form still carries the old definition of built-up area. Not legally reviewed, not tax advice.
