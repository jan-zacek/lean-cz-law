<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P0 Archiv: z jakých textů vycházíme

8 souborů z úředních zdrojů. Každý má v [`manifest.csv`](manifest.csv) adresu, velikost a otisk SHA-256, otisky hlídá `zakony/citaty.py`.

| Soubor | Znění | Staženo | Bajtů |
| --- | --- | --- | ---: |
| `542_2020_zneni_2025-07-01.meta.json` | 1. 7. 2025 | 1. 1. 2027 | 1 472 |
| `542_2020_zneni_2025-07-01.fragmenty.json` | 1. 7. 2025 | 1. 1. 2027 | 1 938 154 |
| `542_2020_zneni_2021-01-01.meta.json` | 1. 1. 2021 | 1. 1. 2027 | 1 325 |
| `542_2020_zneni_2021-01-01.fragmenty.json` | 1. 1. 2021 | 1. 1. 2027 | 1 816 506 |
| `542_2020_vyhlasene.meta.json` | vyhlášené | 1. 1. 2027 | 1 288 |
| `542_2020_vyhlasene.fragmenty.json` | vyhlášené | 1. 1. 2027 | 1 798 413 |
| `PSP10_tisk_58_4_navrh_schvaleny_snemovnou.txt` | 14. 10. 2026 | 1. 1. 2027 | 66 553 |
| `PSP10_tisk_58_5_usneseni_senatu.txt` | 25. 11. 2026 | 1. 1. 2027 | 2 341 |

Soubory `.jsonl` jsou text po částech. Soubory `.fragmenty.json` mají navíc úřední označení míst a cíle odkazů, z nich čtou kontroly P1 až P3.

## Meze

- Úplné znění e-Sbírky je informativní. Závazné je znění vyhlášené ve Sbírce zákonů.
- Předpisy EU mají v `zakony/` vlastní složky. Jsou uložené jako text vytažený z úředního HTML, rozhodující je podoba v Úředním věstníku.
- Oba soubory `PSP10_tisk_58` jsou návrh, který neplatí. Slouží jen k tomu, aby bylo vidět, co chystaná novela opraví.

---

[Zpět na hodnocení zákona](../README.md)
