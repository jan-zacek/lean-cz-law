<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P0 Archiv: z jakých textů vycházíme

6 souborů z úředních zdrojů. Každý má v [`manifest.csv`](manifest.csv) adresu, velikost a otisk SHA-256, otisky hlídá `zakony/citaty.py`.

| Soubor | Znění | Staženo | Bajtů |
| --- | --- | --- | ---: |
| `200_1994_vyhlasene.jsonl` | vyhlášené | 17. 12. 2026 | 111 866 |
| `200_1994_zneni_2026-12-03.jsonl` | 3. 12. 2026 | 17. 12. 2026 | 294 322 |
| `200_1994_zneni_2026-12-03.meta.json` | 3. 12. 2026 | 31. 12. 2026 | 1 602 |
| `200_1994_zneni_2026-12-03.fragmenty.json` | 3. 12. 2026 | 31. 12. 2026 | 714 343 |
| `200_1994_zneni_2027-01-01.meta.json` | 1. 1. 2027 | 31. 12. 2026 | 2 219 |
| `200_1994_zneni_2027-01-01.fragmenty.json` | 1. 1. 2027 | 31. 12. 2026 | 1 141 770 |

Soubory `.jsonl` jsou text po částech. Soubory `.fragmenty.json` mají navíc úřední označení míst a cíle odkazů, z nich čtou kontroly P1 až P3.

## Meze

- Úplné znění e-Sbírky je informativní. Závazné je znění vyhlášené ve Sbírce zákonů.

---

[Zpět na hodnocení zákona](../README.md)
