<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P0 Archiv: z jakých textů vycházíme

5 souborů z úředních zdrojů. Každý má v [`manifest.csv`](manifest.csv) adresu, velikost a otisk SHA-256, otisky hlídá `zakony/citaty.py`.

| Soubor | Znění | Staženo | Bajtů |
| --- | --- | --- | ---: |
| `194_2017_vyhlasene.jsonl` | vyhlášené | 17. 12. 2026 | 141 715 |
| `194_2017_zneni_2026-01-01.jsonl` | 1. 1. 2026 | 17. 12. 2026 | 168 351 |
| `194_2017_zneni_2026-12-03.jsonl` | 3. 12. 2026 | 17. 12. 2026 | 64 199 |
| `194_2017_zneni_2026-12-03.meta.json` | 3. 12. 2026 | 31. 12. 2026 | 2 011 |
| `194_2017_zneni_2026-12-03.fragmenty.json` | 3. 12. 2026 | 31. 12. 2026 | 174 280 |

Soubory `.jsonl` jsou text po částech. Soubory `.fragmenty.json` mají navíc úřední označení míst a cíle odkazů, z nich čtou kontroly P1 až P3.

## Meze

- Úplné znění e-Sbírky je informativní. Závazné je znění vyhlášené ve Sbírce zákonů.

---

[Zpět na hodnocení zákona](../README.md)
