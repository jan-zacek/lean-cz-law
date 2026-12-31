<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P4 Důkazy: co o modelu platí vždy

**9 dokázaných vět.** Porovnání v [P2](../P2/) zkouší jen vybrané případy, věta platí pro všechny vstupy modelu. Nálezy opřené o tyto věty: N1.

| Věta | Co říká |
| --- | --- |
| `penale_nejvys_odvod` | Penále nikdy nepřekročí odvod. |
| `stejne_penale` | Sazba i strop penále jsou u státní dotace stejné jako u dotace od obce nebo kraje. |
| `stat_neni_mirnejsi` | Co se uloží u dotace od obce, vyměří se i u dotace od státu. |
| `prah_se_lisi` | Obráceně to neplatí: penále 1 000 Kč z odvodu 100 000 Kč za 25 dnů se u státní dotace vyměří, u obecní neuloží. |
| `penale_bez_odvodu` | Odvod ve výši 501 až 1 000 Kč by na penále dosáhnout mohl, samotný odvod se ale neuloží. |
| `n1_pomer_vykladu` | Nález N1: po m měsících provizoria je překročení podle prvního výkladu 12/m krát větší než podle druhého. |
| `n1_shoda_po_roce` | Oba výklady dají totéž až po celém roce provizoria. |
| `n1_priklad` | N1 na čísle: rozpočet 1 200 miliard Kč, dva měsíce provizoria, 120 proti 20 miliardám Kč. |
| `provizorium_se_scita` | Nevyčerpaný měsíc provizoria nepropadá: co se vešlo do m měsíců, vejde se i do delšího období. |

Věty jsou v [`Vety218.lean`](Vety218.lean). [`../overit.py`](../overit.py) hlídá, že projdou bez vynechaných důkazů a stojí jen na standardních axiomech Leanu.

## Meze

- Důkaz platí o modelu, ne o zákonu samotném. Že model odpovídá textu, dokládá P2.

---

[Zpět na hodnocení zákona](../README.md)
