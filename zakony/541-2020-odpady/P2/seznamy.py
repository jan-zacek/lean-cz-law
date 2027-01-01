"""P2: které druhy odpadu řadí vyhláška č. 273/2021 Sb. do dvou dílčích základů poplatku zároveň?

python -X utf8 seznamy.py [výstupní složka]

Příloha č. 4 bod E vyjmenovává odpady, které je možné účelně recyklovat (§ 40 odst. 1 písm. c) zákona, sazba využitelných odpadů).
Příloha č. 52 vyjmenovává technologické odpady (§ 106 odst. 2 zákona, sazba 45 Kč za tunu). Hvězdička u čísla znamená nebezpečný odpad.
Kódy se čtou po buňkách tabulek. Skript porovnává jen katalogová čísla, podmínku uložení do samostatných sektorů neposuzuje."""
import csv, json, re, sys
from pathlib import Path
TU=Path(__file__).resolve().parent; VEN=Path(sys.argv[1]) if len(sys.argv)>1 else TU; VEN.mkdir(parents=True,exist_ok=True); sys.dont_write_bytecode=True; sys.path.insert(0,str(TU.parents[2]/'nastroje'))
from text_zakona import holy
F=json.loads((TU.parent/'P0/zdroje/273_2021_zneni_2027-01-01.fragmenty.json').read_text('utf8')); F=F['seznam'] if isinstance(F,dict) else F
def seznam(misto):
    v={}
    for f in F:
        if not f['eli'].split('/dokument/')[-1].startswith(misto): continue
        for r in re.findall(r'<tr.*?</tr>',f.get('xhtml') or '',re.S):
            b=[holy(x) for x in re.findall(r'<t[dh][^>]*>(.*?)</t[dh]>',r,re.S)]; m=re.fullmatch(r'(\d\d) ?(\d\d) ?(\d\d) ?(\*?)',b[0]) if len(b)>1 else None
            if m: v[' '.join(m.groups()[:3])]=(m[4],b[1])
    return v
R,T=seznam('prilohy/priloha_4/bod_E'),seznam('prilohy/priloha_52'); chyby=[]
if len(R)<50 or len(T)<20: chyby.append('seznam se nepodařilo přečíst')
oba=sorted(R.keys()&T.keys()); nebezpecne=sorted(k for k,(h,_) in R.items() if h)
with (VEN/'seznamy.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f,delimiter=';',lineterminator='\n'); w.writerow(['katalogové číslo','název','dva dílčí základy'])
    w.writerows([k,R[k][1],'využitelný i technologický'] for k in oba); w.writerows([k+'*',R[k][1],'využitelný i nebezpečný'] for k in nebezpecne)
V=dict(recyklovatelnych=len(R),technologickych=len(T),v_obou_seznamech=len(oba),recyklovatelnych_nebezpecnych=len(nebezpecne),chyb=len(chyby))
(VEN/'seznamy.json').write_text(json.dumps(V,ensure_ascii=False,indent=1)+'\n',encoding='utf8',newline='\n'); print(V,*chyby); sys.exit(bool(chyby))
