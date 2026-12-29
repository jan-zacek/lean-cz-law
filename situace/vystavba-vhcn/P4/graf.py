"""P4: převede graf z P3 (stavy.csv, prechody.csv) na soubor VystavbaVhcn/Graf.lean."""
from pathlib import Path
import csv
def generate(p):
 def read(n):
  with (p/n).open(encoding='utf-8-sig') as f:return list(csv.reader(f,delimiter=';'))[1:]
 stages='START TRASA PODANO KONTROLA VYZVA DORUCENO BEH LHUTA FIKCE OSVEDCENI ZVEREJNENO'.split()
 terminals='BEZ_POVOLENI ZAMITNUTO OVERIT ROZHODNUTO VCASNY_PODNET BEZ_PODNETU_NELZE MOZNO_EX_OFFICIO PODNET_PO_MEZI_ROZHODNUTI PO_MEZI_ROZHODNUTI'.split()
 nodes={};labels={}
 for i,s,_,dist in read('stavy.csv'):
  rank=11 if s in terminals else stages.index(s)
  nodes[i]=f'({int(i)},{rank},{int(dist)})';labels[i]=s
 edges=[];parents={}
 for u,s,_,_,_,v,t in read('prechody.csv'):
  if labels[u]!=s or labels[v]!=t:raise ValueError('labels')
  edges.append(f'({nodes[u]},{nodes[v]})')
  parents.setdefault(v,u)
 if len(nodes)!=94 or labels['66']!='PODNET_PO_MEZI_ROZHODNUTI' or labels['0']!='START':raise ValueError('graph')
 path=['66']
 for _ in range(9):path.insert(0,parents[path[0]])
 if path[0]!='0':raise ValueError(path)
 proof='\n   '.join(f'refine Walk.next (v := {nodes[v]}) (by decide) ?_' for v in path[1:])+'\n   exact Walk.stay _'
 src='import Std\nnamespace Vhcn.Graf\nabbrev Node := Nat × Nat × Nat\ndef origin : Node := '+nodes['0']+'\ndef target : Node := '+nodes['66']+'\ndef edges : List (Node × Node) := [\n'+',\n'.join(edges)+']\n'
 return src+(Path(__file__).resolve().parent/'Graf.sablona.txt').read_text('utf8').replace('WITNESS',proof)
