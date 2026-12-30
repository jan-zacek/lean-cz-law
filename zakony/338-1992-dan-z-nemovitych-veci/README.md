<!-- Tento soubor skládá P5/zprava.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# Zákon č. 338/1992 Sb., o dani z nemovitých věcí: ověření modelu v Leanu 4

Znění od 1. 1. 2027, stav k 29. 12. 2026.

> Pracovní materiál. Neprošel právní kontrolou, není to úřední výklad ani daňové poradenství.

**Vzor přiznání pro rok 2027 stále započítává arkýře do zastavěné plochy, stavební zákon už ne.** Celkem kontrola našla tři nedostatky v předpisech a osm míst k úpravě v modelu.

**Daň za výpočtový list počítá jádro přesně podle elektronického přiznání (EPO).** Ve všech 105 503 přijatých testovacích případech vyšlo přesně totéž jako nezávislý výpočet podle EPO. Od doslovného znění zákona se výsledná daň liší v 730 případech, vždy kvůli zaokrouhlení zvýšení daně podle § 11a.

**Na příjmy státního rozpočtu má daň přímý dopad nula.** Celý výnos patří obcím. Etapa P6 proto musí počítat zvlášť obce, stát a kraje.

## Nedostatky v předpisech

### N1: Arkýře ve vzoru přiznání

Vzor přiznání pro rok 2027 (příloha vyhlášky č. 206/2026 Sb., úřední PDF) uvádí na dvou místech, že se „plochy lodžií a arkýřů započítávají“. Podle stavebního zákona od 1. 1. 2027 se arkýře nezapočítávají a § 19c určuje, kdy platí která definice. Vzor § 19c vůbec nezmiňuje. Stejnou větu má i nejnovější nalezený popis EPO, ten je ale z listopadu 2024.

- **Úroveň:** P1
- **Ustanovení a znění:** vzor přiznání v příloze vyhlášky č. 206/2026 Sb. a § 19c zákona, znění od 1. 1. 2027
- **Trvání:** od 1. 1. 2027, trvá
- **Dopad:** Pro rok 2027 prakticky žádný, rozhoduje stav k 1. lednu. Od období 2028 by vlastník novostavby s arkýřem podle vzoru přiznal víc, než má.
- **Co s tím:** Větu o arkýřích ve vzoru upravit podle § 19c, nejpozději před přiznáním na rok 2028. Metodický pokyn GFŘ 91154/26 to vykládá správně.
- **Co mluví proti:** Vzor není zákon, rozhoduje text zákona. Metodický pokyn věc vykládá správně, správce daně tedy má podle čeho postupovat.
- **Jak se našel:** Porovnání zdrojů v [P1](P1/), citáty ověřuje [`P1/nalezy.py`](P1/nalezy.py).

### N2: Metry čtvereční zaokrouhlené „na celé koruny“

§ 11d odst. 1 písm. a) nařizuje zaokrouhlit základ daně u staveb „na celé koruny“. Základem jsou ale metry čtvereční. § 11c má správně „na celé koruny nebo m²“.

- **Úroveň:** P1
- **Ustanovení a znění:** § 11d odst. 1 písm. a) a § 11c, znění od 1. 1. 2027
- **Trvání:** zjištěno ve znění od 1. 1. 2027, trvá
- **Dopad:** Výpočet je z kontextu jasný, jde o chybu textu.
- **Co s tím:** Zařadit k nejbližší novele.
- **Co mluví proti:** Výpočet je z kontextu jednoznačný, jde jen o chybu textu.
- **Jak se našel:** Čtení zákona při psaní výpočtu v [P2](P2/), citáty ověřuje [`P1/nalezy.py`](P1/nalezy.py).

### N3: Zaokrouhlení zvýšení daně za podnikání

Zvýšení daně za podnikání v domě (§ 11a) vzor zaokrouhluje zvlášť. § 11d odst. 3 zaokrouhluje až součet po zvýšení a osvobození.

- **Úroveň:** P2 a P4
- **Ustanovení a znění:** § 11a a § 11d odst. 3, znění od 1. 1. 2027; vzor přiznání v příloze vyhlášky č. 206/2026 Sb.
- **Trvání:** zjištěno ve znění od 1. 1. 2027, trvá
- **Dopad:** Rozdíl vzniká jen při souběhu zvýšení a osvobození. Dokázáno: před koeficienty nejvýš 1 Kč, vždy v neprospěch poplatníka. Po koeficientech v testech nejvýš 10 Kč na list.
- **Co s tím:** Nízká priorita, uvést v dokumentaci modelu.
- **Co mluví proti:** Rozdíl je v jednotkách korun a vzniká jen při souběhu zvýšení a osvobození.
- **Jak se našel:** Porovnání výpočtu podle zákona a podle vzoru v [P2](P2/), mez rozdílu dokazuje [P4](P4/). Citáty ověřuje [`P1/nalezy.py`](P1/nalezy.py).

## Výsledky podle úrovní

Každá složka má vlastní přehled: co se kontrolovalo, jaké problémy se našly a co je ve kterém souboru.

| Úroveň | Co se kontrolovalo | Výsledek |
| --- | --- | --- |
| [P0 Archiv](P0/) | 31 zdrojů s adresou a otiskem SHA-256 | úřední text zákona se shoduje s veřejnou kopií ve všech 477 porovnaných částech včetně tabulek sazeb |
| [P1 Odkazy](P1/) | 108 odkazů uvnitř zákona, 24 odkazů modelu, 84 odkazů vzoru přiznání | žádný rozbitý odkaz; 5 rozporů mezi zdroji |
| [P2 Význam a kombinace](P2/) | 122 304 případů včetně všech 768 souběhů místních koeficientů | žádný rozdíl bez vysvětlení |
| [P3 Proces](P3/) | 44 stavů, 65 přechodů, 94 průchodů; 15 876 podání jádrem | žádná slepá ulička, jedna chybějící kontrola vstupu (N5) |
| [P4 Důkazy](P4/) | původních 76 vět a 29 nových (16 obecných, 13 protipříkladů) | všechny prošly, jen standardní axiomy, bez `sorry` a `native_decide` |
| P5 Zpráva | co z toho plyne | tento dokument, skládá ho [`P5/zprava.py`](P5/zprava.py) |
| [P6 Dopady](P6/) | výkazy 6 254 obcí za rok 2025 | změna sazeb vysvětlí výnos až na 7,0 %; [návrh simulátoru](P6/NAVRH.md), **simulátor hotový není** |

## Skoky, které plynou ze zákona

Nejde o chyby modelu. Jsou to místa, kde malá změna vstupu mění daň nečekaně.

| Situace | Výsledek jádra |
| --- | --- |
| Dům 120 m² s patrem 80,1 m² v Praze 4 a stejný dům s půdorysem 121 m² | 3 969 Kč a **2 859 Kč**. Větší dům platí méně, patro přestane přesahovat dvě třetiny. |
| Byt 70 m² v obci s 1 000 a s 1 001 obyvateli | 301 Kč a 422 Kč, tedy o 40 % více |
| Zemědělec s daní 5 000 Kč a 5 001 Kč | splatno 31. 5., nebo až od 31. 8. |
| Čtyři spoluvlastníci, pozemek 50 Kč a dům 200 Kč | společně 250 Kč, samostatně 720 Kč |
| Katastr má koeficient 5,0, městská část 0,5 | platí 0,5 (§ 12 odst. 6) |
| Katastr 1,5, skupina nemovitostí 0,5 | platí 1,5, úleva pro skupinu se neprojeví (§ 12 odst. 7) |
| Opatření obecné povahy zaslané po 30. 6. | pro další rok se nepoužije. Možnost nápravy, kterou má vyhláška do 17. 12., tu chybí. |

## Co přesně dokazuje Lean

Obecné věty platí pro libovolné hodnoty, ne jen pro testované:

- Vyšší výchozí daň ani vyšší inflační koeficient nikdy nesníží výslednou daň a vyšší osvobození ji nikdy nezvýší.
- Použitý místní koeficient je vždy mezi 0,5 a 5,0, u zemědělské půdy a nevyužitelných ploch nejvýš 1,5.
- Vzor přiznání a zákon se před koeficienty liší nejvýš o 1 Kč. Bez osvobození nebo bez zvýšení se neliší vůbec.
- Samostatná přiznání spoluvlastníků nikdy nevyjdou levněji než společné.

Důkaz se týká modelu. Neříká, že je správný výklad zákona, na kterém model stojí.

## Dopady na rozpočty (P6)

|  | mld. Kč |
| --- | ---: |
| Daň 2023 podle daňové statistiky | 12,37 |
| Totéž přepočtené jen změnou sazeb od roku 2024 | 22,08 |
| Skutečný výnos obcí 2025 | 23,62 |
| Rozdíl (místní koeficienty, nová výstavba a další) | 1,55 |
| Pro srovnání: výnos Prahy 4 v roce 2025 | 0,21 |

**Inflační koeficient 1,1** by bez reakce poplatníků přinesl obcím asi 2,0 mld. Kč, z toho asi 1,0 mld. od podnikatelů. Stát by nepřímo ztratil nejvýš asi 0,14 mld. na dani z příjmů. Jde o hrubý odhad se strukturou z roku 2023, plným uplatněním v nákladech a sazbou daně z příjmů 21 %, která je předpoklad. Při 19 % by ztráta byla asi o desetinu menší.

### Modeloví poplatníci (Kč ročně)

IK je inflační koeficient, MK místní koeficient.

| Poplatník | Dnes (IK 1,0) | IK 1,1 | Obec zvedne MK o 0,5 | Obojí |
| --- | ---: | ---: | ---: | ---: |
| Byt 82 m², Praha 4 | 2 387 | 2 627 | 3 182 | 3 502 |
| Byt 60 m², město 6–10 tis. obyvatel, MK 1 | 415 | 457 | 623 | 686 |
| Dům 120 m² s patrem, dvůr 400 m², zahrada 500 m², obec 1–6 tis., MK 1,5 | 1 522 | 1 668 | 2 004 | 2 198 |
| Dům 100 m², dvůr 300 m², obec do 1 tis., MK 1 | 455 | 501 | 683 | 752 |
| Chata 50 m², pozemek 400 m², obec do 1 tis., MK 1 | 690 | 759 | 1 035 | 1 139 |
| Provozovna 300 m² se dvěma dalšími patry, město 25–50 tis., MK 1,5 | 16 110 | 17 721 | 21 480 | 23 628 |
| Zemědělec, 100 ha orné půdy (cena 11,18 Kč/m²), obec do 1 tis., MK 1 | 150 930 | 150 930 | 150 930 | 150 930 |

Ilustrace, typy nemají váhy. Návrh plného simulátoru, zdroje dat a hodnocení nástroje MiroFish jsou v souboru [`P6/NAVRH.md`](P6/NAVRH.md).

## Co upravit v modelu

Jádro zůstalo beze změny. Všechny nálezy jsou doložené testem nebo větou v Leanu.

|  | Co jádro dělá | Co říká předpis | Návrh |
| --- | --- | --- | --- |
| N4 | Plochu pro zvýšení (ř. 318) zaokrouhlí na dvě desetinná místa. | Zákon ani vzor to nežádají, plyne to jen z formátu pole v EPO. Ovlivnilo 104 případů, u jednotek i ve prospěch poplatníka (až 7 Kč). | Popsat jako technickou volbu EPO. |
| N5 | Zcela osvobozenému podílu při volbě `separate` vyměří 90 Kč. | § 15 odst. 4 zcela osvobozené podíly z minima vyjímá. | Odmítnout, nebo přepnout na `separateAllExempt`. |
| N6 | Na jeden list pustí garáž-budovu s garáží-jednotkou i dům s příslušenstvím. | Vzor vyžaduje stejný předmět daně, katastr, koeficient, počet podlaží i podíl. | Rozlišit předměty H až Z. |
| N7 | Zemědělskou jednotku s prostorem pro jiné podnikání odmítne jako chybu. | § 11a odst. 2 dává zvýšení 14,50 Kč za m². Vzor řádek 318 pro tento druh nemá. | Vyjasnit výklad, potom doplnit. |
| N8 | Nerozliší stavbu bez údajů od stavby, která se začala užívat až po 1. 1. 2027 a není dokončená. Obě zdaní podle nové definice. | U druhé je to od období 2028 správně. Pro rok 2027 ani jedna předmětem daně není (§ 7 odst. 1 písm. a), stav k 1. lednu). | Doplnit údaj o zahájení užívání po 1. 1. 2027 a prázdný vstup odmítnout. |
| N9 | Nárok na osvobození vyšší než daň hlásí jako chybu. | § 11c mluví u pozemků o „kladném rozdílu“, tedy nule. § 11d u staveb mlčí. | U pozemků vracet nulu. |
| N10 | Lhůty vyhlášek, kategorie obce a inflační koeficient jsou hotové funkce, hlavní výpočet `assess` je ale nevolá. | § 11f, 12f, 16a, 16b | Propojit, jinak za správnost vstupu ručí uživatel. |
| N11 | README pod popiskem 12/2025 odkazuje na pražskou vyhlášku 11/2024. Závazný vzor přiznání necituje. | Správně `sbirkapp.gov.cz/detail/SPPBD7EKOURUFATM` a vyhláška 388/2025 Sb. | Opravit README. |

## Co jádro nepokrývá

„Vstup“ znamená, že údaj musí zadat člověk, model ho sám neposoudí.

| Ustanovení | Obsah | Stav | Poznámka |
| --- | --- | --- | --- |
| § 1, 1a, 12b | předmět daně, rozdělení na pozemky a stavby | vstup | jádro dostává už kvalifikovanou věc |
| § 2 odst. 2 písm. a) | pozemek pod stavbou není předmětem daně | vstup | změna zastavěné plochy podle § 19c se do výměry pozemku sama nepromítne |
| § 3, 8 | poplatník | vstup | pachtýř a uživatel se nerozlišují |
| § 4 | osvobození pozemků | vstup | jen částka nároku v haléřích |
| § 5a | skupiny pozemků | vstup | zařazení do skupiny dodá uživatel |
| § 7 | předmět daně staveb a jednotek | vstup | zdvojení budovy a jejích jednotek jádro nepozná |
| § 9 | osvobození staveb | vstup | výpočet nároku podle § 9 odst. 3 a zvláštní postup pro ZTP (ř. 326 vzoru) chybí |
| § 10a | skupiny staveb a jednotek | částečně | pravidla převahy a obchodního majetku jsou vstup |
| § 11a odst. 2 | zvýšení u jednotek | částečně | zemědělská jednotka s jiným podnikáním odmítnuta (N7) |
| § 11b | výpočtový list | částečně | slučuje podle skupiny a sazby, vzor vyžaduje užší shodu (N6) |
| § 12a, 12e | označení věcí | vstup | příznak identified |
| § 12d, 17a | osvobození procentem | chybí |  |
| § 13a odst. 2, 3, 8–12 | zvláštní lhůty a moc úřední | chybí | popsáno procesním modelem P3 |
| § 15 odst. 5 | splatnost při prodloužené lhůtě | chybí |  |
| § 13, 13b, 14, 15a, 16 | solidární povinnost, stanovení, pokuta, zvláštní splatnost | chybí |  |

## Meze

- Zaokrouhlení řádku 318 na dvě desetinná místa přibylo do nezávislého výpočtu podle EPO až po prvních neshodách s jádrem. Popis EPO udává jen formát pole, ne způsob zaokrouhlení. U 104 dotčených případů proto shoda s EPO není nezávislý důkaz.
- e-Sbírka 29. 12. 2026 zobrazuje vyhlášku č. 388/2025 Sb. pod datem 1. 1. 2027 se starou přílohou z roku 2026. Nový vzor má jen v PDF, z něj kontrola vychází.
- Nezávislé výpočty v P2 a P3 vznikly podle textu předpisů, psal je Claude stejně jako tuto zprávu. Chybu ve výkladu, kterou by sdílely s jádrem, neodhalí.
- Neurčité pojmy a právní kvalifikaci vstupů (druh stavby, nárok na osvobození) zadává člověk.
- Počty případů popisují testovací mřížku, ne četnost ve skutečnosti.
- Ceny zemědělské půdy pro rok 2027 mění vyhláška č. 287/2026 Sb. Úplné znění ceníku s touto změnou e-Sbírka 29. 12. 2026 ještě neměla.
- Procesní model P3 je přepis § 13a, 15, 16a, 16b a 19c. Navazující kroky podle daňového řádu nezahrnuje.
- Kontroly běží na Leanu 4.36.0. Jádro vzniklo ve verzi 4.19.0 a od té doby se nezměnilo, výsledky jsou v obou verzích stejné. Údaj o větách bez axiomů v `jadro/` platí pro 4.19, v novější verzi jich více využívá standardní axiomy.

## Složky

| Složka | Co v ní je |
|---|---|
| [`jadro/`](jadro/) | výpočetní model a 76 vět, otisk hlídá `overit.py` |
| [`P0/`](P0/) | `manifest.csv` s adresami a otisky 31 zdrojů, právní předpisy ve `zdroje/` |
| [`P1/`](P1/) | odkazy zákona, modelu a vzoru přiznání, změny 2026/2027, rozpory mezi zdroji |
| [`P2/`](P2/) | výpočty podle zákona, vzoru přiznání a EPO, porovnání s jádrem, matice pokrytí |
| [`P3/`](P3/) | stavy, přechody a průchody řízením |
| [`P4/`](P4/) | 29 vět nad jádrem, z toho 13 protipříkladů |
| [`P5/`](P5/) | skripty, které z výsledků skládají tento dokument a přehledy ve složkách |
| [`P6/`](P6/) | návrh simulátoru, kontrola na výnosech obcí, ukázka na modelových poplatnících |

V `P0/zdroje` nejsou studie PAQ Research, kopie zákona ze zakonyprolidi.cz, metodický pokyn GFŘ, popis struktury EPO a stránka Ministerstva financí. Odkazy na ně jsou v manifestu.

## Spuštění

```bash
python -X utf8 overit.py "$(elan which lean)" /tmp/overeni
```

Citáty, na kterých stojí nálezy N1 až N3, a odkazy vzoru přiznání ověří `P1/nalezy.py` (potřebuje knihovnu PyMuPDF).

Skript `overit.py` přeskočí porovnání zdrojů v P1 (`P1/reference.py`) a kalibraci P6. Potřebují podklady třetích stran nebo objemná data, která v repozitáři nejsou. Uložené výsledky obou kontrol pocházejí z úplného běhu 29. 12. 2026, adresy a otisky podkladů jsou v [`P0/manifest.csv`](P0/manifest.csv) a `P6/kalibrace.json`.

Úplný běh včetně obou kontrol potřebuje tyto soubory ve složce `P0/zdroje`, knihovnu PyMuPDF a data z `P6/kalibrace.json`:

```bash
python -X utf8 overit.py <cesta k lean> <prázdná složka> <složka s daty P6>
```
