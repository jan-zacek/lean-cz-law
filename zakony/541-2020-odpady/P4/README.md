<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P4 Důkazy: co o modelu platí vždy

**25 dokázaných vět.** Porovnání v [P2](../P2/) zkouší jen vybrané případy, věta platí pro všechny vstupy modelu. Nálezy opřené o tyto věty: N3, N4, N5, N7.

| Věta | Co říká |
| --- | --- |
| `podil_do_sta` | Podíl obce na výnosu nikdy nepřesáhne 100 %. |
| `vynos_je_cely` | Rozdělení výnosu nic neztratí: obec a fond dostanou dohromady přesně 100 % poplatku, ať je rok a skladba odpadu jakákoli. |
| `obci_z_tuny` | Obec se skládkou dostane z tuny využitelného odpadu rok od roku stejně nebo méně: 480 Kč v roce 2021, 408 Kč v roce 2027 a 370 Kč od roku 2029, i když sazba roste. |
| `dva_zaklady_nebezpecny` | Nález N3: odpad, který je nebezpečný a zároveň vymezený v § 40 odst. 1, patří podle slov zákona do dvou dílčích základů. |
| `dva_zaklady_technologicky` | Nález N3: totéž platí pro vybraný technologický odpad, který je zároveň účelně recyklovatelný. |
| `sazby_prekryvu` | Nález N3: poplatek za jednu tunu takového odpadu v roce 2027 v korunách. Technologický vychází na 45, 1 700 nebo 1 745 Kč, nebezpečný na 1 700, 2 000 nebo 3 700 Kč. |
| `zaklad_vzdy_je` | Každý odpad aspoň do jednoho dílčího základu patří, mezera v § 106 odst. 1 není. |
| `prekryv_jen_tady` | Dva a víc dílčích základů může mít jen odpad podle § 40 odst. 1, technologický nebo azbestový. Ostatní odpad má základ právě jeden. |
| `osvobozeni_2500` | Nález N4: skládka uloží 10 000 tun, z toho 3 000 tun technologického materiálu. Osvobozeno je 2 500 tun. |
| `osvobozeni_dva_vysledky` | Nález N4: materiál tvoří 1 000 tun nebezpečného a 2 000 tun zbytkového odpadu. Podle toho, které tuny se osvobodí, vyjde za stejný materiál v roce 2027 poplatek 300 000 Kč, nebo 1 000 000 Kč. |
| `stejna_sazba_bez_rozdilu` | Nálezu N4 se vyhne materiál jedné sazby: u něj na výběru osvobozených tun nezáleží. |
| `cerpani_po_castech` | Roční množství obce se dá čerpat po čtvrtletích: výsledek nezávisí na tom, jak se uložený odpad rozdělí mezi vyúčtování. |
| `sleva_bez_skoku` | Překročení ročního množství není skok: každý další kilogram stojí obec buď sazbu 500 Kč za tunu, nebo sazbu za využitelný odpad. Nižší sazba se nikdy neztrácí zpětně. |
| `sleva_konci` | Od roku 2030 nižší sazba pro komunální odpad obce neplatí. |
| `oddeleni` | Oddělení části obce nikdy nepřidá obyvatele: součet obou obcí nepřevýší původní počet a zaokrouhlením dolů ztratí nejvýš jednoho. |
| `mezera_10_tun` | Nález N7: přesně při 10 tunách odpadu ze zdravotní péče ročně zákon neukládá ani odbornou osobu, ani školení. Je to jediné takové množství. |
| `stanovisko_vcas_bez_svatku` | Bez svátků a při doručení žádosti v den odeslání skončí lhůta inspekce nejpozději pátý den, tedy ne později než doba pro domněnku. Platí pro každý den v týdnu. |
| `domnenka_predbehne` | Nález N5: žádost odeslaná ve čtvrtek (den 3) a doručená v pátek. Inspekce má čas do středy (den 9), ale pět dnů od odeslání uplyne už v úterý (den 8). |
| `domnenka_predbehne_svatek` | Nález N5: stačí i jediný svátek. Žádost odeslaná a doručená ve čtvrtek, pondělí je svátek: inspekce má čas do středy, pět dnů uplyne v úterý. |
| `zaruka_tvar` | Finanční záruka je vždy celý násobek tisíce a nejméně 10 000 Kč. |
| `zaruka_kryje` | Finanční záruka nikdy nepokryje méně, než kolik vychází ze vzorce. Obě strany jsou vynásobené 10 000 000. |
| `pokuta_prave_jedna` | Každý přestupek z § 117 až 122 má právě jednu horní hranici pokuty. |
| `urad_prave_jeden` | Každý přestupek z § 117 až 122 má v § 123 právě jedno písmeno, které určuje příslušný úřad. |
| `pocet_prestupku` | Počet skutkových podstat § 117 až 122, když se body počítají zvlášť. Žádná se neopakuje. |
| `deleni_je_cele` | Tam, kde § 124 dělení pokuty určuje, se rozdělí celá. |

Věty jsou v [`Vety541.lean`](Vety541.lean). [`../overit.py`](../overit.py) hlídá, že projdou bez vynechaných důkazů a stojí jen na standardních axiomech Leanu.

## Meze

- Důkaz platí o modelu, ne o zákonu samotném. Že model odpovídá textu, dokládá P2.
- Věty o překryvu sazeb mluví o popisech v § 106 čtených doslova. Neříkají, který výklad je správný.
- Lhůta tří pracovních dnů se v modelu počítá ode dne po doručení a pět dnů ode dne po odeslání.

---

[Zpět na hodnocení zákona](../README.md)
