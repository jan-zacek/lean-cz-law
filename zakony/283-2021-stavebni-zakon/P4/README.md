<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P4 Důkazy: co o modelu platí vždy

**8 dokázaných vět.** Porovnání v [P2](../P2/) zkouší jen vybrané případy, věta platí pro všechny vstupy modelu. Nález se o ně neopírá.

| Věta | Co říká |
| --- | --- |
| `pozemek_dvakrat` | Drobná stavba potřebuje pozemek aspoň dvakrát větší, než je její zastavěná plocha: na 60 m² je to nejméně 120 m². |
| `o6_chybi_odstup` | O6: komu chybí jen odstup od hranice, ten má stavbu jednoduchou. |
| `o6_chybi_vsak` | O6: komu chybí jen vsakování, tomu žádná ze tří modelovaných položek druh stavby neurčí. |
| `o6_priklad` | O6 příklad: garáž 40 m² na pozemku 400 m². S odstupem 1 m a vsakem 200 m² je jednoduchá, s odstupem 2 m a vsakem 199 m² určená není. |
| `bydleni_neni_drobne` | Stavba pro bydlení není podle těchto položek nikdy drobná, i kdyby měla jen pár metrů. |
| `lhuta_meze` | Úřad má na rozhodnutí nejméně 30 a nejvýš 120 dnů. |
| `jednoducha_muze_trvat_dele` | Jednoduchá stavba s velkým počtem účastníků může trvat déle než ostatní stavba bez prodloužení. |
| `platnost_nejvys` | Povolení neplatí před zahájením stavby bez prodloužení nikdy déle než 7 let. |

Věty jsou v [`Vety283.lean`](Vety283.lean). [`../overit.py`](../overit.py) hlídá, že projdou bez vynechaných důkazů a stojí jen na standardních axiomech Leanu.

Další věty o tomto zákoně jsou v situaci [výstavba sítě s velmi vysokou kapacitou](../../../situace/vystavba-vhcn/P4/).

## Meze

- Důkaz platí o modelu, ne o zákonu samotném. Že model odpovídá textu, dokládá P2.

---

[Zpět na hodnocení zákona](../README.md)
