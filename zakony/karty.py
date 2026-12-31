"""Ověří, že každý nález v hodnocení zákona má jednotnou kartu. python -X utf8 zakony/karty.py

Nález je oddíl „### N<číslo>: …“ v zakony/<zákon>/README.md. Karta má pole v tomto pořadí:
Úroveň, Ustanovení a znění, Trvání, Dopad, Jak často, Co s tím, Co mluví proti, Jak se našel.
„Jak často“ je volitelné a patří k nálezu, u kterého se výskyt počítal na datech (P6).
„Co mluví proti“ je povinné u nálezu, který trvá (pole Trvání obsahuje slovo „trvá“), jinak je volitelné.
Každý nález musí mít citát v P1/nalezy.csv, nebo musí mít zákon vlastní P1/nalezy.py, který citáty ověřuje.
Podrobnosti jsou v AGENTS.md, oddíl Karta nálezu."""
import csv, re, sys
from pathlib import Path
Z=Path(__file__).resolve().parent
POLE=['Úroveň','Ustanovení a znění','Trvání','Dopad','Jak často','Co s tím','Co mluví proti','Jak se našel']; VOLITELNE={'Jak často','Co mluví proti'}
def karty(text):
    """Vrátí [(označení, název, [(pole, hodnota)])] pro všechny nálezy v textu."""
    v=[]
    for kus in re.split(r'^### ',text,flags=re.M)[1:]:
        m=re.match(r'(N\d+): (.*)',kus)
        if not m: continue
        telo=re.split(r'^## ',kus,flags=re.M)[0]
        v.append((m[1],m[2].strip(),re.findall(r'^- \*\*([^*:]+):\*\* *(.*)$',telo,flags=re.M)))
    return v
def chyby_karty(pole):
    ch=[]; jmena=[p for p,_ in pole]; h=dict(pole)
    for p in jmena:
        if p not in POLE: ch.append(f'neznámé pole „{p}“')
    if len(jmena)!=len(set(jmena)): ch.append('pole se opakuje')
    for p in POLE:
        if p not in h and p not in VOLITELNE: ch.append(f'chybí pole „{p}“')
        elif p in h and not h[p].strip(): ch.append(f'pole „{p}“ je prázdné')
    if [p for p in jmena if p in POLE]!=[p for p in POLE if p in h]: ch.append('pole nejsou v předepsaném pořadí')
    if 'Úroveň' in h and not re.fullmatch(r'P[1-6](?:(?:, P[1-6])* a P[1-6])?',h['Úroveň'].strip()): ch.append('Úroveň má být P1 až P6, například „P2 a P4“')
    if 'trvá' in h.get('Trvání','') and 'Co mluví proti' not in h: ch.append('nález trvá, chybí pole „Co mluví proti“')
    return ch
if __name__=='__main__':
    chyby=[]; n=0; zakonu=0
    for p in sorted(Z.glob('*/README.md')):
        k=karty(p.read_text('utf8'))
        if not k: continue
        zakonu+=1; c=p.parent/'P1/nalezy.csv'
        cit={r['nalez'] for r in csv.DictReader(c.read_text('utf-8-sig').splitlines(),delimiter=';')} if c.exists() else set()
        if len({o for o,_,_ in k})!=len(k): chyby.append(f'{p.parent.name}: označení nálezu se opakuje')
        for o,_,pole in k:
            n+=1
            for ch in chyby_karty(pole): chyby.append(f'{p.parent.name} {o}: {ch}')
            if o not in cit and not (p.parent/'P1/nalezy.py').exists(): chyby.append(f'{p.parent.name} {o}: chybí citát v P1/nalezy.csv')
    for ch in chyby: print('CHYBA',ch)
    if chyby: sys.exit(f'{len(chyby)} chyb v kartách nálezů')
    print(f'OK {n} karet nálezů v {zakonu} zákonech')
