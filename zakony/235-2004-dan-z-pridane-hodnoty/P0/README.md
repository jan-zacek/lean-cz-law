<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P0 Archiv: z jakých textů vycházíme

8 souborů z úředních zdrojů. Každý má v [`manifest.csv`](manifest.csv) adresu, velikost a otisk SHA-256, otisky hlídá `zakony/citaty.py`.

| Soubor | Znění | Staženo | Bajtů |
| --- | --- | --- | ---: |
| `235_2004_zneni_2026-01-01.meta.json` | 1. 1. 2026 | 31. 12. 2026 | 1 381 |
| `235_2004_zneni_2026-01-01.fragmenty.json` | 1. 1. 2026 | 31. 12. 2026 | 4 185 734 |
| `235_2004_zneni_2027-01-01.meta.json` | 1. 1. 2027 | 31. 12. 2026 | 3 381 |
| `235_2004_zneni_2027-01-01.fragmenty.json` | 1. 1. 2027 | 31. 12. 2026 | 11 921 155 |
| `180_2026_vyhlasene.meta.json` | vyhlášené | 31. 12. 2026 | 1 357 |
| `180_2026_vyhlasene.fragmenty.json` | vyhlášené | 31. 12. 2026 | 548 238 |
| `461_2024_vyhlasene.meta.json` | vyhlášené | 31. 12. 2026 | 2 673 |
| `461_2024_vyhlasene.fragmenty.json` | vyhlášené | 31. 12. 2026 | 2 661 947 |

Soubory `.jsonl` jsou text po částech. Soubory `.fragmenty.json` mají navíc úřední označení míst a cíle odkazů, z nich čtou kontroly P1 až P3.

## Meze

- Úplné znění e-Sbírky je informativní. Závazné je znění vyhlášené ve Sbírce zákonů.
- Úřední formuláře (přiznání, kontrolní hlášení, přihláška k registraci) v archivu nejsou.
- Novela č. 215/2026 Sb. je uložená u [svého zákona](../../215-2026-novela-stavebniho-zakona/).

---

[Zpět na hodnocení zákona](../README.md)
