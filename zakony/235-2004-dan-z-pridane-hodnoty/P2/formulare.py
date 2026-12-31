"""P2: porovnání úředního vzoru přiznání a kontrolního hlášení se zákonem ve znění od 1. 1. 2027.

python -X utf8 formulare.py [výstupní složka]

1. Tabulka řádků a částí: ke každé patří ustanovení, slova ze zákona a slova ze vzoru. Skript ověří, že obojí doslova stojí na svém místě.
   Závěr, zda se shodují, psal jazykový model po přečtení obou textů, skript ho nepočítá.
2. Koeficient na řádku 53: plnění se zapíší do řádků podle pokynů a vzorec z pokynů se porovná s výpočtem z § 76 odst. 3 až 5.
   Zařazení do řádků (DRUHY, do_radku) je přepsané z pokynů ručně. Kontrola proto hlídá vzorec a jeho zápis, ne správnost zařazení.
3. Roční odpočet: součet řádků 63 za rok proti § 76 odst. 7.
Řádky a vzorec jsou z pokynů, výpočet podle zákona je z ../P2/kontrola.py. Potřebuje PyMuPDF."""
import collections, csv, json, random, re, sys
from fractions import Fraction as Zl
from pathlib import Path
TU=Path(__file__).resolve().parent; VEN=Path(sys.argv[1]) if len(sys.argv)>1 else TU; VEN.mkdir(parents=True,exist_ok=True)
sys.dont_write_bytecode=True; sys.path[:0]=[str(TU),str(TU.parent/'P1')]
from kontrola import T, koef
from formulare_text import CELE as V
D,K='přiznání','kontrolní hlášení'; ok,oz,na='shoda','pozorování','nález'
# vzor, řádek nebo část, ustanovení, slova ze zákona, slova ze vzoru, závěr, poznámka
TAB=[(D,'ř. 1 a 2','§ 108 odst. 1','je povinen z tohoto plnění přiznat daň','z uskutečněných zdanitelných plnění s místem plnění v tuzemsku podle § 13 (dodání zboží), § 14 (poskytnutí služby)',ok,''),
(D,'ř. 3 a 4','§ 108 odst. 2','kteří toto zboží pořizují','z pořízení zboží z jiného členského státu dle § 16',ok,''),
(D,'ř. 3 a 4','§ 108 odst. 4 písm. b)','kterému je dodáno zboží při třístranném obchodu','při koupi zboží od prostřední osoby kupujícím, který má povinnost přiznat daň podle § 108 odst. 4 písm. b)',ok,''),
(D,'ř. 5 a 6','§ 108 odst. 3 písm. a)','poskytnutí služby podle § 9 až 10d','vznikla-li jejím přijetím povinnost přiznat a zaplatit daň podle § 108 odst. 3 písm. a)',ok,''),
(D,'ř. 10 a 11','§ 108 odst. 4 písm. a)','plátce, kterému je poskytnuto plnění v režimu přenesení daňové povinnosti','plátce, který je v tomto režimu příjemcem zdanitelného plnění',ok,''),
(D,'ř. 12 a 13','§ 108 odst. 3 písm. b)','plátce, kterému je dodáno zboží, pokud osoba neusazená v tuzemsku není registrovaná jako plátce','zboží od osoby neusazené v tuzemsku podle § 24, resp. § 108 odst. 3 písm. b)',ok,''),
(D,'ř. 14','§ 42a odst. 5','se nezahrne do výpočtu koeficientu podle § 76 odst. 2','– ř. 14 (levý sloupec „Základ daně")',oz,'O6: na ř. 14 patří i opravy pořízeného zboží, které v ř. 1 a 2 nejsou'),
(D,'ř. 45','§ 79 odst. 7','Nárok na odpočet daně podle odstavců 1 až 4 lze uplatnit za zdaňovací období, do něhož spadá den, kdy se osoba povinná k dani stala plátcem','v přiznání za zdaňovací období, do něhož spadá den, kdy se osoba povinná k dani stala plátcem',ok,''),
(D,'ř. 50','§ 79 odst. 5','V tomto daňovém přiznání uvede plátce rovněž hodnoty plnění podle § 76 odst. 1 písm. b), která uskutečnila osoba povinná k dani, která nebyla plátcem','uvede v přiznání za zdaňovací období, do něhož spadá den, kdy se stal plátcem, hodnoty plnění podle § 76 odst. 1 písm. b)',na,'N5: pro plnění po přeměně podle § 79 odst. 5 pokyny řádek neurčují'),
(D,'ř. 51','§ 76 odst. 4','Do výpočtu koeficientu se nezapočítávají','do výpočtu koeficientu podle § 76 odst. 4 se nezahrnují rovněž hodnoty plnění podle § 76 odst. 1 písm. b)',na,'N5: odstavec 4 taková plnění nejmenuje'),
(D,'ř. 52','§ 76 odst. 6','plátce použije koeficient vypočtený z údajů za zdaňovací období předcházejícího kalendářního roku','koeficient vypočtený z údajů za zdaňovací období předcházejícího kalendářního roku',ok,''),
(D,'ř. 53','§ 76 odst. 3','Vypočtený koeficient se zaokrouhlí na celé procento nahoru','Vypořádací koeficient se vypočte dle § 76 odst. 3 jako procentní podíl',ok,'zaokrouhlení, hranici 95 % a § 76 odst. 5 pokyny neopakují, viz i N2'),
(D,'ř. 53','§ 76 odst. 7','rozdíl mezi celkovým nárokem na odpočet daně v krácené výši vypočteným z údajů za vypořádávané období a součtem uplatněných nároků','jako rozdíl mezi celkovým nárokem na odpočet daně v krácené výši vypočteným z údajů za vypořádávané období a součtem uplatněných nároků',ok,''),
(D,'ř. 60','§ 78a odst. 1','jedné pětiny, popřípadě jedné desetiny','uvede se součet vypočtených částek úprav odpočtu daně dle § 78 a násl.',ok,''),
(D,'ř. 62','§ 108 odst. 4 písm. g)','osoba, která vystaví doklad, na kterém uvede daň','daň podle § 108 odst. 4 písm. g) a h)',ok,''),
(D,'neplátce, § 19b','§ 19b odst. 6','nárok na odpočet daně zaniká, pokud nebyl v této lhůtě uplatněn','nebo na požádání správce daně neposkytne informace nutné ke správnému stanovení nároku na odpočet daně, nárok mu zaniká',na,'N6'),
(K,'A.1','§ 101c písm. a)','uskutečnil zdanitelné plnění s místem plnění v tuzemsku','Uskutečněná zdanitelná plnění v režimu přenesení daňové povinnosti',ok,''),
(K,'A.2','§ 101c písm. b) bod 1','podle § 108 odst. 2, 3 nebo § 108 odst. 4 písm. a)','u kterého mu vznikla povinnost přiznat daň podle § 108 odst. 4 písm. b)',oz,'O5: třístranný obchod § 101c výslovně nejmenuje'),
(K,'A.3','§ 101c písm. c) bod 2','uskutečnil dodání investičního zlata osvobozené od daně','dodání investičního zlata osvobozené od daně',ok,''),
(K,'A.4 a A.5','§ 101c písm. a)','přijal přede dnem uskutečnění takového plnění úplatu, ze které vznikla povinnost přiznat daň','Uskutečněná zdanitelná plnění a přijaté úplaty s povinností přiznat daň dle § 108 odst. 1',ok,''),
(K,'A.4, příznak L','§ 42a odst. 1','přestala být plátcem nebo identifikovanou osobou','osoby povinné k dani, která přestala být plátcem podle § 42a',na,'N8'),
(K,'B.1','§ 101c písm. b) bod 1','§ 108 odst. 4 písm. a)','Přijatá zdanitelná plnění v režimu přenesení daňové povinnosti, u kterých je povinen přiznat daň příjemce podle § 92a',ok,''),
(K,'B.2 a B.3','§ 101c písm. b) bod 2','uplatňuje nárok na odpočet daně, kterou vůči němu uplatnil jiný plátce','u kterých příjemce uplatňuje nárok na odpočet daně dle § 73 odst. 1 písm. a)',ok,''),
(K,'bez části','§ 101c písm. c) bod 3','investiční zlato vyrobil nebo zlato přeměnil na investiční zlato','',oz,'O7: pro výrobce zlata vzor část nemá')]
def tabulka():
    chyby=[f'{f} {c}: v {u} není „{z[:60]}“' for f,c,u,z,q,_,_ in TAB if z not in T.u(u)]+[f'{f} {c}: ve vzoru není „{q[:60]}“' for f,c,u,z,q,_,_ in TAB if q not in V[f]]
    if re.search(r'vyrob|přeměn\w* (?:na |zlat)',V[K]): chyby.append('kontrolní hlášení výrobu zlata zmiňuje, opravit řádek „bez části“')
    if 'čitatel = ř. 1 a 2 (levý sloupec „Základ daně“) – ř. 14 (levý sloupec „Základ daně") + ř. 20 až 26 (sloupec „Hodnota“) + ř. 31 – ř. 51 (sloupec „S nárokem na odpočet daně“) a jmenovatel = čitatel + ř. 50 – ř. 51 (sloupec „Bez nároku na odpočet“)' not in V[D]: chyby.append('vzorec na ř. 53 je jiný')
    if 'ř. 63 = 46 V plné výši + 52 Odpočet + 53 Změna odpočtu + 60' not in V[D]: chyby.append('vzorec na ř. 63 je jiný')
    return chyby
# druh plnění -> řádek přiznání, zda má nárok na odpočet
DRUHY={'zdanitelné základní sazba':('1',1),'zdanitelné snížená sazba':('2',1),'zboží do členského státu':('20',1),'služba do členského státu':('21',1),'vývoz':('22',1),'nový dopravní prostředek':('23',1),'vybrané plnění':('24',1),
       'přenesení povinnosti':('25',1),'ostatní s nárokem':('26',1),'třístranný obchod':('31',1),'osvobozené v tuzemsku':('50',0),'osvobozené mimo tuzemsko':('50',0),'malé podniky v jiném státě':('50',0)}
def do_radku(P):
    """P = [(druh, částka, příznak)]; příznak: '' | 'odst4' | 'oprava42a' | 'pred' (před registrací)"""
    r=collections.Counter()
    for d,c,p in P:
        cislo,s=DRUHY[d]; r[cislo]+=c
        if p=='odst4': r['51s' if s else '51b']+=c
        if p=='oprava42a': r['14']+=c
        if p=='pred': r['51b']+=c
    return r
def z_radku(r):
    cit=r['1']+r['2']-r['14']+sum(r[str(i)] for i in range(20,27))+r['31']-r['51s']; return cit,cit+r['50']-r['51b']
def podle_zakona(P,pred=False):                                           # § 76 odst. 3 a 4, § 42a odst. 5; pred = počítat i plnění z doby před registrací
    q=[(DRUHY[d][1],c) for d,c,p in P if p=='' or p=='pred' and pred]; s=sum(c for n,c in q if n); o=sum(c for n,c in q if not n); return s,s+o
def k(dvojice): return koef(dvojice[0],dvojice[1]-dvojice[0])
def nahodne(n,R):
    for _ in range(n):
        P=[]
        for _ in range(R.randint(1,12)):
            d=R.choice(list(DRUHY)); s=DRUHY[d][1]; c=R.choice([R.randint(1,3000),R.randint(1,3_000_000),-R.randint(1,500_000)])
            p=R.choice(['','','',*(['odst4'] if d!='třístranný obchod' else []),*(['oprava42a'] if d.startswith('zdan') else []),*([] if s else ['pred'])]); P.append((d,c,p))
        yield P
def rok(R):
    """dvanáct měsíců: krácené s loňským koeficientem, v prosinci vypořádání"""
    plna=[R.randint(0,90_000) for _ in range(12)]; krac=[R.randint(0,90_000) for _ in range(12)]; uprava=R.randint(-5000,5000); lon,let=R.randint(0,100),R.randint(0,100)
    r63=[]; r52=[Zl(x*lon,100) for x in krac]
    for m in range(12): r63.append(plna[m]+r52[m]+((Zl(sum(krac)*let,100)-sum(r52)+uprava) if m==11 else 0))
    return sum(r63)==sum(plna)+Zl(sum(krac)*let,100)+uprava
if __name__=='__main__':
    chyby=tabulka(); R=random.Random(235); n=0; mimo=0; rozdil=0; neurceno=0
    HR=[[('zdanitelné základní sazba',a,''),('osvobozené v tuzemsku',b,'')] for a in (-100_000,-1,0,1,94_000,95_000,940_001,1_000_000) for b in (-1,0,1,5_000,6_000,60_000,99_999,100_000,100_001)]
    for P in [*HR,*nahodne(20_000,R)]:
        f,z=z_radku(do_radku(P)),podle_zakona(P); n+=1
        if f!=z or k(f)!=k(z): chyby.append(f'koeficient: {P} vzor {f} zákon {z}')
        neurceno+=k(z)=='neurčeno'
        if any(p=='pred' for *_,p in P): mimo+=1; rozdil+=k(z)!=k(podle_zakona(P,True))
    roku=2000; chyby+=['roční odpočet nesedí']*sum(not rok(R) for _ in range(roku))
    if chyby: raise SystemExit('\n'.join(chyby[:20]))
    pr=[('zdanitelné základní sazba',1_000_000,''),('osvobozené v tuzemsku',100_000,''),('osvobozené v tuzemsku',1_900_000,'pred')]; kr=100_000
    a,b=k(podle_zakona(pr)),k(podle_zakona(pr,True)); assert k(z_radku(do_radku(pr)))==a
    o6=collections.Counter({'1':600_000,'50':400_000,'14':-200_000})
    with (VEN/'formulare.csv').open('w',encoding='utf-8-sig',newline='') as h: w=csv.writer(h,delimiter=';',lineterminator='\n'); w.writerow('vzor;část;ustanovení;slova zákona;slova vzoru;závěr;poznámka'.split(';')); w.writerows(TAB)
    s=dict(radku=len(TAB),zavery=dict(sorted(collections.Counter(r[5] for r in TAB).items())),koeficient_pripadu=n,koeficient_rozdilu=0,neurceno=neurceno,s_plnenim_pred_registraci=mimo,z_toho_na_vykladu_zalezi=rozdil,roku=roku,
           priklad=dict(pred_registraci=1_900_000,zdanitelna=1_000_000,osvobozena=100_000,kraceny=kr,koef_vzor=a,koef_se_zapoctenim=b,odpocet_vzor=kr*a//100,odpocet_se_zapoctenim=kr*b//100),
           oprava_porizeni=dict(vzor=k(z_radku(o6)),zakon=k((600_000,1_000_000))))
    (VEN/'formulare.json').write_text(json.dumps(s,ensure_ascii=False,indent=1)+'\n',encoding='utf8',newline='\n'); print('OK',s)
