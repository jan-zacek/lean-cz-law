<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P0 Archiv: z jakých textů vycházíme

16 souborů z úředních zdrojů. Každý má v [`manifest.csv`](manifest.csv) adresu, velikost a otisk SHA-256, otisky hlídá `zakony/citaty.py`.

| Soubor | Znění | Staženo | Bajtů |
| --- | --- | --- | ---: |
| `218_2025_vyhlasene.meta.json` | vyhlášené | 1. 1. 2027 | 1 936 |
| `218_2025_vyhlasene.fragmenty.json` | vyhlášené | 1. 1. 2027 | 3 239 390 |
| `541_2020_vyhlasene.meta.json` | vyhlášené | 1. 1. 2027 | 1 204 |
| `541_2020_vyhlasene.fragmenty.json` | vyhlášené | 1. 1. 2027 | 2 395 577 |
| `541_2020_zneni_2021-01-01.meta.json` | 1. 1. 2021 | 1. 1. 2027 | 1 241 |
| `541_2020_zneni_2021-01-01.fragmenty.json` | 1. 1. 2021 | 1. 1. 2027 | 2 451 726 |
| `541_2020_zneni_2025-07-01.meta.json` | 1. 7. 2025 | 1. 1. 2027 | 1 337 |
| `541_2020_zneni_2025-07-01.fragmenty.json` | 1. 7. 2025 | 1. 1. 2027 | 2 379 281 |
| `541_2020_zneni_2027-01-01.meta.json` | 1. 1. 2027 | 1. 1. 2027 | 1 440 |
| `541_2020_zneni_2027-01-01.fragmenty.json` | 1. 1. 2027 | 1. 1. 2027 | 2 636 843 |
| `273_2021_zneni_2027-01-01.meta.json` | 1. 1. 2027 | 1. 1. 2027 | 1 393 |
| `273_2021_zneni_2027-01-01.fragmenty.json` | 1. 1. 2027 | 1. 1. 2027 | 2 882 302 |
| `104_2025_vyhlasene.meta.json` | vyhlášené | 1. 1. 2027 | 1 568 |
| `104_2025_vyhlasene.fragmenty.json` | vyhlášené | 1. 1. 2027 | 361 296 |
| `CELEX_32024R1157_CS.txt` | 30. 4. 2024 | 1. 1. 2027 | 395 522 |
| `CELEX_32019R1021_CS.txt` | 25. 6. 2019 | 1. 1. 2027 | 91 522 |

Soubory `.jsonl` jsou text po částech. Soubory `.fragmenty.json` mají navíc úřední označení míst a cíle odkazů, z nich čtou kontroly P1 až P3.

## Meze

- Úplné znění e-Sbírky je informativní. Závazné je znění vyhlášené ve Sbírce zákonů.
- Novela č. 215/2026 Sb. je uložená u [svého zákona](../../215-2026-novela-stavebniho-zakona/).
- Nařízení EU jsou uložená jako text vytažený z úředního HTML. Rozhodující je podoba v Úředním věstníku.
- Tištěná částka Sbírky z roku 2020 v archivu není, její stažení se nepodařilo.

---

[Zpět na hodnocení zákona](../README.md)
