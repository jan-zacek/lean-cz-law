"""P2: devatenáct dílčích pravidel k výstavbě sítě s velmi vysokou kapacitou. Každé má výslovné předpoklady, viz README.
Neznámá skutečnost je None. Model nekvalifikuje konkrétní záměr a nevybírá mezi předpisy."""
from datetime import date,timedelta
from calendar import monthrange
from pathlib import Path
import json
D=date.fromisoformat
ONE=timedelta(days=1)
BASE=Path(__file__).resolve().parent
def month(d,n):
 y,m=divmod(d.year*12+d.month-1+n,12)
 return date(y,m+1,min(d.day,monthrange(y,m+1)[1]))
def work(d):
 easter={2026:(4,5),2027:(3,28),2028:(4,16),2029:(4,1)}
 if d.year not in easter:raise ValueError('Kalendář 2026–2029')
 sun=date(d.year,*easter[d.year])
 return d.weekday()<5 and d not in (sun-2*ONE,sun+ONE) and (d.month,d.day) not in {(1,1),(5,1),(5,8),(7,5),(7,6),(9,28),(10,28),(11,17),(12,24),(12,25),(12,26)}
def wd(d,n):
 while n:
  d+=ONE
  if work(d):n-=1
 return d
def cut(d,mode):
 if mode not in ('nominal','pracovni'):raise ValueError(mode)
 while mode=='pracovni' and not work(d):d+=ONE
 return d
def evidence(mm,volba,areal=False,mimoradna=False):
 if mm is not None and (type(mm)!=int or mm<0):raise ValueError('Délka v mm')
 if areal or mimoradna or (mm is not None and mm<=100000):
  return 'VYJIMKA' if volba is True else ('EVIDOVAT' if volba is False else 'OVERIT_VOLBU')
 return 'OVERIT_DELKU' if mm is None else 'EVIDOVAT'
def drobna(mm,pripojka,vlastni_nebo_souhlas,vyluka):
 if vyluka is True:return 'VYLOUCENO'
 if mm is not None and (type(mm)!=int or mm<0):raise ValueError('Délka v mm')
 if vyluka is None:return 'OVERIT'
 if vlastni_nebo_souhlas is True or (pripojka is True and mm is not None and mm<=100000):return 'DROBNA_37'
 if vlastni_nebo_souhlas is None or (pripojka is not False and (mm is None or (pripojka is None and mm<=100000))):return 'OVERIT'
 return 'MIMO_BOD_37'
def pripoloz(pasmo,dohoda):
 if False in (pasmo,dohoda):return 'NESPLNENO'
 return 'OVERIT' if None in (pasmo,dohoda) else 'VYJIMKA_2i'
def prechod(start,nedokonceno,stary_zapis):
 if start and D(start)>=D('2026-12-03') or nedokonceno is False or stary_zapis is True:return 'MIMO_19_5'
 if not start or None in (nedokonceno,stary_zapis):return 'OVERIT'
 return month(D('2026-12-03'),12).isoformat()
def mez(podani):
 return month(D(podani),-2).isoformat()
def spoustec(znalost,prace,zadani):
 if not all([znalost,prace,zadani]):return 'OVERIT'
 z,p,c=map(D,(znalost,prace,zadani))
 if not z<=p<=month(z,6):return 'OVERIT_HORIZONT'
 return 'EU_DRIVE' if z<c else ('CZ_DRIVE' if c<z else 'SHODA')
def prevzeti(potvrzeno):
 return 'PREVZATO_7_5' if potvrzeno is True else ('OVERIT' if potvrzeno is None else 'PROVERIT_JINY_ZAPIS')
def opusteni(posledni,ke_dni,platne):
 if D(ke_dni)<month(D(posledni),36):return 'PRED_MEZI'
 if platne is None:return 'OVERIT'
 return 'VYJIMKA' if platne else 'UPOUSTI'
def eu(prijato,ke_dni,minimum,stejny,vyjimka):
 a,b=map(D,(prijato,ke_dni))
 if b<a:raise ValueError('Před přijetím')
 if b>wd(a,15):return 'MIMO_OKNO'
 if vyjimka is True or (minimum is True and stejny is True):return 'BEZ_SIGNALU'
 if vyjimka is None:return 'OVERIT'
 if minimum is False or (minimum is True and stejny is False):return 'LZE_POSOUDIT'
 return 'OVERIT'
def vady(podani,konec_dne,vypraveno,doruceno=None):
 a,b=map(D,(podani,konec_dne));limit=wd(a,20)
 if b<a:raise ValueError('Před podáním')
 if vypraveno is None:return 'OVERIT'
 if vypraveno!='NE' and not a<=D(vypraveno)<=b:raise ValueError('Datum vypravení')
 if vypraveno=='NE' or D(vypraveno)>limit:
  return 'OD_POCATKU' if b>=limit else 'BEZI'
 if not doruceno:return 'CEKA_DORUCENI'
 if not D(vypraveno)<=D(doruceno)<=b:raise ValueError('Datum doručení')
 return wd(D(doruceno),20).isoformat()
def vhcn(bezvadna,prodlouzeni,duvod,usneseni,mode='nominal'):
 if not bezvadna or D(bezvadna)<D('2026-12-03'):return 'OVERIT'
 if type(prodlouzeni)!=int or not 0<=prodlouzeni<=60:return 'MIMO_LIMIT'
 if prodlouzeni and (duvod not in ('mnoho','184_3','oba') or usneseni is not True):return 'NEDOLOZENO'
 return cut(D(bezvadna)+ONE*(60+prodlouzeni),mode).isoformat()
def rychle(zahajeni,zadost,plan,eia,s193,souhlasy,druh,prodlouzeni=0,duvod='',usneseni=False,mode='nominal'):
 if D(zahajeni)<D('2027-01-01'):return 'OVERIT_PRECHOD'
 if False in (zadost,plan,s193,souhlasy,druh) or eia is True:return 'MIMO_RYCHLOU_FIKCI'
 if None in (zadost,plan,eia,s193,souhlasy,druh):return 'OVERIT'
 if prodlouzeni and (not usneseni or duvod not in ('196_2a','196_2b')):return 'NEDOLOZENO'
 if type(prodlouzeni)!=int or not 0<=prodlouzeni<=(30 if duvod=='196_2a' else 60):return 'MIMO_LIMIT'
 return cut(D(zahajeni)+ONE*(30+prodlouzeni),mode).isoformat()
def fikce(mez,den,rozhodnuti):
 if rozhodnuti is None:return 'OVERIT'
 if rozhodnuti!='NE' and D(rozhodnuti)<=D(mez):return 'ROZHODNUTO'
 return 'KANDIDAT' if D(den)>=D(mez) else 'BEZI'
def prava_cesty(pravo,odchylka):
 if pravo is True:return 'VYLUKA_8_1'
 if pravo is None or odchylka is None:return 'OVERIT'
 return 'ODCHYLKA' if odchylka else 'POSOUDIT_8_1'
def osvedceni(rezim,mez):
 a=D(mez)
 if rezim=='A':return wd(a,5).isoformat()
 if rezim=='S':return (a+15*ONE).isoformat()
 raise ValueError(rezim)
def prezkum(rezim,mez,zverejneni,podnet,den,mode='nominal'):
 if rezim not in ('A','S'):raise ValueError(rezim)
 m,z,b=map(D,(mez,zverejneni,den))
 if not m<=z<=b:raise ValueError('Chronologie')
 limit=cut(month(m,2) if rezim=='A' else month(z,3),mode)
 if b>limit:return 'PO_MEZI_ROZHODNUTI'
 if podnet is None:return 'OVERIT'
 if podnet!='NE' and not z<=D(podnet)<=b:raise ValueError('Datum podnětu')
 if podnet!='NE' and D(podnet)<=cut(z+15*ONE,mode):return 'VCASNY_PODNET'
 return 'BEZ_PODNETU_NELZE' if rezim=='A' else 'MOZNO_EX_OFFICIO'
def stary(typ):
 return {'rizeni_194_neukoncene':'DOKONCIT_194','smlouva_194':'ZACHOVAT_PRAVA','spor_ze_smlouvy_194':'SPOR_14'}.get(typ,'OVERIT')
def okna(prijato,podano):
 return wd(D(prijato),15).isoformat()+' / '+wd(D(prijato),20).isoformat()+' / '+wd(D(podano),20).isoformat()
def soubeh(drobna37,povoleni_overeno,rychla,cesta):
 if drobna37=='DROBNA_37' or povoleni_overeno is False:return 'VYRADIT_FIKCI_STAVEBNIHO_POVOLENI'
 if drobna37=='OVERIT' or povoleni_overeno is None or cesta is not False:return 'OVERIT'
 if rychla is None:return 'OVERIT'
 return 'POROVNAT_A_S' if rychla else 'POUZE_A_Z_DVOJICE'
rules={f.__name__:f for f in (evidence,drobna,pripoloz,prechod,mez,spoustec,prevzeti,opusteni,eu,vady,vhcn,rychle,fikce,prava_cesty,osvedceni,prezkum,stary,okna,soubeh)}
def run(path):
 data=json.loads(Path(path).read_text(encoding='utf-8-sig'))
 seen=set();rows=[]
 for x in data:
  if x['id'] in seen:raise ValueError('Duplicitní ID')
  seen.add(x['id'])
  val=rules[x['rule']](*x['args'])
  rows.append([x['id'],x['case'],x['rule'],x['ref'],json.dumps(x['args'],ensure_ascii=False),x.get('expected',''),val,('OK' if x['expected']==val else 'CHYBA') if 'expected' in x else 'SIMULACE'])
 return rows
