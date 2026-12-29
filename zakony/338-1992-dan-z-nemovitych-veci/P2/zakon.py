"""P2 – nezávislý výpočet z textu předpisů, přesné zlomky. Nevychází z kódu modelu ani z jeho verify.py.
Podklad: § 5, 6, 10, 11, 11a, 11c, 11d, 12, 19c zákona, zaokrouhluje jen tam, kde to říká zákon.
vypocet(c)            zákon
vypocet(c, vzor=True)  řádky 307–328 vzoru (388/2025 Sb. ve znění 206/2026 Sb.): zvýšení zaokrouhleno zvlášť
vypocet(c, epo=True)   vzor + pole ř. 318 v EPO DNEDP6 na dvě desetinná místa"""
from fractions import Fraction as Q
from math import ceil
VK=[Q(10,10),Q(14,10),Q(16,10),Q(2),Q(25,10),Q(35,10),Q(45,10),Q(5)]        # § 6/3, § 11/4, zvýšení o kategorii /5
ZEM={0:('cena',Q(135,10000)),1:('cena',Q(45,10000)),2:('les',Q(45,10000)),3:('m2',Q(180,100)),4:('m2',Q(9)),
     5:('m2vk',Q(350,100)),6:('m2',Q(8,100)),7:('m2',Q(35,100)),8:('m2',Q(35,100)),9:('m2',Q(35,100))}      # § 6/1,2
BUD=[Q(35,10),Q(35,10),Q(11),Q(35,10),Q(145,10),Q(35,10),Q(18),Q(18),Q(11)]                                 # § 11/1
JED=[Q(35,10),Q(145,10),Q(35,10),Q(18),Q(18)]
def mk(obec,ku,mc,skup,oop,kolize,jen_skupina):            # § 12 odst. 3–8, § 12ab odst. 6
    if jen_skupina: return skup if skup is not None else Q(1)
    if oop is not None: return oop                          # odst. 4
    platne={'obec':obec,'ku':ku,'mc':mc,'skup':skup}; platne={k:v for k,v in platne.items() if v is not None}
    if len(platne)>1: platne.pop('obec',None)               # odst. 5
    if 'mc' in platne: platne.pop('ku',None)                # odst. 6
    if set(platne)=={'skup','mc'} and kolize: return platne['skup' if kolize==1 else 'mc']  # odst. 8 „nestanoví-li jinak“
    return max(platne.values(),default=Q(1))                # odst. 7, 8, 3
def stare_pravidlo(rok,dokonceno_drive,uzivano_drive,nove):  # § 19c
    if rok<2027: return True
    if nove is not None and nove<=rok*10000+101: return False
    return dokonceno_drive or uzivano_drive
def zaver(c,hruba,zvyseni,ik,zakladni,vzor):
    zv=sum(zvyseni)
    if vzor: zv=ceil(zv)                                   # ř. 319 „Zaokrouhlete na celé Kč nahoru“
    pred=ceil(max(Q(0),hruba+zv-c['osv'])); i=ceil(pred*ik); p=ceil(i*c['podil'])
    k=mk(*c['mk'],c['kol'],c['jen']); return (zakladni,hruba,pred,i,p,int(k*10),ceil(p*k))
def vypocet(c,vzor=False,epo=False):
    v=VK[c['obec']+(1 if c['vk'] else 0)]
    if c['typ']=='L':
        druh,s=ZEM[c['druh']]; m=sum(c['plochy'])
        z=ceil(m*(c['cena'] if druh=='cena' else Q(38,10) if druh=='les' else 1))
        c['jen']=c['druh'] in (0,1,6); ik=Q(1) if c['druh'] in (0,1) else c['ik']     # § 11f/6
        return zaver(c,ceil(z*s*(v if druh=='m2vk' else 1)),[],ik,z,vzor)
    c['jen']=False; zaklady=[]; sazby=set(); zv=[]
    for a in c['veci']:
        if a['t']=='B':
            pl=a['stara'] if stare_pravidlo(c['rok'],*a['hist']) else a['nova']; k=a['k']
            zaklady.append(max(Q(0),pl-16) if k==1 else pl)
            prah=Q(1,3) if k in (5,6,7) else Q(2,3); s=BUD[k]+Q(14,10)*sum(f>prah*pl for f in a['podlazi'])
            s*= v if k in (0,1) else 2 if k in (2,3) and a['park'] else 1
            if a['nebyt']: zv.append((a['nebyt'],Q(35,10)))
        else:
            kf=Q(122,100) if a['bytdum'] and (a['podilpoz'] or a['jinypoz']) else Q(12,10)
            pl=next(x for x in (a['kn'],a['prohl'],a['skut']) if x is not None); zaklady.append(pl*kf)
            s=JED[a['k']]*(v if a['k']==0 else 1)
            if a['nebyt']: zv.append((a['nebyt']*kf,max(Q(0),Q(18)-s)))
        sazby.add(s)
    if len(sazby)>1: return None
    if epo and zv:                                          # pole vym_podnikpo má jen 2 desetinná místa
        zv=[(Q(int(sum(x for x,_ in zv)*100+Q(1,2)),100),zv[0][1])]
    z=ceil(sum(zaklady)); return zaver(c,ceil(z*s),[x*y for x,y in zv],c['ik'],z,vzor or epo)
