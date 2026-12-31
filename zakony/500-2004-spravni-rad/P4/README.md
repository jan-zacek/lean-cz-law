<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P4 Důkazy: co o modelu platí vždy

**9 dokázaných vět.** Porovnání v [P2](../P2/) zkouší jen vybrané případy, věta platí pro všechny vstupy modelu. Nález se o ně neopírá.

| Věta | Co říká |
| --- | --- |
| `posun_nezkrati` | Pravidlo o víkendu a svátku lhůtu nikdy nezkrátí. |
| `posun_jen_do_pracovniho_dne` | Co je včas před posunutým koncem a je v pracovní den, bylo včas i podle neposunutého konce. |
| `odDne_roste` | Kdo začne později, neskončí dřív. Platí pro libovolný kalendář pracovních dnů. |
| `posun_a_mensi` | U lhůt „do X, nejpozději však do Y“ nezáleží na tom, zda se na pracovní den posouvá každá zvlášť, nebo až kratší z nich. |
| `vadne_pouceni_neskodi` | Vadné poučení odvolací lhůtu proti řádné nikdy nezkrátí, ať oprava přijde kdykoli po oznámení. |
| `pozdni_oprava` | Oprava poučení oznámená po 75. dni už lhůtu neprodlouží: strop 90 dnů platí i pro ni. |
| `oprava_po_lhute` | Oprava oznámená až po 90 dnech lhůtu neobnoví: konec už uplynul dřív, než oprava přišla. |
| `konec_unora` | Lhůta na měsíce z 31. ledna končí posledním dnem února. |
| `vanoce` | Vánoce: lhůta s koncem na Štědrý den 2026 končí v pondělí 28. prosince, v roce 2025 se posouvala o pět dnů na 29. prosince. |

Věty jsou v [`Vety500.lean`](Vety500.lean). [`../overit.py`](../overit.py) hlídá, že projdou bez vynechaných důkazů a stojí jen na standardních axiomech Leanu.

## Meze

- Důkaz platí o modelu, ne o zákonu samotném. Že model odpovídá textu, dokládá P2.

---

[Zpět na hodnocení zákona](../README.md)
