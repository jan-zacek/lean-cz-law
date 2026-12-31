<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P0 Archiv: z jakých textů vycházíme

4 soubory z úředních zdrojů. Každý má v [`manifest.csv`](manifest.csv) adresu, velikost a otisk SHA-256, otisky hlídá `zakony/citaty.py`.

| Soubor | Znění | Staženo | Bajtů |
| --- | --- | --- | ---: |
| `500_2004_vyhlasene.jsonl` | vyhlášené | 17. 12. 2026 | 620 517 |
| `500_2004_zneni_2025-07-01.jsonl` | 1. 7. 2025 | 17. 12. 2026 | 635 709 |
| `500_2004_zneni_2025-07-01.meta.json` | 1. 7. 2025 | 31. 12. 2026 | 1 708 |
| `500_2004_zneni_2025-07-01.fragmenty.json` | 1. 7. 2025 | 31. 12. 2026 | 1 766 114 |

Soubory `.jsonl` jsou text po částech. Soubory `.fragmenty.json` mají navíc úřední označení míst a cíle odkazů, z nich čtou kontroly P1 až P3.

## Meze

- Úplné znění e-Sbírky je informativní. Závazné je znění vyhlášené ve Sbírce zákonů.

---

[Zpět na hodnocení zákona](../README.md)
