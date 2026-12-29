<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P6 Dopady: koho se to týká a o kolik?

**Simulátor hotový není.** Hotový je [návrh](NAVRH.md), kontrola na výnosech 6 254 obcí a ukázka na sedmi modelových poplatnících.

## Co zatím chybí nebo není doložené

- **Dopad na skutečné domácnosti a firmy** spočítaný není. Modeloví poplatníci jsou ilustrace, typy nemají váhy.
- **1,55 mld. Kč výnosu (7,0 %) změna sazeb nevysvětluje.** Může jít o místní koeficienty, novou výstavbu a další vlivy, rozdělené to není.
- **Složení daně je z roku 2023.** Novější podrobná daňová statistika v podkladech není.
- **Dva předpoklady nejsou doložené:** sazba daně z příjmů 21 % a plné uplatnění daně v nákladech podnikatelů.
- **S reakcí lidí a obcí** výpočet nepočítá.

## Kontrola na skutečném výnosu

|  | mld. Kč |
| --- | ---: |
| Daň 2023 podle daňové statistiky | 12,37 |
| Totéž přepočtené jen změnou sazeb od roku 2024 | 22,08 |
| Skutečný výnos obcí 2025 | 23,62 |
| Nevysvětleno | 1,55 |

## Výnos podle velikosti obce v roce 2025

| Počet obyvatel | Obcí | Výnos (mld. Kč) | Kč na obyvatele |
| --- | ---: | ---: | ---: |
| do 1 000 | 4 718 | 4,93 | 2 719 |
| 1 001–6 000 | 1 313 | 6,01 | 2 164 |
| 6 001–10 000 | 91 | 1,44 | 2 063 |
| 10 001–25 000 | 94 | 3,10 | 2 044 |
| 25 001–50 000 | 20 | 1,61 | 2 130 |
| nad 50 000 bez Prahy | 17 | 3,81 | 1 957 |
| Praha | 1 | 2,72 | 1 934 |

Výnos jednotlivých obcí má [`vynos_podle_obci_2025.csv`](vynos_podle_obci_2025.csv).

## Co by udělal inflační koeficient 1,1

| Rozpočet | Změna (mld. Kč) |
| --- | ---: |
| Obce, výnos daně | +1,99 |
| Stát, nižší daň z příjmů | −0,14 |
| Kraje a obce, nižší podíl na dani z příjmů | −0,08 |

Z částky pro obce by asi 1,03 mld. Kč zaplatili podnikatelé. Jde o hrubý odhad bez reakce poplatníků. Přímý dopad na státní rozpočet je nula, celý výnos patří obcím.

Dopad na modelové poplatníky je v [závěrečné zprávě](../README.md#modeloví-poplatníci-kč-ročně) a v [`modelovi_poplatnici.csv`](modelovi_poplatnici.csv).

## Soubory

| Soubor | Co v něm je |
|---|---|
| [`NAVRH.md`](NAVRH.md) | návrh simulátoru, zdroje dat a podmínka, kdy je hotový |
| [`kalibrace.json`](kalibrace.json) | výsledky kontroly a otisky vstupních dat |
| [`vynos_podle_obci_2025.csv`](vynos_podle_obci_2025.csv) | výnos daně po obcích |
| [`modelovi_poplatnici.csv`](modelovi_poplatnici.csv) | sedm typů poplatníků, čtyři scénáře |
| [`kalibrace.py`](kalibrace.py) | kontrola na výnosech, potřebuje data mimo repozitář |
| [`domacnosti.py`](domacnosti.py) | výpočet modelových poplatníků jádrem v Leanu |

---

[Zpět na závěrečnou zprávu](../README.md)
