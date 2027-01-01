"""P1: stavba textu a odkazy zákona ve zněních vyjmenovaných v P1/zneni.txt (bez něj ve všech stažených).
Společná kontrola. Volá ji krátký skript P1/odkazy.py ve složce zákona:

python -X utf8 zakony/<zákon>/P1/odkazy.py [výstupní složka]     bez složky zapisuje vedle sebe

Odkazy se čtou dvakrát a nezávisle:
  A) značky e-Sbírky (kotvy v textu a cíl, který k nim e-Sbírka sama uvádí),
  B) vlastní čtení prostého textu („§ 5 odst. 1 písm. a)“, „odstavce 2 až 4“), které najde i odkazy bez značky.
Každý odkaz bez cíle musí být posouzen v posouzeni.csv, jinak skript skončí chybou. Znění „*“ v posouzení platí pro všechna znění.
Ustanovení, kterými zákon mění jiné zákony („… se mění takto:“), se ve čtení B a u poznámek vynechávají: jejich odkazy patří do měněného zákona."""
import collections, csv, html, json, re, sys
from pathlib import Path
TU=ZDROJE=VEN=None; PC=PR=PREDPIS=''; ZNENI=[]
def nastav(tu,ven=None):
    """tu = složka P1 zákona. Číslo předpisu se bere z názvu složky zákona."""
    global TU,ZDROJE,VEN,PC,PR,PREDPIS,ZNENI
    TU=Path(tu); ZDROJE=TU.parent/'P0/zdroje'; VEN=Path(ven) if ven else TU; VEN.mkdir(parents=True,exist_ok=True)
    PC,PR=TU.parent.name.split('-')[:2]; PREDPIS=f'/sb/{PR}/{PC}/'
    ZNENI=(TU/'zneni.txt').read_text('utf8').split() if (TU/'zneni.txt').exists() else sorted(re.search(r'_zneni_(.+)\.fragmenty\.json$',p.name)[1] for p in ZDROJE.glob(f'{PC}_{PR}_zneni_*.fragmenty.json'))
ABECEDA='abcdefghijklmnopqrstuvwxyz'
def uloz(jmeno,hlavicka,radky):
    with (VEN/jmeno).open('w',encoding='utf-8-sig',newline='') as f: w=csv.writer(f,delimiter=';',lineterminator='\n'); w.writerow(hlavicka.split()); w.writerows(radky)
def holy(x): return re.sub(r'[ \xa0]+',' ',html.unescape(re.sub(r'<[^>]+>','',x or ''))).strip()
def nazev(k):
    """par_116/odst_3/pism_a -> § 116 odst. 3 písm. a)"""
    v=[]
    for s in k.split('/'):
        d,_,c=s.partition('_'); c=c.replace(':',' (výskyt ')+(')' if ':' in c else '')
        v.append({'par':'§ '+c,'odst':'odst. '+c,'pism':f'písm. {c})','bod':'bod '+c,'priloha':'příloha č. '+c,'cl':'čl. '+c,'ppc':'poznámka pod čarou č. '+c}.get(d,s))
    return ' '.join(v)

class Zneni:
    def __init__(self,datum):
        self.datum=datum; d=json.loads((ZDROJE/f'{PC}_{PR}_zneni_{datum}.fragmenty.json').read_text('utf8')); self.F=d['seznam'] if isinstance(d,dict) else d   # starší archivy mají obálku se seznamem
        self.mista={}                                   # místo -> fragment; místo je konec úředního označení (eli) bez částí, hlav a dílů
        self.deti=collections.defaultdict(list)         # rodič -> označení dětí v pořadí textu
        self.ids={f['id'] for f in self.F}; self.kotvy=set()                                # kotvy adres e-Sbírky (#par_5-odst_1)
        self.novelizacni=set()                          # paragrafy, kterými zákon mění jiný zákon
        for f in self.F:
            f['misto']=m=self.misto(f['eli']); f['text']=holy(f.get('xhtml'))
            if m.startswith('par_') and re.search(r'(?:se mění|mění a doplňuje se)(?: a doplňuje)?(?: takto)?:?$|se mění takto',f['text']) and re.search(r'[Zz]ákon|[Vv]yhlášk|[Nn]ařízení|[Ss]azebník',f['text']) or m.startswith('par_') and re.match(r'V zákoně č\. .* se .*zní:$',f['text']): self.novelizacni.add(m.split('/')[0])
            if '#' in f['staleUrl']: self.kotvy.add(f['staleUrl'].split('#')[1])
            if m and not re.search(r'frag_\d+$',f['eli']):
                self.mista.setdefault(m,f); r,_,s=m.rpartition('/'); self.deti[r].append(s)
    @staticmethod
    def misto(eli):
        s=[x for x in eli.split('/dokument/')[-1].split('/') if re.match(r'(par|odst|pism|bod|priloha|ppc)_',x) or '/prilohy/' in eli and x.startswith('cl_')]   # přílohy se dělí i na články
        return '/'.join(s)
    def je(self,m): return m in self.mista
    def cizi(self,f): return f['misto'].split('/')[0] in self.novelizacni

def stavba(z):
    """Dvojí označení, mezery v řadě odstavců, písmen a bodů, pořadí paragrafů."""
    v=[]
    for m in z.mista:
        if ':' in m.rsplit('/',1)[-1]: v.append((z.datum,'dvojí označení',nazev(re.sub(r':\d+$','',m)),z.mista[m]['text'][:120]))
    for rodic,deti in z.deti.items():
        for druh in ('odst','pism','bod'):
            r=[d.split('_',1)[1] for d in deti if d.startswith(druh+'_') and ':' not in d]
            if not r or rodic.startswith('ppc') : continue
            if druh=='pism': ceka=[ABECEDA[i] if i<26 else ABECEDA[i//26-1]+ABECEDA[i%26] for i in range(len(r))]
            else: ceka=[str(i+1) for i in range(len(r))]
            if r!=ceka and not (druh=='bod' and z.mista[rodic+'/'+druh+'_'+r[0]]['kodTypuFragmentu']=='Bod_Rd' if rodic else False):
                i=next(i for i,(a,b) in enumerate(zip(r,ceka)) if a!=b)
                v.append((z.datum,'řada není souvislá',nazev(rodic) if rodic else 'zákon',f'{druh}: po {r[i-1] if i else "začátku"} následuje {r[i]}, čeká se {ceka[i]}'))
    par=[d.split('_',1)[1] for d in z.deti[''] if d.startswith('par_')]
    klic=lambda p:(int(re.match(r'\d+',p)[0]),re.sub(r'\d+','',p))
    if par!=sorted(par,key=klic): v.append((z.datum,'paragrafy nejsou vzestupně','zákon',''))
    return v,par

def poznamky(z):
    """Značky poznámek pod čarou v textu proti poznámkám, oběma směry."""
    je={m.split('_',1)[1].split(':')[0] for m in z.mista if m.startswith('ppc_')}; v=[]; uzito=collections.Counter()
    for f in z.F:
        if f['kodTypuFragmentu']=='PPC' or not f.get('xhtml') or z.cizi(f): continue
        for m in re.finditer(r'(?:<a [^>]*>)?<sup>(\d+[a-z]?)</sup>\)',f['xhtml']):
            if not m[0].startswith('<a') and re.search(r'(?:m|km|cm)\s*$',holy(f['xhtml'][:m.start()])): continue   # m2), ne poznámka
            uzito[m[1]]+=1
            if m[1] not in je: v.append((z.datum,'značka bez poznámky',nazev(f['misto']),m[1]))
    for c in sorted(je-set(uzito),key=lambda c:(int(re.match(r'\d+',c)[0]),c)): v.append((z.datum,'poznámka bez značky v textu','poznámka pod čarou č. '+c,z.mista['ppc_'+c]['text'][:120]))
    return v,len(je),sum(uzito.values())

def kotvy_esbirky(z):
    """A) Cíl, který ke každému vnitřnímu odkazu uvádí e-Sbírka, musí ve stejném znění existovat."""
    v=[]; pocty=collections.Counter(); bez=[]
    for f in z.F:
        popisy={m[1]:holy(m[2]) for m in re.finditer(r'<a data-odkaz-id="(\d+)"[^>]*>(.*?)</a>',f.get('xhtml') or '')}
        # Značka vnitřního odkazu v textu, ke které e-Sbírka neuvádí cíl: kontrola A ji nevidí, zbývá jen čtení B.
        scilem={str(o['odkazBaseId']) for o in f['odkazyZFragmentu'] if o['cil'].get('staleUrl')}
        for m in re.finditer(r'<a (?=[^>]*class="int_odkaz")[^>]*data-odkaz-id="(\d+)"[^>]*>(.*?)</a>',f.get('xhtml') or ''):
            pocty['značka vnitřní']+=1
            if m[1] not in scilem: bez.append((z.datum,nazev(f['misto']) or f['zkracenaCitace'],holy(m[2]),holy(f['xhtml'][max(0,m.start()-200):m.end()+60])[-160:]))
        for o in f['odkazyZFragmentu']:
            cil=o['cil'].get('staleUrl',''); druh=o['kodTypuVazbyOdkazu']; pocty[druh]+=1; popis=popisy.get(str(o['odkazBaseId']),'')
            if not cil.startswith(PREDPIS): continue
            pocty['vnitřní']+=1; d,_,k=cil[len(PREDPIS):].partition('#')
            if k.startswith('frag_'):
                if int(k[5:]) not in z.ids: v.append((z.datum,'cíl neexistuje',nazev(f['misto']),popis,cil))
                continue
            if not k: continue
            zac,_,kon=k.partition('$'); konce=[zac]+([kon if re.match(r'(par|pril|cast|ppc)_',kon) or '-' not in zac else zac.rsplit('-',1)[0]+'-'+kon] if kon else [])
            for c in konce:
                if c not in z.kotvy: v.append((z.datum,'cíl neexistuje' if d==z.datum else 'cíl jen v jiném znění',nazev(f['misto']),popis,cil))
    return v,pocty,bez

CISLO=r'\d+[a-z]{0,2}'; SPOJ=r'(?:\s*,\s*|\s+a\s+|\s+nebo\s+|\s+anebo\s+|\s+či\s+|\s+až\s+|\s+a\s+až\s+)'
RADA=lambda x:rf'({x}(?:{SPOJ}{x})*)'
PISMENO=r'[a-z]{1,2}\)'
VZOR=re.compile(rf'(?:§\s*{RADA(CISLO)}|\b[Oo]dstav(?:ec|ce|ci|cem|ců|cům|cích|ců|ce)\s+{RADA(r"[0-9]+[a-z]?")})(?:\s+odst\.\s*{RADA(r"[0-9]+[a-z]?")})?(?:\s+písm\.\s*{RADA(PISMENO)})?(?:\s+bod(?:u|ě|em|ů|y)?\s+{RADA(r"[0-9]+")})?')
CIZI=re.compile(r'^\s*(?:(?:odst\.|písm\.|bod)[^§]{0,40}?)?(?:vět[ya]? \w+(?: a \w+)? )?(?:zákona (?:č\.|o |upravujícího)|(?:\w+ho |\w+ího )(?:zákona|zákoníku|řádu|soudního řádu|zřízení)|zákoníku práce|zákona, kterým|vyhlášky|nařízení|\w+ zákona|atomového|vodního|krizového|horního|lesního|živnostenského|energetického|katastrálního|liniového|kontrolního)',re.I)
# Výčet odkazů, za kterým teprve stojí jméno jiného zákona: „§ 74 odst. 2, § 76 odst. 1 a § 88, 90 a 99 stavebního zákona“
VYCET=re.compile(r'^(?:\s*(?:,|a|nebo|až|§|odst\.|písm\.|bod(?:u|y)?|vět[aouy]?|první|druhé|třetí|poslední|\d+[a-z]{0,2}|[a-z]\))(?![a-zá-ž]))*\s+(?:\w+ho |\w+ího )?zákon[au](?! České| o státním rozpočtu)(?: o| č\.| se| neb|$|[,.;])',re.I)
def rozloz(r,rozsah):
    """'1, 2 a 4' -> [1,2,4]; '1 až 3' -> [1,2,3] u čísel, u písmen a paragrafů podle řady v textu (rozsah)."""
    casti=re.split(r'(\s*,\s*|\s+a\s+až\s+|\s+až\s+|\s+a\s+|\s+nebo\s+|\s+anebo\s+|\s+či\s+)',r); v=[casti[0].rstrip(')')]
    for s,x in zip(casti[1::2],casti[2::2]):
        x=x.rstrip(')')
        if 'až' in s: v+=rozsah(v[-1],x)
        else: v.append(x)
    return v
def vlastni_cteni(z,par_rada):
    """B) Odkazy přečtené z prostého textu. Vrací (všechny, bez cíle)."""
    vse=[]; chybi=[]
    def cisla(a,b): return [str(i) for i in range(int(a)+1,int(b)+1)] if a.isdigit() and b.isdigit() and int(b)>int(a) else [b]
    def pismena(a,b): return list(ABECEDA[ABECEDA.index(a)+1:ABECEDA.index(b)+1]) if len(a)==len(b)==1 and b>a else [b]
    def paragrafy(a,b): return par_rada[par_rada.index(a)+1:par_rada.index(b)+1] if a in par_rada and b in par_rada else [b]
    for f in z.F:
        if f['kodTypuFragmentu'] in ('PPC','Paragraf') or not f['text'] or '/poznamkypodcarou' in f['eli'] or z.cizi(f): continue
        x=f.get('xhtml') or ''; t=''; useky=[]          # prostý text a úseky kotev v něm
        for kus in re.split(r'(<a [^>]*>.*?</a>)',x):
            m=re.match(r'<a [^>]*class="(\w+)"',kus); h=html.unescape(re.sub(r'<[^>]+>','',re.sub(r'</t[dh]>',' ',kus)))   # sousední buňky tabulky se nesmí slepit do jednoho čísla
            if m: useky.append((len(t),len(t)+len(h),m[1]))
            t+=h
        t=t.replace('\xa0',' ')
        kde=dict(s.split('_',1) for s in f['misto'].split('/')) if f['misto'] else {}
        for m in VZOR.finditer(t):
            par,odstR,odst,pism,bod=m.groups(); trida={u[2] for u in useky if u[0]<m.end() and m.start()<u[1]}
            if 'ext_odkaz' in trida or (not trida and par and (CIZI.match(t[m.end():m.end()+90]) or VYCET.match(t[m.end():m.end()+160]) and not re.match(r'\s*(?:tohoto|tento)',t[m.end():]))): vse.append('jiný předpis'); continue
            if not par and 'priloha' in kde: continue      # odstavce uvnitř příloh se číslují po svém
            if not par and 'par' not in kde: continue
            pril=re.match(r'[^;§]{0,80}?(?:této přílohy|přílohy č\. (\d+))',t[m.end():]) if not par else None
            if pril:                                        # „odstavci 1 písm. b) přílohy č. 2“ míří do přílohy, ne do paragrafu
                c=pril[1] or (re.findall(r'přílo[hz]\w* č\. (\d+)',t[:m.start()]) or [''])[-1]
                if not c: continue
                zaklad=['priloha_'+c]; odsty=rozloz(odstR,cisla)
            elif par: zaklad=['par_'+p for p in rozloz(par,paragrafy)]; odsty=rozloz(odst,cisla) if odst else []
            else: zaklad=['par_'+kde['par']]; odsty=rozloz(odstR,cisla)
            cile=[zaklad[-1]+'/odst_'+o for o in odsty] if odsty else []
            cile=zaklad[:-1]+cile if cile else zaklad
            if pism: cile=cile[:-1]+[cile[-1]+'/pism_'+p for p in rozloz(pism,pismena)]
            if bod and pism: cile=cile[:-1]+[cile[-1]+'/bod_'+b for b in rozloz(bod,cisla)]
            for c in cile:
                ok=z.je(c) or (re.search(r'/pism_',c) and '/odst_' not in c and z.je(c.replace('/pism_','/odst_1/pism_')))
                vse.append('nalezeno' if ok else 'chybí')
                if not ok: chybi.append((z.datum,nazev(f['misto']) or f['zkracenaCitace'],m[0],nazev(c),'se značkou e-Sbírky' if trida else 'bez značky',t[max(0,m.start()-70):m.end()+70].strip()))
            if not par and not pril and kde.get('odst') in odsty and not pism: chybi.append((z.datum,nazev(f['misto']),m[0],nazev(zaklad[0]+'/odst_'+kde['odst']),'odkaz na sebe',t[max(0,m.start()-70):m.end()+70].strip()))
    return collections.Counter(vse),chybi

def prilohy(z):
    je={m.split('_')[1] for m in z.mista if re.fullmatch(r'priloha_\d+',m)}; uzito=set(); v=[]
    for f in z.F:
        if '/prilohy' in f['eli'] or f['kodTypuFragmentu']=='PPC' or z.cizi(f): continue
        for m in re.finditer(r'přílo[hz]\w* č\. (\d+)(?:(?:,| a| nebo| až) (?:č\. )?(\d+))?(?! k (?:zákonu|vyhlášce|nařízení))',f['text']):
            if re.match(r' (?:k |)(?:zákon[au] |vyhlášk|nařízení|\w+ho zákona)',f['text'][m.end():]): continue
            x,y=m.groups(); rada=[str(i) for i in range(int(x),int(y)+1)] if y and 'až' in m[0] else [c for c in (x,y) if c]
            for c in rada:
                uzito.add(c)
                if c not in je: v.append((z.datum,'příloha neexistuje',nazev(f['misto']),m[0]))
    for c in sorted(je-uzito,key=int): v.append((z.datum,'na přílohu nikdo neodkazuje','příloha č. '+c,''))
    return v,len(je)

def hlavni(tu,ven=None):
    nastav(tu,ven)
    S=[]; B=[]; A=[]; Z=[]; souhrn={}; vynechano={}
    for d in ZNENI:
        z=Zneni(d); s,par=stavba(z); p,npoz,nznacek=poznamky(z); a,pocty,bezc=kotvy_esbirky(z); Z+=bezc; cteni,chybi=vlastni_cteni(z,par); pr,npril=prilohy(z)
        S+=s+p+pr; A+=a; B+=chybi; vynechano[d]=len(z.novelizacni)
        souhrn[d]=dict(casti=len(z.F),paragrafu=len(par),priloh=npril,poznamek=npoz,znacek_poznamek=nznacek,kotev_esbirky=sum(v for k,v in pocty.items() if k not in ('vnitřní','značka vnitřní')),znacek_vnitrnich=pocty['značka vnitřní'],znacek_bez_udaje_o_cili=len(bezc),kotev_vnitrnich=pocty['vnitřní'],kotev_na_jine_predpisy=pocty['JINYPRED']+pocty['JINEUSTAN']-(pocty['vnitřní']-pocty['INTUSTAN']-pocty['POZNAMKA']),
            vlastni_cteni_vnitrnich=cteni['nalezeno']+cteni['chybí'],vlastni_cteni_bez_cile=cteni['chybí'],vlastni_cteni_jiny_predpis=cteni['jiný předpis'],stavba=len(s),poznamky=len(p),prilohy=len(pr),esbirka_bez_cile=len(a))
    uloz('stavba.csv','zneni druh misto podrobnost',S)
    uloz('esbirka_bez_cile.csv','zneni druh misto odkaz cil',A)
    uloz('znacky_bez_udaje_o_cili.csv','zneni misto odkaz okoli',Z)
    uloz('cteni_bez_cile.csv','zneni misto odkaz cil znacka okoli',B)
    # Každý řádek bez cíle musí mít posouzení. Klíč je znění, místo a odkaz.
    P={(r['zneni'],r['misto'],r['odkaz']):r for r in csv.DictReader((TU/'posouzeni.csv').read_text('utf-8-sig').splitlines(),delimiter=';')} if (TU/'posouzeni.csv').exists() else {}
    klice=[(r[0],r[2],r[3]) for r in S+A]+[(r[0],r[1],r[2]) for r in B]
    hvezda={k[1:]:r for k,r in P.items() if k[0]=='*'}; P={k:r for k,r in P.items() if k[0]!='*'}
    uzite={k[1:] for k in klice}; navic=sorted(set(P)-set(klice))+[('*',*k) for k in sorted(set(hvezda)-uzite)]
    for k in klice:
        if k not in P and k[1:] in hvezda: P[k]=hvezda[k[1:]]
    bez=sorted(set(k for k in klice if k not in P))
    for d,c in vynechano.items():
        if c: souhrn[d]['novelizacnich_paragrafu']=c
    souhrn['posouzeno']=dict(collections.Counter(P[k]['zaver'] for k in set(klice) if k in P)); souhrn['neposouzeno']=len(bez)
    (VEN/'souhrn.json').write_text(json.dumps(souhrn,ensure_ascii=False,indent=1,sort_keys=True)+'\n',encoding='utf8',newline='\n')
    for d in ZNENI: print(d,souhrn[d])
    print('posouzení:',souhrn['posouzeno'])
    for k in bez[:40]: print('NEPOSOUZENO',k)
    for k in navic[:20]: print('POSOUZENÍ BEZ ŘÁDKU',k)
    if bez or navic: raise SystemExit(f'{len(bez)} řádků bez posouzení, {len(navic)} posouzení navíc')

if __name__=='__main__': raise SystemExit('Spouští se skriptem P1/odkazy.py ve složce zákona.')
