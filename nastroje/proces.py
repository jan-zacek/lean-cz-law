"""P3: ověří tabulku přechodů P3/prechody.csv proti textu zákona a vypíše všechny průchody.

Společná kontrola, volá ji overit.py zákona. Samostatně: python -X utf8 nastroje/proces.py zakony/<zákon> [výstupní složka]

Sloupce prechody.csv: proces;z;do;podmínka;lhůta;ustanovení;citát
  konečný stav má v názvu „[konec]“, výchozí je ten, do kterého nic nevede,
  ustanovení je „§ 22 odst. 8“, „§ 5 odst. 1 písm. a)“ nebo „příloha č. 2 čl. 5 bod 1“, víc jich odděluje „ + “,
  citát jsou slova ze zákona, která přechod dokládají, víc citátů odděluje „ | “.

Kontroluje se: ustanovení ve znění existuje, citát v něm (nebo v jeho částech) doslova je, číslo a jednotka lhůty jsou ve stejném textu,
každý proces má právě jeden výchozí stav, každý další je z něj dosažitelný a z každého se dá dojít do konce. Smyčka se dovoluje, průchod ji projde nejvýš jednou.
Kontrola neříká, že tabulka vystihuje celé řízení, jen že to, co v ní je, v zákoně stojí."""
import csv, json, re, sys
from pathlib import Path
from text_zakona import Text
def over(zakon,zneni=None):
    """Vrátí (souhrn, průchody)."""
    T=Text(zakon,zneni); d=T.zneni; R=list(csv.DictReader((zakon/'P3/prechody.csv').read_text('utf-8-sig').splitlines(),delimiter=';')); chyby=[]; G={}; citatu=0
    for i,r in enumerate(R,2):
        kde=f'řádek {i} ({r["z"]} → {r["do"]})'; texty=[T.u(u) if T.je(u) else '' for u in r['ustanovení'].split(' + ')]
        for u,t in zip(r['ustanovení'].split(' + '),texty):
            if not t: chyby.append(f'{kde}: ustanovení „{u}“ ve znění není')
        vse=' '.join(texty)
        for c in r['citát'].split(' | '):
            citatu+=1
            if len(c)<8 or c not in vse: chyby.append(f'{kde}: citát v ustanovení není: „{c}“')
        for c,j in re.findall(r'(\d+) (\w+(?: dn\w+)?)',r['lhůta']):
            if f'{c} {j}' not in vse: chyby.append(f'{kde}: lhůta „{c} {j}“ v ustanovení není')
        G.setdefault((r['proces'],r['z']),[]).append(r)
    stavy={(r['proces'],s) for r in R for s in (r['z'],r['do'])}; cile={(r['proces'],r['do']) for r in R if r['do']!=r['z']}; start=sorted(stavy-cile); cesty=[]
    for p in sorted({p for p,_ in stavy}):
        zac=[s for q,s in start if q==p]
        if len(zac)!=1: chyby.append(f'proces {p}: má mít jeden výchozí stav, má {zac}')
    def jdi(p,s,c,o):
        if '[konec]' in s: cesty.append((p,c+[s],o)); return
        for r in G.get((p,s),[]):
            if r['do'] not in c+[s]: jdi(p,r['do'],c+[s],o+[r['ustanovení']])
    for p,s in start: jdi(p,s,[],[])
    videno={(p,x) for p,c,_ in cesty for x in c}; dal={k:{(k[0],r['do']) for r in v} for k,v in G.items()}
    konci={s for s in stavy if '[konec]' in s[1]}
    while True:
        n={s for s in stavy if dal.get(s,set())&konci}|konci
        if n==konci: break
        konci=n
    for p,s in sorted(stavy-konci): chyby.append(f'proces {p}: slepá ulička „{s}“')
    for p,s in sorted(stavy-videno):
        if (p,s) in konci: chyby.append(f'proces {p}: nedosažitelný stav „{s}“')
    for p,s in sorted(k for k in G if '[konec]' in k[1]): chyby.append(f'proces {p}: z konečného stavu „{s}“ vede přechod')
    return dict(zneni=d,procesu=len({p for p,_ in stavy}),stavu=len(stavy),prechodu=len(R),citatu=citatu,lhut=sum(bool(r['lhůta']) for r in R),pruchodu=len(cesty),chyby=chyby),cesty
def hlavni(zakon,ven=None,zneni=None):
    zakon=Path(zakon).resolve(); ven=Path(ven) if ven else zakon/'P3'; ven.mkdir(parents=True,exist_ok=True); s,cesty=over(zakon,zneni)
    with (ven/'pruchody.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f,delimiter=';',lineterminator='\n'); w.writerow(['č.','proces','cesta','ustanovení']); w.writerows((i,p,' → '.join(c),' | '.join(o)) for i,(p,c,o) in enumerate(cesty,1))
    (ven/'proces.json').write_text(json.dumps(s,ensure_ascii=False,indent=1)+'\n',encoding='utf8',newline='\n')
    for c in s['chyby']: print('CHYBA',c)
    print({k:v for k,v in s.items() if k!='chyby'}); return s
if __name__=='__main__':
    if hlavni(sys.argv[1],sys.argv[2] if len(sys.argv)>2 else None)['chyby']: sys.exit(1)
