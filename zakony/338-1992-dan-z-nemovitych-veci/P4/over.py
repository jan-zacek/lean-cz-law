"""P4 – přeloží jádro a nové věty, zkontroluje axiomy. python over.py <lean.exe> <pracovní složka>"""
import re, subprocess, sys, os, json, hashlib
from pathlib import Path
here=Path(__file__).resolve().parent; j=here.parent/'jadro'; lean,tmp=sys.argv[1],Path(sys.argv[2]); tmp.mkdir(parents=True,exist_ok=True)
env=dict(os.environ,LEAN_PATH=str(tmp))
def l(*a,cwd=here):
    r=subprocess.run([lean,'-DwarningAsError=true',*map(str,a)],cwd=cwd,env=env,capture_output=True,encoding='utf8')
    if r.returncode: raise SystemExit((r.stdout+r.stderr)[:6000])
    return r.stdout
src=(here/'Overeni.lean').read_text('utf8'); kod=re.sub(r'/-.*?-/|--[^\n]*','',src,flags=re.S)
assert not re.search(r'\b(sorry|admit|axiom|native_decide|unsafe|partial)\b',kod)
if not (tmp/'CzechPropertyTax.olean').exists(): l('-Dlinter.deprecated=false','-o',tmp/'CzechPropertyTax.olean','CzechPropertyTax.lean',cwd=j)  # beze změny z 4.19
l('-o',tmp/'Overeni.olean','Overeni.lean')
n=re.findall(r'^theorem (\w+)',src,re.M)
(tmp/'Aud.lean').write_text('import Overeni\n'+'\n'.join(f'#print axioms Overeni.{x}' for x in n),encoding='utf8')
out=l(tmp/'Aud.lean'); ax={}
for x in n:
    m=re.search(rf"'Overeni\.{x}' (does not depend on any axioms|depends on axioms: \[([^\]]*)\])",out); ax[x]=[a.strip() for a in m[2].split(',')] if m[2] else []
    assert set(ax[x])<={'propext','Classical.choice','Quot.sound'},(x,ax[x])
b=n.index('vetsi_dum_nizsi_dan')
r=dict(lean=l('--version').strip(),vet=len(n),obecnych=b,protiprikladu=len(n)-b,bez_axiomu=sum(not a for a in ax.values()),axiomy=ax,
  sha256={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in (j/'CzechPropertyTax.lean',here/'Overeni.lean')})
(here/'vysledek.json').write_text(json.dumps(r,ensure_ascii=False,indent=1),encoding='utf8'); print({k:v for k,v in r.items() if k not in('axiomy',)})
