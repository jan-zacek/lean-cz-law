<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P4 Důkazy: co platí pro všechny vstupy?

**Mezera ve lhůtách není náhoda jednoho kalendáře. Lean dokazuje přesnou podmínku, kdy vznikne, a také to, že lhůta počítaná od zveřejnění ji mít nemůže.** Všech 46 vět prošlo jen se standardními axiomy, 11 z nich žádný axiom nepotřebuje.

## K čemu se důkazy vztahují

| Věta | Co říká | Platí pro |
| --- | --- | --- |
| [`threshold`](VystavbaVhcn/Lhuty.lean) | Mezera vznikne právě tehdy, když prodleva zveřejnění překročí mez danou lhůtami | libovolné lhůty |
| [`sharp`](VystavbaVhcn/Lhuty.lean) | Tato mez je přesná, o den kratší prodleva mezeru nezpůsobí | libovolné lhůty |
| [`exclusion`](VystavbaVhcn/Lhuty.lean) | Po vydaném rozhodnutí už povolení uplynutím lhůty vzniknout nemůže | libovolný průchod |
| [`overlap`](VystavbaVhcn/Lhuty.lean) | Pořadí dvou úvodních lhůt závisí jen na odstupu podání a obdržení | libovolný den |
| [`publication_based`](VystavbaVhcn/Protipriklad.lean) | Lhůta od zveřejnění dlouhá aspoň 15 dnů mezeru mít nemůže | libovolný den |
| [`no_gap_through_39`](VystavbaVhcn/Protipriklad.lean) | V příkladu z ledna 2027 do 39 dnů mezera není | příklad |
| [`first_gap`](VystavbaVhcn/Protipriklad.lean) | Při 40 dnech už je | příklad |
| [`counterexample`](VystavbaVhcn/Protipriklad.lean) | Tvrzení „každý včasný podnět přijde dřív, než skončí lhůta pro rozhodnutí“ neplatí | protipříklad |
| [`duplicate_2n`](VystavbaVhcn/Protipriklad.lean) | Odkaz na zdvojený odstavec nemá jednoznačný cíl | protipříklad |
| [`splitCounterexample`](VystavbaVhcn/Pravidla.lean) | Tři úseky po 80 m výjimku mají, 240 m vcelku ne | protipříklad |
| [`differentReview`](VystavbaVhcn/Pravidla.lean) | Bez podnětu lze přezkoumat jen povolení ze zrychleného řízení | porovnání zákonů |
| [`acyclic`](VystavbaVhcn/Graf.lean) | Řízení se nemůže zacyklit | celý graf |
| [`shortest`](VystavbaVhcn/Graf.lean) | K mezeře vede nejkratší cesta o devíti krocích | celý graf |

Nejdůležitější věty patří k nálezu [č. 218 N1](../../../zakony/218-2026-site-s-velmi-vysokou-kapacitou/README.md#n1-lhůta-k-přezkumu-může-skončit-před-lhůtou-pro-podnět). Zbylé věty jsou pomocné.

Pokud se konec lhůty posouvá na pracovní den, předpokládají první dvě věty, že konečná lhůta sama na pracovní den připadne.

## Porovnání s Pythonem

Stejné lhůty počítá zvlášť Lean a zvlášť Python. Výsledky se porovnávají řádek po řádku a shodují se všechny:

| Co se porovnává | Řádků |
| --- | ---: |
| Pracovní dny a posuny lhůt | 720 |
| Kalendář roku 2027 | 730 |
| Souběh úvodních lhůt | 10 950 |
| Průchody řízením | 46 807 |
| **Celkem** | **59 207** |

## Meze

- Lean dokazuje vlastnosti modelu. Že model správně čte zákon, dokázat neumí.
- Lean i Python vycházejí ze stejného výkladu. Shoda vylučuje chybu ve výpočtu, ne ve výkladu.
- Věta o dělení trasy je jen počet. Zda se dělení připouští, je otázka výkladu.
