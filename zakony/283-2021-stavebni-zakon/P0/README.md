<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P0 Archiv: z jakých textů vycházíme

11 souborů z e-Sbírky. Každý má v [`manifest.csv`](manifest.csv) adresu, velikost a otisk SHA-256, otisky hlídá `zakony/citaty.py`.

| Soubor | Znění | Staženo | Bajtů |
| --- | --- | --- | ---: |
| `283_2021_vyhlasene.jsonl` | vyhlášené | 2026-12-17 | 1 311 615 |
| `283_2021_zneni_2026-12-01.jsonl` | 2026-12-01 | 2026-12-17 | 1 470 038 |
| `283_2021_zneni_2027-01-01.jsonl` | 2027-01-01 | 2026-12-17 | 1 475 130 |
| `283_2021_zneni_2026-12-01.meta.json` | 2026-12-01 | 2026-12-29 | 1 353 |
| `283_2021_zneni_2026-12-01.fragmenty.json` | 2026-12-01 | 2026-12-29 | 3 437 764 |
| `283_2021_zneni_2027-01-01.meta.json` | 2027-01-01 | 2026-12-29 | 1 432 |
| `283_2021_zneni_2027-01-01.fragmenty.json` | 2027-01-01 | 2026-12-29 | 3 311 394 |
| `283_2021_zneni_2028-01-01.meta.json` | 2028-01-01 | 2026-12-29 | 1 683 |
| `283_2021_zneni_2028-01-01.fragmenty.json` | 2028-01-01 | 2026-12-29 | 4 542 086 |
| `283_2021_zneni_2026-06-11.meta.json` | 2026-06-11 | 2026-12-30 | 1 429 |
| `283_2021_zneni_2026-06-11.fragmenty.json` | 2026-06-11 | 2026-12-30 | 3 418 983 |

## Na co si dát pozor

- **Existuje znění od 1. 1. 2028.** Lednové znění 2027 platí jen do 31. 12. 2027, potom se mění § 36. e-Sbírka to u znění uvádí v údaji `datumUcinnostiZneniDo`, proto ho `nastroje/stahni.py` vypisuje.
- **Dva formáty téhož textu.** Soubory `.jsonl` jsou zkrácená kopie ze 17. 12. 2026, na které stojí situace výstavba sítí. Soubory `.fragmenty.json` z 29. 12. 2026 mají navíc úřední označení míst a cíle odkazů. Text obou se shoduje, liší se jen značkami pojmů, které e-Sbírka mezitím přidala.
- **Znění od 11. 6. 2026** je v archivu kvůli nálezům N3, N6 a N8: ukazuje stav před novelou č. 215/2026 Sb.
- e-Sbírka u žádné části nehlásí konflikt při skládání znění, přesto v § 230 odst. 2 chybějí slova z novely (N8).


---

[Zpět na hodnocení zákona](../README.md)
