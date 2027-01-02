# Lean CZ Law

**English summary** · [Česká dokumentace níže](#lean-cz-law-1)

> **23 acts and decrees assessed · 80 findings, 71 still in force · ~350 theorems checked by the Lean kernel** (as of 1 Jan 2027)

Czech statutes rewritten in [Lean 4](https://lean-lang.org/) and checked end to end: from the
official text, through the official tax form, to the impact on public budgets.

A statute, the official form and its electronic version should all say the same thing. This
repository checks that they do. Each calculation the law prescribes is written as a program,
its properties are proved by the Lean kernel, and its results are compared with the official
forms. Where they disagree, the mismatch is recorded as a finding with a citation.

**What it has found so far.** 23 acts and decrees are covered, including the Building Act, VAT, real estate
tax, waste, public procurement, municipal budget rules and the Prague City Act. Examples:

- The Building Act: a new provision points to a section that the same amendment repealed.
- The Electronic Communications Act: an offence punishes breach of a duty that no longer exists.
- The Real Estate Tax Act: the official 2027 tax form still counts bay windows in the built-up
  area, even though the Building Act no longer does.
- The Act on Very High Capacity Networks: the deadline for reviewing a permit can end before the
  deadline for asking for the review.

**How it works.** Each act goes through the same levels, from P0 (source archive) and P1 (do all
cross-references lead somewhere?) through P2–P3 (does the model compute what the law and the
form compute? does every procedure reach an outcome?) to P4 (kernel-checked proofs for all
inputs) and P5 (findings report). About 350 theorems in 68 Lean files, with no `sorry` and no
custom axioms. `situace/` combines several acts into one real-life procedure, such as building a
broadband network or running a municipal budget.

**Try it.** Run `lake build --wfail` to check the proofs. Open the repo in an AI coding agent
(Claude Code, Codex, Gemini CLI, Copilot) and ask a question in plain Czech. The bundled skill
makes the agent quote the provision from the archive and compute amounts with a script.

**Limits.** The Lean kernel guarantees that theorems follow from the model, not that the model
reads the law correctly. Models and proofs are written with the help of language models. This is
working material: not legally reviewed, not an official interpretation, not legal or tax advice.

License: [MIT](LICENSE) for code and docs. Czech statutes are official works and not subject to
copyright.

---

# Lean CZ Law

**České zákony přepsané do Lean 4 a prověřené od úředního textu přes formulář až po dopad na rozpočty.**

> **23 prověřených předpisů · 80 nálezů, z toho 71 stále platí · ~350 vět ověřených jádrem Leanu** (stav k 1. 1. 2027)

Zákon, vzor přiznání a elektronický formulář mají říkat totéž. Tento repozitář to kontroluje: výpočet ze zákona je zapsaný jako program, jeho vlastnosti dokazuje jádro Leanu a výsledky se porovnávají s úředními předlohami. Kde se rozcházejí, je to popsané jako nález s odkazem na zdroj.

> Pracovní materiál, stav k 1. 1. 2027. Neprošel právní kontrolou, není to úřední výklad ani daňové poradenství.

Repozitář má dvě části. [`zakony/`](zakony/) hodnotí jednotlivé předpisy, [`situace/`](situace/) je skládá do postupu, kterým člověk nebo firma skutečně prochází.

## Zákony

| Zákon | Znění | Stav | Hlavní nález |
|---|---|---|---|
| [Daň z nemovitých věcí](zakony/338-1992-dan-z-nemovitych-veci/) | od 1. 1. 2027 | P0 až P5 hotové, P6 návrh | Vzor přiznání pro rok 2027 stále započítává arkýře do zastavěné plochy, stavební zákon už ne |
| [Daň z přidané hodnoty](zakony/235-2004-dan-z-pridane-hodnoty/), č. 235/2004 Sb. | od 1. 1. 2026 a od 1. 1. 2027 | P0 až P5 hotové, včetně porovnání s přiznáním a kontrolním hlášením pro rok 2027 | Zákon neříká, zda plnění z doby před registrací snižují odpočet nového plátce, vzor přiznání je vyřazuje; koeficient není určen při záporném čitateli a nulovém jmenovateli; hranice 25 dnů u přiznání za zemřelého nic nerozlišuje; odkaz na neexistující písmeno v § 106 |
| [Odpady](zakony/541-2020-odpady/), č. 541/2020 Sb. | od 1. 7. 2025 a od 1. 1. 2027 | P0 až P5 hotové | Deset druhů odpadu spadá do dvou sazeb skládkovacího poplatku a zákon neříká, která platí (45 Kč, nebo 1 700 Kč za tunu); tři přestupky míří na zrušená ustanovení; pět kódů odpadů v příloze č. 4 nesouhlasí s Katalogem; domněnka, že zboží není odpadem, může nastat dřív, než inspekci uplyne lhůta |
| [Výrobky s ukončenou životností](zakony/542-2020-vyrobky-s-ukoncenou-zivotnosti/), č. 542/2020 Sb. | od 1. 7. 2025 | P0 až P5 hotové, včetně srovnání s předpisy EU | Část o bateriích stojí na směrnici zrušené 18. 8. 2025 a v šesti bodech odporuje platnému nařízení (novela se projednává); za solární panely z konce roku 2012 platí provozovatel elektrárny, i když podle směrnice má platit výrobce; kauce výrobce nezaručuje likvidaci jeho výrobků |
| [Katalog odpadů](zakony/8-2021-katalog-odpadu/), vyhláška č. 8/2021 Sb. | od 1. 1. 2023 | porovnání se seznamem odpadů EU | Od 9. 11. 2026 chybí 42 nových kódů, hlavně pro baterie, a alkalické baterie v něm nejsou nebezpečný odpad |
| [Podrobnosti k výrobkům s ukončenou životností](zakony/16-2022-podrobnosti-vyrobky/), vyhláška č. 16/2022 Sb. | od 1. 2. 2025 | P1 část | Nejmenší baterie nemusejí mít značku, kterou nařízení EU žádá |
| [Sítě s velmi vysokou kapacitou](zakony/218-2026-site-s-velmi-vysokou-kapacitou/), č. 218/2026 Sb. | od 3. 12. 2026 | P0 až P5 hotové, model v situaci výstavba sítě | Lhůta k přezkumu povolení může skončit dřív než lhůta pro podnět |
| [Stavební zákon](zakony/283-2021-stavebni-zakon/), č. 283/2021 Sb. | od 1. 12. 2026, od 1. 1. 2027 a od 1. 1. 2028 | P0 až P5 hotové, model druhu stavby a lhůt | Nový § 193 odst. 2 odkazuje na § 91, který tatáž novela zrušila; výjimka v § 277 odst. 2 míří po přečíslování na jiné podmínky; v úplném znění § 230 odst. 2 chybějí slova z novely |
| [Novela stavebního zákona](zakony/215-2026-novela-stavebniho-zakona/), č. 215/2026 Sb. | vyhlášené a od 1. 1. 2027 | P1 čl. I a část | Dělená účinnost rozpojila šest dvojic souvisejících změn, jeden bod odkazuje na paragraf, který jiný bod ruší, jedno přečíslování zůstalo bez opravy odkazu |
| [Strategicky významná infrastruktura](zakony/416-2009-strategicky-vyznamna-infrastruktura/), č. 416/2009 Sb. | od 1. 12. 2026 a od 1. 1. 2027 | P0 až P5 hotové | § 2n má v prosinci 2026 dva odstavce 4 |
| [Elektronické komunikace](zakony/127-2005-elektronicke-komunikace/), č. 127/2005 Sb. | od 3. 12. 2026 | P0 až P5 hotové | Přestupek trestá porušení povinnosti, která byla zrušena |
| [Správní řád](zakony/500-2004-spravni-rad/), č. 500/2004 Sb. | od 1. 7. 2025 | P0 až P5 hotové | Dva odkazy nevedou, kam mají, bez věcného dopadu |
| [Rozpočtová odpovědnost](zakony/23-2017-rozpoctova-odpovednost/), č. 23/2017 Sb. | od 29. 8. 2026 | P0 až P5 hotové, dluhový limit obcí a P6 v situaci hospodaření obce | Zákon chce, aby obec nad limitem dluh snížila, ministerstvo podle všeho posuzuje zaplacené splátky |
| [Rozpočtové určení daní](zakony/243-2000-rozpoctove-urceni-dani/), č. 243/2000 Sb. | od 29. 8. 2026 a od 1. 1. 2028 | P0 až P5 hotové, model a P6 v situaci hospodaření obce | Komu ke splnění dluhového pravidla chybí koruna, tomu se má pozastavit převod daní ve výši plných 5 % překročení |
| [Rozpočtová pravidla](zakony/218-2000-rozpoctova-pravidla/), č. 218/2000 Sb. | od 1. 1. 2027 | P0 až P5 hotové | Není jasné, z čeho se v provizoriu počítá překročení výdajů o 10 % |
| [Zadávání veřejných zakázek](zakony/134-2016-zadavani-verejnych-zakazek/), č. 134/2016 Sb. | od 1. 1. 2027 | P0 až P5 hotové, režim a změny smlouvy v situaci zadání zakázky | Strop 30 % na vícepráce omezuje cenu, ne rozsah výměny |
| [Finanční limity pro veřejné zakázky](zakony/172-2016-financni-limity-verejnych-zakazek/), č. 172/2016 Sb. | od 1. 1. 2026 | P1, P2 | Sociální služby v oblasti obrany mají podle textu dva limity |
| [Hlavní město Praha](zakony/131-2000-hlavni-mesto-praha/), č. 131/2000 Sb. | od 1. 1. 2027 | P0 až P5 hotové | § 119 odkazuje na § 29 a 30, které zákon nemá; rada městské části se sudým počtem členů se s polovinou členů nemusí usnést (závisí na výkladu) |
| [Rozpočtová pravidla územních rozpočtů](zakony/250-2000-uzemni-rozpocty/), č. 250/2000 Sb. | od 1. 1. 2027 | P0 až P5 hotové | Bez nálezu; odvod do 1 000 Kč se neuloží, o korunu vyšší celý |
| [Jednací řád Poslanecké sněmovny](zakony/90-1995-jednaci-rad-snemovny/), č. 90/1995 Sb. | od 15. 9. 2026 | P0 až P5 hotové | Pravidlo, kterému klubu odebrat přebývající místo ve výboru, nikdy nikoho neurčí |
| [Zeměměřictví](zakony/200-1994-zememerictvi/), č. 200/1994 Sb. | od 3. 12. 2026 a od 1. 1. 2027 | P0 až P5 hotové | Rozsah nahlížení do rejstříku odkazuje na písmena, která odstavec nemá |
| [Státní svátky](zakony/245-2000-statni-svatky/), č. 245/2000 Sb. | od 13. 5. 2026 | P0 až P5 hotové | Bez nálezu; počítá svátky a posun lhůt pro ostatní zákony |
| [Koordinace staveb infrastruktury](zakony/194-2017-koordinace-staveb-infrastruktury/), č. 194/2017 Sb. | od 3. 12. 2026 | P0 až P5 hotové, není co modelovat | Bez nálezu; vlastní pravidla zákona jsou zrušená |

Jako podklad jsou uložené i [novela zákona o veřejných zakázkách č. 166/2023 Sb.](zakony/166-2023-novela-zadavani-verejnych-zakazek/), čtyři vyhlášky k veřejným zakázkám ([formuláře](zakony/345-2023-uverejnovani-formularu-zakazek/), [stavební dokumentace](zakony/169-2016-dokumentace-stavebnich-praci/), [náklady řízení](zakony/170-2016-naklady-rizeni-o-prezkoumani/), [elektronické nástroje](zakony/260-2016-elektronicke-nastroje-zakazek/)), [nařízení o gigabitové infrastruktuře](zakony/eu-2024-1309-gigabitova-infrastruktura/), jedenáct složek s předpisy EU o odpadech, elektrozařízeních, bateriích a vozidlech (`zakony/eu-…`), [doprovodný zákon č. 219/2026 Sb.](zakony/219-2026-doprovodny-zakon-k-218-2026/), [novela zákonů o veřejných rozpočtech](zakony/155-2026-novela-verejnych-rozpoctu/) a [pravidla EU pro lhůty](zakony/eu-1182-1971-lhuty-a-terminy/).

Všechny nálezy, počty kontrol a omezení jsou v README každého zákona. Složky jednotlivých úrovní mají vlastní přehled.

**„Hotové“ neznamená, že je spočítaný celý zákon.** Odkazy a stavba textu (P1) jsou prověřené celé. Výpočet a řízení (P2 až P4) jen v částech, které přehled úrovně vyjmenuje. Kolik ustanovení zůstává na posouzení člověka, říká u každého zákona přehled P2.

## Životní situace

| Situace | Stav |
|---|---|
| [Výstavba sítě s velmi vysokou kapacitou](situace/vystavba-vhcn/) | P1 až P4 hotové, spojuje dvanáct předpisů |
| [Hospodaření obce](situace/hospodareni-obce/) | dluhové pravidlo a rozdělení daní, P1, P2, P4 a P6 hotové |
| [Zadání veřejné zakázky](situace/zadani-verejne-zakazky/) | režim podle hodnoty a změny smlouvy, P1, P2 a P4 hotové |
| [Osobní daně](situace/osobni-dane/) | hotová jen daň z nemovitých věcí |
| [Podnikání](situace/podnikani/) | záměr |

## Jak se zákon prověřuje

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/schema-tmave.svg">
  <img src="docs/schema-svetle.svg" alt="Schéma úrovní ve třech sloupcích. Blok 1: P0 Archiv, P1 Odkazy, P2 Význam, P3 Proces. Blok 2: P4 Důkazy, P5 Zpráva. Blok 3: P6 Dopady (návrh), P7 až P10 modelace, simulace a zapojení agentů (záměr)." width="100%">
</picture>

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

Porovnávací kontroly mají zákony a situace s vlastním modelem ve skriptu `overit.py` (Python 3.12 bez dalších knihoven). Citáty, na kterých stojí nálezy v odkazech, hlídá společný skript:

```bash
python -X utf8 zakony/citaty.py
python -X utf8 zakony/338-1992-dan-z-nemovitych-veci/overit.py "$(elan which lean)" /tmp/dan
python -X utf8 situace/vystavba-vhcn/overit.py "$(elan which lean)" /tmp/vhcn
```

## Ptejte se zákona

Otevřete repozitář v AI agentovi, který umí spouštět příkazy (Codex, Claude Code, Gemini CLI, GitHub Copilot), a zeptejte se běžnou větou, například „Kdy je daň splatná?“ nebo „Kolik zaplatím za byt 70 m² v Praze 4?“. Skill [`dotazy-na-zakon`](.agents/skills/dotazy-na-zakon/SKILL.md) ho vede k tomu, aby ustanovení ocitoval z archivu, uvedl znění a odkaz do e-Sbírky a částku spočítal skriptem.

Totéž jde i bez agenta, stačí Python 3.12:

```bash
python -X utf8 nastroje/zakon.py hledej "osvědčení"
python -X utf8 nastroje/zakon.py text "§ 15 odst. 2" --zakon 338
python -X utf8 zakony/338-1992-dan-z-nemovitych-veci/P2/spocitej.py --praha 4 --jednotka byt:70
```

Odpovědi jsou orientační, nenahrazují právní ani daňové poradenství. Agent se může splést, proto si citaci ověřte podle odkazu.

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

## Jak přidat další zákon

Postup krok za krokem, uspořádání složek a pravidla jsou v souboru [`AGENTS.md`](AGENTS.md). Je psaný pro AI agenty, poslouží ale i lidem.

## Chyba nebo jiný výklad?

Založte prosím issue. Nejvíc pomůže ustanovení, konkrétní vstup, očekávaná částka a zdroj.

## Licence

Kód a dokumentace mají licenci [MIT](LICENSE). Texty předpisů ve složkách `P0/zdroje` pocházejí z [e-Sbírky](https://e-sbirka.gov.cz/) a pražské vyhlášky ze [Sbírky právních předpisů územních samosprávných celků](https://sbirkapp.gov.cz/). Předpisy EU pocházejí z [EUR-Lex](https://eur-lex.europa.eu/), © Evropská unie, podmínky opakovaného použití stanoví EUR-Lex. České právní předpisy jsou úředními díly a autorskoprávní ochraně nepodléhají (§ 3 písm. a) zákona č. 121/2000 Sb.), licence MIT se na ně proto nevztahuje.
