<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P4 Důkazy: co o modelu platí vždy

**14 dokázaných vět.** Porovnání v [P2](../P2/) zkouší jen vybrané případy, věta platí pro všechny vstupy modelu. Nálezy opřené o tyto věty: N1.

| Věta | Co říká |
| --- | --- |
| `rozklad` | pomocný krok pro další důkazy |
| `soucet` | Součet přidělených míst a zbytků odpovídá počtu poslanců v klubech. |
| `nejvys_jedno_navic` | Při prvním dělení se nerozdělí víc než jedno místo navíc. |
| `nula_v_souctu` | pomocný krok pro další důkazy |
| `n1_prebyva_jen_beze_zbytku` | Nález N1: jedno místo přebývá, jen když jsou všechny zbytky nulové. Pravidlo o nejmenším zbytku tak klub nikdy neurčí. |
| `n1_priklad` | N1 na čísle: výbor o 19 členech a kluby se 100, 60 a 40 členy. Rozdělí se 20 míst a zákon neříká, komu jedno vzít. |
| `n1_vybor_se_zvetsi` | Podle písmene d) by tentýž výbor měl 20 členů, ne 19. |
| `zbytky_pod` | pomocný krok pro další důkazy |
| `zbylych_mist_je_malo` | Jsou-li všichni poslanci v klubech, zbylých míst je méně než klubů: žádný klub nedostane ze zbytků víc než jedno. |
| `nezarazeni_a_malo_klubu` | S nezařazenými poslanci to neplatí: dva kluby po 50 členech nedokážou obsadit výbor o 19 místech, ani když se zvětšuje. |
| `nejmene_34_hlasu` | K přijetí běžného usnesení stačí 34 hlasů, méně nikdy. |
| `hlasu_34_staci` | pomocný krok pro další důkazy |
| `hranice_vetsin` | Hranice většin: 101 ze všech, 120 u ústavního zákona. |
| `ustavni_splni_vse` | Tři pětiny všech splňují i obě nižší většiny. |

Věty jsou v [`Vety90.lean`](Vety90.lean). [`../overit.py`](../overit.py) hlídá, že projdou bez vynechaných důkazů a stojí jen na standardních axiomech Leanu.

## Meze

- Důkaz platí o modelu, ne o zákonu samotném. Že model odpovídá textu, dokládá P2.

---

[Zpět na hodnocení zákona](../README.md)
