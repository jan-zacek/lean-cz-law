# Lean CZ Law

**České zákony přepsané do Lean 4 a prověřené od úředního textu přes formulář až po dopad na rozpočty.**

Zákon, vzor přiznání a elektronický formulář mají říkat totéž. Tento repozitář to kontroluje: výpočet ze zákona je zapsaný jako program, jeho vlastnosti dokazuje jádro Leanu a výsledky se porovnávají s úředními předlohami. Kde se rozcházejí, je to popsané jako nález s odkazem na zdroj.

> Pracovní materiál, stav k 29. 12. 2026. Neprošel právní kontrolou, není to úřední výklad ani daňové poradenství.

## Zpracované zákony

| Zákon | Znění | Stav | Hlavní nález |
|---|---|---|---|
| [Daň z nemovitých věcí](zakony/338-1992-dan-z-nemovitych-veci/) | od 1. 1. 2027 | P0 až P5 hotové, P6 návrh | Vzor přiznání pro rok 2027 stále započítává arkýře do zastavěné plochy, stavební zákon už ne |

Všechny nálezy, počty kontrol a omezení jsou v README každého zákona.

## Jak se zákon prověřuje

| Úroveň | Otázka |
|---|---|
| P0 Archiv | Z jakých textů vycházíme? |
| P1 Odkazy | Vede každý odkaz na existující ustanovení? |
| P2 Význam a kombinace | Počítá model totéž co zákon a úřední formulář? |
| P3 Proces | Vede každý průchod řízením k výsledku? |
| P4 Důkazy | Co platí pro všechny vstupy? |
| P5 Zpráva | Co z toho plyne? |
| P6 Dopady | Koho se to týká a o kolik? |

## Spuštění

Důkazy ověří [elan](https://github.com/leanprover/elan), verzi Leanu si vezme ze souboru `lean-toolchain`:

```bash
lake build --wfail
```

Porovnávací kontroly má každý zákon ve vlastním skriptu `overit.py` (Python 3.12 bez dalších knihoven):

```bash
python -X utf8 zakony/<zákon>/overit.py "$(elan which lean)" /tmp/overeni
```

## Co důkaz znamená a co ne

Jádro Leanu zaručuje, že věta plyne z definic modelu. Nezaručuje, že model správně vykládá zákon. Mezera mezi textem zákona a kódem je hlavní riziko celé metody, proto jsou vedle důkazů úrovně P1 až P3.

- Modely, důkazy i porovnávací výpočty vznikají s pomocí jazykových modelů. Společnou chybu ve výkladu samy neodhalí.
- Počty případů popisují testovací mřížku, ne četnost ve skutečnosti.
- Neurčité pojmy a právní kvalifikace vstupů model nerozhoduje, zadává je člověk.

Podrobněji: [Proč Lean 4 v legislativě](docs/proc-lean-v-legislative.md).

## Další projekty

Projekt navazuje na myšlenku [lexifina/lean-us-law](https://github.com/lexifina/lean-us-law), kód z něj nepřebírá. České právo v Leanu zpracovávají i další: [darwin/lean-cz-taxes](https://github.com/darwin/lean-cz-taxes) (daně a pojistné), [thewulf7/lean-cz-law](https://github.com/thewulf7/lean-cz-law) (stejnojmenný, na tomto nezávislý projekt), [pavelkudrna83/lean-czech-law](https://github.com/pavelkudrna83/lean-czech-law) a [cepice/lawcheck-cz](https://github.com/cepice/lawcheck-cz) (odkazy a konzistence předpisů). Srovnání: [Přehled projektů](docs/prehled-projektu.md).

## Chyba nebo jiný výklad?

Založte prosím issue. Nejvíc pomůže ustanovení, konkrétní vstup, očekávaná částka a zdroj.

## Licence

Kód a dokumentace mají licenci [MIT](LICENSE). Texty předpisů ve složkách `P0/zdroje` pocházejí z [e-Sbírky](https://e-sbirka.gov.cz/) a pražské vyhlášky ze [Sbírky právních předpisů územních samosprávných celků](https://sbirkapp.gov.cz/). Právní předpisy jsou úředními díly a autorskoprávní ochraně nepodléhají (§ 3 písm. a) zákona č. 121/2000 Sb.), licence MIT se na ně proto nevztahuje.

## In English

Czech statutes in Lean 4, checked from the official text through the official form to the fiscal impact. Each act has its own folder under `zakony/` with an executable model, kernel-checked theorems, comparison with separately written calculations and a list of findings. The first one covers the Real Estate Tax Act: the official 2027 form still carries the old definition of built-up area. Not legally reviewed, not legal or tax advice.
