"""P2: nezávislý výpočet z textu zákona. Váhy, procenta a koeficienty čte z archivovaného znění, nejsou opsané z modelu v Leanu.
Vypíše řádky ve stejném tvaru jako P4/PrehraniObce.lean. Porovnává je ../overit.py."""
import datetime, json, random, re
from fractions import Fraction as F
from pathlib import Path
K=Path(__file__).resolve().parents[3]
def fragmenty(jm): return {str(x['fragmentId']):x['text'] for x in map(json.loads,next(K.glob(f'zakony/*/P0/zdroje/{jm}.jsonl')).read_text('utf8').splitlines())}
cislo=lambda t: F(t.replace(' ','').replace('\xa0','').replace(',','.'))
def najdi(D,vzor,kolik):
    v=[m for t in D.values() for m in re.findall(vzor,t)]
    if len(v)!=kolik: raise SystemExit(f'{vzor}: nalezeno {len(v)}, čekáno {kolik}')
    return v
RUD,PRO=fragmenty('243_2000_zneni_2026-08-29'),fragmenty('23_2017_zneni_2026-08-29')
# § 4 odst. 2 a 5 mají stejné čtyři váhy, § 3 odst. 2 dvě
v=[cislo(x) for x in najdi(RUD,r'násoben\w+ koeficientem (0,\d{4})',10)]
kraje_vahy,obce_vahy,mesta_vahy=v[:2],v[2:6],v[6:]
pr1=najdi(RUD,r'^KrajProcento(.*)Úhrn100,000000$',1)[0]; kraje=[cislo(x) for x in re.findall(r'(\d+,\d{6})',pr1)]
pr2=najdi(RUD,r'^Obce s počtem obyvatel od-do.*$',1)[0].replace('\xa0',' ')
pasma=[]   # hranice a pevné částky jsou dané, násobitel se čte z tabulky u nich
for hr,pevna in ((50,'50'),(2000,'2 136,5'),(30000,'34 400,9')):
    h=f'{hr:,}'.replace(',',' '); m=re.search(re.escape(pevna)+r' ?\+ ?(\d,\d{4}) x počet obyvatel z počtu obyvatel obce přesahujících '+h,pr2)
    if not m: raise SystemExit(f'příloha č. 2: pásmo nad {hr} nenalezeno')
    pasma.append((hr,cislo(pevna),cislo(m[1])))
if '1,0000 x počet obyvatel obce' not in pr2: raise SystemExit('příloha č. 2: první pásmo')
def nasobek(n):
    for hr,pevna,k in reversed(pasma):
        if n>hr: return pevna+k*(n-hr)
    return F(n)
# § 17 a § 6a: limit, sazba a základ z textu
limit=F(int(najdi(PRO,r'nepřekročila k rozvahovému dni (\d+) % průměru jeho příjmů za poslední 4 rozpočtové roky',1)[0]),100)
sazba=F(int(najdi(PRO,r'snížit nejméně o (\d+) % z rozdílu mezi výší svého dluhu',1)[0]),100)
sazba6a=F(int(najdi(RUD,r've výši (\d+) % z rozdílu mezi dosaženým dluhem a 60 % průměru',1)[0]),100)
def rozdil(d,s): return d-limit*F(s,4)
def pozastaveno(d0,s0,d1,s1,vyjimka):
    r0,r1=rozdil(d0,s0),rozdil(d1,s1)
    if r0<=0 or r1<=0 or vyjimka: return F(0)
    return F(0) if d0-d1>=sazba*r0 else sazba6a*r1
def pripady():
    """Hranice kolem povinné splátky a náhodné modelové obce. Pevný začátek, stejné vstupy čte Lean ze souboru."""
    r=random.Random(20261230); p=[]
    for d0,s0,s1 in ((65_000_000,400_000_000,400_000_000),(66_000_020,440_000_000,400_000_000),(65_000_000,440_000_000,400_000_000),(60_000_001,400_000_000,400_000_000),(1,1,1)):
        z=max(0,int(sazba*rozdil(d0,s0)))
        for sp in {0,z-1,z,z+1,z+2,d0-s1*3//20,d0-s1*3//20-1}:
            if 0<=sp<=d0: p.append((d0,s0,d0-sp,s1))
    while len(p)<3000:
        s0=r.randrange(4_000_000,2_000_000_000); s1=int(s0*r.uniform(.7,1.2)); d0=int(s0*3/20*r.uniform(.8,1.6)); z=int(max(F(0),sazba*rozdil(d0,s0)))
        p.append((d0,s0,max(0,d0-r.choice((0,z-1,z,z+1,r.randrange(-z-1,3*z+2)))),s1))
    return p
OBYVATEL=sorted({0,1,49,50,51,52,1999,2000,2001,2002,29999,30000,30001,30002,*range(0,60000,37),100_000,1_400_000})
def radky():
    for d0,s0,d1,s1 in pripady():
        for v in (0,1): yield f'D;{d0};{s0};{d1};{s1};{v};{pozastaveno(d0,s0,d1,s1,v)*400}'
    for n in OBYVATEL: yield f'N;{n};{nasobek(n)*10000}'
    yield 'V;'+';'.join(str(x*10000) for x in obce_vahy); yield 'K;'+';'.join(str(x*10000) for x in kraje_vahy); yield 'P;'+';'.join(str(x*1000000) for x in kraje)
def lhuta(rok):
    """§ 24 odst. 5 zákona č. 218/2000 Sb.: nejméně kolik dnů zbude ministerstvu na žádost podanou poslední možný den. Svátek na 30. 11. až 2. 12. a 15. až 17. 12. nepřipadá."""
    def posun(d):
        while d.weekday()>4: d+=datetime.timedelta(1)
        return d
    a,b=posun(datetime.date(rok,11,30)),posun(datetime.date(rok,12,15)); return min(30,(b-a).days)
def cisla():
    e=F(5_000_000); roky=0          # model okna: rozdíl 5 mil. Kč, splácí se povinných 5 %
    while e>2_500_000: e*=F(19,20); roky+=1
    deset=F(5_000_000)*F(19,20)**10
    lh=[lhuta(r) for r in range(2026,2126)]
    return dict(vahy_mest_stejne=obce_vahy==mesta_vahy,roky_na_polovinu=roky,zbytek_po_10_letech=int(deset),pripadu=len(pripady())*2,velikosti_obci=len(OBYVATEL),nejkratsi_lhuta=min(lh),nejdelsi_lhuta=max(lh))
if __name__=='__main__': print(json.dumps(cisla(),ensure_ascii=False)); print(obce_vahy,kraje_vahy,sum(kraje),pasma)
