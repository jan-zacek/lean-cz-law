"""P2 – vygeneruje případy, pustí jádro a porovná s oběma výpočty. python mrizka.py <lean.exe> <pracovní složka>"""
import random, subprocess, sys, os, json, csv, itertools
from fractions import Fraction as Q
from collections import Counter
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,str(Path(__file__).parent)); from zakon import vypocet
here=Path(__file__).resolve().parent; lean,tmp=sys.argv[1],Path(sys.argv[2]); tmp.mkdir(parents=True,exist_ok=True)
R=random.Random(338); pick=R.choice; o=lambda v:'-' if v is None else str(v)
MK=[None,5,8,10,11,13,15,20,27,35,50]; POD=[(1,1),(1,1),(1,2),(1,3),(2,3),(1,7),(3,16),(5,100),(999,1000)]
def spol(typ):
    m=[pick(MK) if R.random()<p else None for p in (.6,.35,.35,.35,.15)]; a,b=pick(POD)
    return dict(typ=typ,obec=R.randrange(7),vk=R.random()<.4,m=m,kol=R.randrange(3),ab=(a,b),podil=Q(a,b),e=0,ikd=pick([10,10,11,12,13,16,20]))
def hotovo(c,osv): c['e']=osv; c['osv']=Q(osv,100); c['ik']=Q(c['ikd'],10); c['mk']=[None if x is None else Q(x,10) for x in c['m']]; return c
def pozemek(d):
    c=spol('L'); c['druh']=d
    if d in (0,1,6) and c['m'][3] is not None: c['m'][3]=min(c['m'][3],15)
    c['ph']=[R.choice([R.randrange(1,3000),R.randrange(100,100000),R.randrange(1,4000000)]) for _ in range(pick([1,1,2,4]))]
    c['cenah']=pick([1118,437,1,1999,2560]); c['cena']=Q(c['cenah'],100); c['plochy']=[Q(x,100) for x in c['ph']]; return c
def budova(k):
    st=pick([R.randrange(1600,60000),R.randrange(100,3000),R.randrange(1600,900000)]); no=max(1,st-pick([0,0,400,1201]))
    h=pick([(1,0,None),(0,1,None),(0,0,None),(0,1,20270215),(1,1,20280701),(0,0,20270101)]); a0=st
    fl=[max(1,x) for x in R.choices([a0,a0*2//3,a0*2//3+1,a0//3,a0//3+1,no*2//3+1,no//3,a0//2],k=pick([0,1,2,5]))]
    nb=R.randrange(0,st) if k==0 and R.random()<.5 else 0; park=R.random()<.3
    return dict(t='B',k=k,stara=Q(st,100),nova=Q(no,100),hist=(bool(h[0]),bool(h[1]),h[2]),podlazi=[Q(x,100) for x in fl],park=park,nebyt=Q(nb,100)),\
           f'B:{k}:{st}:{no}:{h[0]}:{h[1]}:{o(h[2])}:{int(park)}:{nb}:'+'+'.join(map(str,fl))
def jednotka(k):
    s=R.randrange(500,30000); kn=pick([None,s,s-137]); pr=pick([None,s+55]); b,p,j=[R.random()<.6 for _ in '123']
    val=next(x for x in (kn,pr,s) if x is not None); nb=R.randrange(0,val) if k in (0,1) and R.random()<.5 else 0
    q=lambda x:None if x is None else Q(x,100)
    return dict(t='U',k=k,skut=q(s),kn=q(kn),prohl=q(pr),bytdum=b,podilpoz=p,jinypoz=j,nebyt=q(nb)),f'U:{k}:{s}:{o(kn)}:{o(pr)}:{int(b)}:{int(p)}:{int(j)}:{nb}'
def stavba(rod,k):
    c=spol('B'); c['rok']=pick([2026,2027,2027,2028,2029]); c['veci'],c['tx']=map(list,zip(*[(budova if rod=='B' else jednotka)(k) for _ in range(pick([1,1,1,2,3]))])); return c
def radek(c):
    g=[c['typ'],c['obec'],int(c['vk']),*map(o,c['m']),c['kol'],*c['ab'],c['e'],c['ikd']]
    g+= [c['druh'],c['cenah'],'+'.join(map(str,c['ph']))] if c['typ']=='L' else [c['rok'],'|'.join(c['tx'])]
    return ';'.join(map(str,g))
N=int(sys.argv[3]) if len(sys.argv)>3 else 4000
P=[]
for _ in range(N):
    P+=[pozemek(d) for d in range(10)]+[stavba('B',k) for k in range(9)]+[stavba('U',k) for k in range(5)]
for c in P:                                                # nárok na osvobození: 0, haléře, část, celá daň, nad daň
    hotovo(c,0); v=vypocet(c); h=v[1] if v else 0
    hotovo(c,pick([0,0,0,1,60,h*37,h*50+1,h*100,h*100+1 if R.random()<.2 else 0]))
for i,(w,a,d,g,s,k) in enumerate(itertools.product([None,5,15,50],[None,5,20,50],[None,8,20,50],[None,8,15,50],[None,5,50],range(3))):
    c=pozemek(9); c['m']=[w,a,d,g,s]; c['kol']=k; P.append(hotovo(c,0))      # úplná mřížka souběhu koeficientů
env=dict(os.environ,LEAN_PATH=str(tmp)); jadro=here.parent/'jadro'
def l(*x,cwd=jadro):
    r=subprocess.run([lean,'-DwarningAsError=true',*map(str,x)],cwd=cwd,env=env,capture_output=True,encoding='utf8')
    if r.returncode: raise SystemExit(r.stdout[:3000]+r.stderr[:2000])
if not (tmp/'CzechPropertyTax.olean').exists(): l('-Dlinter.deprecated=false','-o',tmp/'CzechPropertyTax.olean','CzechPropertyTax.lean')
W=4; casti=[P[i::W] for i in range(W)]
for i,c in enumerate(casti): (tmp/f'in{i}.txt').write_text('\n'.join(map(radek,c)),encoding='utf8',newline='\n')
with ThreadPoolExecutor(W) as ex: list(ex.map(lambda i:l('--run','Davka.lean',tmp/f'in{i}.txt',tmp/f'out{i}.txt',cwd=here),range(W)))
S=Counter(); prik={}; maxr=0; rozd=[]
for i,c in enumerate(casti):
    ven=(tmp/f'out{i}.txt').read_text('utf8').splitlines(); assert len(ven)==len(c),(len(ven),len(c))
    for x,y in zip(c,ven):
        z,f,e=vypocet(x),vypocet(x,vzor=True),vypocet(x,epo=True); S['případů']+=1
        if y[0]=='E':
            if z is None and y=='E mixedRate': t='obě strany odmítly: různé sazby na listu'
            elif y=='E overExemption' and x['osv']>z[1]: t='jádro odmítlo: nárok na osvobození vyšší než daň'
            else: t='NEVYSVĚTLENO '+y
        else:
            m=tuple(map(int,y.split()))
            t='NEVYSVĚTLENO rozdíl proti EPO' if m!=e else ('shoda se zákonem, vzorem i EPO' if m==z==f else 'jen EPO a vzor, zákon jinak' if m==f else 'jen EPO a zákon, vzor jinak' if m==z else 'jen EPO, zákon i vzor jinak')
            if m!=z and m==e: rozd.append((m[6]-z[6],m[6],f[6],z[6],radek(x)))
            if x['typ']=='B' and any(v['nebyt'] for v in x['veci']): S['(případů se zvýšením § 11a)']+=1
        S[t]+=1; prik.setdefault(t,(radek(x),y,z,f,e))
rozd.sort(key=lambda r:-r[0]); vysl=dict(souhrn=dict(S),nejvyssi_rozdil_Kc=rozd[0][0] if rozd else 0,min_rozdil=rozd[-1][0] if rozd else 0,rozdily=dict(Counter(r[0] for r in rozd)))
(here/'vysledek.json').write_text(json.dumps(vysl,ensure_ascii=False,indent=1),encoding='utf8')
with open(here/'rozdily_zakon_vzor.csv','w',newline='',encoding='utf-8-sig') as fh:
    w=csv.writer(fh,delimiter=';'); w.writerow(['rozdíl Kč','jádro = EPO','vzor','zákon','případ']); w.writerows([(*r[:4],"'"+r[4]) for r in rozd[:200]+rozd[-200:]])
print(json.dumps(vysl,ensure_ascii=False,indent=1)); [print(k,'→',v) for k,v in prik.items() if 'NEVY' in k]
