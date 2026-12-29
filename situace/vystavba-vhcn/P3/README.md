<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P3 Proces: vede každý průchod řízením k výsledku?

**Ano, slepá ulička se nenašla. V postupu podle zákona č. 218/2026 Sb. ale může včasný podnět k přezkumu přijít až po dni, do kdy se dá rozhodnout.** Zrychlené řízení podle stavebního zákona tuto mezeru nemá.

## Nalezený problém

| Problém | Rozsah v modelu | Nález |
| --- | --- | --- |
| Lhůta pro rozhodnutí běží od uplynutí lhůty pro povolení, lhůta pro podnět až od zveřejnění osvědčení | 4 384 průchodů zvláštním postupem, 0 zrychleným řízením | [č. 218 N1](../../../zakony/218-2026-site-s-velmi-vysokou-kapacitou/README.md#n1-lhůta-k-přezkumu-může-skončit-před-lhůtou-pro-podnět) |

Příklad: bezvadná žádost podaná 4. 1. 2027, osvědčení vydané 12. 3. 2027.

| Zveřejnění po | Zveřejněno | Podnět lze podat do | Rozhodnout lze do | Zbývá dnů |
| --- | --- | --- | --- | ---: |
| 0 dnech | 12. 3. 2027 | 27. 3. 2027 | 5. 5. 2027 | 39 |
| 30 dnech | 11. 4. 2027 | 26. 4. 2027 | 5. 5. 2027 | 9 |
| 39 dnech | 20. 4. 2027 | 5. 5. 2027 | 5. 5. 2027 | 0 |
| 40 dnech | 21. 4. 2027 | 6. 5. 2027 | 5. 5. 2027 | -1 |
| 45 dnech | 26. 4. 2027 | 11. 5. 2027 | 5. 5. 2027 | -6 |
| 60 dnech | 11. 5. 2027 | 26. 5. 2027 | 5. 5. 2027 | -21 |

Mezera v příkladu začíná při prodlevě 40 dnů. Podle dne podání v roce 2027 je to 36 až 44 dnů.

## Procesní trasy

Model má 94 stavů a 172 přechodů, z nich vznikne 175 různých průchodů. S různou délkou prodloužení, prodlevy zveřejnění a dnem podnětu jich je 46 807:

| Výsledek | Zvláštní postup (č. 218/2026) | Zrychlené řízení (č. 283/2021) |
| --- | ---: | ---: |
| Úřad rozhodl před posledním dnem | 36 | 36 |
| Úřad rozhodl poslední den lhůty | 36 | 36 |
| Včasný podnět, na rozhodnutí zbývá čas | 7 072 | 11 664 |
| Včasný podnět přišel v poslední možný den rozhodnutí | 208 | 0 |
| **Včasný podnět, ale rozhodnout už nelze** | 4 384 | 0 |
| Podnět přišel pozdě | 5 832 | 5 832 |
| Bez podnětu, přezkum z moci úřední zákon nepřipouští | 3 136 | 0 |
| Bez podnětu, konečná lhůta uplynula dřív než lhůta pro podnět | 2 696 | 0 |
| Bez podnětu, přezkum z moci úřední je možný | 0 | 5 832 |
| Chybí údaj, je potřeba ověřit | 4 | 0 |
| Žádost zamítnuta | 1 | 1 |

Zbývá jeden průchod pro drobnou stavbu, která povolení nepotřebuje. Průchody, ve kterých běží lhůta, jsou spočítané dvakrát: s posunem jejího konce na pracovní den a bez něj.

## Meze

- Počty popisují testovací mřížku. Neříkají, jak často situace nastane.
- Model nehodnotí nečinnost úřadu, ochranu proti ní ani soudní přezkum.
- Vyvlastnění, posuzování vlivů na životní prostředí a památková péče v grafu nejsou.
