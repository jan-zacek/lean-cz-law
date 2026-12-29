"""Orientační výpočet daně z běžných údajů. Počítá kontrolním výpočtem zakon.py, který se v P2 porovnává s modelem v Leanu.

python -X utf8 P2/spocitej.py --praha 4 --jednotka byt:82 --jednotka garaz:18
python -X utf8 P2/spocitej.py --obyvatel 3500 --mk 1,5 --stavba dum:120,podlazi=100 --pozemek zastavena:400 --pozemek "orna:500,cena=11,18"

Stavba      druh:zastavěná plocha   dum, prislusenstvi, chata, prislusenstvi-chaty, garaz, zemedelstvi, prumysl, podnikani, ostatni
            podlazi=100+80          plochy dalších nadzemních podlaží; podnikani=30 plocha pro podnikání v domě; park=ano národní park nebo I. zóna CHKO
Jednotka    druh:podlahová plocha   byt, garaz, zemedelstvi, prumysl, podnikani
            koeficient=1,20         jinak 1,22 (bytový dům a podíl na pozemku, § 10 odst. 3); podnikani=30 plocha pro podnikání v bytě
Pozemek     druh:výměra             orna, trava, les, zpevnena-zemedelska, zpevnena-podnikani, stavebni, nevyuzitelna, jina, vybrana-ostatni, zastavena
            cena=11,18              cena za m² z vyhlášky č. 298/2014 Sb., povinná u orna a trava; les se počítá cenou 3,80 Kč za m²
Kterákoli položka může mít mk=3     místní koeficient, který se na ni nakonec použije, je-li jiný než koeficient obce
Praha: --praha 4 nebo --praha Kunratice doplní všechny koeficienty podle vyhlášky č. 11/2024 ve znění č. 12/2025.
Obec: --obec Beroun najde počet obyvatel ve vyhlášce č. 145/2026 Sb. (§ 12f). Stejné názvy rozliší okres: --obec "Lhota, Kladno".
Jinde než v Praze: --mk koeficient obce, --zvyseni když obec vyhláškou zvýšila koeficient velikosti o jednu kategorii.
Každá položka je samostatný list. Osvobození, pravidla § 19c pro novostavby a prodloužené lhůty výpočet neřeší."""
import argparse, html, json, re, sys, zipfile
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent)); from zakon import vypocet
ST=dict(zip('dum prislusenstvi chata prislusenstvi-chaty garaz zemedelstvi prumysl podnikani ostatni'.split(),range(9)))
JE=dict(zip('byt garaz zemedelstvi prumysl podnikani'.split(),range(5)))
PO=dict(zip('orna trava les zpevnena-zemedelska zpevnena-podnikani stavebni nevyuzitelna jina vybrana-ostatni zastavena'.split(),range(10)))
PO.update(zahrada=0,vinice=0,chmelnice=0,sad=0)         # stejná skupina jako orná půda (§ 5a odst. 1 písm. a)
KAT=['do 1 000 obyvatel','1 001 až 6 000 obyvatel','6 001 až 10 000 obyvatel','10 001 až 25 000 obyvatel','25 001 až 50 000 obyvatel','nad 50 000 obyvatel, statutární město nebo lázně podle § 11 odst. 4 písm. f)','Praha']
# OZV hl. m. Prahy č. 11/2024: § 3 odst. 1 a 2 (koeficienty skupin), § 4 (celá Praha); přílohy 1 a 2 ve znění č. 12/2025 se čtou z archivu
PRAHA_P={2:2,3:2,4:2,7:2,8:2,9:Q(3,2)}; PRAHA_S={2:3,3:3,4:3,5:3,6:3,7:3,8:Q(3,2)}; PRAHA_J={1:3,2:3,3:3,4:3}; PRAHA_OBEC=Q(3,2)
def praha(cast):
    with zipfile.ZipFile(Path(__file__).resolve().parents[1]/'P0/zdroje/Praha_OZV_12_2025.docx') as f: x=f.read('word/document.xml').decode('utf8')
    bunka=lambda b: ''.join(re.findall(r'<w:t(?: [^>]*)?>([^<]*)</w:t>',b)).strip()
    t=[{q[0]:cislo(q[1]) for q in ([bunka(b) for b in re.findall(r'<w:tc>.*?</w:tc>',r,re.S)] for r in re.findall(r'<w:tr[ >].*?</w:tr>',u,re.S)) if len(q)==2 and re.fullmatch(r'[\d,]+',q[1])} for u in re.findall(r'<w:tbl>.*?</w:tbl>',x,re.S)]
    if len(t)!=2 or len(t[0])!=57: konec('přílohy pražské vyhlášky se nepodařilo přečíst')
    n=re.sub(r'^Praha[ -]*','',cast.strip(),flags=re.I); j=[k for k in t[0] if re.sub(r'^Praha[ -]*','',k).lower()==n.lower()]
    if not j: konec(f'městskou část „{cast}“ vyhláška nezná. Zadejte například 4 nebo Kunratice')
    if t[0][j[0]] not in (Q(9,2),5): konec('nečekaný koeficient ve vyhlášce')
    return j[0],t[0][j[0]]==5,t[1].get(j[0])
def obec(jmeno):
    j=json.loads((Path(__file__).resolve().parents[1]/'P0/zdroje/145_2026_pocty_obyvatel.fragmenty.json').read_text('utf8'))['seznam']; n,_,okres=(q.strip().lower() for q in jmeno.partition(','))
    x=max((f.get('xhtml') or '' for f in j),key=len); r=[[html.unescape(re.sub('<[^>]+>','',b)).strip() for b in re.findall(r'<td[^>]*>(.*?)</td>',q,re.S)] for q in re.findall(r'<tr[^>]*>.*?</tr>',x,re.S)]
    v=[q for q in r if len(q)==11 and q[2].lower()==n and okres in q[1].lower()]
    if not v: konec(f'obec „{jmeno}“ ve vyhlášce o počtech obyvatel není, zkontrolujte název nebo zadejte --obyvatel')
    if len(v)>1: konec(f'obcí s tímto názvem je {len(v)}, přidejte okres: '+', '.join(f'"{q[2]}, {q[1]}"' for q in v[:20]))
    if n=='praha' or v[0][2]=='Hlavní město Praha': konec('pro Prahu použijte --praha a městskou část')
    return v[0][2],v[0][1],int(re.sub(r'\D','',v[0][4]))
def konec(t): raise SystemExit('CHYBA: '+t)
def cislo(t):
    if not re.fullmatch(r'\d+([.,]\d+)?',t or ''): konec(f'„{t}“ není číslo')
    return Q(t.replace(',','.'))
def rozeber(t,druhy,klice):
    m=re.fullmatch(r'([a-z-]+):(\d+(?:[.,]\d+)?)((?:,[a-z]+=.+)?)',t)
    if not m or m[1] not in druhy: konec(f'nerozumím „{t}“. Druhy: '+', '.join(druhy))
    v=dict(x.split('=',1) for x in re.split(r',(?=[a-z]+=)',m[3]) if x); spatne=set(v)-set(klice)
    if spatne: konec(f'u „{t}“ neznám '+', '.join(sorted(spatne)))
    if cislo(m[2])==0: konec('plocha musí být větší než 0')
    return m[1],cislo(m[2]),v
kc=lambda x: f'{x:,}'.replace(',',' ')+' Kč'
des=lambda x: f'{float(x):g}'.replace('.',',')
def main():
    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter); g=p.add_mutually_exclusive_group(required=True)
    g.add_argument('--obyvatel',type=int); g.add_argument('--praha',nargs='?',const='',metavar='ČÁST')
    g.add_argument('--obec',metavar='NÁZEV'); g.add_argument('--statutarni',action='store_true',help='statutární město a města jmenovaná v § 11 odst. 4 písm. f)')
    p.add_argument('--mk',help='místní koeficient obce'); p.add_argument('--zvyseni',action='store_true',help='obec zvýšila koeficient velikosti o kategorii'); p.add_argument('--ik',default='1',help='inflační koeficient'); p.add_argument('--podil',default='1/1')
    p.add_argument('--samostatne',action='store_true',help='spoluvlastník podává přiznání jen za svůj podíl'); p.add_argument('--zemedelec',action='store_true',help='poplatník provozuje zemědělskou výrobu')
    for x in ('stavba','jednotka','pozemek'): p.add_argument('--'+x,action='append',default=[])
    a=p.parse_args(); sys.stdout.reconfigure(encoding='utf8')
    if not a.stavba+a.jednotka+a.pozemek: konec('zadejte aspoň jednu stavbu, jednotku nebo pozemek')
    if a.obyvatel is not None and a.obyvatel<1: konec('počet obyvatel musí být kladný')
    ob=obec(a.obec) if a.obec else None
    if ob: a.obyvatel=ob[2]; a.statutarni=ob[0] in ('Františkovy Lázně','Luhačovice','Mariánské Lázně','Poděbrady')
    kat=6 if a.praha is not None else 5 if a.statutarni else sum(a.obyvatel>h for h in (1000,6000,10000,25000,50000))
    mc=None
    if a.praha:
        if a.mk or a.zvyseni: konec('u městské části Prahy se --mk a --zvyseni nezadávají, doplní je vyhláška')
        cast,a.zvyseni,mc=praha(a.praha)
    mk,ik=PRAHA_OBEC if a.praha else cislo(a.mk or '1'),cislo(a.ik); m=re.fullmatch(r'([1-9]\d*)/([1-9]\d*)',a.podil)
    if not m or int(m[1])>int(m[2]): konec('podíl zadejte jako zlomek, například 1/2')
    def mez(x,hi=5):
        if not Q(1,2)<=x<=hi or (x*10).denominator!=1: konec(f'místní koeficient je 0,5 až {hi if hi!=5 else "5,0"} na jedno desetinné místo (§ 12)'.replace('3/2','1,5'))
        return x
    mez(mk)
    def koef(v,k,skupiny,jen=False):                       # pořadí: obec, katastr, městská část, skupina, opatření obecné povahy
        if 'mk' in v: x=mez(cislo(v['mk']),Q(3,2) if jen else 5); return [None,None,None,x,None] if jen else [x,None,None,None,None]
        s=skupiny.get(k) if a.praha else None; return [None if mk==1 else mk,None,mc,None if s is None else Q(s),None]
    if ik<1 or (ik*10).denominator!=1: konec('inflační koeficient je nejméně 1,0 na jedno desetinné místo (§ 11f)')
    podil=Q(int(m[1]),int(m[2])); listy=[]; pozn=set()
    if a.samostatne and podil==1: konec('--samostatne má smysl jen s --podil')
    spol=dict(obec=kat,vk=a.zvyseni,kol=0,osv=Q(0),ik=ik,podil=podil,rok=2027)
    for t in a.pozemek:
        d,pl,v=rozeber(t,PO,['cena','mk']); k=PO[d]
        if k in (0,1) and 'cena' not in v: konec(f'u „{t}“ chybí cena za m² podle vyhlášky č. 298/2014 Sb.')
        if 'cena' in v and k>1: konec(f'u „{t}“ se cena nezadává')
        if k in (0,1): pozn.add('Vyhlášku o cenách zemědělských pozemků mění od 1. 1. 2027 novela č. 287/2026 Sb. Její text archiv nemá, zadanou cenu proto ověřte.')
        if k==2: pozn.add('Les je počítaný cenou 3,80 Kč za m² (§ 5 odst. 2), ne cenou zjištěnou podle oceňovacích předpisů.')
        if k in (0,1,6) and mk!=1 and 'mk' not in v: pozn.add('Koeficient celé obce se na vybrané zemědělské pozemky, trvalé travní porosty a nevyužitelné plochy nepoužil (§ 12ab odst. 6).')
        listy.append(('P',t,dict(spol,typ='L',mk=koef(v,k,PRAHA_P,k in (0,1,6)),druh=k,plochy=[pl],cena=cislo(v['cena']) if 'cena' in v else Q(0))))
    for t in a.stavba:
        d,pl,v=rozeber(t,ST,['podlazi','podnikani','park','mk']); k=ST[d]
        if 'podnikani' in v and k!=0: konec('podnikani= jde zadat jen u domu (§ 11a odst. 1)')
        if 'park' in v and (k not in (2,3) or v['park']!='ano'): konec('park=ano platí jen pro rekreační budovy (§ 11 odst. 6)')
        listy.append(('S',t,dict(spol,typ='B',mk=koef(v,k,PRAHA_S),veci=[dict(t='B',k=k,stara=pl,nova=pl,hist=(True,True,None),podlazi=[cislo(x) for x in v['podlazi'].split('+')] if 'podlazi' in v else [],park='park' in v,nebyt=cislo(v.get('podnikani','0')))])))
    for t in a.jednotka:
        d,pl,v=rozeber(t,JE,['koeficient','podnikani','mk']); k=JE[d]; kf=cislo(v.get('koeficient','1,22')); x22=kf==Q(122,100)
        if kf not in (Q(122,100),Q(12,10)): konec('koeficient jednotky je 1,22 nebo 1,20 (§ 10 odst. 3)')
        if 'podnikani' in v and k!=0: konec('podnikani= jde zadat jen u bytu')
        pozn.add('Podlahová plocha jednotky je násobená koeficientem '+('1,22: bytový dům a podíl na pozemku' if x22 else '1,20')+' (§ 10 odst. 3).')
        listy.append(('S',t,dict(spol,typ='B',mk=koef(v,k,PRAHA_J),veci=[dict(t='U',k=k,skut=pl,kn=pl,prohl=None,bytdum=x22,podilpoz=x22,jinypoz=False,nebyt=cislo(v.get('podnikani','0')))])))
    velikost=['1,0','1,4','1,6','2,0','2,5','3,5','4,5','5,0'][kat+a.zvyseni]
    if ob: pozn.add(f'{ob[0]} (okres {ob[1]}) má podle vyhlášky č. 145/2026 Sb. '+f'{ob[2]:,}'.replace(',',' ')+' obyvatel (§ 12f).')
    if ob and kat<5 and ob[2]>25000: pozn.add('Je-li obec statutární město, platí koeficient 3,5: zadejte --statutarni místo --obec (§ 11 odst. 4 písm. f).')
    if not a.praha and not a.mk: pozn.add('Místní koeficient 1, protože nebyl zadaný. Obec ho mohla stanovit vyhláškou (§ 12).')
    if a.praha: pozn.add('Koeficienty podle vyhlášky hl. m. Prahy č. 11/2024 ve znění č. 12/2025, stav archivu k 29. 12. 2026.')
    print(f'Období 2027, {cast if a.praha else KAT[kat]}, koeficient velikosti obce {velikost} (jen obytné budovy, byty a stavební pozemky), místní koeficient obce {des(mk)}'+(f', městské části {des(mc)}' if mc else '')+f', inflační koeficient {des(ik)}, podíl {a.podil}\n'); suma={'P':0,'S':0}
    for vetev,t,c in listy:
        z,_,pred,infl,pod,mkd,dan=vypocet(c,epo=True); podle=vypocet(c)[6]; suma[vetev]+=dan
        zaklad=kc(z) if c['typ']=='L' and c['druh']<3 else f'{z} m²'
        print(f'{t}\n  základ {zaklad}; daň před koeficienty {kc(pred)}; po inflačním {kc(infl)}; na podíl {kc(pod)}; místní koeficient {des(Q(mkd,10))}; daň {kc(dan)}')
        if podle!=dan: print(f'  POZOR: podle doslovného znění zákona {kc(podle)} (nález N3 nebo N4)')
    for v,j in (('P','pozemků'),('S','staveb a jednotek')):
        if a.samostatne and any(x[0]==v for x in listy) and suma[v]<90: pozn.add(f'Daň ze {j} zvýšena z {kc(suma[v])} na minimum 90 Kč (§ 15 odst. 4).'.replace('ze pozemků','z pozemků')); suma[v]=90
    u=sum(suma.values()); print(f'\nDaň z pozemků {kc(suma["P"])}, ze staveb a jednotek {kc(suma["S"])}, celkem {kc(u)}')
    print('Splatnost: '+('méně než 50 Kč, daň se nepředepíše (§ 15 odst. 3)' if u<50 else 'najednou do 31. května (§ 15 odst. 2)' if u<=5000 else f'dvě stejné splátky do {"31. srpna" if a.zemedelec else "31. května"} a 30. listopadu, nebo vše do 31. května (§ 15 odst. 1 a 2)'))
    for x in sorted(pozn): print('Předpoklad: '+x)
    print('Počítáno jako elektronické přiznání, bez osvobození a bez dalších nemovitostí u téhož správce daně.')
if __name__=='__main__': main()
