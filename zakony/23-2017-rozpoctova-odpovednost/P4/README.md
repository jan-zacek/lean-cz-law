<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P4 Důkazy: co o modelu platí vždy

**6 dokázaných vět.** Porovnání v [P2](../P2/) zkouší jen vybrané případy, věta platí pro všechny vstupy modelu. Důkazy k N1, N2 jsou v situaci [hospodaření obce](../../../situace/hospodareni-obce/P4/).

| Věta | Co říká |
| --- | --- |
| `nad_60_bez_brzdy` | Hranice se počítají z různých čísel: dluh 61 % HDP s odečty 7 % HDP překročí hranici 60 %, a brzdu přitom nespustí. |
| `brzda_pri_malych_odectech` | Nad 60 % HDP platí brzda vždy, jen když odečty nepřesáhnou 5 % HDP. |
| `odecty_brzdu_vypinaji` | Vyšší odečty brzdu nikdy nespustí, jen ji mohou vypnout. |
| `hranice` | Přesně 55 % brzdu spouští, přesně 60 % povinnost podle § 16 nezakládá. |
| `krizovy_stav` | V krizovém stavu se opatření neuplatní, ať je dluh jakýkoli. Povinnosti podle § 16 se výjimka netýká. |
| `zacatek_je_mesic` | Opatření začne vždy v platném měsíci. |

Věty jsou v [`Vety23.lean`](Vety23.lean). [`../overit.py`](../overit.py) hlídá, že projdou bez vynechaných důkazů a stojí jen na standardních axiomech Leanu.

Další věty o tomto zákoně jsou v situaci [hospodaření obce](../../../situace/hospodareni-obce/P4/).

## Meze

- Důkaz platí o modelu, ne o zákonu samotném. Že model odpovídá textu, dokládá P2.

---

[Zpět na hodnocení zákona](../README.md)
