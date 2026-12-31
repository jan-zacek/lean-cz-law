<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P3 Proces: řízení a lhůty

**2 řízení jsou zapsaná jako tabulka 29 přechodů, slepá ulička v ní není.** Program prošel 37 cest od začátku do konce ([`pruchody.csv`](pruchody.csv)). U každého přechodu ověřil, že ustanovení existuje a citovaná slova v něm doslova jsou ([`prechody.csv`](prechody.csv)).

## Návrh zákona

| Z | Do | Kdy | Lhůta | Ustanovení |
| --- | --- | --- | --- | --- |
| návrh předložen předsedovi | stanovisko vlády | navrhovatelem není vláda | do 30 dnů od doručení žádosti | § 87 odst. 2 |
| návrh předložen předsedovi | organizační výbor | navrhovatelem je vláda | – | § 87 odst. 1 |
| stanovisko vlády | organizační výbor | vláda se vyjádřila, nebo lhůta uplynula | – | § 88 odst. 1 |
| organizační výbor | první čtení | výbor doporučí zařazení, jinak rozhodne předseda | do 15 dnů | § 88 odst. 1, § 88 odst. 3 |
| první čtení | Senát | souhlas už v prvním čtení, bez námitky dvou klubů nebo 50 poslanců | – | § 90 odst. 3, § 90 odst. 6, § 97 odst. 1 |
| první čtení | **konec:** vráceno navrhovateli | – | – | § 90 odst. 7 |
| první čtení | **konec:** návrh zamítnut | – | – | § 90 odst. 7 |
| první čtení | projednání ve výboru | přikázáno výboru | 60 dnů, zkrátit až o 30 dnů, prodloužit až o 20 dnů | § 90 odst. 7, § 91 |
| projednání ve výboru | druhé čtení | usnesení výboru doručeno poslancům | nejméně 24 hodin předem | § 92 odst. 2, § 93 odst. 1 |
| druhé čtení | projednání ve výboru | vráceno garančnímu výboru | – | § 93 odst. 2, § 94 odst. 3 |
| druhé čtení | třetí čtení | souhrn pozměňovacích návrhů doručen | nejdříve za 14 dnů, zkrátit nejvýše na 7 dnů | § 95 odst. 1 |
| třetí čtení | druhé čtení | opakování druhého čtení | – | § 95 odst. 2 |
| třetí čtení | **konec:** návrh zamítnut | – | – | § 95 odst. 3 |
| třetí čtení | Senát | Sněmovna vyslovila souhlas | – | § 95 odst. 3, § 97 odst. 1 |
| Senát | prezident | schváleno, Senát se nezabývá, nebo se neusnesl | do 30 dnů | § 97 odst. 2, § 98 odst. 1 |
| Senát | nové hlasování Sněmovny | Senát zamítl nebo vrátil | nejdříve za deset dnů | § 97 odst. 3, § 97 odst. 4 |
| nové hlasování Sněmovny | prezident | přijato ve znění Senátu, nebo nadpoloviční většinou všech poslanců | – | § 97 odst. 3, § 97 odst. 4, § 97 odst. 5 |
| nové hlasování Sněmovny | **konec:** zákon nepřijat | většina chybí | – | § 97 odst. 5 |
| prezident | **konec:** zákon se vyhlásí | prezident zákon nevrátí | do 15 dnů | § 98 odst. 2 |
| prezident | hlasování o vráceném zákoně | prezident zákon vrátí | do 15 dnů, hlasuje se nejdříve za deset dnů | § 98 odst. 2 |
| hlasování o vráceném zákoně | **konec:** zákon se vyhlásí | nadpoloviční většina všech poslanců | – | § 98 odst. 2 |
| hlasování o vráceném zákoně | **konec:** zákon nepřijat | většina chybí | – | § 98 odst. 2 |

## Obsazení výboru

| Z | Do | Kdy | Lhůta | Ustanovení |
| --- | --- | --- | --- | --- |
| návrhy klubů | výpočet míst | – | nejpozději 24 hodin přede dnem volby | příloha č. 2 čl. 5 bod 3 |
| výpočet míst | výpočet míst | nelze rozhodnout, výbor se zvětší o 1 | – | příloha č. 2 čl. 5 bod 5 |
| výpočet míst | hlasování Sněmovny | místa přidělena | – | příloha č. 2 čl. 5 bod 7 |
| hlasování Sněmovny | **konec:** výbor ustaven | – | – | příloha č. 2 čl. 5 bod 7 |
| hlasování Sněmovny | nový návrh | návrh nepotvrzen | – | příloha č. 2 čl. 5 bod 7 |
| nový návrh | **konec:** výbor ustaven | – | – | příloha č. 2 čl. 5 bod 7 |
| nový návrh | **konec:** schůze přerušena | ani nový návrh nepotvrzen, zákon další krok neurčuje | – | příloha č. 2 čl. 5 bod 8 |

## Soupis lhůt

[`lhuty.csv`](lhuty.csv) uvádí 72 lhůt a dob v 40 ustanoveních znění od 15. 9. 2026, u každé i okolní text. Nejčastější: 24 hodin (15×), 30 dnů (14×), 15 dnů (7×), 00 hodin (4×), 14 dnů (3×).

## Meze

- Tabulka zachycuje jen hlavní trasy, ne každou odbočku. Které to jsou, vybral člověk.
- Kontrola ověřuje, že citovaná slova v zákoně stojí. Zda přechod celé pravidlo vystihuje, neověřuje.
- Lhůta zapsaná slovy v soupisu chybí a soupis neříká, od kdy lhůta běží.

---

[Zpět na hodnocení zákona](../README.md)
