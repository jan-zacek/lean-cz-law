"""Společné čtení textu zákona z archivu P0. Používá ho kontrola procesu (P3) i nezávislé výpočty (P2/kontrola.py).

    from text_zakona import Text
    T=Text(složka zákona, '2027-01-01')           bez data vezme nejnovější stažené znění
    T.u('§ 22 odst. 8')                            text ustanovení i s jeho částmi
    T.cislo(r'penále, které .* nepřesáhne ([\\d ]+) Kč', '§ 22 odst. 8')     jediné číslo, které vzoru odpovídá

Číslo, které v textu není právě jednou, je chyba: kontrolní výpočet se nesmí opřít o náhodnou shodu."""
import html, json, re
from pathlib import Path
def holy(x): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',x or '')).replace('\xa0',' ')).strip()
def klic(u):
    """„§ 5 odst. 1 písm. a)“ -> par_5/odst_1/pism_a, „příloha č. 2 čl. 5 bod 1“ -> priloha_2/cl_5/bod_1"""
    v=[]
    for vzor,k in ((r'§ (\w+)','par_'),(r'příloha č\. (\d+)','priloha_'),(r'čl\. (\w+)','cl_'),(r'odst\. (\w+)','odst_'),(r'písm\. (\w+)\)','pism_'),(r'bod (\w+)','bod_')):
        m=re.search(vzor,u)
        if m: v.append(k+m[1])
    return '/'.join(v)
class Text:
    def __init__(self,zakon,zneni=None):
        zakon=Path(zakon); c,r=zakon.name.split('-')[:2]
        S={re.search(r'_zneni_(.+)\.fragmenty\.json$',p.name)[1]:p for p in (zakon/'P0/zdroje').glob(f'{c}_{r}_zneni_*.fragmenty.json')}
        self.zneni=zneni or max(S); F=json.loads(S[self.zneni].read_text('utf8')); F=F['seznam'] if isinstance(F,dict) else F; self.mista=[]
        for f in F:
            if f['kodTypuFragmentu']=='PPC': continue
            m='/'.join(x for x in f['eli'].split('/dokument/')[-1].split('/') if re.match(r'(par|odst|pism|bod|priloha)_',x) or x.startswith('cl_') and '/prilohy/' in f['eli'])
            self.mista.append((m,holy(f.get('xhtml'))))
    def u(self,ustanoveni):
        k=klic(ustanoveni); t=' '.join(t for m,t in self.mista if m==k or m.startswith(k+'/'))
        if not t: raise SystemExit(f'Ustanovení „{ustanoveni}“ ve znění {self.zneni} není.')
        return t
    def je(self,ustanoveni): k=klic(ustanoveni); return any(m==k or m.startswith(k+'/') for m,_ in self.mista)
    def cislo(self,vzor,ustanoveni):
        """Jediné číslo podle vzoru. Vrací int, u desetinného zápisu dvojici (čitatel, jmenovatel)."""
        m=re.findall(vzor,self.u(ustanoveni))
        if len(m)!=1: raise SystemExit(f'{ustanoveni}: vzor „{vzor}“ nalezen {len(m)}×, čekáno jednou.')
        x=m[0].replace(' ','')
        if ',' in x: a,b=x.split(','); return int(a+b),10**len(b)
        return int(x)
    def obsahuje(self,slova,ustanoveni):
        """Slova, na kterých výpočet stojí, musí v ustanovení být."""
        if slova not in self.u(ustanoveni): raise SystemExit(f'{ustanoveni}: chybí „{slova}“')
