"""Spustí všechny kontroly jednoho zákona a porovná je s uloženými výsledky.

Společná kontrola. Volá ji krátký skript overit.py ve složce zákona:

python -X utf8 zakony/<zákon>/overit.py <lean> <prázdná pracovní složka> [--ulozit] [--otisk]

Co zákon nemá (jádro, tabulku procesu), to se nekontroluje a overeni.json to neuvádí jako splněné.
  P1/odkazy.py, P2/pokryti.py    vždy
  jadro/, P4/Vety*.lean          otisk jádra, zakázané obraty, překlad, axiomy
  P2/kontrola.py                 nezávislý výpočet z textu zákona proti modelu v Leanu (P4/Prehrani*.lean)
  P3/prechody.csv                nastroje/proces.py
S volbou --ulozit se výsledky přepíšou i v repozitáři, jinak je rozdíl chyba. --otisk vypíše otisk jádra."""
import collections, hashlib, json, os, re, subprocess, sys
from pathlib import Path
AXIOMY={'propext','Classical.choice','Quot.sound'}
def bez_cr(p): return p.read_bytes().replace(b'\r\n',b'\n') if p.exists() else None
def hlavni(root,otisk=None,moduly=(),vety=None,prehrani=None,zavislosti=(),skripty=(),vysledky=(),zneni=None,v_readme=None):
    """moduly = soubory jádra v pořadí překladu (bez .lean), zavislosti = [(složka vůči zakony/, modul)] z jiného zákona,
    skripty a vysledky = další kontroly zákona a soubory, které zapisují, v_readme = funkce(výsledky) -> slova, která musí být v README."""
    root=Path(root).resolve(); lean=sys.argv[1]; tmp=Path(sys.argv[2]).resolve(); ulozit='--ulozit' in sys.argv[3:]
    if tmp.exists() and any(tmp.iterdir()): raise SystemExit('Pracovní složka musí být prázdná.')
    tmp.mkdir(parents=True,exist_ok=True); sys.dont_write_bytecode=True; chyby=[]; v={}
    def py(skript,kam):
        p=subprocess.run([sys.executable,'-B','-X','utf8',str(root/skript),str(tmp/kam)],capture_output=True,encoding='utf8')
        if p.returncode: chyby.append(skript); print((p.stdout+p.stderr)[-2500:])
        print(('OK    ' if not p.returncode else 'CHYBA ')+skript)
    for s,k in [('P1/odkazy.py','P1'),('P2/pokryti.py','P2'),*skripty]: py(s,k)
    porovnat=[(f'P1/{s}',f'P1/{s}') for s in ('stavba.csv','esbirka_bez_cile.csv','cteni_bez_cile.csv','znacky_bez_udaje_o_cili.csv','souhrn.json')]+[('P2/pokryti.csv',)*2,('P2/pokryti.json',)*2,('P2/lhuty.csv','P3/lhuty.csv'),*((s,s) for s in vysledky)]
    S=json.loads((tmp/'P1/souhrn.json').read_text('utf8')) if (tmp/'P1/souhrn.json').exists() else {}
    if moduly:
        J,P4,o=root/'jadro',root/'P4',tmp/'P4'; o.mkdir(); env=dict(os.environ,LEAN_PATH=str(o)); L=[lean,'-DwarningAsError=true']
        def beh(*a,cwd):
            r=subprocess.run([*map(str,a)],cwd=cwd,env=env,capture_output=True,encoding='utf8')
            if r.returncode: raise SystemExit('Lean: '+(r.stdout+r.stderr)[:5000])
            return r.stdout
        h=hashlib.sha256(b''.join(bez_cr(J/f'{m}.lean') for m in moduly)).hexdigest()
        if '--otisk' in sys.argv: print(h)
        if h!=otisk: chyby.append('jádro se změnilo, otisk '+h)
        for p in [*(J/f'{m}.lean' for m in moduly),P4/f'{vety}.lean',P4/f'{prehrani}.lean']:
            kod=re.sub(r'/-.*?-/|--[^\n]*','',p.read_text('utf8'),flags=re.S)
            if re.search(r'\b(sorry|admit|axiom|native_decide|unsafe|partial)\b',kod): chyby.append('nedovolený obrat v '+p.name)
        for slozka,m in [*((root.parent/s,m) for s,m in zavislosti),*((J,m) for m in moduly),(P4,vety)]:
            (o/m).parent.mkdir(parents=True,exist_ok=True); beh(*L,'-o',o/f'{m}.olean',f'{m}.lean',cwd=slozka)
        t=(P4/f'{vety}.lean').read_text('utf8'); jmena=[]; prostor=''
        for m in re.finditer(r'^(?:namespace ([\w.]+)|theorem (\w+))',t,re.M):
            if m[1]: prostor=m[1]+'.'
            else: jmena.append(prostor+m[2])
        (o/'Axiomy.lean').write_text(f'import {vety}\n'+''.join(f'#print axioms {x}\n' for x in jmena),encoding='utf8'); ax=beh(*L,o/'Axiomy.lean',cwd=P4)
        for x in jmena:
            m=re.search(rf"'{re.escape(x)}' (?:does not depend on any axioms|depends on axioms: \[([^\]]*)\])",ax)
            if not m or not {a.strip() for a in (m[1] or '').split(',') if a.strip()}<=AXIOMY: chyby.append('axiomy '+x)
        v['vet']=len(jmena); print('OK    P4 věty',len(jmena))
        sys.path[:0]=[str(root/'P2'),str(Path(__file__).resolve().parent)]; import kontrola
        cekam=list(kontrola.radky()); vstup=[';'.join(x.split(';')[:kontrola.VSTUPU[x.split(';')[0]]]) for x in cekam]
        (o/'vstup.txt').write_text('\n'.join(vstup)+'\n',encoding='utf8',newline='\n')
        mam=beh(*L,'--run',f'{prehrani}.lean',o/'vstup.txt',cwd=P4).splitlines(); rozdily=[(a,b) for a,b in zip(cekam,mam) if a!=b]
        if len(mam)!=len(cekam) or rozdily: chyby.append(f'P2: {len(rozdily)} rozdílů, řádků {len(mam)} a {len(cekam)}, první {rozdily[:2]}')
        v['porovnano']=dict(sorted(collections.Counter(x.split(';')[0] for x in cekam).items())); v['porovnanych_radku']=len(cekam); v['rozdilu']=len(rozdily); print('OK    ' if not rozdily else 'CHYBA ','P2 porovnáno',len(cekam))
        if hasattr(kontrola,'cisla'): v['cisla']=kontrola.cisla()
    if (root/'P3/prechody.csv').exists():
        sys.path.insert(0,str(Path(__file__).resolve().parent)); import proces
        s=proces.hlavni(root,tmp/'P3',zneni); chyby+=['P3: '+c for c in s['chyby']]; v['proces']={k:s[k] for k in ('procesu','stavu','prechodu','citatu','lhut','pruchodu')}; porovnat+=[('P3/pruchody.csv',)*2,('P3/proces.json',)*2]
    v['posouzeno']=S.get('posouzeno',{})
    if v_readme:
        R=(root/'README.md').read_text('utf8').replace('\xa0',' '); chyby+=[f'v README chybí „{x}“' for x in v_readme(v) if x not in R]
    lisi=[]
    for novy,stary in porovnat:
        a,b=bez_cr(tmp/novy),bez_cr(root/stary)
        if a is not None and a!=b:
            if ulozit: (root/stary).parent.mkdir(exist_ok=True); (root/stary).write_bytes(a)
            else: lisi.append(stary)
    v=dict(vse_ok=not chyby and not lisi,chyby=chyby,lisi_se_od_ulozenych=lisi,nevysvetlene=[] if S.get('neposouzeno')==0 else ['P1: řádky bez posouzení'],preskoceno=[],**v)
    nove=(json.dumps(v,ensure_ascii=False,indent=1)+'\n').encode(); stare=bez_cr(root/'overeni.json')
    if ulozit: (root/'overeni.json').write_bytes(nove)
    elif v['vse_ok'] and nove!=stare: v['vse_ok']=False; print('CHYBA overeni.json neodpovídá, spusťte s --ulozit')
    print(json.dumps(v,ensure_ascii=False)); sys.exit(not v['vse_ok'])
