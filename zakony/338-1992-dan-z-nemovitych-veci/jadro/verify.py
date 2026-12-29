"""Lean 4.19.0 + Python 3.11+, only the standard library. Run from any path."""
from pathlib import Path
from itertools import product
from fractions import Fraction as Q
from math import ceil
import hashlib, json, os, re, subprocess, tempfile

here = Path(__file__).resolve().parent
lean = os.environ.get('LEAN', 'lean')
def require(condition, msg):
    if not condition:
        raise RuntimeError(msg)

def check(work):
    env = dict(os.environ, LEAN_PATH=str(work))
    def run(*args):
        p = subprocess.run([lean,*args], cwd=here, env=env, encoding='utf-8',
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        require(not p.returncode, p.stdout[:3000])
        return p.stdout
    version = run('--version').strip()
    require('version 4.19.0,' in version, version)
    src = (here/'CzechPropertyTax.lean').read_text('utf-8')
    require(not re.search(r'\b(sorry|admit|axiom|native_decide|unsafe|partial)\b', src),'untrusted construct')
    names = re.findall(r'^theorem (\w+)',src,re.M)
    require(len(names)==len(set(names)) and len(names)>0,'theorem count')
    opts = ['-DwarningAsError=true']
    run(*opts,'-o',str(work/'CzechPropertyTax.olean'),'CzechPropertyTax.lean')
    example = run(*opts,'--run','Example.lean','8200','15')
    require('2387' in example and '1591' in example,example)
    audit = run(*opts,'Audit.lean')
    proofs = {}
    for line in audit.splitlines():
        m = re.fullmatch(r"'CzechPropertyTax\.(\w+)' (?:does not depend on any axioms|depends on axioms: \[([^]]*)\])",line)
        require(m,line)
        deps = m[2].split(', ') if m[2] else []
        require(set(deps) <= {'Classical.choice','propext','Quot.sound'},line)
        proofs[m[1]] = deps
    require(list(proofs)==names,'audit order or coverage')
    output = run(*opts,'--run','Vectors.lean')
    lines = iter(output.splitlines())
    checked = {'multiplications':0,'collisions':0,'land':0,'building':0,'unit':0}
    def compare(section, expected, context):
        got = next(lines,None)
        wanted = ','.join(map(str,expected))
        require(got==wanted, f'{section} {context}: {got} != {wanted}')
        checked[section] += len(expected) if section=='multiplications' else 1
    errors = 0
    for t in range(1,5001):
        exact = [ceil(Q(t*m,10)) for m in range(5,51)]
        errors += sum(ceil(t*(m/10))!=v for m,v in enumerate(exact,5))
        compare('multiplications',exact,t)
    for w,a,d,g,o in product([None,5,8,10,15,20,50],repeat=5):
        for mode in range(3):
            winner = max(d or a or 0,g or 0) or w or 10
            if g and d and mode:
                winner = g if mode==1 else d
            compare('collisions',[o or winner],(w,a,d,g,o,mode))
    for n in range(1,1001):
        area = Q(10000+13*n,100)
        vk = Q(5) if n%4<2 else Q(9,2)
        def sheet(section,i,base,rate,extra=0,agri=False,restricted=False):
            gross = ceil(ceil(base)*rate)
            pre = ceil(gross+ceil(extra)-Q(n%81,100))
            inflated = ceil(pre*(1 if agri else Q(10+n%5,10)))
            owned = ceil(Q(inflated,3 if n%2==0 else 1))
            mk = 10 if restricted else 5+n%46
            compare(section,[ceil(base),gross,pre,inflated,owned,mk,ceil(Q(owned*mk,10))],(n,i))
        for i,r in enumerate([Q(135,10000),Q(45,10000),Q(45,10000),Q(18,10),9,
                              Q(7,2)*vk,Q(8,100),Q(35,100),Q(35,100),Q(35,100)]):
            base = area*(Q(1118,100) if i<2 else Q(38,10) if i==2 else 1)
            sheet('land',i,base,r,agri=i<2,restricted=i in (0,1,6))
        floors = [Q(int(area*100*f/3)+n%3,100) for f in (1,2)]
        for i,r in enumerate([350,350,1100,350,1450,350,1800,1800,1100]):
            count = sum(f > area*(1 if i in (5,6,7) else 2)/3 for f in floors)
            coeff = vk if i<2 else 2 if i in (2,3) and n%2 else 1
            sheet('building',i,area-(16 if i==1 else 0),Q(r+140*count,100)*coeff,
                  Q(n*350,10000) if i==0 else 0)
        factor = Q(122 if n%3==0 else 120,100)
        for i,rate in enumerate([Q(7,2)*vk,Q(29,2),Q(7,2),18,18]):
            room = Q(int(n*factor+Q(1,2)),100)
            sheet('unit',i,area*factor,rate,room*(18-rate) if i<2 else 0)
    require(next(lines,None) is None,'extra results')
    report = dict(lean=version,theorems=len(names),without_axioms=sum(not d for d in proofs.values()),
                  vectors=checked, total=sum(checked.values()),mismatches=0,
                  float64_ceil_mismatches=errors,proofs=proofs,
                  vector_sha256=hashlib.sha256(output.encode()).hexdigest(),
                  source_sha256={f.name:hashlib.sha256(f.read_bytes()).hexdigest()
                                 for f in sorted(here.glob('*.lean'))})
    print(json.dumps({k:v for k,v in report.items() if k!='proofs'},indent=2))
    (here/'verified.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    (here/'lean-output.txt').write_text(version+'\n'+audit,encoding='utf-8')

if __name__ == '__main__':
    with tempfile.TemporaryDirectory(dir=here) as tmp:
        check(Path(tmp))
