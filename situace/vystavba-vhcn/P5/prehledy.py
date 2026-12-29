"""Složí README ve složkách P1 až P4 z uložených výsledků a ověří čísla v ručně psaných hodnoceních.
python -X utf8 P5/prehledy.py"""
import csv, json, re
from pathlib import Path
V=Path(__file__).resolve().parents[1]; Z=V.parents[1]/'zakony'
tab=lambda p: list(csv.DictReader((V/p).read_text('utf-8-sig').splitlines(),delimiter=';'))
js=lambda p: json.loads((V/p).read_text('utf8'))
c=lambda n: f'{int(n):,}'.replace(',',' ')
HLAV='<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->\n'
def md(h,rows,vpravo=()):
    return '\n'.join('| '+' | '.join(map(str,r))+' |' for r in [h,['---:' if i in vpravo else '---' for i in range(len(h))],*rows])
def zapis(p,t): (V/p/'README.md').write_text(HLAV+t.strip()+'\n',encoding='utf8',newline='\n')
SL={'127':'127-2005-elektronicke-komunikace','194':'194-2017-koordinace-staveb-infrastruktury','200':'200-1994-zememerictvi','215':'215-2026-novela-stavebniho-zakona','218':'218-2026-site-s-velmi-vysokou-kapacitou','219':'219-2026-doprovodny-zakon-k-218-2026','245':'245-2000-statni-svatky','283':'283-2021-stavebni-zakon','416':'416-2009-strategicky-vyznamna-infrastruktura','500':'500-2004-spravni-rad','GIA':'eu-2024-1309-gigabitova-infrastruktura'}
def nalez(z,n):
    """Odkaz na nález i s kotvou, kterou z nadpisu vytvoří GitHub."""
    t=(Z/SL[z]/'README.md').read_text('utf8'); m=re.search(rf'^### ({n}: .+)$',t,re.M)
    k='#'+re.sub(r'[^\w\- ]','',m[1].lower()).replace(' ','-') if m else ''
    if not m and f'**{n}: ' not in t: raise SystemExit(f'{z} {n} v hodnocení chybí')
    return f'[{z if z=="GIA" else "č. "+z} {n}](../../../zakony/{SL[z]}/README.md{k})'

# P1
s={r['stav']:int(r['pocet']) for r in tab('P1/souhrn.csv')}; pr=tab('P1/predpisy.csv'); P={r['predpis']:r for r in pr}; vse=sum(s.values())
mimo=sum(int(r['mimo']) for r in pr); assert vse==sum(int(r['odkazu']) for r in pr)
NAL=[('127','N1','Přestupek trestá porušení povinnosti ze zrušeného § 42','trvá'),('127','N2','§ 88a odkazuje na neexistující odstavec 7','trvá'),('127','N3','§ 129 má dva odstavce 5','trvá'),('127','N4','Odkaz na odst. 1 v § 54, který odstavce nemá','trvá, bez dopadu'),('500','N1','Odkaz na odst. 1 v § 115, který odstavce nemá','trvá, bez dopadu'),
 ('215','N1','Dělená účinnost rozpojila čtyři dvojice změn','jen prosinec 2026'),('283','N1','§ 264 odkazuje na § 111a, který ještě neplatí','jen prosinec 2026'),('283','N2','Přestupek odkazuje na zrušený § 244','jen prosinec 2026'),('283','N3','§ 116 má dva odstavce 3','do 31. 12. 2026'),('283','N4','Chybí poznámka pod čarou č. 80','jen prosinec 2026'),('416','N1','§ 2n má dva odstavce 4','jen prosinec 2026')]
zapis('P1',f'''# P1 Odkazy: vede každý odkaz na existující ustanovení?

**Ne vždy. {len(NAL)} nálezů v {len({x[0] for x in NAL})} předpisech, věcný dopad má hlavně přestupek navázaný na zrušený § 42 zákona o elektronických komunikacích.** Většina ostatních se týká jen prosince 2026, kdy část novely stavebního zákona platila dřív než zbytek.

## Nalezené problémy

{md(['Problém','Trvání','Nález'],[[t,d,nalez(z,n)] for z,n,t,d in NAL])}

Vedle nálezů jsou tři pozorování, která vadou být nemusejí: {nalez('283','O1')}, {nalez('200','O1')} a {nalez('219','O1')}.

## Kontrola odkazů

{md(['Předpis','Odkazů','Chybějící cíl','Program neurčil','Mimo archiv'],[[f"[č. {r['predpis']} Sb.](../../../zakony/{SL[r['predpis'].split('/')[0]]}/)",*(c(r[k]) for k in ('odkazu','chybi','neurceno','mimo'))] for r in pr]+[['**Celkem**',*(f"**{c(sum(int(r[k]) for r in pr))}**" for k in ('odkazu','chybi','neurceno','mimo'))]],(1,2,3,4))}

Odkaz je jeden zápis v textu ve znění platném 17. 12. 2026. Chybějící cíl je paragraf, odstavec, část rozsahu nebo poznámka, které ve znění nejsou. Novela č. 215/2026 Sb. v tabulce není, její odkazy se četly až ve znění od 1. 1. 2027.

## Meze

- {c(s['neurčeno'])} odkazů program neurčil a {c(s['kandidát dle názvu'])} přiřadil jen podle názvu předpisu. Chyba v nich vyloučená není.
- Program pracuje s odkazy, které vyznačila e-Sbírka. Odkaz, který e-Sbírka nevyznačila, může chybět.
- Existující cíl neznamená správný cíl. Smysl odkazu se kontroloval jen u ustanovení použitých v P2.
''')

# P2
pv=tab('P2/vysledky.csv'); r=tab('P2/pravidla.csv'); scen=len(pv); assert all(x['Stav']=='OK' for x in pv)
POP=dict(evidence='Musí se práce zapsat do evidence, nebo platí výjimka do 100 m?',drobna='Je stavba sítě drobná, tedy bez povolení?',pripoloz='Splňuje přípolož podmínky § 2i zákona č. 416/2009 Sb.?',prechod='Do kdy se zapíší stavby rozpracované před účinností zákona?',mez='Kdy nejpozději zapsat práce před podáním žádosti?',spoustec='Začíná povinnost zápisu dřív podle nařízení, nebo podle zákona?',prevzeti='Nahradí převzetí údajů ze stavebního úřadu vlastní aktualizaci?',opusteni='Kdy se má za to, že stavebník od záměru upustil?',eu='Lze žádost zamítnout pro nezveřejněné informace?',vady='Kdy se vadná žádost považuje za bezvadnou?',vhcn='Kdy uplyne lhůta zvláštního postupu?',rychle='Kdy uplyne lhůta zrychleného řízení?',fikce='Vzniklo povolení uplynutím lhůty?',prava_cesty='Týká se žádost práv cesty, kde povolení mlčením nevzniká?',osvedceni='Do kdy se vydá osvědčení?',prezkum='Lze povolení ještě přezkoumat?',stary='Podle čeho doběhnou stará řízení a smlouvy?',okna='Která ze dvou úvodních lhůt skončí dřív?',soubeh='Které cesty k povolení připadají v úvahu?')
ZK=lambda t: re.sub(r'\bA(?=\d)','č. 218 § ',re.sub(r'\bS(?=\d)','č. 283 § ',re.sub(r'\bL2i','č. 416 § 2i',re.sub(r'GIA ','nařízení čl. ',t))))
p2=js('P2/vysledek.json'); komb=p2['kombinaci_stavby']+p2['kombinaci_rizeni']; assert p2['scenaru']==scen
zapis('P2',f'''# P2 Význam: říkají předpisy dohromady jednu věc?

**Ne vždy. Na čtyřech místech není zákon č. 218/2026 Sb. jednoznačný, sám o sobě nebo ve vztahu k nařízení EU a jiným zákonům.** Jde o otázky výkladu, ne o prokázané chyby.

## Nalezené problémy

{md(['Problém','Čeho se týká','Nález'],[['Dvě povolení uplynutím lhůty, 60 a 30 dnů, bez pravidla o přednosti','souběh se stavebním zákonem',nalez('218','N2')],['Povinnost zapsat práce začíná jinou událostí než v nařízení','evidence plánovaných prací',nalez('218','N3')],['U hranice 100 m není řečeno, zda platí pro úsek, nebo celý záměr','výjimka z evidence a koordinace',nalez('218','N4')],['Odkaz na celý § 2i zahrnuje i pravidla o kolaudaci a územním plánu','práce bez povolení',nalez('218','N5')]])}

Pozorování {nalez('GIA','O1')} popisuje dvě úvodní lhůty, které neběží souběžně.

## Co model posuzuje

{md(['Otázka','Opora','Scénářů'],[[POP[x['Funkce']],ZK(x['Pramen']),x['Testů']] for x in r],(2,))}

Všech {scen} scénářů vyšlo podle očekávání. K nim přibylo {c(komb)} kombinací vstupů pro evidenci, drobné stavby, souběh cest a zrychlené řízení. Přehled je ve [`vysledky.csv`](vysledky.csv), znění použitých ustanovení v [`prameny.csv`](prameny.csv).

## Meze

- Očekávané výsledky i pravidla vycházejí ze stejného čtení zákona. Shoda ukazuje, že model dělá, co má, ne že je výklad správný.
- Skutečnost, kterou nikdo neověřil, model nedomýšlí a vrátí „ověřit“.
- Pravidla nepokrývají celé zákony, jen kroky potřebné k povolení stavby sítě.
''')

# P3
pp,pru=js('P3/vysledek_procesu.json'),js('P3/vysledek_pruchodu.json'); so=tab('P3/souhrn.csv'); pub=tab('P3/publikace.csv')
def poc(v,vy): return sum(int(x['pocet']) for x in so if x['vetev']==v and x['vysledek']==vy)
NZ=dict(ROZHODNUTO_DRIVE='Úřad rozhodl před posledním dnem',ROZHODNUTO='Úřad rozhodl poslední den lhůty',KLADNA_REZERVA='Včasný podnět, na rozhodnutí zbývá čas',NULOVA_REZERVA='Včasný podnět přišel v poslední možný den rozhodnutí',VCASNY_PO_MEZI='**Včasný podnět, ale rozhodnout už nelze**',POZDNI_PODNET='Podnět přišel pozdě',BEZ_PODNETU_NELZE='Bez podnětu, přezkum z moci úřední zákon nepřipouští',BEZ_PODNETU_PO_MEZI='Bez podnětu, konečná lhůta uplynula dřív než lhůta pro podnět',MOZNO_EX_OFFICIO='Bez podnětu, přezkum z moci úřední je možný',OVERIT='Chybí údaj, je potřeba ověřit',ZAMITNUTO='Žádost zamítnuta',BEZ_POVOLENI='Drobná stavba, povolení není potřeba')
assert poc('S','VCASNY_PO_MEZI')==0 and set(NZ)=={x['vysledek'] for x in so}
cal=pru['calendar']; mi=min(int(k) for v in cal.values() for k in v); ma=max(int(k) for v in cal.values() for k in v)
prvni=next(int(x['zpozdeni']) for x in pub if int(x['rezerva_A'])<0)
ram=[0,30,39,40,45,60]
zapis('P3',f'''# P3 Proces: vede každý průchod řízením k výsledku?

**Ano, slepá ulička se nenašla. V postupu podle zákona č. 218/2026 Sb. ale může včasný podnět k přezkumu přijít až po dni, do kdy se dá rozhodnout.** Zrychlené řízení podle stavebního zákona tuto mezeru nemá.

## Nalezený problém

{md(['Problém','Rozsah v modelu','Nález'],[['Lhůta pro rozhodnutí běží od uplynutí lhůty pro povolení, lhůta pro podnět až od zveřejnění osvědčení',f"{c(poc('A','VCASNY_PO_MEZI'))} průchodů zvláštním postupem, 0 zrychleným řízením",nalez('218','N1')]])}

Příklad: bezvadná žádost podaná 4. 1. 2027, osvědčení vydané 12. 3. 2027.

{md(['Zveřejnění po','Zveřejněno','Podnět lze podat do','Rozhodnout lze do','Zbývá dnů'],[[f"{x['zpozdeni']} dnech",*('{2}. {1}. {0}'.format(*map(int,x[k].split('-'))) for k in ('zverejneni','posledni_podnet','mez_A')),x['rezerva_A']] for x in pub if int(x['zpozdeni']) in ram],(4,))}

Mezera v příkladu začíná při prodlevě {prvni} dnů. Podle dne podání v roce 2027 je to {mi} až {ma} dnů.

## Procesní trasy

Model má {pp['states']} stavů a {pp['edges']} přechodů, z nich vznikne {pp['runs']} různých průchodů. S různou délkou prodloužení, prodlevy zveřejnění a dnem podnětu jich je {c(pru['runs'])}:

{md(['Výsledek','Zvláštní postup (č. 218/2026)','Zrychlené řízení (č. 283/2021)'],[[NZ[k],c(poc('A',k)),c(poc('S',k))] for k in NZ if k!='BEZ_POVOLENI'],(1,2))}

Zbývá jeden průchod pro drobnou stavbu, která povolení nepotřebuje. Průchody, ve kterých běží lhůta, jsou spočítané dvakrát: s posunem jejího konce na pracovní den a bez něj.

## Meze

- Počty popisují testovací mřížku. Neříkají, jak často situace nastane.
- Model nehodnotí nečinnost úřadu, ochranu proti ní ani soudní přezkum.
- Vyvlastnění, posuzování vlivů na životní prostředí a památková péče v grafu nejsou.
''')

# P4
p4=js('P4/vysledek.json'); assert p4['vet']==len(p4['axiomy']) and p4['prvni_presah_dni']==prvni
VE=[('Lhuty','threshold','Mezera vznikne právě tehdy, když prodleva zveřejnění překročí mez danou lhůtami','libovolné lhůty'),('Lhuty','sharp','Tato mez je přesná, o den kratší prodleva mezeru nezpůsobí','libovolné lhůty'),('Lhuty','exclusion','Po vydaném rozhodnutí už povolení uplynutím lhůty vzniknout nemůže','libovolný průchod'),('Lhuty','overlap','Pořadí dvou úvodních lhůt závisí jen na odstupu podání a obdržení','libovolný den'),('Protipriklad','publication_based','Lhůta od zveřejnění dlouhá aspoň 15 dnů mezeru mít nemůže','libovolný den'),('Protipriklad','no_gap_through_39','V příkladu z ledna 2027 do 39 dnů mezera není','příklad'),('Protipriklad','first_gap','Při 40 dnech už je','příklad'),('Protipriklad','counterexample','Tvrzení „každý včasný podnět přijde dřív, než skončí lhůta pro rozhodnutí“ neplatí','protipříklad'),('Protipriklad','duplicate_2n','Odkaz na zdvojený odstavec nemá jednoznačný cíl','protipříklad'),('Pravidla','splitCounterexample','Tři úseky po 80 m výjimku mají, 240 m vcelku ne','protipříklad'),('Pravidla','differentReview','Bez podnětu lze přezkoumat jen povolení ze zrychleného řízení','porovnání zákonů'),('Graf','acyclic','Řízení se nemůže zacyklit','celý graf'),('Graf','shortest','K mezeře vede nejkratší cesta o devíti krocích','celý graf')]
for m,v,*_ in VE: assert f'Vhcn.{m}.{v}' in p4['axiomy'],(m,v)
sr=p4['shodne_radky']
zapis('P4',f'''# P4 Důkazy: co platí pro všechny vstupy?

**Mezera ve lhůtách není náhoda jednoho kalendáře. Lean dokazuje přesnou podmínku, kdy vznikne, a také to, že lhůta počítaná od zveřejnění ji mít nemůže.** Všech {p4['vet']} vět prošlo jen se standardními axiomy, {p4['bez_axiomu']} z nich žádný axiom nepotřebuje.

## K čemu se důkazy vztahují

{md(['Věta','Co říká','Platí pro'],[[f'[`{v}`](VystavbaVhcn/{m}.lean)',t,k] for m,v,t,k in VE])}

Nejdůležitější věty patří k nálezu {nalez('218','N1')}. Zbylé věty jsou pomocné.

Pokud se konec lhůty posouvá na pracovní den, předpokládají první dvě věty, že konečná lhůta sama na pracovní den připadne.

## Porovnání s Pythonem

Stejné lhůty počítá zvlášť Lean a zvlášť Python. Výsledky se porovnávají řádek po řádku a shodují se všechny:

{md(['Co se porovnává','Řádků'],[['Pracovní dny a posuny lhůt',c(sr['pracovni_dny'])],['Kalendář roku 2027',c(sr['kalendar_lhut'])],['Souběh úvodních lhůt',c(sr['soubehy_lhut'])],['Průchody řízením',c(sr['pruchody'])],['**Celkem**',f"**{c(p4['shodne_celkem'])}**"]],(1,))}

## Meze

- Lean dokazuje vlastnosti modelu. Že model správně čte zákon, dokázat neumí.
- Lean i Python vycházejí ze stejného výkladu. Shoda vylučuje chybu ve výpočtu, ne ve výkladu.
- Věta o dělení trasy je jen počet. Zda se dělení připouští, je otázka výkladu.
''')

# Čísla v ručně psaných hodnoceních
o=lambda n: c(P[n]['odkazu'])
KONTROLA=[(V/'README.md',[f"| {c(vse)} odkazů devíti",f"{c(s['neurčeno'])} odkazů program neurčil, {c(mimo)} vede mimo archiv",f"19 pravidel, {scen} scénářů",f"{c(komb)} kombinací",f"{pp['states']} stavů, {pp['edges']} přechodů, {pp['runs']} průchodů; s různými lhůtami {c(pru['runs'])} průchodů",f"ve {c(poc('A','VCASNY_PO_MEZI'))} průchodech",f"{p4['vet']} vět, {c(p4['shodne_celkem'])} výsledků",f'přesně na {prvni} dnech']),
 (Z/SL['218']/'README.md',[f"{o('218/2026')} odkazů",f'{mi} až {ma} dnů',f"{P['218/2026']['mimo']} odkazů vede mimo archiv",f'při prodlevě {prvni} dnů','zbývá 39 dnů']),
 (Z/SL['283']/'README.md',[f"{o('283/2021')} odkazů v prosincovém",f"U {P['283/2021']['neurceno']} odkazů"]),
 (Z/SL['416']/'README.md',[f"{P['416/2009']['neurceno']} z {o('416/2009')} program neurčil"]),
 (Z/SL['127']/'README.md',[f"{o('127/2005')} odkazů"]),
 (Z/SL['500']/'README.md',[f"{o('500/2004')} odkazů, {P['500/2004']['neurceno']} program neurčil"]),
 (Z/SL['200']/'README.md',[f"{o('200/1994')} odkazů, {P['200/1994']['neurceno']} z nich program neurčil"]),
 (Z/SL['219']/'README.md',[f"všech {o('219/2026')} odkazů, {P['219/2026']['mimo']} z nich vede"]),
 (Z/SL['GIA']/'README.md',[f"{s['článek GIA']} odkazů zákona č. 218/2026"])]
assert P['219/2026']['neurceno']=='0' and len(r)==19 and pub[0]['rezerva_A']=='39'
n=0
for p,texty in KONTROLA:
    t=p.read_text('utf8')
    for x in texty:
        if x not in t: raise SystemExit(f'{p}: neodpovídá výsledkům, očekává se „{x}“')
        n+=1
print(f'OK 4 přehledy, {n} čísel v hodnoceních')
