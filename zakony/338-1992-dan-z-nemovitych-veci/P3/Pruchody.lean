import CzechPropertyTax
open CzechPropertyTax

/-! P3 • průchody jádrem. Pozemek i stavba s cílovou daní (před společným podáním), podíl, volba podání,
zemědělec, platba najednou. A celá časová osa § 19c, § 16a a § 16b. -/
def cil : List Nat := [0,1,49,50,89,90,91,4999,5000,5001]
def st (s : Bool) : Share := if s then ⟨1,2,by decide,by decide⟩ else whole
/-- list, jehož daň za poplatníka je přesně t: hrubá daň g zaokrouhlená, zbytek jako osvobození -/
def poz (t : Nat) (s : Bool) : LandSheet :=
  let c := if s then 2*t else t
  let base := (c+100)*100/35 + 1
  let g := ceilDiv (base*35) 100
  { municipality := .upTo1k, group := .builtUpAndCourtyard, areasH := [base*100], share := st s, exemptHaler := (g-c)*100 }
def sta (t : Nat) (s : Bool) : BuildingSheet :=
  let c := if s then 2*t else t
  let base := (c+100)*100/350 + 1
  let g := ceilDiv (base*350) 100
  { municipality := .upTo1k, first := .building .house (withBay (base*100) 0 {oldCompletion := true}) [] false 0,
    share := st s, exemptHaler := (g-c)*100 }
def modes : List (Nat × Filing) := [(0,.common),(1,.separate),(2,.separateAllExempt)]
def vety : List (Option (Nat × Bool)) := none :: (cil.flatMap fun t => [some (t,false), some (t,true)])
def ck : Option (Nat × Bool) → String | none => "-,0" | some (t,s) => s!"{t},{if s then 1 else 0}"
def due : Due → String | .may31 => "0531" | .august31 => "0831" | .november30 => "1130"
def main (args : List String) : IO Unit := do
  let mut a := #[]
  for l in vety do for b in vety do for (i,lm) in modes do for (j,bm) in modes do for f in [false,true] do for p in [false,true] do
    let r := assess { land := l.toList.map fun (t,s) => ("p",poz t s), buildings := b.toList.map fun (t,s) => ("s",sta t s),
                      landMode := lm, buildingMode := bm, farmer := f, payAll := p }
    let v := match r with
      | .error e => "E " ++ ((reprStr e).splitOn ".").getLast!
      | .ok x => s!"{x.landTax} {x.buildingTax} {x.assessed} {x.prescribed} " ++ String.intercalate "+" (x.payments.map fun (q : Due × Nat) => s!"{due q.1}:{q.2}")
    a := a.push s!"{ck l};{ck b};{i};{j};{f};{p};{v}"
  IO.FS.writeFile args[0]! (String.intercalate "\n" a.toList)
  let mut h := #[]
  for y in [2026,2027,2028,2029,2030] do for o in [false,true] do for u in [false,true] do
    for d in [none,some 20270101,some 20270215,some 20280101,some 20280102,some 20291231] do
      h := h.push s!"H;{y};{o};{u};{d.getD 0};{oldRules y ⟨o,u,d⟩}"
  for v in [20260630,20260930,20261001,20261002,20261217,20261218,20270101] do for e in [20261231,20270101,20270102] do for b in [false,true] do
    h := h.push s!"V;{v};{e};{b};{ozvApplies 2027 v e b};{oopApplies 2027 v e b}"
  for c in [9000,10000,10999,11000,11999,12000,13199,14400,17000,20000] do for p in [10,11,12,14] do
    h := h.push s!"I;{p};{c};{nextInflationCoeff p c}"
  for n in [0,1000,1001,6000,6001,10000,10001,25000,25001,50000,50001] do for (k,z) in [(0,Status.ordinary),(1,.statutory),(2,.namedSpa),(3,.prague)] do
    h := h.push s!"K;{n};{k};{sizeCoeffTenth (category n z) false}"
  IO.FS.writeFile args[1]! (String.intercalate "\n" h.toList)
