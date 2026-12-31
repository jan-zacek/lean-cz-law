<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P3 Proces: řízení a lhůty

**2 řízení jsou zapsaná jako tabulka 27 přechodů, slepá ulička v ní není.** Program prošel 19 cest od začátku do konce ([`pruchody.csv`](pruchody.csv)). U každého přechodu ověřil, že ustanovení existuje a citovaná slova v něm doslova jsou ([`prechody.csv`](prechody.csv)).

## Řízení o dotaci

| Z | Do | Kdy | Lhůta | Ustanovení |
| --- | --- | --- | --- | --- |
| výzva zveřejněna | podaná žádost | – | přístupná nejméně 30 dnů před koncem lhůty pro žádosti | § 14j odst. 1 |
| podaná žádost | **konec:** řízení zastaveno | pozdě, mimo okruh žadatelů nebo v rozporu s výzvou | – | § 14j odst. 4 |
| podaná žádost | výzva k odstranění vad | žádost má vady a výzva opravu připouští | – | § 14k odst. 1 |
| výzva k odstranění vad | **konec:** řízení zastaveno | vady trvají | – | § 14k odst. 2 |
| výzva k odstranění vad | posouzení žádosti | vady odstraněny | – | § 14k odst. 1, § 14m odst. 1 |
| podaná žádost | posouzení žádosti | žádost je bez vad | – | § 14m odst. 1 |
| posouzení žádosti | posouzení žádosti | doplnění podkladů nebo úprava žádosti | – | § 14k odst. 3, § 14k odst. 4 |
| posouzení žádosti | **konec:** řízení zastaveno | žadatel zemřel nebo zanikl | – | § 14l |
| posouzení žádosti | **konec:** dotace poskytnuta zcela | – | – | § 14m odst. 1 písm. a) |
| posouzení žádosti | zamítnuto zcela nebo zčásti | – | úplné zamítnutí nejpozději do 30 dnů od posledního poskytnutí | § 14m odst. 1, § 14n |
| zamítnuto zcela nebo zčásti | **konec:** nové rozhodnutí vyhoví | žadatel souhlasí | – | § 14p |
| zamítnuto zcela nebo zčásti | **konec:** zamítnutí platí | odvolání, rozklad ani obnova nejsou přípustné | – | § 14q odst. 2 |

## Nevyplacení a odvod

| Z | Do | Kdy | Lhůta | Ustanovení |
| --- | --- | --- | --- | --- |
| podezření na porušení podmínek | dotace nevyplacena | peníze ještě nejsou vyplacené | – | § 14e odst. 1, § 14e odst. 2 |
| dotace nevyplacena | námitky | příjemce nesouhlasí | do 15 dnů od informace | § 14e odst. 2 |
| dotace nevyplacena | **konec:** dotace se nevyplatí | námitky nepodány | – | § 14e odst. 1 |
| námitky | **konec:** dotace se nevyplatí | opatření plně oprávněné | – | § 14e odst. 4 |
| námitky | **konec:** doplacení | opatření zčásti nebo zcela neoprávněné | do pěti pracovních dnů od právní moci | § 14e odst. 4 |
| podezření na porušení podmínek | výzva k nápravě nebo vrácení | peníze už jsou vyplacené | – | § 14f odst. 1, § 14f odst. 3 |
| výzva k nápravě nebo vrácení | **konec:** kázeň porušena není | příjemce vyhověl ve lhůtě | – | § 14f odst. 2 |
| výzva k nápravě nebo vrácení | řízení finančního úřadu | příjemce nevyhověl | – | § 14f odst. 7, § 44a odst. 11 |
| řízení finančního úřadu | **konec:** odvod se neuloží | v souhrnu do 1 000 Kč | – | § 44a odst. 6 |
| řízení finančního úřadu | **konec:** odvod už nelze vyměřit | uplynula lhůta | do 10 let od 1. ledna roku po porušení | § 44a odst. 11 |
| řízení finančního úřadu | platební výměr | – | penále splatné do 30 dnů od doručení | § 44a odst. 11 |
| platební výměr | žádost o prominutí | – | nejpozději do 1 roku od právní moci | § 44a odst. 13 |
| platební výměr | **konec:** odvod a penále se platí | žádost nepodána | – | § 44a odst. 3 |
| žádost o prominutí | **konec:** prominuto zcela nebo zčásti | – | – | § 44a odst. 12 |
| žádost o prominutí | **konec:** odvod a penále se platí | žádosti nevyhověno | – | § 44a odst. 3, § 44a odst. 12 |

## Soupis lhůt

[`lhuty.csv`](lhuty.csv) uvádí 23 lhůt a dob v 16 ustanoveních znění od 1. 1. 2027, u každé i okolní text. Nejčastější: 30 dnů (4×), 10 pracovních dnů (3×), 1 roku (2×), 11 let (2×), 12 měsíců (2×).

## Meze

- Tabulka zachycuje jen hlavní trasy, ne každou odbočku. Které to jsou, vybral člověk.
- Kontrola ověřuje, že citovaná slova v zákoně stojí. Zda přechod celé pravidlo vystihuje, neověřuje.
- Lhůta zapsaná slovy v soupisu chybí a soupis neříká, od kdy lhůta běží.

---

[Zpět na hodnocení zákona](../README.md)
