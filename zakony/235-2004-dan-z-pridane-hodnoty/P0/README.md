<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P0 Archiv: z jakých textů vycházíme

18 souborů z úředních zdrojů. Každý má v [`manifest.csv`](manifest.csv) adresu, velikost a otisk SHA-256, otisky hlídá `zakony/citaty.py`.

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
| `387_2025_zneni_2026-01-01.meta.json` | 1. 1. 2026 | 31. 12. 2026 | 1 409 |
| `387_2025_zneni_2026-01-01.fragmenty.json` | 1. 1. 2026 | 31. 12. 2026 | 2 254 139 |
| `387_2025_zneni_2027-01-01.meta.json` | 1. 1. 2027 | 31. 12. 2026 | 1 464 |
| `387_2025_zneni_2027-01-01.fragmenty.json` | 1. 1. 2027 | 31. 12. 2026 | 944 014 |
| `254_2026_vyhlasene.meta.json` | vyhlášené | 31. 12. 2026 | 1 496 |
| `254_2026_vyhlasene.fragmenty.json` | vyhlášené | 31. 12. 2026 | 87 218 |
| `254_2026_priloha_01_priznani.pdf` | účinnost 2027-01-01 | 31. 12. 2026 | 425 938 |
| `254_2026_priloha_12_kontrolni_hlaseni.pdf` | účinnost 2027-01-01 | 31. 12. 2026 | 503 035 |
| `tisk_726_0.pdf` | předložený návrh | 31. 12. 2026 | 4 303 256 |
| `informace_79_odst_7.html` | 22. 5. 2025 | 31. 12. 2026 | 43 519 |

Soubory `.jsonl` jsou text po částech. Soubory `.fragmenty.json` mají navíc úřední označení míst a cíle odkazů, z nich čtou kontroly P1 až P3.

## Meze

- Úplné znění e-Sbírky je informativní. Závazné je znění vyhlášené ve Sbírce zákonů.
- Vzory přiznání a kontrolního hlášení pro rok 2027 jsou uložené jako PDF, protože je e-Sbírka jinak nevydává. Přihláška k registraci v archivu není.
- Důvodová zpráva a informace Finanční správy v repozitáři nejsou. Manifest má jen jejich adresu a otisk, kontrola otisků je vynechává.
- Novela č. 215/2026 Sb. je uložená u [svého zákona](../../215-2026-novela-stavebniho-zakona/).

---

[Zpět na hodnocení zákona](../README.md)
