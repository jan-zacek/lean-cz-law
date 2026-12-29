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

```mermaid
flowchart LR
    subgraph B1["Blok 1: Korpus, sémantika, stavový automat"]
        direction TB
        P0["<b>P0 Archiv</b><br/>právní korpus"] --> P1["<b>P1 Odkazy</b><br/>vazby mezi ustanoveními"]
        P1 --> P2["<b>P2 Význam</b><br/>sémantika, počítání vektorů"]
        P2 --> P3["<b>P3 Proces</b><br/>stavový automat, procesní trasy"]
    end
    subgraph B2["Blok 2: Matematické jádro a výstup"]
        direction TB
        P4["<b>P4 Důkazy</b><br/>tvrzení v Leanu 4"] --> P5["<b>P5 Zpráva</b><br/>finální prezentace"]
    end
    subgraph B3["Blok 3: Empirické a reformní dopady"]
        direction TB
        P6["<b>P6 Dopady</b><br/>návrh simulátoru"] -.-> P7["<b>P7 až P10</b><br/>modelace, simulace,<br/>zapojení agentů"]
    end
    B1 --> B2
    B2 -.-> B3
    classDef hotovo fill:#dcefe3,stroke:#2f6b4a,color:#16301f
    classDef navrh fill:#fdf0d5,stroke:#9a6b12,color:#3b2a08
    classDef zamer fill:#f1f1f1,stroke:#777,color:#333,stroke-dasharray:5 4
    class P0,P1,P2,P3,P4,P5 hotovo
    class P6 navrh
    class P7 zamer
    style B1 fill:none,stroke:#888
    style B2 fill:none,stroke:#888
    style B3 fill:none,stroke:#888
```

Zelené úrovně jsou u prvního zákona hotové, žlutá je návrh. Čárkované úrovně P7 až P10 jsou záměr, práce na nich nezačala.

Vektor je jedna kombinace vstupů, na které se porovnává model se zákonem a formulářem. Procesní trasa je jeden průchod řízením od začátku do konce.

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

## Další iniciativy

Po zveřejnění projektu lean-us-law 5. 12. 2026 začaly podobné projekty vznikat po celém světě. Rejstřík [awesome-formal-law](https://github.com/lexifina/awesome-formal-law) jich k 18. 12. 2026 uvádí 405, z toho 312 formalizuje právo 67 zemí a Evropské unie. Ne všechny používají Lean.

### Česko

| Projekt | Rozsah | Přínos |
|---|---|---|
| [darwin/lean-cz-taxes](https://github.com/darwin/lean-cz-taxes) (Alenka) | Daně a pojistné v Leanu 4 | Porovnává scénáře zapsané v Markdownu a ukazuje, co rozdíl způsobilo |
| [thewulf7/lean-cz-law](https://github.com/thewulf7/lean-cz-law) | 18 základních předpisů z e-Sbírky | 1 980 nálezů v odkazech, číslování, slovech a logice, z toho 1 099 dokázaných jádrem Leanu. Stejnojmenný, na tomto nezávislý projekt |
| Patrick Zandl, [Když zákon přepíšete do jazyka Lean](https://www.marigold.cz/item/prepsani-zakona-do-lean/) | Zákon o dávce státní sociální pomoci (č. 151/2025 Sb.) a data ČSÚ a EU-SILC | Podle autora kalkulačka MPSV vynechává podmínku pracovního bonusu v § 40 odst. 1. Podle textu zákona by pár bez dětí ve vlastním bytě při příjmu vyšším o korunu ztratil až 4 019 Kč. Článek na kód neodkazuje |
| [pavelkudrna83/lean-czech-law](https://github.com/pavelkudrna83/lean-czech-law) | Otevřená data e-Sbírky | Kontrola konzistence předpisů |
| [cepice/lawcheck-cz](https://github.com/cepice/lawcheck-cz) | Předpisy z e-Sbírky | Rozbité odkazy a rozpory, malé jádro v Leanu |

### Zahraničí

| Projekt | Rozsah | Přínos |
|---|---|---|
| USA: [lexifina/lean-us-law](https://github.com/lexifina/lean-us-law) | 757 554 ustanovení US Code, 2 104 096 ustanovení CFR a další | 65 233 nalezených vad, samostatný model Gödelovy mezery v ústavě |
| Německo: [JuliBD/lean-german-law](https://github.com/JuliBD/lean-german-law) | 6 153 spolkových předpisů, 109 732 norem, 219 990 odkazů | Celý korpus zkontroluje asi za 37 sekund |
| Kanada: [richardsondx/lean-canadian-law](https://github.com/richardsondx/lean-canadian-law) | 11 748 federálních dokumentů, 269 084 oddílů, 186 888 odkazů | Kontroluje anglické i francouzské znění |
| Slovensko: MartinMikusat/lean-slovak-law | 4 865 platných předpisů ze Slov-Lexu podle rejstříku | Repozitář nebyl 29. 12. 2026 veřejně dostupný, proto bez odkazu |

### Nástroje a metody

| Projekt | K čemu je |
|---|---|
| [edu-ap/legal-lean](https://github.com/edu-ap/legal-lean) (LegalLean) | Knihovna pro Lean 4. Typ `FormalisationBoundary` odděluje, co lze dokázat, od toho, co musí posoudit člověk |
| [CatalaLang/catala](https://github.com/CatalaLang/catala) (Catala) | Programovací jazyk, ve kterém se kód píše přímo vedle textu zákona |

Čísla uvádějí autoři projektů nebo rejstřík, stav k 29. 12. 2026. Nezávisle jsme je neověřovali. Tento repozitář navazuje na myšlenku lean-us-law, kód z něj nepřebírá. Podrobnější srovnání: [Přehled projektů](docs/prehled-projektu.md).

## Chyba nebo jiný výklad?

Založte prosím issue. Nejvíc pomůže ustanovení, konkrétní vstup, očekávaná částka a zdroj.

## Licence

Kód a dokumentace mají licenci [MIT](LICENSE). Texty předpisů ve složkách `P0/zdroje` pocházejí z [e-Sbírky](https://e-sbirka.gov.cz/) a pražské vyhlášky ze [Sbírky právních předpisů územních samosprávných celků](https://sbirkapp.gov.cz/). Právní předpisy jsou úředními díly a autorskoprávní ochraně nepodléhají (§ 3 písm. a) zákona č. 121/2000 Sb.), licence MIT se na ně proto nevztahuje.

## In English

Czech statutes in Lean 4, checked from the official text through the official form to the fiscal impact. Each act has its own folder under `zakony/` with an executable model, kernel-checked theorems, comparison with separately written calculations and a list of findings. The first one covers the Real Estate Tax Act: the official 2027 form still carries the old definition of built-up area. Not legally reviewed, not legal or tax advice.
