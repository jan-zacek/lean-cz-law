"""P4: přeloží věty, zkontroluje axiomy a porovná výpočet Leanu s Pythonem řádek po řádku.
python -X utf8 over.py <lean> <pracovní složka>. Ve složce už musí být výstupy P1 a P3, viz ../overit.py."""
import ast, collections, csv, gzip, hashlib, json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from datetime import date, timedelta
from itertools import zip_longest
from pathlib import Path
from graf import generate
here=Path(__file__).resolve().parent; sys.path.insert(0,str(here.parent/'P2')); import model
lean,tmp=sys.argv[1],Path(sys.argv[2]).resolve(); p1,p3,o=tmp/'P1',tmp/'P3',tmp/'P4'; (o/'VystavbaVhcn').mkdir(parents=True,exist_ok=True)
env=dict(os.environ,LEAN_PATH=str(o)); MOD=['Lhuty','Graf','Protipriklad','Pravidla']
def l(*a):
    r=subprocess.run([lean,'-DwarningAsError=true',*map(str,a)],cwd=here,env=env,capture_output=True,encoding='utf8')
    if r.returncode: raise SystemExit((r.stdout+r.stderr)[:6000])
    return r.stdout
def tab(f): return list(csv.reader(f.open(encoding='utf-8-sig',newline=''),delimiter=';'))[1:]
def shoda(x,co):
    if not x: raise SystemExit('Neshoda: '+co)

# Důkazy
zdroj={m:(here/f'VystavbaVhcn/{m}.lean').read_text('utf8') for m in MOD}
shoda(zdroj['Graf']==generate(p3),'Graf.lean neodpovídá grafu z P3')
vety=[]
for m,t in zdroj.items():
    kod=re.sub(r'/-.*?-/|--[^\n]*','',t,flags=re.S)
    shoda(not re.search(r'\b(sorry|admit|axiom|native_decide|unsafe|partial)\b',kod),'nedovolený obrat v '+m)
    vety+=[f"{re.search(r'^namespace (.+)$',t,re.M)[1].strip()}.{x}" for x in re.findall(r'^theorem (\w+)',t,re.M)]
with ThreadPoolExecutor(4) as ex: list(ex.map(lambda m:l('-o',o/f'VystavbaVhcn/{m}.olean',f'VystavbaVhcn/{m}.lean'),MOD))
(o/'Axiomy.lean').write_text(''.join(f'import VystavbaVhcn.{m}\n' for m in MOD)+''.join(f'#print axioms {v}\n' for v in vety)+
    'open Vhcn.Protipriklad in\n#eval (List.range 81).map fun d => if cutoffA < publish d + 15 then 1 else 0\n',encoding='utf8')
with ThreadPoolExecutor(2) as ex: a,b=ex.submit(l,o/'Axiomy.lean'),ex.submit(l,'--run','Prehrani.lean'); out,radky=a.result(),b.result().splitlines()
ax={}
for v in vety:
    m=re.search(rf"'{re.escape(v)}' (does not depend on any axioms|depends on axioms: \[([^\]]*)\])",out); shoda(m,'chybí výpis axiomů '+v)
    ax[v]=[x.strip() for x in m[2].split(',')] if m[2] else []; shoda(set(ax[v])<={'propext','Classical.choice','Quot.sound'},f'axiomy {v}')

# 81 prodlev zveřejnění, stopa protipříkladu a zdvojený odstavec z P1
hodn=ast.literal_eval(re.search(r'^\[[01,\s]+\]',out,re.M)[0]); pub=tab(p3/'publikace.csv'); shoda(len(hodn)==len(pub)==81,'počet prodlev')
for i,(n,z,konec,mez,_,rez) in enumerate(pub):
    z,konec,mez=map(date.fromisoformat,(z,konec,mez))
    shoda(int(n)==i and z==date(2027,3,12)+timedelta(i) and konec==z+timedelta(15) and mez==date(2027,5,5) and (mez-konec).days==int(rez) and hodn[i]==(int(rez)<0),f'prodleva {i}')
shoda([x[0] for x in tab(p3/'stopa.csv')][-4:]==['2027-03-05','2027-03-12','2027-04-26','2027-05-11'],'stopa')
shoda(sorted(int(x[3].split('#')[1]) for x in tab(p1/'duplicity.csv') if x[2]=='2n/4')==[7529987,1254562385],'zdvojený odstavec § 2n')

# Kalendář, souběhy lhůt a všechny průchody
radky.sort(key=lambda x:'DKWR'.index(x[0])); den0=date(2027,1,1)
iso=lambda x: str((date.fromisoformat(x)-den0).days) if re.fullmatch(r'\d{4}-\d\d-\d\d',x) else x
def python():
    for n in range(720):
        d=den0+timedelta(n); yield ['D',str(n),str(int(model.work(d))),iso(str(model.cut(d,'pracovni'))),iso(str(model.wd(d,5)))]
    for t,f in (('K','kalendar.csv'),('W','soubehy.csv'),('R','prubehy.csv.gz')):
        with (gzip.open if f.endswith('gz') else open)(p3/f,'rt',encoding='utf-8-sig',newline='') as h:
            r=csv.reader(h,delimiter=';'); next(r)
            for x in r: yield [t,*map(iso,x)]
poc,vys=collections.Counter(),collections.Counter()
for i,(p,q) in enumerate(zip_longest(python(),radky)):
    shoda(p is not None and q is not None and q.split(';')==p,f'řádek {i}: Python {p}, Lean {q}'); poc[p[0]]+=1
    if p[0]=='R': vys[p[3]]+=1
nazvy=dict(D='pracovni_dny',K='kalendar_lhut',W='soubehy_lhut',R='pruchody')
r=dict(vet=len(vety),bez_axiomu=sum(not x for x in ax.values()),axiomy=ax,shodne_radky={nazvy[k]:v for k,v in poc.items()},shodne_celkem=sum(poc.values()),vysledky_pruchodu=dict(sorted(vys.items())),prvni_presah_dni=hodn.index(1),otisk_vypoctu=hashlib.sha256('\n'.join(radky).encode()).hexdigest())
(o/'vysledek.json').write_text(json.dumps(r,ensure_ascii=False,indent=1)+'\n',encoding='utf8',newline='\n'); print({k:v for k,v in r.items() if k!='axiomy'})
