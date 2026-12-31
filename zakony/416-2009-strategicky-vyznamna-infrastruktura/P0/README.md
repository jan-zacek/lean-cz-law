<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P0 Archiv: z jakých textů vycházíme

5 souborů z úředních zdrojů. Každý má v [`manifest.csv`](manifest.csv) adresu, velikost a otisk SHA-256, otisky hlídá `zakony/citaty.py`.

| Soubor | Znění | Staženo | Bajtů |
| --- | --- | --- | ---: |
| `416_2009_vyhlasene.jsonl` | vyhlášené | 17. 12. 2026 | 21 029 |
| `416_2009_zneni_2026-12-01.jsonl` | 1. 12. 2026 | 17. 12. 2026 | 288 741 |
| `416_2009_zneni_2027-01-01.fragmenty.json` | 1. 1. 2027 | 29. 12. 2026 | 835 348 |
| `416_2009_zneni_2026-12-01.meta.json` | 1. 12. 2026 | 31. 12. 2026 | 1 485 |
| `416_2009_zneni_2026-12-01.fragmenty.json` | 1. 12. 2026 | 31. 12. 2026 | 548 714 |

Soubory `.jsonl` jsou text po částech. Soubory `.fragmenty.json` mají navíc úřední označení míst a cíle odkazů, z nich čtou kontroly P1 až P3.

## Meze

- Úplné znění e-Sbírky je informativní. Závazné je znění vyhlášené ve Sbírce zákonů.

---

[Zpět na hodnocení zákona](../README.md)
