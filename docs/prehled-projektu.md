# Přehled projektů

Stav k 29. 12. 2026. Čísla uvádějí autoři projektů ve svých README, pokud není napsáno jinak. Nezávisle jsme je neověřovali.

Rejstřík [awesome-formal-law](https://github.com/lexifina/awesome-formal-law) měl 18. 12. 2026 celkem 405 projektů, z toho 312 formalizuje právo 67 zemí a Evropské unie. Většinu vlny spustil projekt lean-us-law zveřejněný 5. 12. 2026, některé projekty jsou starší. Ne všechny používají Lean.

## Zahraničí

| Projekt | Rozsah | Co je na něm zajímavé |
|---|---|---|
| USA, [lexifina/lean-us-law](https://github.com/lexifina/lean-us-law) | 757 554 ustanovení US Code, 2 104 096 ustanovení CFR a další, celkem 3,2 mil. | 65 233 vad. Z toho 26 188 dokázal Lean, 7 538 našla mechanická kontrola a 31 507 čtení textu ověřené druhým čtením. Logických vad je 1 516. Zvlášť modeluje Gödelovu mezeru v ústavě. |
| Německo, [JuliBD/lean-german-law](https://github.com/JuliBD/lean-german-law) | 6 153 spolkových předpisů, 109 732 norem, 219 990 odkazů | Celý korpus zkontroluje za 37 sekund. |
| Německo, [0hEve/lean-german-law](https://github.com/0hEve/lean-german-law) | tytéž předpisy, 452 289 odkazů ověřených jádrem | Uvádí přesnost: na čerstvém vzorku 38 dokázaných vad jich bylo skutečných 25, zbytek způsobilo čtení textu programem. |
| Kanada, [richardsondx/lean-canadian-law](https://github.com/richardsondx/lean-canadian-law) | 11 748 dokumentů (anglické a francouzské znění), 269 084 oddílů, 186 888 odkazů | Porovnává strukturu obou jazykových znění. Opravy vlastních chyb vede veřejně. |
| [edu-ap/legal-lean](https://github.com/edu-ap/legal-lean) | knihovna, ne sbírka zákonů | Typ `FormalisationBoundary` pro neurčité pojmy. |
| [Catala](https://catala-lang.org/) | vlastní programovací jazyk, ne Lean | Kód se píše přímo vedle textu zákona. |

Slovenský projekt `MartinMikusat/lean-slovak-law` uvádí rejstřík se 4 865 předpisy ze Slov-Lexu. Repozitář 29. 12. 2026 nebyl veřejně dostupný.

## Česko

| Projekt | Zaměření |
|---|---|
| [darwin/lean-cz-taxes](https://github.com/darwin/lean-cz-taxes) (Alenka) | Kalkulačka daní a pojistného pro roky 2020 až 2027, DPH, firmy i daň z nemovitých věcí. V nabídce pro uživatele nejdál. |
| [thewulf7/lean-cz-law](https://github.com/thewulf7/lean-cz-law) | 18 základních předpisů, odkazy, číslování a slovní chyby, celkem 1 980 nálezů. |
| [pavelkudrna83/lean-czech-law](https://github.com/pavelkudrna83/lean-czech-law) | Denní kontrola konzistence asi 15 000 předpisů z otevřených dat e-Sbírky. |
| [cepice/lawcheck-cz](https://github.com/cepice/lawcheck-cz) | Rozbité odkazy a rozpory, malé jádro v Leanu. |
| Patrick Zandl, [článek o superdávce](https://www.marigold.cz/item/prepsani-zakona-do-lean/) (9. 12. 2026) | Zákon č. 151/2025 Sb. Podle článku kalkulačka MPSV nepočítá s podmínkou pracovního bonusu v § 40 odst. 1. Kdyby se postupovalo podle textu zákona, přišel by pár bez dětí ve vlastním bytě při zvýšení příjmu o korunu až o 4 019 Kč. Článek na kód neodkazuje. |

## Čím se liší tento repozitář

Neprochází celou sbírku a není to kalkulačka pro veřejnost. Bere jednotlivé zákony a životní situace a sleduje je celou cestou: úřední text, odkazy, výpočet, vzor přiznání, elektronický formulář, lhůty, důkazy a dopad na rozpočty.
