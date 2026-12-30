# P6: Dluhové pravidlo na skutečných obcích

Data k 31. 12. 2025, zpracováno 30. 12. 2026. Jsou tu jen souhrny, žádná data jednotlivých obcí.

**Nad limitem je asi 577 obcí z 6 247. Převod daní ale ministerstvo podle zpráv za roky 2019, 2023, 2024 a 2025 nepozastavilo žádné.**

## Kolik obcí je nad limitem a kolik neplní povinnost

| Rok | Nad 60 %: výpočet z výkazů | Nad 60 %: ministerstvo | Nesplnily: ministerstvo | Nesplnily: podle splátek | Nesplnily: podle čistého snížení dluhu |
| --- | --- | --- | --- | --- | --- |
| 2019 | 549 | 549 | 3 | | |
| 2022 | 585 | 585 | | | |
| 2023 | 546 až 575 | 565 | 8 | 7 | 71 |
| 2024 | 527 až 556 | 547 | 11 | 8 až 14 | 68 až 75 |
| 2025 | 557 až 581 | 577 | 16 | 15 až 26 | 90 až 100 |

Prázdné pole znamená, že údaj v přehledu není. Rozpětí vzniká u účtu 459, ostatních dlouhodobých závazků. Část z nich do dluhu nepatří, například kauce nájemníků. Ministerstvo se na ně obcí ptá, z výkazů se to nepozná. Dolní číslo je bez účtu 459, horní s ním. Do konce roku 2022 se účet nepočítal.

## Co z toho plyne

- **Zákon a praxe se liší.** Zákon ukládá dluh snížit. Počty ministerstva odpovídají zaplaceným splátkám, i když si obec mezitím půjčila víc. Podrobně to popisuje nález N4 u [zákona č. 23/2017 Sb.](../../../zakony/23-2017-rozpoctova-odpovednost/)
- **Za rok 2025 splátky stačily, ale čisté snížení dluhu ne, u 75 až 82 obcí.**
- **Skok o korunu je vzácný.** Za roky 2020 až 2025 nesplnily obce čisté snížení v 514 případech. Méně než 1 000 Kč chybělo v jediném.
- **Překročení bez růstu dluhu je menšina.** Z 901 nových překročení za stejné roky jich bylo 51, ve 47 z nich vypadl z průměru rok s nejvyššími příjmy.
- **Povinné tempo některým obcím nestačí.** Ze 109 obcí, které byly nad limitem na konci každého roku 2019 až 2025, jich 34 pokaždé snížilo dluh aspoň o povinné minimum.
- **Většina se pod limit dostane.** Z 548 obcí nad limitem na konci roku 2019 jich bylo na konci roku 2025 pod limitem 398. Bez růstu příjmů by jich 90 z nich nad limitem zůstalo.
- **Týká se to hlavně malých obcí.** Z 581 obcí nad limitem včetně účtu 459 jich má 544 nejvýš 2 000 obyvatel.

Model v Leanu přepočítal 37 484 skutečných dvojic po sobě jdoucích let a ve všech se shodl s výpočtem z textu zákona. Oba počítají s čistým snížením dluhu, shoda tedy potvrzuje výpočet, ne výklad.

## Jak se počítalo

1. **Příjmy** jsou řádek 4200 výkazu FIN 2-12 M, příjmy celkem po konsolidaci.
2. **Dluh** je součet účtů 281, 282, 283, 289, 322, 326, 362, 451, 452, 453, 456, 457 a 459 z rozvahy. Výčet účtů je z metodického sdělení ministerstva.
3. **Splátky** jsou položky financování 8112, 8114, 8122, 8124, 8212, 8214, 8222 a 8224.
4. **Povinnost nesplnila** obec, která byla nad limitem na začátku i na konci roku a jejíž splátky, případně čisté snížení dluhu, nedosáhly 5 % rozdílu.
5. Trvání nad limitem (109, 34, 548, 398 a 90 obcí) se počítá bez účtu 459, aby byla definice ve všech letech stejná.

Adresy a otisky podkladů jsou v [zdroje.csv](zdroje.csv), souhrny v [obce.json](obce.json).

## Meze

- **Městské části Prahy v přehledu nejsou.** Jejich příjmy v použitých souborech chybějí.
- Praxe ministerstva je odvozená z jeho počtů a metodiky, výslovně ji takto nepopsalo.
- Výjimky, například odložené splátky, se z výkazů nepoznají.
- Zprávy za roky 2020 až 2022 se kvůli pozastavení neprověřovaly.
- U hlavního města Prahy vychází poměr za rok 2024 jinak než ve zprávě rozpočtové rady, příčina není známá. Na počty obcí to vliv nemá.
- Výkazy ani skripty, které z nich souhrny spočítaly, v repozitáři nejsou. Automatická kontrola hlídá jen to, že texty odpovídají souhrnům.
