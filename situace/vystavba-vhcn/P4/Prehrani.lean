import VystavbaVhcn.Lhuty
open Vhcn.Lhuty
def label (a : Bool) := if a then "pracovni" else "nominal"
def emit (s : String) : IO Unit := IO.println s
def main : IO Unit := do
 for d in [:720] do
  let next := roll true d
  unless work next do throw (IO.userError "calendar horizon")
  emit s!"D;{d};{if work d then 1 else 0};{next};{wd d 5}"
 for d in [:365] do
  for a in [false,true] do
   let m := roll a (d+60)
   let i := wd m 5
   let b := roll a (months m 2)
   let n := critical i b 15
   unless (!a || work b) do throw (IO.userError "bound")
   emit s!"K;{d};{label a};{m};{i};{b};{n};{roll a (i+n+15)}"
  for lag in [0,3,5,6,10] do
   let r := wd d lag
   let g := wd r 15
   let v := wd d 20
   let ord := if lag < 5 then "PRED" else if lag == 5 then "SHODA" else "PO"
   for k in [19,20,21] do
    let x := wd d k
    for wait in [0,3] do
     let y := x + wait
     let ans := if x > v then "OD_POCATKU" else toString (wd y 20)
     emit s!"W;{d};{lag};{r};{g};{v};{ord};{x};{y};{ans}"
 -- Early exits are a fixed fixture of the P3 graph.
 for j in [:7] do
  let r := if j < 5 then "A" else if j == 5 then "S" else "D"
  let (out,k) := if j == 6 then ("BEZ_POVOLENI",2) else if j == 2 || j == 5 then ("ZAMITNUTO",3) else ("OVERIT",6)
  emit s!"R;{r};spolecne;{out};E{j};;;;;;;;;{k}"
 for j in [:12] do
  let special := j < 6
  let r := if special then "A" else "S"
  let plain := j % 3 == 0
  let k := if plain then 4 else 6
  let delivery := wd 3 20 + (if j%3 == 2 then 3 else 0)
  let start := if plain then 3 else if special then wd delivery 20 else delivery + 10
  for a in [false,true] do
   for ext in [0,30,60] do
    let m := roll a (start + (if special then 60 else 30) + ext)
    for result in ["ROZHODNUTO_DRIVE","ROZHODNUTO"] do
     emit s!"R;{r};{label a};{result};{j};{ext};{m};;;;;;;{k+2}"
    for i in [m+1, if special then wd m 5 else roll a (m+15)] do
     for n in [:81] do
      let z := i+n
      let l := roll a (z+15)
      let b := roll a (if special then months m 2 else months z 3)
      unless m < i && (!a || work b) && (special || l ≤ b) do throw (IO.userError "invariant")
      for p in [some (z+1),some l,some (l+1),none] do
       let value := classify special l b p
       let u := (p.map toString).getD ""
       emit s!"R;{r};{label a};{value};{j};{ext};{m};{i};{n};{z};{u};{l};{b};{k+5}"
