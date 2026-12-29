"""P5 – složí ../README.md (přes zprava.py) a přehledy README.md ve složkách P0 až P6. Čísla čte z výsledků kontrol.
python -X utf8 P5/prehledy.py"""
import ast, re
from collections import Counter
from zprava import J, S, csv, d, jinak, k, n, o, p2, p3, p4, pok, pp, prijato, r, r318, stejna_dan, tab
R=lambda p,od=';': list(csv.DictReader((r/p).read_text('utf-8-sig').splitlines(),delimiter=od))
N={'N1':'../README.md#n1-arkýře-ve-vzoru-přiznání','N2':'../README.md#n2-metry-čtvereční-zaokrouhlené-na-celé-koruny','N3':'../README.md#n3-zaokrouhlení-zvýšení-daně-za-podnikání'}
N=lambda x,N=N: f'[{x}]({N.get(x,"../README.md#co-upravit-v-modelu")})'
def zapis(p,nadpis,uvod,telo):
    t=f'''<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->
# {nadpis}

{uvod}

{telo.strip()}

---

[Zpět na závěrečnou zprávu](../README.md)
'''
    (r/p/'README.md').write_text(t,encoding='utf8',newline='\n')

# P0
mf=R('P0/manifest.csv'); mimo=[x for x in mf if not (r/'P0/zdroje'/x['soubor']).exists()]; stat=Counter(x['status'] for x in mf)
odk=lambda x: f'[{x["soubor"]}]({x["zdroj"]})' if x['zdroj'].startswith('http') else f'{x["soubor"]} ({x["zdroj"]})'
zapis('P0','P0 Archiv: z jakých textů vycházíme',f'{len(mf)} zdrojů stažených 29. 12. 2026, z toho {stat["úřední"]} úředních a {stat["sekundární"]} sekundární. Každý má v [`manifest.csv`](manifest.csv) adresu, velikost a otisk SHA-256.',f'''
## Na co si dát pozor

- **e-Sbírka pod datem 1. 1. 2027 vydávala starý vzor přiznání.** Vyhláška č. 388/2025 Sb. tam 29. 12. 2026 měla ještě přílohu z roku 2026. Nový vzor je jen v PDF novely č. 206/2026 Sb. ([`206_2026_priloha_vzor_2027.pdf`](zdroje/206_2026_priloha_vzor_2027.pdf)), kontrola proto vychází z něj.
- **Ceník zemědělské půdy je bez poslední novely.** Vyhlášku č. 298/2014 Sb. mění od 1. 1. 2027 vyhláška č. 287/2026 Sb. Úplné znění k 29. 12. 2026 chybělo, místo textu novely e-Sbírka vydávala jen oznámení, že ho teprve digitalizuje. Archiv proto ceny pro rok 2027 nemá.
- **Popis elektronického přiznání (EPO) je z 29. 11. 2024.** Novější se nenašel.
- **{len(mimo)} zdrojů v repozitáři není.** Jde o materiály, které nejsou právním předpisem. Adresy jsou níže, otisky v manifestu.

## Zdroje v repozitáři

{tab(['Soubor','Předpis','Znění','K čemu je'],[[f'[{x["soubor"]}](zdroje/{x["soubor"]})',x['predpis'],x['zneni'],x['role']] for x in mf if x not in mimo])}

## Zdroje mimo repozitář

{tab(['Soubor','Co to je','Znění','K čemu je'],[[odk(x),x['predpis'],x['zneni'],x['role']] for x in mimo])}
''')

# P1
z,m,v=R('P1/odkazy_zakona.csv'),R('P1/odkazy_modelu.csv'),R('P1/odkazy_vzoru.csv'); zm=R('P1/zmeny_2026_2027.csv'); jiny=[x for x in z if x['stav']=='jiný předpis']
zapisu=len({(x['fragment'],x['odkaz'],x['okolí']) for x in z}); nesh=len(R('P1/neshoda_uredni_vs_sekundarni.csv')); rozp={x['id'] for x in R('P1/rozpory.csv')}
assert rozp=={'R1','R2','R3','R4','R5'} and not nesh and all(x['stav']!='NENALEZENO' for x in z+m+v)
kam={'§ 71 odst. 3':'daňový řád','§ 4':'zákon č. 172/1988 Sb., o zemědělské dani','§ 1 písm. g)':'zákon ČNR č. 565/1990 Sb., o místních poplatcích','§ 8':'zákon ČNR č. 565/1990 Sb., o místních poplatcích'}
zapis('P1','P1 Odkazy: vede každý odkaz na existující ustanovení?',f'**Rozbitý odkaz se nenašel žádný. Při porovnání zdrojů ale vyšlo {len(rozp)} rozporů**, tedy míst, kde dva zdroje říkají něco jiného.',f'''
## Nalezené rozpory

{tab(['','Rozpor','Zdroj A','Zdroj B','Nález'],[
['R1','Vzor přiznání pro rok 2027 používá starou definici zastavěné plochy.','Vzor: „Plochy lodžií a arkýřů se započítávají“, § 19c vůbec nezmiňuje.','Stavební zákon od 1. 1. 2027: „plochy balkonů a arkýřů se nezapočítávají“. Stejně metodický pokyn GFŘ 91154/26.',N('N1')],
['R2','Plocha se má zaokrouhlit na koruny.','§ 11d odst. 1 písm. a): „na celé koruny nahoru“','§ 11c: „na celé koruny nebo m²“',N('N2')],
['R3','Zvýšení daně za podnikání se zaokrouhluje jinak.','Vzor: zvýšení „zaokrouhlete na celé Kč nahoru“ zvlášť','§ 11d odst. 3 písm. a): zaokrouhluje se až součet',N('N3')],
['R4','README modelu odkazuje na jinou pražskou vyhlášku, než uvádí.','Popisek: vyhláška 12/2025','Odkaz vede na vyhlášku 11/2024',N('N11')],
['R5','Starou definici má i popis elektronického přiznání (EPO).','EPO: „arkýřů se započítávají“, popis z listopadu 2024','Stavební zákon od 1. 1. 2027',N('N1')]])}

Přesné citáty jsou v [`rozpory.csv`](rozpory.csv).

## Kontrola odkazů

Odkaz je jeden zápis v textu. Cíl je jedno ustanovení, na které míří: „písm. d) až f)“ je jeden odkaz a tři cíle.

{tab(['Kde','Odkazů','Cílů','Nenalezeno','Výpis'],[
['Uvnitř zákona',str(zapisu),str(len(z)),'0','[`odkazy_zakona.csv`](odkazy_zakona.csv)'],
['Z modelu na zákon',str(len({(x['soubor'],x['řádek'],x['odkaz']) for x in m})),str(len(m)),'0','[`odkazy_modelu.csv`](odkazy_modelu.csv)'],
['Ze vzoru přiznání na zákon',str(len({(x['odkaz'],x['okolí']) for x in v})),str(len(v)),'0','[`odkazy_vzoru.csv`](odkazy_vzoru.csv)']])}

{len(jiny)} odkazů vede do jiných předpisů, ten v § 15 odst. 6 je tam dvakrát. Archiv tyto předpisy neobsahuje, cíl proto ověřený není:

{tab(['V ustanovení','Odkaz','Předpis'],[[a,b,kam[b]] for a,b in dict.fromkeys((x['v ustanovení'],x['odkaz']) for x in jiny)])}

Písmeno q) v § 9 odst. 1 neexistuje, přestože leží uvnitř rozsahu „m) až r)“ v § 9 odst. 5. Chybí ve všech archivovaných zněních od roku 2021 a stejně tak v § 4, kontrola ho proto za rozbitý odkaz nepovažuje.

## Co se v zákoně mění od 1. 1. 2027

Změnilo se {len(zm)} částí textu:

- **§ 4 odst. 1 písm. v):** místo „v zastavěném území“ a „v zastavitelné ploše“ se nově píše „v zastavitelném území“.
- **§ 19c (nový, čtyři odstavce):** určuje, kdy se u starších staveb použije stará definice zastavěné plochy.

Obě znění vedle sebe jsou v [`zmeny_2026_2027.csv`](zmeny_2026_2027.csv).

## Shoda úředního textu s veřejnou kopií

Úřední text z e-Sbírky se s kopií na zakonyprolidi.cz shoduje ve všech 477 porovnaných částech. Soubor [`neshoda_uredni_vs_sekundarni.csv`](neshoda_uredni_vs_sekundarni.csv) má proto jen hlavičku.

## Meze

- Kontrola ověřuje, že cíl existuje. Neposuzuje, jestli odkaz míří na věcně správné místo.
- U odkazů na konkrétní bod se ověřuje jen písmeno, ve kterém bod je.
- Rozpory nejsou úplný seznam. Hledaly se na místech, o která se výpočet opírá.

## Skripty

| Soubor | Co dělá | Běží z repozitáře |
|---|---|---|
| [`odkazy.py`](odkazy.py) | odkazy uvnitř zákona a z modelu | ano |
| [`nalezy.py`](nalezy.py) | citáty k N1 až N3 a odkazy vzoru přiznání, potřebuje PyMuPDF | ano |
| [`reference.py`](reference.py) | porovnání zdrojů, změny znění a rozpory | ne, potřebuje i zdroje mimo repozitář |
''')

# P2
roz={int(a):b for a,b in p2['rozdily'].items()}; nahoru=sum(b for a,b in roz.items() if a>0); dolu=sum(b for a,b in roz.items() if a<0)
assert roz[0]==stejna_dan and nahoru+dolu+stejna_dan==jinak
st=Counter(x['stav v jádru'] for x in pok); ex=R('P2/rozdily_zakon_vzor.csv')
zapis('P2','P2 Význam a kombinace: počítá model totéž co zákon a úřední formulář?',f'**Model počítá daň za výpočtový list přesně jako elektronické přiznání (EPO), ve všech {n(prijato)} přijatých případech. Od doslovného znění zákona se v {n(nahoru+dolu)} případech liší výsledná daň**, vždy kvůli zaokrouhlení zvýšení daně za podnikání (§ 11a).',f'''
## Nalezené problémy

{tab(['Problém','Rozsah','Nález'],[
['Vzor přiznání i EPO zaokrouhlují zvýšení daně zvlášť, zákon až součet.',f'{n(S["jen EPO a vzor, zákon jinak"])} případů',N('N3')],
['EPO má na plochu pro zvýšení (ř. 318) jen dvě desetinná místa. Zákon ani vzor to nežádají, model postupuje jako EPO.',f'{r318} případů',N('N4')],
['Dům s příslušenstvím nebo garáž-budova s garáží-jednotkou projdou na jednom listu, vzor to nedovoluje.','věty v [P4](../P4/)',N('N6')],
['Zemědělskou jednotku s prostorem pro jiné podnikání model odmítne, zákon pro ni zvýšení zná.','věta v [P4](../P4/)',N('N7')],
['Nárok na osvobození vyšší než daň model hlásí jako chybu.',f'{n(S["jádro odmítlo: nárok na osvobození vyšší než daň"])} případů',N('N9')]])}

## Jak se porovnávalo

Každý případ spočítal model v Leanu a zvlášť tři výpočty v Pythonu napsané podle textu předpisů: podle zákona, podle vzoru přiznání a podle EPO. Případy jsou náhodné kombinace druhů nemovitostí, výměr, podílů, koeficientů a osvobození. K tomu přibylo všech 768 souběhů místních koeficientů.

{tab(['Výsledek','Případů'],[
['Model, zákon, vzor i EPO dávají totéž',n(S['shoda se zákonem, vzorem i EPO'])],
['Model jako EPO a vzor, zákon jinak',n(S['jen EPO a vzor, zákon jinak'])],
['Model jako EPO, zákon i vzor jinak',n(S['jen EPO, zákon i vzor jinak'])],
['Model jako EPO a zákon, vzor jinak',n(S['jen EPO a zákon, vzor jinak'])],
['Odmítl model i kontrolní výpočet: různé sazby na jednom listu',n(S['obě strany odmítly: různé sazby na listu'])],
['Odmítl jen model: osvobození vyšší než daň',n(S['jádro odmítlo: nárok na osvobození vyšší než daň'])],
['**Celkem**',f'**{n(S["případů"])}**']],True)}

## Jak velké jsou rozdíly proti zákonu

Liší se {n(jinak)} případů. U {n(stejna_dan)} z nich je jiný jen mezisoučet a výsledná daň vyjde stejně.

{tab(['Výsledná daň podle modelu proti zákonu','Případů'],[['vyšší o 1 Kč',n(roz[1])],['vyšší o 2 až 5 Kč',n(sum(b for a,b in roz.items() if 2<=a<=5))],[f'vyšší o 6 až {p2["nejvyssi_rozdil_Kc"]} Kč',n(sum(b for a,b in roz.items() if a>5))],['stejná, jiný jen mezisoučet',n(stejna_dan)],[f'nižší o 1 až {-p2["min_rozdil"]} Kč',n(dolu)]],True)}

Příklad: list s daní {n(int(ex[0]["jádro = EPO"]))} Kč podle modelu i vzoru má podle zákona vyjít {n(int(ex[0]["zákon"]))} Kč.

## Pokrytí zákona

{tab(['Stav','Skupin ustanovení'],[[a,str(b)] for a,b in st.most_common()],True)}

Celou tabulku má [`pokryti.csv`](pokryti.csv). Výběr toho, co model nepokrývá, je v [závěrečné zprávě](../README.md#co-jádro-nepokrývá).

## Meze

- Počty popisují testovací mřížku, ne četnost ve skutečnosti.
- Kontrolní výpočty psal stejný autor (Claude) jako tuto zprávu. Společnou chybu ve výkladu porovnání neodhalí.
- Zaokrouhlení řádku 318 přibylo do výpočtu podle EPO až po prvních neshodách. U {r318} dotčených případů proto shoda s EPO není nezávislý důkaz.

## Soubory

| Soubor | Co v něm je |
|---|---|
| [`vysledek.json`](vysledek.json) | počty případů a rozdělení rozdílů |
| [`rozdily_zakon_vzor.csv`](rozdily_zakon_vzor.csv) | {len(ex)} ukázek: 200 případů s největším a 200 s nejmenším rozdílem |
| [`pokryti.csv`](pokryti.csv) | co ze zákona model počítá, co je vstup a co chybí |
| [`spocitej.py`](spocitej.py) | orientační výpočet daně z běžných údajů, bez osvobození |
| [`zakon.py`](zakon.py) | výpočet podle zákona, vzoru a EPO |
| [`mrizka.py`](mrizka.py) | vytvoří případy a porovná je |
| [`Davka.lean`](Davka.lean) | pouští model nad souborem případů |

Zápis případu v posledním sloupci ukázek: typ (L pozemek, B budova nebo U jednotka na začátku stavby); kategorie obce 0 až 6; zvýšení o kategorii; místní koeficient obce, katastru, městské části, skupiny a z opatření obecné povahy; přednost při souběhu; podíl (čitatel; jmenovatel); osvobození v haléřích; inflační koeficient. Koeficienty jsou v desetinách, pomlčka znamená, že údaj není.
''')

# P3
od=R('P3/odchylky.csv','|'); pr,pc=R('P3/pruchody.csv'),R('P3/prechody.csv'); P=p3['podani']; C=p3['cas_a_prahy']; pp5=P['volba .separate u zcela osvobozeného podílu: jádro přidá 90 Kč']
assert len(od)==pp5 and not pp['chyby'] and not p3['vady']; n8=next(b for a,b in C.items() if 'N8' in a)
jm={'A':'Poplatník: od 1. ledna po zaplacení daně','B':'Obec: od záměru po použitelný koeficient','C':'Stavba: která definice zastavěné plochy platí (§ 19c)'}
ex5=next(x for x in od if x['případ a výsledek jádra'].startswith('90,0;0,1;0;1;false;false'))
assert ' 180 ' in ex5['případ a výsledek jádra'] and ex5['podle zákona'].startswith('90 0 90 90')
zapis('P3','P3 Proces: vede každý průchod řízením k výsledku?',f'**Žádná slepá ulička, smyčka ani nedosažitelný stav. Model má tři slabá místa:** osvobozenému podílu může přičíst 90 Kč, nepozná chybějící údaj o stáří stavby a lhůty vyhlášek hlavní výpočet sám nekontroluje.',f'''
## Nalezené problémy

{tab(['Problém','Rozsah','Nález'],[
['Zcela osvobozenému podílu při volbě `separate` model vyměří 90 Kč. § 15 odst. 4 takový podíl z minima vyjímá.',f'{pp5} z {n(P["průchodů"])} podání',N('N5')],
['Stavba bez údajů o dokončení a užívání se tváří stejně jako stavba užívaná až po 1. 1. 2027.',f'{n8} z {C["H ok"]} kontrol § 19c',N('N8')],
['Lhůty vyhlášek, kategorie obce a inflační koeficient mají v modelu vlastní funkce, hlavní výpočet je ale nevolá.','vlastnost modelu',N('N10')]])}

Příklad k N5: pozemky mají daň 90 Kč a podíl na stavbě je zcela osvobozený. Model předepíše 180 Kč, podle zákona to má být 90 Kč. Všech {pp5} případů je v [`odchylky.csv`](odchylky.csv).

## Procesní trasy

Trasa je jeden průchod řízením od začátku do konce. Každý přechod má odkaz na ustanovení, ze kterého plyne.

{tab(['Proces','Přechodů','Tras'],[[jm[a],str(sum(x['proces']==a for x in pc)),str(b)] for a,b in pp['podle_procesu'].items()]+[['**Celkem**',f'**{pp["prechodu"]}**',f'**{pp["pruchodu"]}**']],True)}

## Kontrola modelu na podáních

{tab(['Výsledek','Podání'],[['Model a zákon dávají totéž',n(P['shoda'])],['Nepřípustnou volbu odmítly obě strany',n(P['obě strany odmítly nepřípustnou volbu'])],['Model přidal 90 Kč (N5)',n(pp5)],['**Celkem**',f'**{n(P["průchodů"])}**']],True)}

Lhůty a hranice se ověřovaly zvlášť, všechny vyšly shodně: {C["H ok"]} kontrol § 19c, {C["V ok"]} lhůt vyhlášek a opatření, {C["I ok"]} inflačních koeficientů a {C["K ok"]} kategorií obcí.

## Meze

- Proces je přepis § 13a, 15, 16a, 16b a 19c. Navazující kroky podle daňového řádu (opravná a dodatečná přiznání, odvolání, vymáhání) v něm nejsou.
- Zvláštní lhůty podle § 13a jsou jen v procesním popisu, výpočetní model je nemá.

## Soubory

| Soubor | Co v něm je |
|---|---|
| [`prechody.csv`](prechody.csv) | {pp["prechodu"]} přechodů s podmínkou, lhůtou a oporou v zákoně |
| [`pruchody.csv`](pruchody.csv) | všech {pp["pruchodu"]} tras |
| [`odchylky.csv`](odchylky.csv) | podání, kde model počítá jinak než zákon |
| [`vysledek_procesu.json`](vysledek_procesu.json), [`vysledek_pruchodu.json`](vysledek_pruchodu.json) | souhrnné počty |
| [`proces.py`](proces.py) | vytvoří trasy a hledá slepé uličky |
| [`pruchody.py`](pruchody.py), [`Pruchody.lean`](Pruchody.lean) | porovnají podání s modelem |
''')

# P4: popisy vět jsou komentáře ze zdrojového souboru
vety=[]; popis=''
for x in re.finditer(r'/--(.*?)-/|^theorem (\w+)',(r/'P4/Overeni.lean').read_text('utf8'),re.S|re.M):
    if x[2]: vety.append((x[2],popis)); popis=''
    else: popis=re.sub(r'\s+',' ',x[1]).strip().replace(' m = 10^6 dílků koruny.','')
assert len(vety)==p4['vet']; obec,proti=vety[:p4['obecnych']],vety[p4['obecnych']:]; pom=[a for a,b in obec if not b]; assert all(b for _,b in proti)
nal={'zakon_vs_vzor':'N3','garaz_L_a_V_projde':'N6','dum_a_prislusenstvi_projde':'N6','zemedelska_jednotka_odmitnuta':'N7','osvobozeny_podil_90':'N5','prazdna_historie':'N8'}; assert set(nal)<={a for a,_ in proti}
popisy={**dict(vety),'dum_a_prislusenstvi_projde':'Dům (H) a příslušenství (I) na jednom listu také projdou.','settle_eq':'Obecný přepis výpočtu listu se shoduje s modelem.','skupina_proti_obci_a_ku':'§ 12 odst. 5 a 7: nižší koeficient skupiny nahradí koeficient celé obce, proti koeficientu katastru ale platí ten vyšší.','zakon_vs_vzor':'Zvýšení daně spolu s osvobozením: zákon 357 Kč, model a vzor 358 Kč.','den_dokonceni':'Stavba se změnou dokončenou 1. 1. přejde na nová pravidla týž rok, dokončenou 2. 1. až další rok.'}
radek=lambda a: [f'`{a}`',popisy[a]]
zapis('P4','P4 Důkazy: co platí pro všechny vstupy?',f'**Všech {p4["vet"]} nových vět prošlo.** {p4["obecnych"]} platí obecně, {p4["protiprikladu"]} jsou protipříklady na konkrétních číslech. K tomu patří 76 původních vět v [jádře](../jadro/).',f'''
## Protipříklady, které ukazují problém modelu

{tab(['Věta','Co ukazuje','Nález'],[[*radek(a),N(nal[a])] for a,_ in proti if a in nal])}

## Skoky, které plynou ze zákona

Nejde o chyby modelu. Malá změna vstupu tu mění daň nečekaně.

{tab(['Věta','Co ukazuje'],[radek(a) for a,_ in proti if a not in nal])}

## Obecné věty

{tab(['Věta','Co říká'],[radek(a) for a,b in obec if b])}

Zbylé {len(pom)} věty jsou pomocné: {', '.join(f'`{a}`' for a in pom)}.

## Jak důkazy číst

- Obecná věta platí pro libovolné vstupy, ne jen pro testované.
- Důkaz se týká modelu. Neříká, že model správně vykládá zákon.
- Důkazy neobsahují `sorry` ani `native_decide`. {p4["bez_axiomu"]} vět nepoužívá žádný axiom, ostatní jen standardní axiomy Leanu (`propext`, `Classical.choice`, `Quot.sound`).

## Soubory

| Soubor | Co v něm je |
|---|---|
| [`Overeni.lean`](Overeni.lean) | znění vět a důkazy |
| [`vysledek.json`](vysledek.json) | seznam vět a axiomů, které používají |
| [`over.py`](over.py) | přeloží důkazy a zkontroluje axiomy |
''')

# P5
zapis('P5','P5 Zpráva: co z toho plyne?','**Závěrečnou zprávu najdete v [README zákona](../README.md).** Tady jsou jen skripty, které ji skládají.','''
| Soubor | Co dělá |
|---|---|
| [`zprava.py`](zprava.py) | složí závěrečnou zprávu |
| [`prehledy.py`](prehledy.py) | složí zprávu i přehledy ve složkách P0 až P6 |

Čísla čtou skripty z uložených výsledků. README se proto neupravují ručně, mění se skript a spustí se znovu:

```bash
python -X utf8 P5/prehledy.py
```
''')

# P6
sk=ast.literal_eval(k['skupiny']) if isinstance(k['skupiny'],str) else k['skupiny']; I=k['scenar_IK_1_1']
por=['do 1 000','1 001–6 000','6 001–10 000','10 001–25 000','25 001–50 000','nad 50 000 bez Prahy','Praha']; assert set(por)==set(sk),set(sk)^set(por)
zapis('P6','P6 Dopady: koho se to týká a o kolik?',f'**Simulátor hotový není.** Hotový je [návrh](NAVRH.md), kontrola na výnosech {n(k["obci"])} obcí a ukázka na sedmi modelových poplatnících.',f'''
## Co zatím chybí nebo není doložené

- **Dopad na skutečné domácnosti a firmy** spočítaný není. Modeloví poplatníci jsou ilustrace, typy nemají váhy.
- **{d(k["nevysvetleno_mld"],2)} mld. Kč výnosu ({d(k["nevysvetleno_proc"])} %) změna sazeb nevysvětluje.** Může jít o místní koeficienty, novou výstavbu a další vlivy, rozdělené to není.
- **Složení daně je z roku 2023.** Novější podrobná daňová statistika v podkladech není.
- **Dva předpoklady nejsou doložené:** sazba daně z příjmů 21 % a plné uplatnění daně v nákladech podnikatelů.
- **S reakcí lidí a obcí** výpočet nepočítá.

## Kontrola na skutečném výnosu

{tab(['','mld. Kč'],[['Daň 2023 podle daňové statistiky',d(k['statistika_mld']['2023'],2)],['Totéž přepočtené jen změnou sazeb od roku 2024',d(k['mechanicky_z_2023_mld'],2)],['Skutečný výnos obcí 2025',d(k['vynos_1511_2025_mld'],2)],['Nevysvětleno',d(k['nevysvetleno_mld'],2)]],True)}

## Výnos podle velikosti obce v roce 2025

{tab(['Počet obyvatel','Obcí','Výnos (mld. Kč)','Kč na obyvatele'],[[a,n(sk[a]['obci']),d(sk[a]['vynos_mld'],2),n(sk[a]['na_obyvatele_Kc'])] for a in por],True)}

Výnos jednotlivých obcí má [`vynos_podle_obci_2025.csv`](vynos_podle_obci_2025.csv).

## Co by udělal inflační koeficient 1,1

{tab(['Rozpočet','Změna (mld. Kč)'],[['Obce, výnos daně','+'+d(I['obce_mld'],2)],['Stát, nižší daň z příjmů',d(I['stat_neprimo_dan_z_prijmu_mld'],2)],['Kraje a obce, nižší podíl na dani z příjmů',d(I['obce_kraje_neprimo_mld'],2)]],True)}

Z částky pro obce by asi {d(I["z_toho_podnikatele_mld"],2)} mld. Kč zaplatili podnikatelé. Jde o hrubý odhad bez reakce poplatníků. Přímý dopad na státní rozpočet je nula, celý výnos patří obcím.

Dopad na modelové poplatníky je v [závěrečné zprávě](../README.md#modeloví-poplatníci-kč-ročně) a v [`modelovi_poplatnici.csv`](modelovi_poplatnici.csv).

## Soubory

| Soubor | Co v něm je |
|---|---|
| [`NAVRH.md`](NAVRH.md) | návrh simulátoru, zdroje dat a podmínka, kdy je hotový |
| [`kalibrace.json`](kalibrace.json) | výsledky kontroly a otisky vstupních dat |
| [`vynos_podle_obci_2025.csv`](vynos_podle_obci_2025.csv) | výnos daně po obcích |
| [`modelovi_poplatnici.csv`](modelovi_poplatnici.csv) | sedm typů poplatníků, čtyři scénáře |
| [`kalibrace.py`](kalibrace.py) | kontrola na výnosech, potřebuje data mimo repozitář |
| [`domacnosti.py`](domacnosti.py) | výpočet modelových poplatníků jádrem v Leanu |
''')
print('přehledy P0 až P6 hotové')
