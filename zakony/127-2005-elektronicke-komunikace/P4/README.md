<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P4 Důkazy: co o modelu platí vždy

**5 dokázaných vět.** Porovnání v [P2](../P2/) zkouší jen vybrané případy, věta platí pro všechny vstupy modelu. Nález se o ně neopírá.

| Věta | Co říká |
| --- | --- |
| `kdy_rozhoduje_obrat` | U písmene b) rozhoduje pevná částka do obratu 300 milionů Kč, u písmene c) do 500 milionů Kč. |
| `skupiny_jsou_serazene` | Skupiny jsou seřazené: co se vejde do mírnější, vejde se i do přísnější. |
| `uhrada_nejvys_1_2_pausalu` | U smlouvy na dobu určitou s měsíčním paušálem p je úhrada za předčasné ukončení nejvýš 1,2 paušálu. |
| `uhrada_priklad` | Příklad: paušál 500 Kč, zbývá 22 měsíců. Úhrada je nejvýš 550 Kč, po třech měsících nulová. |
| `zarizeni_obe_meze` | Úhrada za zařízení nepřekročí ani jeho poměrnou hodnotu, ani zbývající cenu služeb. |

Věty jsou v [`Vety127.lean`](Vety127.lean). [`../overit.py`](../overit.py) hlídá, že projdou bez vynechaných důkazů a stojí jen na standardních axiomech Leanu.

## Meze

- Důkaz platí o modelu, ne o zákonu samotném. Že model odpovídá textu, dokládá P2.

---

[Zpět na hodnocení zákona](../README.md)
