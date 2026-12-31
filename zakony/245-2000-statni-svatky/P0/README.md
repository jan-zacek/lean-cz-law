<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P0 Archiv: z jakých textů vycházíme

4 soubory z úředních zdrojů. Každý má v [`manifest.csv`](manifest.csv) adresu, velikost a otisk SHA-256, otisky hlídá `zakony/citaty.py`.

| Soubor | Znění | Staženo | Bajtů |
| --- | --- | --- | ---: |
| `245_2000_vyhlasene.jsonl` | vyhlášené | 17. 12. 2026 | 9 942 |
| `245_2000_zneni_2026-05-13.jsonl` | 13. 5. 2026 | 17. 12. 2026 | 12 472 |
| `245_2000_zneni_2026-05-13.meta.json` | 13. 5. 2026 | 31. 12. 2026 | 1 957 |
| `245_2000_zneni_2026-05-13.fragmenty.json` | 13. 5. 2026 | 31. 12. 2026 | 48 330 |

Soubory `.jsonl` jsou text po částech. Soubory `.fragmenty.json` mají navíc úřední označení míst a cíle odkazů, z nich čtou kontroly P1 až P3.

## Meze

- Úplné znění e-Sbírky je informativní. Závazné je znění vyhlášené ve Sbírce zákonů.

---

[Zpět na hodnocení zákona](../README.md)
