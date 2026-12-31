<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P4 Důkazy: co o modelu platí vždy

**7 dokázaných vět.** Porovnání v [P2](../P2/) zkouší jen vybrané případy, věta platí pro všechny vstupy modelu. Nález se o ně neopírá.

| Věta | Co říká |
| --- | --- |
| `penale_nejvys_odvod` | Penále nikdy nepřekročí odvod. |
| `strop_po_2500_dnech` | Penále dosáhne výše odvodu právě po 2 500 dnech prodlení, tedy za necelých sedm let, bez ohledu na částku. |
| `penale_roste` | Delší prodlení penále nikdy nesníží. |
| `bez_odvodu_bez_penale` | Kdo nemá odvod, nemá ani penále: u odvodu do 1 000 Kč se penále neuloží po libovolně dlouhé době. |
| `skok_odvodu` | Skok, který plyne ze zákona: odvod 1 000 Kč se neuloží, odvod 1 001 Kč se uloží celý. |
| `skok_penale` | Totéž u penále: při odvodu 100 000 Kč se po 25 dnech neuloží nic, po 26 dnech celých 1 040 Kč. |
| `fond_odmen_mez` | Fond odměn: o tom, která z obou mezí platí, rozhoduje, zda je zlepšený výsledek větší než polovina objemu platů. |

Věty jsou v [`Vety250.lean`](Vety250.lean). [`../overit.py`](../overit.py) hlídá, že projdou bez vynechaných důkazů a stojí jen na standardních axiomech Leanu.

## Meze

- Důkaz platí o modelu, ne o zákonu samotném. Že model odpovídá textu, dokládá P2.

---

[Zpět na hodnocení zákona](../README.md)
