<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P4 Důkazy: co o modelu platí vždy

**8 dokázaných vět.** Porovnání v [P2](../P2/) zkouší jen vybrané případy, věta platí pro všechny vstupy modelu. Nález se o ně neopírá.

| Věta | Co říká |
| --- | --- |
| `jedenact_pevnych_svatku` | Svátků s pevným datem je jedenáct: 1. leden stojí v zákoně dvakrát, jako státní i ostatní svátek. |
| `vyznamny_a_svatek` | Jediný významný den, který je zároveň svátkem, a není tedy pracovní, je 1. květen. |
| `velikonoce_jsou_v_nedeli` | Velikonoční neděle připadne vždy na neděli. |
| `patek_a_pondeli` | Velký pátek je proto vždy pátek a Velikonoční pondělí vždy pondělí. |
| `velikonoce_2027` | Příklad: v roce 2027 je Velký pátek 26. března a Velikonoční pondělí 29. března. |
| `nejde_zpet` | Hledání pracovního dne nikdy nejde zpět. |
| `nejblizsi` | Najde se nejbližší pracovní den: žádný dřívější ho nepředběhne. |
| `najde` | Je-li pracovní den nejvýš `k` dnů daleko, výsledek pracovním dnem opravdu je. |

Věty jsou v [`Vety245.lean`](Vety245.lean). [`../overit.py`](../overit.py) hlídá, že projdou bez vynechaných důkazů a stojí jen na standardních axiomech Leanu.

## Meze

- Důkaz platí o modelu, ne o zákonu samotném. Že model odpovídá textu, dokládá P2.

---

[Zpět na hodnocení zákona](../README.md)
