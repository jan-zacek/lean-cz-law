<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P3 Proces: řízení a lhůty

**3 řízení jsou zapsaná jako tabulka 20 přechodů, slepá ulička v ní není.** Program prošel 12 cest od začátku do konce ([`pruchody.csv`](pruchody.csv)). U každého přechodu ověřil, že ustanovení existuje a citovaná slova v něm doslova jsou ([`prechody.csv`](prechody.csv)).

## Zasedání zastupitelstva

| Z | Do | Kdy | Lhůta | Ustanovení |
| --- | --- | --- | --- | --- |
| potřeba zasedání | svolané zasedání | svolává primátor | nejméně jednou za 3 měsíce | § 60 odst. 1 |
| potřeba zasedání | žádost členů | žádá třetina všech členů | – | § 60 odst. 2 |
| žádost členů | svolané zasedání | – | nejpozději do 21 dnů od doručení | § 60 odst. 2 |
| svolané zasedání | zahájené zasedání | informace na úřední desce | nejméně 7 dní předem, v mimořádné situaci 2 dnů | § 60 odst. 3 |
| zahájené zasedání | svolané zasedání | zastupitelstvo není usnášeníschopné, náhradní zasedání | nejpozději do 21 dnů | § 60 odst. 6 |
| zahájené zasedání | hlasování | přítomná nadpoloviční většina | – | § 60 odst. 6 |
| hlasování | **konec:** usnesení přijato | souhlas nadpoloviční většiny všech členů | – | § 62 |
| hlasování | **konec:** usnesení nepřijato | souhlasů je méně | – | § 62 |

## Převod nemovitosti

| Z | Do | Kdy | Lhůta | Ustanovení |
| --- | --- | --- | --- | --- |
| záměr prodat nebo pronajmout | zveřejněný záměr | – | nejméně 15 dnů před schválením | § 36 odst. 1 |
| záměr prodat nebo pronajmout | schválené jednání bez záměru | výjimka: byty, krátká doba, vlastní organizace | kratší než 30 dnů | § 36 odst. 3 |
| záměr prodat nebo pronajmout | **konec:** jednání je neplatné | záměr nezveřejněn, ač měl být | – | § 36 odst. 1 |
| zveřejněný záměr | cena | schváleno | – | § 36 odst. 2 |
| schválené jednání bez záměru | cena | – | – | § 36 odst. 2 |
| cena | **konec:** platné jednání | cena obvyklá, nebo nižší a zdůvodněná | – | § 36 odst. 2 |
| cena | **konec:** jednání je neplatné | nižší cena bez zdůvodnění | – | § 36 odst. 2 |

## Rada městské části

| Z | Do | Kdy | Lhůta | Ustanovení |
| --- | --- | --- | --- | --- |
| pokles počtu radních | **konec:** rada je doplněna | doplněno na nejbližším zasedání aspoň na polovinu | – | § 96 odst. 1 |
| pokles počtu radních | funkce rady vykonává zastupitelstvo | nedoplněno, zbývá méně než polovina | – | § 96 odst. 1 |
| funkce rady vykonává zastupitelstvo | úkoly svěřené starostovi | – | – | § 96 odst. 1 |
| funkce rady vykonává zastupitelstvo | **konec:** rada je doplněna | – | – | § 96 odst. 1 |
| úkoly svěřené starostovi | **konec:** rada je doplněna | – | – | § 96 odst. 1 |

## Soupis lhůt

[`lhuty.csv`](lhuty.csv) uvádí 65 lhůt a dob v 34 ustanoveních znění od 1. 1. 2027, u každé i okolní text. Nejčastější: 15 dnů (13×), 30 dnů (12×), 60 dnů (10×), 18 let (4×), 18 měsíců (3×).

## Meze

- Tabulka zachycuje jen hlavní trasy, ne každou odbočku. Které to jsou, vybral člověk.
- Kontrola ověřuje, že citovaná slova v zákoně stojí. Zda přechod celé pravidlo vystihuje, neověřuje.
- Lhůta zapsaná slovy v soupisu chybí a soupis neříká, od kdy lhůta běží.

---

[Zpět na hodnocení zákona](../README.md)
