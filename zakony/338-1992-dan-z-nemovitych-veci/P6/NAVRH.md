# P6 · Simulátor dopadů: návrh a první kontrola na datech

Stav k 29. 12. 2026. Hotová je kontrola na datech a ukázka na modelových poplatnících. Simulátor celé republiky hotový není.

## Co je potřeba vědět předem

**Přímý dopad na státní rozpočet je nula.** Výnos daně z nemovitých věcí patří obci, na jejímž území nemovitost leží (§ 4 odst. 1 písm. a) zákona 243/2000 Sb., fragment 4502211). Model proto musí počítat tři veřejné rozpočty zvlášť:

| Rozpočet | Cesta dopadu |
|---|---|
| Obce | celý výnos |
| Stát | nepřímo: firmy si daň dají do nákladů, klesne daň z příjmů; stát z ní má 63,84 % |
| Kraje a obce sdílenou daní | zbývajících 36,16 % poklesu daně z příjmů (10,23 % kraje, 25,93 % obce) |

Peníze pro stát by přinesla až změna rozpočtového určení daní. To je samostatný parametr scénáře.

## Kontrola na skutečných datech (`kalibrace.py`)

| | mld. Kč | Zdroj |
|---|---|---|
| Daň 2023 | 12,37 | daňová statistika, 20 druhů nemovitostí |
| Totéž přepočtené jen změnou sazeb od 2024 | 22,08 | sazby z archivu P0 (znění 2021–2023 a 2027) |
| Skutečný výnos obcí 2025 (položka 1511) | 23,62 | výkaz FIN 2-12 M, prosinec 2025 |
| Nevysvětleno | 1,55 (7,0 %) | místní koeficienty, koeficient velikosti, nová výstavba, změny výměr |

Pozor na dvojí započtení: výkaz hl. m. Prahy už městské části obsahuje (2,72 mld. Kč). Z toho Praha 4 vybrala 212,6 mil. Kč.

**Scénář „inflační koeficient 1,1“** bez reakce poplatníků: obce asi +2,0 mld. Kč, z toho asi 1,0 mld. zaplatí podnikatelé. Stát nepřímo ztratí nejvýš asi 0,14 mld. Kč. *Odhad:* předpokládá strukturu z roku 2023, sazbu daně z příjmů 21 % a plné uplatnění v nákladech. Poslední dva předpoklady nejsou doložené v archivu P0.

## Ukázka na modelových poplatnících (`domacnosti.py`)

Sedm typů, čtyři scénáře, počítá výhradně jádro v Lean. Výsledky jsou v `modelovi_poplatnici.csv`. Jde o ilustraci, typy nemají váhy. Zemědělská půda na inflační koeficient ani na koeficient obce nereaguje (§ 11f odst. 6, § 12ab odst. 6).

## Jak simulátor postavit

1. **Základ je soubor nemovitostí, ne lidí.** Zastavěná plocha a podlaží z RÚIAN, podlahové plochy bytů ze Sčítání 2021 a katastru, pozemky ze souhrnů ČÚZK, ceny půdy z vyhlášky 298/2014 Sb.
2. **Parametry obcí.** Kategorie velikosti z vyhlášky 145/2026 Sb., koeficienty z vyhledávače Finanční správy.
3. **Výpočet dělá jádro.** Rozhraní už existuje: `P2/Davka.lean` zpracovalo přes 120 tisíc případů za necelou minutu.
4. **Kalibrace** na položku 1511 po obcích. Nejdřív Praha 4, potom celá republika.
5. **Rozložení dopadu na domácnosti** přes EU-SILC. Šetření neobsahuje výměry ani daňový základ, nemovitosti se k domácnostem musí přiřadit statisticky. Mikrodata vydává ČSÚ na žádost. PAQ Research takto postupoval ve studii Chytřejší daně, je to vhodný protějšek pro srovnání.
6. **Scénáře:** IK, místní koeficienty, sazby, slevy na poplatníka, cenové skupiny katastrů, změna rozpočtového určení.

## K postupu s MiroFish

MiroFish je simulace diskuse mnoha agentů poháněných jazykovým modelem. Umí navrhnout, **jak by lidé a obce mohli reagovat** (odpor, změna koeficientu, prodej). Neumí spočítat výnos daně a její čísla nelze kalibrovat na skutečnost. Doporučuji ji použít až nakonec, jako zdroj hypotéz o chování. Fiskální a distribuční čísla mají vzejít z jádra a dat.

## Hotovo znamená

Simulátor vrátí výnos roku 2025 pro Prahu 4 i pro celou republiku s odchylkou do 5 % proti položce 1511 a u každého scénáře vypíše zvlášť obce, stát a kraje.
