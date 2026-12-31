<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P4 Důkazy: co o modelu platí vždy

**5 dokázaných vět.** Porovnání v [P2](../P2/) zkouší jen vybrané případy, věta platí pro všechny vstupy modelu. Nález se o ně neopírá.

| Věta | Co říká |
| --- | --- |
| `kdy_je_pole_drazsi` | Skok, který ze zákona plyne: vlastník obyčejného pozemku dostane víc než vlastník stavebního, jakmile je cena podle posudku aspoň nad třemi šestnáctinami (18,75 %) ceny stavebního pozemku. |
| `priklad` | Příklad: pozemek za 1 000 000 Kč. Nestavební se vykoupí za 8 000 000 Kč, stavební za 1 500 000 Kč. |
| `pomer` | Při stejném posudku dostane vlastník nestavebního pozemku vždy víc než pětinásobek. |
| `jednani_nezdrzi` | Kdo začne jednat do 31 dnů od doručení návrhu, o žádost o vyvlastnění se tím nezdrží. |
| `pozdni_jednani` | Později zahájené jednání posouvá žádost den za den. |

Věty jsou v [`Vety416.lean`](Vety416.lean). [`../overit.py`](../overit.py) hlídá, že projdou bez vynechaných důkazů a stojí jen na standardních axiomech Leanu.

Další věty o tomto zákoně jsou v situaci [výstavba sítě s velmi vysokou kapacitou](../../../situace/vystavba-vhcn/P4/).

## Meze

- Důkaz platí o modelu, ne o zákonu samotném. Že model odpovídá textu, dokládá P2.

---

[Zpět na hodnocení zákona](../README.md)
