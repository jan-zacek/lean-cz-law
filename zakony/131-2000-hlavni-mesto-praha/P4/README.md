<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P4 Důkazy: co o modelu platí vždy

**19 dokázaných vět.** Porovnání v [P2](../P2/) zkouší jen vybrané případy, věta platí pro všechny vstupy modelu. Nálezy opřené o tyto věty: N1, N2.

| Věta | Co říká |
| --- | --- |
| `rada_jde_slozit` | Kde se rada volí, tam jde vždy složit: pět členů vyhoví každému zastupitelstvu s aspoň 15 členy. |
| `devet_radnich` | Devítičlennou radu může mít jen zastupitelstvo s aspoň 27 členy. |
| `bez_urceni_bez_rady` | Městská část do 10 000 obyvatel, která počet zastupitelů neurčí včas, radu nevolí. |
| `nad_deset_tisic_rada` | Nad 10 000 obyvatel se rada volí při každém přípustném počtu zastupitelů. |
| `vetsiny_se_protinaji` | Dvě usnesení přijatá většinou všech členů mají společného hlasujícího: protichůdná usnesení neprojdou zároveň. |
| `tretina_nahoru` | Třetina všech členů je počet zaokrouhlený nahoru. |
| `rada_hmp_se_usnese` | Rada hlavního města Prahy, která své funkce vykonává, se dokáže usnést, shodnou-li se všichni její členové. |
| `rada_mc_licha` | Totéž platí pro radu městské části s lichým stanoveným počtem členů. |
| `rada_mc_suda` | Nález N1: rada se sudým stanoveným počtem a právě polovinou členů své funkce vykonává, ale usnést se nemůže, ani kdyby se všichni shodli. |
| `n1_prave_suda` | N1 obecně: rada, která vykonává funkce, se vždy dokáže usnést, právě když je stanovený počet lichý. |
| `n1_priklad` | N1 na číslech: šestičlenná rada je při 18 zastupitelích přípustná, se třemi členy trvá a neusnese se. |
| `n2_ucast` | Nález N2: majetková účast za přesně 25 000 000 Kč není vyhrazena zastupitelstvu ani radě. Jiná částka zbytková není. |
| `pary_bez_mezery` | U ostatních jednání s hranicí pro zastupitelstvo i radu žádná částka nezbývá. |
| `doVcetne_zast` | pomocný krok pro další důkazy |
| `nadHranici_zast` | pomocný krok pro další důkazy |
| `ucast_zast` | pomocný krok pro další důkazy |
| `vyssi_castka_zustava` | Co je vyhrazeno zastupitelstvu, zůstane mu vyhrazeno i při vyšší částce. |
| `mc_rada_nevyhrazeno` | Rada městské části nemá u těchto jednání nic vyhrazeno. |
| `mc_prisnejsi` | Hranice městské části nejsou nikde vyšší: co je vyhrazeno zastupitelstvu hlavního města, je ve stejné výši vyhrazeno i zastupitelstvu městské části. |

Věty jsou v [`VetyPraha.lean`](VetyPraha.lean). [`../overit.py`](../overit.py) hlídá, že projdou bez vynechaných důkazů a stojí jen na standardních axiomech Leanu.

## Meze

- Důkaz platí o modelu, ne o zákonu samotném. Že model odpovídá textu, dokládá P2.

---

[Zpět na hodnocení zákona](../README.md)
