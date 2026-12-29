<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P2 Význam: říkají předpisy dohromady jednu věc?

**Ne vždy. Na čtyřech místech není zákon č. 218/2026 Sb. jednoznačný, sám o sobě nebo ve vztahu k nařízení EU a jiným zákonům.** Jde o otázky výkladu, ne o prokázané chyby.

## Nalezené problémy

| Problém | Čeho se týká | Nález |
| --- | --- | --- |
| Dvě povolení uplynutím lhůty, 60 a 30 dnů, bez pravidla o přednosti | souběh se stavebním zákonem | [č. 218 N2](../../../zakony/218-2026-site-s-velmi-vysokou-kapacitou/README.md#n2-dvě-povolení-uplynutím-lhůty-vedle-sebe) |
| Povinnost zapsat práce začíná jinou událostí než v nařízení | evidence plánovaných prací | [č. 218 N3](../../../zakony/218-2026-site-s-velmi-vysokou-kapacitou/README.md#n3-evidence-plánovaných-prací-začíná-jinou-událostí-než-v-nařízení) |
| U hranice 100 m není řečeno, zda platí pro úsek, nebo celý záměr | výjimka z evidence a koordinace | [č. 218 N4](../../../zakony/218-2026-site-s-velmi-vysokou-kapacitou/README.md#n4-u-hranice-100-metrů-chybí-jednotka-ke-které-se-vztahuje) |
| Odkaz na celý § 2i zahrnuje i pravidla o kolaudaci a územním plánu | práce bez povolení | [č. 218 N5](../../../zakony/218-2026-site-s-velmi-vysokou-kapacitou/README.md#n5-odkaz-na-celý--2i-je-příliš-široký) |

Pozorování [GIA O1](../../../zakony/eu-2024-1309-gigabitova-infrastruktura/README.md) popisuje dvě úvodní lhůty, které neběží souběžně.

## Co model posuzuje

| Otázka | Opora | Scénářů |
| --- | --- | ---: |
| Musí se práce zapsat do evidence, nebo platí výjimka do 100 m? | nařízení čl. 6/2, č. 218 § 8/3 | 10 |
| Je stavba sítě drobná, tedy bez povolení? | č. 283 § 171, příl. 1/1/a/37 a 1/2, č. 218 § 12 | 6 |
| Splňuje přípolož podmínky § 2i zákona č. 416/2009 Sb.? | č. 416 § 2i/2–3, č. 218 § 12 | 3 |
| Do kdy se zapíší stavby rozpracované před účinností zákona? | č. 218 § 19/5 | 4 |
| Kdy nejpozději zapsat práce před podáním žádosti? | nařízení čl. 6/1, č. 218 § 7/1 | 3 |
| Začíná povinnost zápisu dřív podle nařízení, nebo podle zákona? | nařízení čl. 6/1, č. 218 § 7/4 | 1 |
| Nahradí převzetí údajů ze stavebního úřadu vlastní aktualizaci? | č. 218 § 7/5, č. 218 § 8/2, č. 218 § 19/3 | 3 |
| Kdy se má za to, že stavebník od záměru upustil? | č. 218 § 8/1 | 3 |
| Lze žádost zamítnout pro nezveřejněné informace? | nařízení čl. 7/4 | 7 |
| Kdy se vadná žádost považuje za bezvadnou? | č. 218 § 9 | 6 |
| Kdy uplyne lhůta zvláštního postupu? | č. 218 § 10, č. 283 § 184/3–4 | 8 |
| Kdy uplyne lhůta zrychleného řízení? | č. 283 § 196, č. 283 § 212, č. 283 § 212a | 10 |
| Vzniklo povolení uplynutím lhůty? | č. 218 § 11/1, č. 283 § 212a/1 | 3 |
| Týká se žádost práv cesty, kde povolení mlčením nevzniká? | nařízení čl. 8/1–2 | 2 |
| Do kdy se vydá osvědčení? | č. 218 § 11/2, č. 283 § 212a/2 | 2 |
| Lze povolení ještě přezkoumat? | č. 218 § 11/3–5, č. 283 § 212a/3–5 | 7 |
| Podle čeho doběhnou stará řízení a smlouvy? | č. 218 § 19/6–7 | 3 |
| Která ze dvou úvodních lhůt skončí dřív? | nařízení čl. 7/4–5, č. 218 § 9 | 2 |
| Které cesty k povolení připadají v úvahu? | č. 218 § 10–12, č. 283 § 171, č. 283 § 212a | 4 |

Všech 87 scénářů vyšlo podle očekávání. K nim přibylo 4 374 kombinací vstupů pro evidenci, drobné stavby, souběh cest a zrychlené řízení. Přehled je ve [`vysledky.csv`](vysledky.csv), znění použitých ustanovení v [`prameny.csv`](prameny.csv).

## Meze

- Očekávané výsledky i pravidla vycházejí ze stejného čtení zákona. Shoda ukazuje, že model dělá, co má, ne že je výklad správný.
- Skutečnost, kterou nikdo neověřil, model nedomýšlí a vrátí „ověřit“.
- Pravidla nepokrývají celé zákony, jen kroky potřebné k povolení stavby sítě.
