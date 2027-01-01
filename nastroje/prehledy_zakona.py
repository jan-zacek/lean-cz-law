"""P5: složí přehledy úrovní P0 až P4 a tabulku výsledků v README zákona z uložených výsledků kontrol.

Společný nástroj. Volá ho krátký skript P5/prehledy.py ve složce zákona, který doplní jen odkazy na situace a vlastní meze.
Nálezy v README zákona jsou psané ručně a skript je nemění: přepisuje jen oddíl „Výsledky podle úrovní“.
Čísla se berou z overeni.json, P1/souhrn.json, P2/pokryti.json, P3/proces.json a z tabulek, nic se neopisuje.
Zákon s vlastním skládaným README (celé README ze skriptu) použije jen funkci prehledy()."""
import csv, importlib.util, json, re, sys
from collections import Counter
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'zakony'))
from karty import karty
HLAVICKA='<!-- Tento soubor skládá P5/prehledy.py z výsledků kontrol. Ruční úpravy by se ztratily, měňte skript. -->\n'
ZNACKA='<!-- Tabulku skládá P5/prehledy.py z výsledků kontrol. -->'
PATA='\n\n---\n\n[Zpět na hodnocení zákona](../README.md)'
n=lambda x: f'{x:,}'.replace(',','\u00a0')
def datum(d): a=re.fullmatch(r'(\d{4})-(\d\d)-(\d\d)',d); return f'{int(a[3])}. {int(a[2])}. {a[1]}' if a else d
def bunka(t): return t.replace('|','\\|') or '–'
def sklonuj(k,a,b,c): return f'{n(k)} {a if k==1 else b if 2<=k<=4 else c}'
class Zakon:
    def __init__(self,root):
        self.r=r=Path(root).resolve(); J=lambda p: json.loads((r/p).read_text('utf8')) if (r/p).exists() else None; R=lambda p: list(csv.DictReader((r/p).read_text('utf-8-sig').splitlines(),delimiter=';')) if (r/p).exists() else []
        self.over=J('overeni.json'); self.souhrn=J('P1/souhrn.json'); self.pok=J('P2/pokryti.json'); self.proces=J('P3/proces.json')
        self.mf,self.pos,self.prech,self.lhuty,self.porov=R('P0/manifest.csv'),R('P1/posouzeni.csv'),R('P3/prechody.csv'),R('P3/lhuty.csv'),R('P2/porovnano.csv')
        self.zneni=sorted(k for k in self.souhrn if re.fullmatch(r'\d{4}-\d\d-\d\d',k)); self.karty=sorted(((o,nz,set(dict(pl).get('Úroveň','').replace(' a ',', ').split(', '))) for o,nz,pl in karty((r/'README.md').read_text('utf8'))),key=lambda x:int(x[0][1:]))
        self.vety=[]; v=sorted((r/'P4').glob('Vety*.lean')) if (r/'P4').exists() else []
        if v:
            t=v[0].read_text('utf8'); self.vety=[(m[2],' '.join((m[1] or '').split())) for m in re.finditer(r'(?:/--((?:(?!-/).)*)-/\s*)?^theorem (\w+)',t,re.M|re.S)]; self.vety_soubor=v[0].name
        self.popis={}
        if (r/'P2/kontrola.py').exists():
            sys.path.insert(0,str(r/'P2')); sys.dont_write_bytecode=True; s=importlib.util.spec_from_file_location('kontrola_zakona',r/'P2/kontrola.py'); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); self.popis=m.POPIS
    def zapis(self,p,t): c=self.r/p; c.parent.mkdir(exist_ok=True); c.write_text(HLAVICKA+t.strip()+PATA+'\n',encoding='utf8',newline='\n')
    def nalezy(self,uroven):
        x=[o for o,_,u in self.karty if uroven in u]; return ', '.join(x)
    def dukazy(self):   # nálezy s úrovní P4: ty, které zmiňuje popis některé věty zákona, a ty ostatní
        t=' '.join(d for _,d in self.vety); x=[o for o,_,u in self.karty if 'P4' in u]
        tady=[o for o in x if re.search(rf'\b{o}\b',t)]; return ', '.join(tady),', '.join(o for o in x if o not in tady)
def odrazky(m): return '\n'.join('- '+x for x in m)
def p0(z,meze):
    z.zapis('P0/README.md',f'''
# P0 Archiv: z jakých textů vycházíme

{sklonuj(len(z.mf),"soubor","soubory","souborů")} z úředních zdrojů. Každý má v [`manifest.csv`](manifest.csv) adresu, velikost a otisk SHA-256, otisky hlídá `zakony/citaty.py`.

| Soubor | Znění | Staženo | Bajtů |
| --- | --- | --- | ---: |
'''+'\n'.join(f'| `{x["soubor"]}` | {datum(x["zneni"])} | {datum(x["stazeno"])} | {n(int(x["bajtu"])) if x["bajtu"].isdigit() else "–"} |' for x in z.mf)+f'''

Soubory `.jsonl` jsou text po částech. Soubory `.fragmenty.json` mají navíc úřední označení míst a cíle odkazů, z nich čtou kontroly P1 až P3.

## Meze

{odrazky(["Úplné znění e-Sbírky je informativní. Závazné je znění vyhlášené ve Sbírce zákonů.",*meze])}
''')
def p1(z,meze):
    zav=Counter(x['zaver'] for x in z.pos); s=z.souhrn
    def radek(d): x=s[d]; return f'| {datum(d)} | {n(x["casti"])} | {n(x["paragrafu"])} | {n(x["poznamek"])} | {n(x["kotev_vnitrnich"])} | {n(x["vlastni_cteni_vnitrnich"])} | {n(x["vlastni_cteni_bez_cile"]+x["esbirka_bez_cile"]+x["stavba"]+x["poznamky"]+x["prilohy"])} |'
    N=z.nalezy('P1'); po=sorted({x['nalez'] for x in z.pos if x['zaver']=='pozorování' and x['nalez']},key=lambda o:int(o[1:])); vysl=(f'Ne vždy. K odkazům, číslování a zdrojům patří {N}.' if N else 'Ano, nález tu není.')+(f' K vědomí: {", ".join(po)}.' if po else '')
    x=s[z.zneni[-1]]
    z.zapis('P1/README.md',f'''
# P1 Odkazy: vede každý odkaz na existující ustanovení?

**{vysl}** Popis je v [README zákona](../README.md).

| Znění od | Částí textu | Paragrafů | Poznámek pod čarou | Vnitřních odkazů podle e-Sbírky | Vnitřních odkazů podle vlastního čtení | Označených řádků |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
'''+'\n'.join(map(radek,z.zneni))+f'''

Odkazy se čtou dvakrát a nezávisle: jednou podle značek a cílů, které uvádí e-Sbírka, podruhé z prostého textu, kde se najde i odkaz bez značky. Vedle toho se kontroluje stavba: dvojí označení, souvislé řady odstavců, písmen a bodů, poznámky pod čarou a přílohy.

'''+(f'''Každý označený řádek musí mít závěr v [`posouzeni.csv`](posouzeni.csv), jinak [`odkazy.py`](odkazy.py) skončí chybou. Tabulka závěrů má {sklonuj(len(z.pos),"řádek","řádky","řádků")}'''+(': '+', '.join(f'{k} {n(v)}×' for k,v in sorted(zav.items())) if zav else '')+f'''. Jeden nedostatek může mít řádků víc, proto jich bývá víc než nálezů.''' if z.pos else 'Kontrola neoznačila žádný řádek, který by bylo potřeba posoudit. Kdyby se objevil, [`odkazy.py`](odkazy.py) skončí chybou, dokud nedostane závěr.')+f'''

## Meze

{odrazky(["Kontrola pozná odkaz bez cíle. Odkaz, který má cíl, ale věcně špatný, nepozná.",f"Odkazy na jiné předpisy se neověřovaly, ve znění od {datum(z.zneni[-1])} jich je {n(x['kotev_na_jine_predpisy'])}.","Počty odkazů se liší od počtů v životních situacích. Situace počítají jiným programem a v některém případě i jiné znění a odkazy do jiných předpisů.","Vlastní čtení rozumí paragrafům, odstavcům, písmenům, bodům, výčtům a rozsahům. Slovní odkazy („předchozí věta“) nečte.",*([] if (z.r/'P1/novela.json').exists() else ["Promítnutí novel do úplného znění a odkazy na místa, která novela přečíslovala, se u tohoto zákona strojově nekontrolují."]),*meze])}
''')
def p2(z,situace,meze):
    p=z.pok; v=z.over or {}; t=''
    if z.popis:
        t=f'''## Vlastní model

Model je v [`jadro/`](../jadro/). Kontrolní výpočet [`kontrola.py`](kontrola.py) čte částky, sazby a lhůty přímo z archivovaného textu a počítá je jiným postupem, z modelu nic nepřebírá.

| Ustanovení | Co se počítá | Případů | Rozdílů |
| --- | --- | ---: | ---: |
'''+'\n'.join(f'| {u} | {bunka(c)} | {n(v["porovnano"][k])} | 0 |' for k,(u,c) in z.popis.items())+f'''

Celkem {n(v["porovnanych_radku"])} porovnaných případů, rozdílů {n(v["rozdilu"])}. Případy jsou na hranicích a náhodné s pevným začátkem, takže se dají zopakovat.

'''
    if situace: t+='## V životních situacích\n\n'+'\n'.join(f'- [{a}](../../../situace/{b}/): {c}' for a,b,c in situace)+'\n\n'
    N=z.nalezy('P2')
    z.zapis('P2/README.md',f'''
# P2 Význam: co se v zákoně dá počítat a co je porovnané

**Porovnané je aspoň zčásti {n(p["porovnano"])} z {n(p["ustanoveni"])} ustanovení.** {"K výpočtu a významu patří "+N+"." if N else "Nález z výpočtu tu není."}

{t}## Pokrytí celého zákona

| Stav | Ustanovení |
| --- | ---: |
| porovnáno aspoň zčásti | {n(p["porovnano"])} |
| neporovnáno, obsahuje lhůtu nebo číselnou mez | {n(p["da_se_pocitat"])} |
| neporovnáno, posuzuje člověk | {n(p["posuzuje_clovek"])} |

[`pokryti.csv`](pokryti.csv) má řádek pro každý paragraf a přílohu znění od {datum(p["zneni"])}. Skládá ho [`pokryti.py`](pokryti.py) hledáním v textu.

## Meze

{odrazky(["„Porovnáno“ se týká jen uvedených odstavců, ne celého paragrafu.","Kontrolní výpočet a model psal tentýž autor nad stejným textem. Společný omyl ve výkladu proto porovnání neodhalí.","Hledání podle slov přehlédne mez zapsanou slovy a započítá číslo, které mezí není. „Posuzuje člověk“ znamená jen to, že skript lhůtu ani číslo nenašel.",*meze] if z.popis else ["„Porovnáno“ se týká jen uvedených odstavců, ne celého paragrafu.","Hledání podle slov přehlédne mez zapsanou slovy a započítá číslo, které mezí není. „Posuzuje člověk“ znamená jen to, že skript lhůtu ani číslo nenašel.",*meze])}
''')
def p3(z,situace,meze):
    p,q=z.pok,z.proces; t=''
    if q:
        t='**'+sklonuj(q["procesu"],"řízení je zapsané","řízení jsou zapsaná","řízení je zapsaných")+f' jako tabulka {n(q["prechodu"])} přechodů, slepá ulička v ní není.** Program prošel {sklonuj(q["pruchodu"],"cestu","cesty","cest")} od začátku do konce ([`pruchody.csv`](pruchody.csv)). U každého přechodu ověřil, že ustanovení existuje a citovaná slova v něm doslova jsou ([`prechody.csv`](prechody.csv)).\n\n'
        for x in dict.fromkeys(r['proces'] for r in z.prech):
            t+=f'## {x[0].upper()+x[1:]}\n\n| Z | Do | Kdy | Lhůta | Ustanovení |\n| --- | --- | --- | --- | --- |\n'+'\n'.join('| '+' | '.join(bunka(re.sub(r'^\[konec\] ','**konec:** ',r[k]).replace(' + ',', ')) for k in ('z','do','podmínka','lhůta','ustanovení'))+' |' for r in z.prech if r['proces']==x)+'\n\n'
    else: t='**Vlastní tabulku řízení zákon nemá.**\n\n'
    N=z.nalezy('P3')
    if N: t+=f'K procesu a lhůtám patří {N}.\n\n'
    if situace: t+='Další průchody jsou v situaci '+', '.join(f'[{a}](../../../situace/{b}/)' for a,b,_ in situace)+'.\n\n'
    if p['lhut']:
        top=', '.join(f'{k} ({v}×)' for k,v in sorted(p["lhuty_podle_delky"].items(),key=lambda q:-q[1])[:5])
        t+=f'## Soupis lhůt\n\n[`lhuty.csv`](lhuty.csv) uvádí {sklonuj(p["lhut"],"lhůtu nebo dobu","lhůty a doby","lhůt a dob")} v {n(p["ustanoveni_s_lhutou"])} ustanoveních znění od {datum(p["zneni"])}, u každé i okolní text. Nejčastější: {top}.\n'
    else: t+=f'## Soupis lhůt\n\nVe znění od {datum(p["zneni"])} kontrola žádnou lhůtu zapsanou číslem nenašla.\n'
    m=["Lhůta zapsaná slovy v soupisu chybí a soupis neříká, od kdy lhůta běží."]
    if q: m=["Tabulka zachycuje jen hlavní trasy, ne každou odbočku. Které to jsou, vybral člověk.","Kontrola ověřuje, že citovaná slova v zákoně stojí. Zda přechod celé pravidlo vystihuje, neověřuje."]+m
    z.zapis('P3/README.md','\n# P3 Proces: řízení a lhůty\n\n'+t+f'\n## Meze\n\n{odrazky([*m,*meze])}\n')
def p4(z,situace,meze):
    if not z.vety: return
    tady,jinde=z.dukazy(); S=', '.join(f'[{a}](../../../situace/{b}/P4/)' for a,b,_ in situace)
    N=' '.join(x for x in (f'Nálezy opřené o tyto věty: {tady}.' if tady else '',f'Důkazy k {jinde} jsou v situaci {S}.' if jinde else '') if x) or 'Nález se o ně neopírá.'
    z.zapis('P4/README.md',f'''
# P4 Důkazy: co o modelu platí vždy

**{sklonuj(len(z.vety),"dokázaná věta","dokázané věty","dokázaných vět")}.** Porovnání v [P2](../P2/) zkouší jen vybrané případy, věta platí pro všechny vstupy modelu. {N}

| Věta | Co říká |
| --- | --- |
'''+'\n'.join(f'| `{j}` | {bunka(d or "pomocný krok pro další důkazy")} |' for j,d in z.vety)+f'''

Věty jsou v [`{z.vety_soubor}`]({z.vety_soubor}). [`../overit.py`](../overit.py) hlídá, že projdou bez vynechaných důkazů a stojí jen na standardních axiomech Leanu.

{"Další věty o tomto zákoně jsou v situaci "+", ".join(f"[{a}](../../../situace/{b}/P4/)" for a,b,_ in situace)+"."+chr(10)+chr(10) if situace else ""}## Meze

{odrazky(["Důkaz platí o modelu, ne o zákonu samotném. Že model odpovídá textu, dokládá P2.",*meze])}
''')
def prehledy(root,situace=(),meze=None):
    """situace = [(název, složka, co je v ní porovnané)], meze = {'P2': [věty navíc], …}"""
    z=Zakon(root); m=meze or {}
    if not z.over or not z.over['vse_ok']: raise SystemExit('overeni.json chybí nebo hlásí chybu, nejdřív spusťte overit.py')
    p0(z,m.get('P0',[])); p1(z,m.get('P1',[])); p2(z,situace,m.get('P2',[])); p3(z,situace,m.get('P3',[])); p4(z,situace,m.get('P4',[])); return z
def tabulka(z,situace,bez_modelu=''):
    x=z.souhrn[z.zneni[-1]]; p,v=z.pok,z.over; vys=lambda u: z.nalezy(u) or 'bez nálezu'; S=', '.join(f'[{a}](../../situace/{b}/)' for a,b,_ in situace)
    navrh=sum(q['status'].startswith('návrh') for q in z.mf)
    zn=', '.join(datum(q['zneni']) for q in {q['zneni']:q for q in z.mf if not q['status'].startswith('návrh')}.values())+(f'; z toho {sklonuj(navrh,"text","texty","textů")} návrhu, který neplatí' if navrh else '')
    r=['| Úroveň | Co se kontrolovalo | Výsledek |','| --- | --- | --- |',f'| [P0 Archiv](P0/) | {sklonuj(len(z.mf),"soubor","soubory","souborů")}, znění: {zn} | otisky v manifestu |',
       f'| [P1 Odkazy](P1/) | stavba textu a {n(x["vlastni_cteni_vnitrnich"])} vnitřních odkazů ve znění od {datum(z.zneni[-1])}, čtené dvakrát | {vys("P1")} |']
    if z.popis: r.append(f'| [P2 Význam](P2/) | {n(v["porovnanych_radku"])} případů modelu proti výpočtu z textu, {n(p["porovnano"])} z {n(p["ustanoveni"])} ustanovení aspoň zčásti{", část v situaci "+S if situace else ""} | {vys("P2")} |')
    else: r.append(f'| [P2 Význam](P2/) | {bez_modelu or n(p["porovnano"])+" z "+n(p["ustanoveni"])+" ustanovení aspoň zčásti v situaci "+S} | {vys("P2")} |')
    q=z.proces; r.append('| [P3 Proces](P3/) | '+(f'{sklonuj(q["prechodu"],"přechod","přechody","přechodů")} v {sklonuj(q["procesu"],"řízení","řízeních","řízeních")}, ' if q else '')+f'soupis {n(p["lhut"])} lhůt | {z.nalezy("P3") or ("žádná slepá ulička" if q else "řízení zákon neupravuje")} |')
    if z.vety: r.append(f'| [P4 Důkazy](P4/) | {sklonuj(len(z.vety),"věta","věty","vět")} o modelu{", další v situaci "+", ".join(f"[{a}](../../situace/{b}/P4/)" for a,b,_ in situace) if situace else ""} | {z.nalezy("P4") or "vše dokázáno"} |')
    elif situace: r.append('| P4 Důkazy | věty v situaci '+', '.join(f'[{a}](../../situace/{b}/P4/)' for a,b,_ in situace)+f' | {z.nalezy("P4") or "bez nálezu"} |')
    else: r.append(f'| P4 Důkazy | {bez_modelu or "–"} | – |')
    return '\n'.join(r)
def hlavni(root,situace=(),meze=None,bez_modelu='',navic=''):
    """Přehledy a oddíl „Výsledky podle úrovní“ v README. navic = řádky tabulky nebo věty za tabulkou."""
    z=prehledy(root,situace,meze); c=z.r/'README.md'; t=c.read_text('utf8'); nadpis='## Výsledky podle úrovní'
    novy=f'{nadpis}\n\n{ZNACKA}\n\n{tabulka(z,situace,bez_modelu)}\n'+(('\n' if not navic.startswith('|') else '')+navic+'\n' if navic else '')
    if t.count(nadpis)!=1: raise SystemExit(f'README má mít právě jeden oddíl „{nadpis}“')
    a,b=t.split(nadpis); dal=re.search(r'^## ',b,re.M); c.write_text(a+novy+('\n'+b[dal.start():] if dal else ''),encoding='utf8',newline='\n'); print('Přehledy složené.')
