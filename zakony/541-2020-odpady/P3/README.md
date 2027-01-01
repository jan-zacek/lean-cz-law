<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# P3 Proces: řízení a lhůty

**5 řízení je zapsaných jako tabulka 38 přechodů, slepá ulička v ní není.** Program prošel 20 cest od začátku do konce ([`pruchody.csv`](pruchody.csv)). U každého přechodu ověřil, že ustanovení existuje a citovaná slova v něm doslova jsou ([`prechody.csv`](prechody.csv)).

## Poplatek za ukládání odpadů

| Z | Do | Kdy | Lhůta | Ustanovení |
| --- | --- | --- | --- | --- |
| odpad uložený na skládku | vybraný poplatek | odpad je v první fázi provozu skládky a není osvobozený | – | § 104 odst. 1, § 112 odst. 2 |
| odpad uložený na skládku | **konec:** bez poplatku | následky krizové situace nebo technologický materiál do 25 % | – | § 105 odst. 1, § 105 odst. 2 |
| vybraný poplatek | podané vyúčtování | skončí kalendářní čtvrtletí | 25 dnů po uplynutí období | § 109, § 113 odst. 2 |
| podané vyúčtování | platební výměr | vydává fond | 30 dnů od podání vyúčtování | § 111 odst. 3 |
| platební výměr | **konec:** zaplaceno | výměr nabyl právní moci | třicátý den od právní moci | § 114 |
| platební výměr | nedoplatek | poplatek není zaplacený včas | – | § 115 |
| nedoplatek | **konec:** zaplaceno | platí se i úrok z prodlení | – | § 115 |

## Povolení provozu zařízení

| Z | Do | Kdy | Lhůta | Ustanovení |
| --- | --- | --- | --- | --- |
| žádost o povolení | povolení vydané | zařízení určené pro nakládání s odpady, stanovisko hygienické stanice je přiložené | – | § 21 odst. 2, § 22 odst. 3 |
| žádost o povolení | **konec:** provoz bez povolení | zařízení v příloze č. 4 nebo malé zařízení | – | § 21 odst. 3 |
| povolení vydané | povolení vykonatelné | právní moc kolaudace, pokud ji stavební zákon vyžaduje | – | § 22 odst. 5 |
| povolení vykonatelné | zpráva o revizi | zařízení není mobilní | 6 let od právní moci | § 23 odst. 1 |
| povolení vykonatelné | **konec:** povolení zaniklo | zpráva o revizi není předložená | 6 let od právní moci | § 23 odst. 1 |
| povolení vykonatelné | **konec:** povolení zaniklo | mobilní zařízení, doba uplynula a žádost o prodloužení není | 6 let | § 22 odst. 1, § 25 odst. 3 |
| povolení vykonatelné | žádost o prodloužení | mobilní zařízení | 6 měsíců před koncem | § 22 odst. 1 |
| žádost o prodloužení | **konec:** povolení prodloužené | povolení do rozhodnutí nezaniká | – | § 22 odst. 1 |
| povolení vykonatelné | **konec:** povolení zrušené | opakované porušení povinností | – | § 25 odst. 2 |
| zpráva o revizi | povolení vykonatelné | důvody ke změně nejsou, běží nová lhůta | – | § 23 odst. 3 |
| zpráva o revizi | výzva k doplnění | jsou důvody ke změně a žádost o ni chybí | – | § 23 odst. 2 |
| zpráva o revizi | **konec:** povolení zrušené | jsou důvody ke zrušení | – | § 23 odst. 2 |
| výzva k doplnění | povolení vykonatelné | doplněno, povolení se změní | – | § 25 odst. 1 |
| výzva k doplnění | **konec:** povolení zrušené | nedoplněno | – | § 23 odst. 2 |

## Stanovisko pro celní úřad

| Z | Do | Kdy | Lhůta | Ustanovení |
| --- | --- | --- | --- | --- |
| pochybnost, zda je zboží odpadem | žádost odeslaná inspekci | – | – | § 142 odst. 2 |
| žádost odeslaná inspekci | žádost doručená inspekci | – | – | § 142 odst. 2 |
| žádost doručená inspekci | **konec:** stanovisko vydané | lhůtu může celní úřad prodloužit | 3 pracovních dnů od doručení | § 142 odst. 2 |
| žádost odeslaná inspekci | **konec:** zboží není odpadem | stanovisko nedorazilo (nález N5) | 5 dnů od odeslání | § 142 odst. 3 |
| žádost doručená inspekci | **konec:** zboží není odpadem | stanovisko nedorazilo (nález N5) | 5 dnů od odeslání | § 142 odst. 3 |

## Nezákonně soustředěný odpad

| Z | Do | Kdy | Lhůta | Ustanovení |
| --- | --- | --- | --- | --- |
| zjištěný odpad | zjišťování vlastníka | oznámí vlastník pozemku nebo se úřad dozví jinak | – | § 14 odst. 2, § 14 odst. 3 |
| zjišťování vlastníka | **konec:** odpad předaný | vlastník odpadu je známý | – | § 14 odst. 1 |
| zjišťování vlastníka | výzva vlastníkovi pozemku | odpovědnou osobu nelze zjistit nebo zanikla | – | § 14 odst. 4 |
| výzva vlastníkovi pozemku | **konec:** odpad předaný | vlastník pozemku vyhověl, lhůta může být delší | 30 dnů od doručení výzvy | § 14 odst. 4 |
| výzva vlastníkovi pozemku | marná výzva | odpad není odklizený | 30 dnů od doručení výzvy | § 14 odst. 5 |
| marná výzva | **konec:** odpad předaný | odklidí úřad, není to jeho povinnost | – | § 14 odst. 5 |
| marná výzva | **konec:** odpad zabezpečený na místě | úřad uloží zabezpečení místa nebo zabezpečí odpad sám | – | § 14 odst. 5 |
| marná výzva | **konec:** bez dalšího postupu | úřad možnost nevyužije | – | § 14 odst. 5 |

## Povolení k obchodování

| Z | Do | Kdy | Lhůta | Ustanovení |
| --- | --- | --- | --- | --- |
| žádost o povolení | povolení vydané | sídlo nebo odštěpný závod v České republice | 6 let | § 26 odst. 1, § 26 odst. 2 |
| povolení vydané | žádost o prodloužení | kdy nejpozději, zákon říká nejasně (nález N9) | 6 měsíců před koncem | § 26 odst. 2 |
| žádost o prodloužení | **konec:** povolení prodloužené | podmínky jsou splněné | 6 let | § 26 odst. 2 |
| povolení vydané | **konec:** povolení skončilo | doba uplynula bez žádosti nebo ho úřad zrušil | – | § 26 odst. 2, § 26 odst. 3 |

K procesu a lhůtám patří N5, N9.

## Soupis lhůt

[`lhuty.csv`](lhuty.csv) uvádí 124 lhůt a dob v 53 ustanoveních znění od 1. 1. 2027, u každé i okolní text. Nejčastější: 5 let (24×), 30 dnů (11×), 1 roku (8×), 3 pracovních dnů (8×), 6 měsíců (8×).

## Meze

- Tabulka zachycuje jen hlavní trasy, ne každou odbočku. Které to jsou, vybral člověk.
- Kontrola ověřuje, že citovaná slova v zákoně stojí. Zda přechod celé pravidlo vystihuje, neověřuje.
- Lhůta zapsaná slovy v soupisu chybí a soupis neříká, od kdy lhůta běží.
- Tabulka nemá řízení o přeshraniční přepravě, souhlasy obcí s rozšířenou působností ani změny povolení skládky mezi jejími fázemi.
- Začátek a konec lhůt podle správního a daňového řádu se nepočítá, ty předpisy tu nejsou zapojené.

---

[Zpět na hodnocení zákona](../README.md)
