<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P4 Důkazy: co o modelu platí vždy

**21 dokázaných vět.** Porovnání v [P2](../P2/) zkouší jen vybrané případy, věta platí pro všechny vstupy modelu. Nálezy opřené o tyto věty: N1, N3, N4, N7, N9.

| Věta | Co říká |
| --- | --- |
| `panely_mezera` | Nález N1: za panel uvedený na trh od 13. 8. 2012 do 1. 1. 2013 platí podle zákona provozovatel elektrárny a podle směrnice výrobce. |
| `panely_jinak_shoda` | Mimo toto období se zákon a směrnice nerozcházejí: provozovatel platí právě tehdy, když směrnice výrobci povinnost neukládá. |
| `panely_spolecny_den` | Den 1. 1. 2013 patří do obou režimů zákona: platí provozovatel a výrobce zároveň skládá kauci. Jiný takový den není. |
| `ucinnost_nizsi` | Nález N3: u olova, niklkadmia a lithia zákon žádá méně než nařízení, a to v každém roce od konce roku 2025. U ostatních baterií se shodují. |
| `sber_klesajici` | Nález N4: výrobci klesá prodej, 120, 100 a 100 tun v předchozích letech a 40 tun letos. Zákonu stačí odebrat 36 tun, nařízení při stejném cíli 45 % chce 48 tun. |
| `sber_rostouci` | Nález N4 obráceně: když prodej roste ze 40 na 120 tun, chce víc zákon. |
| `sber_stejne` | Oba výpočty dají totéž, když se letos prodalo stejně jako před třemi lety a prodávalo se každý rok. |
| `cil_sberu` | Cíl 45 % v příloze č. 2 je v rozporu s nařízením až od konce roku 2027. |
| `kauce_zamcena` | Nález N7: dokud náklady na neodebrané výrobky nejsou nižší než kauce, povolit čerpání nelze. |
| `kauce_minimum` | Nález N7: kauce ve výši zákonného minima se proto nedá čerpat, dokud zbývá odebrat výrobky za víc než 20 % ročních nákladů. |
| `kauce_prizniva` | Totéž platí i při výkladu příznivém pro výrobce, kdy se od zbývajících nákladů odečte to, co se z kauce právě platí. |
| `nejmene_staci` | Minimální úroveň se počítá správně: nejmenší hmotnost stačí a o kilogram míň už ne. |
| `skok_prvniho_roku` | Výrobce elektra, který loni prodal jednu tunu a letos sto tun, musí odebrat 650 kg. Kdo loni neprodal nic, musí odebrat 65 tun. |
| `skok_u_panelu` | Dodavatel tisíce tun panelů ročně nemusí dosáhnout žádné úrovně. Přidá-li tunu jiného elektrozařízení, musí odebrat 650,65 tuny. |
| `aspon_tri_spolecnici` | Podíl nejvýš 34 % znamená, že kolektivní systém musí mít aspoň tři společníky. |
| `rezerva_obden` | § 48 odst. 4 dovoluje, aby rezerva chyběla každé druhé období bez časového omezení. |
| `rezerva_dvakrat` | Dvě období po sobě rezerva chybět nesmí. |
| `emisni_klesa` | Emisní poplatek se zvyšujícím se stupněm EURO nikdy neroste. |
| `prestupky_uplne` | Každá skutková podstata má právě jednu horní hranici pokuty a právě jedno písmeno § 126 odst. 1. |
| `prestupku_73` | Skutkových podstat je 73 a žádná se neopakuje. |
| `kdo_tresta` | Nález N9: oddělené uvádění nákladů u baterií trestá inspekce, chybějícího pověřeného zástupce Česká obchodní inspekce. |

Věty jsou v [`Vety542.lean`](Vety542.lean). [`../overit.py`](../overit.py) hlídá, že projdou bez vynechaných důkazů a stojí jen na standardních axiomech Leanu.

## Meze

- Důkaz platí o modelu, ne o zákonu samotném. Že model odpovídá textu, dokládá P2.
- Věty o předpisech EU mluví jen o číslech a datech přepsaných do modelu, ne o celých předpisech.
- Kauce se v modelu porovnává s náklady na dosud neodebrané výrobky. Jak tyto náklady odhadnout, zákon neurčuje.

---

[Zpět na hodnocení zákona](../README.md)
