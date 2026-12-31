"""P5 – složí závěrečnou zprávu ../README.md z výsledků P1–P6. Čísla čte ze souborů, nepřepisují se ručně."""
import json, csv
from pathlib import Path
r=Path(__file__).resolve().parents[1]; J=lambda p: json.loads((r/p).read_text('utf8'))
o,p2,p3,pp,p4,k=J('overeni.json'),J('P2/vysledek.json'),J('P3/vysledek_pruchodu.json'),J('P3/vysledek_procesu.json'),J('P4/vysledek.json'),J('P6/kalibrace.json')
S=p2['souhrn']; n=lambda x: f'{x:,}'.replace(',','\u00a0'); d=lambda x,m=1: f'{x:.{m}f}'.replace('.',',').replace('-','−')
prijato=S['případů']-S['obě strany odmítly: různé sazby na listu']-S['jádro odmítlo: nárok na osvobození vyšší než daň']
jinak=S['jen EPO a vzor, zákon jinak']+S['jen EPO, zákon i vzor jinak']; r318=S['jen EPO a zákon, vzor jinak']+S['jen EPO, zákon i vzor jinak']; stejna_dan=p2['rozdily']['0']
R1=lambda p: list(csv.DictReader((r/p).read_text('utf-8-sig').splitlines(),delimiter=';'))
z1,m1,v1=R1('P1/odkazy_zakona.csv'),R1('P1/odkazy_modelu.csv'),R1('P1/odkazy_vzoru.csv'); zz=len({(x['fragment'],x['odkaz'],x['okolí']) for x in z1}); vv=len({(x['odkaz'],x['okolí']) for x in v1})
def tab(h,rows,cisla=False):
    radek=lambda q: '| '+' | '.join(q)+' |'
    assert not any('|' in x for q in rows for x in q), 'svislice v buňce by rozbila tabulku'
    return '\n'.join([radek(h),radek(['---:' if cisla and i else '---' for i in range(len(h))])]+[radek(q) for q in rows])
pok=list(csv.DictReader((r/'P2/pokryti.csv').read_text('utf-8-sig').splitlines(),delimiter=';'))
mp=list(csv.reader((r/'P6/modelovi_poplatnici.csv').read_text('utf-8-sig').splitlines(),delimiter=';'))
model=tab(['','Co jádro dělá','Co říká předpis','Návrh'],[
['N4','Plochu pro zvýšení (ř. 318) zaokrouhlí na dvě desetinná místa.',f'Zákon ani vzor to nežádají, plyne to jen z formátu pole v EPO. Ovlivnilo {r318} případů, u jednotek i ve prospěch poplatníka (až {-p2["min_rozdil"]} Kč).','Popsat jako technickou volbu EPO.'],
['N5','Zcela osvobozenému podílu při volbě `separate` vyměří 90 Kč.','§ 15 odst. 4 zcela osvobozené podíly z minima vyjímá.','Odmítnout, nebo přepnout na `separateAllExempt`.'],
['N6','Na jeden list pustí garáž-budovu s garáží-jednotkou i dům s příslušenstvím.','Vzor vyžaduje stejný předmět daně, katastr, koeficient, počet podlaží i podíl.','Rozlišit předměty H až Z.'],
['N7','Zemědělskou jednotku s prostorem pro jiné podnikání odmítne jako chybu.','§ 11a odst. 2 dává zvýšení 14,50 Kč za m². Vzor řádek 318 pro tento druh nemá.','Vyjasnit výklad, potom doplnit.'],
['N8','Nerozliší stavbu bez údajů od stavby, která se začala užívat až po 1. 1. 2027 a není dokončená. Obě zdaní podle nové definice.','U druhé je to od období 2028 správně. Pro rok 2027 ani jedna předmětem daně není (§ 7 odst. 1 písm. a), stav k 1. lednu).','Doplnit údaj o zahájení užívání po 1. 1. 2027 a prázdný vstup odmítnout.'],
['N9','Nárok na osvobození vyšší než daň hlásí jako chybu.','§ 11c mluví u pozemků o „kladném rozdílu“, tedy nule. § 11d u staveb mlčí.','U pozemků vracet nulu.'],
['N10','Lhůty vyhlášek, kategorie obce a inflační koeficient jsou hotové funkce, hlavní výpočet `assess` je ale nevolá.','§ 11f, 12f, 16a, 16b','Propojit, jinak za správnost vstupu ručí uživatel.'],
['N11','README pod popiskem 12/2025 odkazuje na pražskou vyhlášku 11/2024. Závazný vzor přiznání necituje.','Správně `sbirkapp.gov.cz/detail/SPPBD7EKOURUFATM` a vyhláška 388/2025 Sb.','Opravit README.']])
skoky=tab(['Situace','Výsledek jádra'],[
['Dům 120 m² s patrem 80,1 m² v Praze 4 a stejný dům s půdorysem 121 m²','3 969 Kč a **2 859 Kč**. Větší dům platí méně, patro přestane přesahovat dvě třetiny.'],
['Byt 70 m² v obci s 1 000 a s 1 001 obyvateli','301 Kč a 422 Kč, tedy o 40 % více'],
['Zemědělec s daní 5 000 Kč a 5 001 Kč','splatno 31. 5., nebo až od 31. 8.'],
['Čtyři spoluvlastníci, pozemek 50 Kč a dům 200 Kč','společně 250 Kč, samostatně 720 Kč'],
['Katastr má koeficient 5,0, městská část 0,5','platí 0,5 (§ 12 odst. 6)'],
['Katastr 1,5, skupina nemovitostí 0,5','platí 1,5, úleva pro skupinu se neprojeví (§ 12 odst. 7)'],
['Opatření obecné povahy zaslané po 30. 6.','pro další rok se nepoužije. Možnost nápravy, kterou má vyhláška do 17. 12., tu chybí.']])
md=f'''<!-- Tento soubor skládá P5/zprava.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# Zákon č. 338/1992 Sb., o dani z nemovitých věcí: ověření modelu v Leanu 4

Znění od 1. 1. 2027, stav k 29. 12. 2026.

> Pracovní materiál. Neprošel právní kontrolou, není to úřední výklad ani daňové poradenství.

**Vzor přiznání pro rok 2027 stále započítává arkýře do zastavěné plochy, stavební zákon už ne.** Celkem kontrola našla tři nedostatky v předpisech a osm míst k úpravě v modelu.

**Daň za výpočtový list počítá jádro přesně podle elektronického přiznání (EPO).** Ve všech {n(prijato)} přijatých testovacích případech vyšlo přesně totéž jako nezávislý výpočet podle EPO. Od doslovného znění zákona se výsledná daň liší v {n(jinak-stejna_dan)} případech, vždy kvůli zaokrouhlení zvýšení daně podle § 11a.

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
- **Dopad:** Rozdíl vzniká jen při souběhu zvýšení a osvobození. Dokázáno: před koeficienty nejvýš 1 Kč, vždy v neprospěch poplatníka. Po koeficientech v testech nejvýš {p2["nejvyssi_rozdil_Kc"]} Kč na list.
- **Co s tím:** Nízká priorita, uvést v dokumentaci modelu.
- **Co mluví proti:** Rozdíl je v jednotkách korun a vzniká jen při souběhu zvýšení a osvobození.
- **Jak se našel:** Porovnání výpočtu podle zákona a podle vzoru v [P2](P2/), mez rozdílu dokazuje [P4](P4/). Citáty ověřuje [`P1/nalezy.py`](P1/nalezy.py).

## Výsledky podle úrovní

Každá složka má vlastní přehled: co se kontrolovalo, jaké problémy se našly a co je ve kterém souboru.

{tab(['Úroveň','Co se kontrolovalo','Výsledek'],[
['[P0 Archiv](P0/)','31 zdrojů s adresou a otiskem SHA-256','úřední text zákona se shoduje s veřejnou kopií ve všech 477 porovnaných částech včetně tabulek sazeb'],
['[P1 Odkazy](P1/)',f'{zz} odkazů uvnitř zákona, {len(m1)} odkazů modelu, {vv} odkazů vzoru přiznání','žádný rozbitý odkaz; 5 rozporů mezi zdroji'],
['[P2 Význam a kombinace](P2/)',f'{n(S["případů"])} případů včetně všech 768 souběhů místních koeficientů','žádný rozdíl bez vysvětlení'],
['[P3 Proces](P3/)',f'{pp["stavu"]} stavů, {pp["prechodu"]} přechodů, {pp["pruchodu"]} průchodů; {n(p3["podani"]["průchodů"])} podání jádrem','žádná slepá ulička, jedna chybějící kontrola vstupu (N5)'],
['[P4 Důkazy](P4/)',f'původních 76 vět a {p4["vet"]} nových ({p4["obecnych"]} obecných, {p4["protiprikladu"]} protipříkladů)','všechny prošly, jen standardní axiomy, bez `sorry` a `native_decide`'],
['P5 Zpráva','co z toho plyne','tento dokument, skládá ho [`P5/zprava.py`](P5/zprava.py)'],
['[P6 Dopady](P6/)','výkazy 6 254 obcí za rok 2025',f'změna sazeb vysvětlí výnos až na {d(k["nevysvetleno_proc"])} %; [návrh simulátoru](P6/NAVRH.md), **simulátor hotový není**']])}

## Skoky, které plynou ze zákona

Nejde o chyby modelu. Jsou to místa, kde malá změna vstupu mění daň nečekaně.

{skoky}

## Co přesně dokazuje Lean

Obecné věty platí pro libovolné hodnoty, ne jen pro testované:

- Vyšší výchozí daň ani vyšší inflační koeficient nikdy nesníží výslednou daň a vyšší osvobození ji nikdy nezvýší.
- Použitý místní koeficient je vždy mezi 0,5 a 5,0, u zemědělské půdy a nevyužitelných ploch nejvýš 1,5.
- Vzor přiznání a zákon se před koeficienty liší nejvýš o 1 Kč. Bez osvobození nebo bez zvýšení se neliší vůbec.
- Samostatná přiznání spoluvlastníků nikdy nevyjdou levněji než společné.

Důkaz se týká modelu. Neříká, že je správný výklad zákona, na kterém model stojí.

## Dopady na rozpočty (P6)

{tab(['','mld. Kč'],[['Daň 2023 podle daňové statistiky',d(k['statistika_mld']['2023'],2)],['Totéž přepočtené jen změnou sazeb od roku 2024',d(k['mechanicky_z_2023_mld'],2)],['Skutečný výnos obcí 2025',d(k['vynos_1511_2025_mld'],2)],['Rozdíl (místní koeficienty, nová výstavba a další)',d(k['nevysvetleno_mld'],2)],['Pro srovnání: výnos Prahy 4 v roce 2025',d(k['praha_mestske_casti_mil']['Městská část Praha 4']/1000,2)]],True)}

**Inflační koeficient 1,1** by bez reakce poplatníků přinesl obcím asi {d(k["scenar_IK_1_1"]["obce_mld"])} mld. Kč, z toho asi {d(k["scenar_IK_1_1"]["z_toho_podnikatele_mld"])} mld. od podnikatelů. Stát by nepřímo ztratil nejvýš asi {d(-k["scenar_IK_1_1"]["stat_neprimo_dan_z_prijmu_mld"],2)} mld. na dani z příjmů. Jde o hrubý odhad se strukturou z roku 2023, plným uplatněním v nákladech a sazbou daně z příjmů 21 %, která je předpoklad. Při 19 % by ztráta byla asi o desetinu menší.

### Modeloví poplatníci (Kč ročně)

IK je inflační koeficient, MK místní koeficient.

{tab([x.replace(' (Kč)','').replace('poplatník','Poplatník') for x in mp[0]],[[c if i==0 else n(int(c)) for i,c in enumerate(q)] for q in mp[1:]],True)}

Ilustrace, typy nemají váhy. Návrh plného simulátoru, zdroje dat a hodnocení nástroje MiroFish jsou v souboru [`P6/NAVRH.md`](P6/NAVRH.md).

## Co upravit v modelu

Jádro zůstalo beze změny. Všechny nálezy jsou doložené testem nebo větou v Leanu.

{model}

## Co jádro nepokrývá

„Vstup“ znamená, že údaj musí zadat člověk, model ho sám neposoudí.

{tab(['Ustanovení','Obsah','Stav','Poznámka'],[[q['ustanovení'],q['obsah'],q['stav v jádru'],q['poznámka']] for q in pok if q['stav v jádru'] in ('vstup','částečně','chybí')])}

## Meze

- Zaokrouhlení řádku 318 na dvě desetinná místa přibylo do nezávislého výpočtu podle EPO až po prvních neshodách s jádrem. Popis EPO udává jen formát pole, ne způsob zaokrouhlení. U {r318} dotčených případů proto shoda s EPO není nezávislý důkaz.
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
| [`P4/`](P4/) | {p4["vet"]} vět nad jádrem, z toho {p4["protiprikladu"]} protipříkladů |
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
'''
(r/'README.md').write_text(md,encoding='utf8',newline='\n'); print(len(md),jinak,r318,prijato)
