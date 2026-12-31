<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P4 Důkazy: co o modelu platí vždy

**5 dokázaných vět.** Porovnání v [P2](../P2/) zkouší jen vybrané případy, věta platí pro všechny vstupy modelu. Nález se o ně neopírá.

| Věta | Co říká |
| --- | --- |
| `obrat_rozhoduje_nad_200_mil` | Procento z obratu rozhoduje teprve nad obratem 200 milionů Kč. Do něj platí pevná hranice. |
| `prvni_vyssi_pokuta` | Nad 200 milionů Kč obratu je pokuta 10 milionů a 1 Kč možná od obratu 200 000 020 Kč. |
| `vyssi_obrat_mez_nesnizi` | Co smí být uloženo menší firmě, smí být uloženo i větší. |
| `odborny_bez_rozdilu` | U autorizované osoby nerozhoduje, zda podniká: mez 250 000 Kč je stejná. |
| `prisnejsi_pokuta_kratsi_promlceni` | Neohlášený údaj o síti má proti odborné chybě nejméně čtyřicetkrát vyšší mez pokuty, ale promlčí se o dva roky dřív. |

Věty jsou v [`Vety200.lean`](Vety200.lean). [`../overit.py`](../overit.py) hlídá, že projdou bez vynechaných důkazů a stojí jen na standardních axiomech Leanu.

Další věty o tomto zákoně jsou v situaci [výstavba sítě s velmi vysokou kapacitou](../../../situace/vystavba-vhcn/P4/).

## Meze

- Důkaz platí o modelu, ne o zákonu samotném. Že model odpovídá textu, dokládá P2.

---

[Zpět na hodnocení zákona](../README.md)
