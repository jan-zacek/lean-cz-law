"""P3 – průchody jádrem proti pravidlům § 11f, 12f, 13a, 15, 16a, 16b, 19c zapsaným zvlášť v Pythonu."""
import subprocess, sys, os, json, csv
from collections import Counter
from pathlib import Path
here=Path(__file__).resolve().parent; lean,tmp=sys.argv[1],Path(sys.argv[2])
r=subprocess.run([lean,'-DwarningAsError=true','--run','Pruchody.lean',str(tmp/'pr.txt'),str(tmp/'ca.txt')],cwd=here,env=dict(os.environ,LEAN_PATH=str(tmp)),capture_output=True,encoding='utf8')
if r.returncode: raise SystemExit((r.stdout+r.stderr)[:3000])
def vetev(v,mode):   # § 15 odst. 4: daň větve podle zákona, None = nepřípustná volba
    if v is None: return 0 if mode==0 else None
    t,s=v
    if s!=(mode!=0): return None                         # samostatné podání jen u podílu, § 13a odst. 5
    if mode==2 and t: return None
    return max(90,t) if mode and t else t                 # zcela osvobozený podíl minimum nemá
S=Counter(); ruz=[]
for x in (tmp/'pr.txt').read_text('utf8').splitlines():
    l,b,i,j,f,p,v=x.split(';'); q=lambda s:None if s[0]=='-' else (int(s.split(',')[0]),s[-1]=='1')
    L,B=vetev(q(l),int(i)),vetev(q(b),int(j)); S['průchodů']+=1
    if L is None or B is None: o='E'
    else:
        u=L+B; d=[] if u<50 else [('0531',u*100)] if u<=5000 or p=='true' else [('0831' if f=='true' else '0531',u*50),('1130',u*50)]
        o=f"{L} {B} {u} {0 if u<50 else u} "+'+'.join(f'{a}:{c}' for a,c in d)
    if o=='E' and v[0]=='E': S['obě strany odmítly nepřípustnou volbu']+=1
    elif o==v: S['shoda']+=1
    else:
        t='volba .separate u zcela osvobozeného podílu: jádro přidá 90 Kč' if (i=='1' and l=='0,1') or (j=='1' and b=='0,1') else 'NEVYSVĚTLENO'
        S[t]+=1; ruz.append([t,x,o])
C=Counter(); vada=[]
for x in (tmp/'ca.txt').read_text('utf8').splitlines():
    a=x.split(';'); B=lambda s:s=='true'
    if a[0]=='H':
        y,o,u,d,m=int(a[1]),B(a[2]),B(a[3]),int(a[4]),B(a[5]); z=y<2027 or ((o or u) and not (d and d<=y*10000+101))
        if y>=2027 and not o and not u and (not d or d>y*10000+101): C['§ 19c: prázdná historie, jádro nerozliší chybějící údaj od užívání zahájeného po 1. 1. 2027 (N8)']+=1
        ok=z==m
    elif a[0]=='V':
        v,e,b=int(a[1]),int(a[2]),B(a[3]); ok=B(a[4])==((v<=20261001 or (b and v<=20261217)) and e<=20270101) and B(a[5])==(b and v<=20260630 and e<=20270101)
    elif a[0]=='I':
        from fractions import Fraction as Q
        p,c=Q(int(a[1]),10),Q(int(a[2]),10000); k=max(c,p); k=p*Q(6,5) if k>=p*Q(6,5) else k; ok=int(k*10)==int(a[3])
    else:
        n,k=int(a[1]),int(a[2]); ok=int(a[3])==(45 if k==3 else 35 if k or n>50000 else 25 if n>25000 else 20 if n>10000 else 16 if n>6000 else 14 if n>1000 else 10)
    C[a[0]+(' ok' if ok else ' NESHODA')]+=1
    if not ok: vada.append(x)
out=dict(podani=dict(S),cas_a_prahy=dict(C),vady=vada[:20]); (here/'vysledek_pruchodu.json').write_text(json.dumps(out,ensure_ascii=False,indent=1),encoding='utf8')
with open(here/'odchylky.csv','w',newline='',encoding='utf-8-sig') as fh: w=csv.writer(fh,delimiter='|'); w.writerow(['typ','případ a výsledek jádra','podle zákona']); w.writerows(ruz)
print(json.dumps(out,ensure_ascii=False,indent=1))
