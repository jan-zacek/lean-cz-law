import Zakon218
/-! Přepočítá případy z P2 modelem v Leanu. Tvar řádků popisuje `P2/kontrola.py`. -/
open Zakon218

def b (p : Prop) [Decidable p] : String := if p then "1" else "0"

def radek (l : String) : Option String :=
  match l.splitOn ";" with
  | ["O", v, o] => do
    let x := odvodNejvys (← v.toNat?) (← o.toNat?)
    return s!"{l};{x};{b (odvodSeUlozi x)}"
  | ["P", o, d] => do
    let o ← o.toNat?; let d ← d.toNat?
    return s!"{l};{penale o d};{b (penaleSeVymeri o d)}"
  | ["Z", r, m, c] => do return s!"{l};{b (provizoriumVMezi (← r.toNat?) (← m.toNat?) (← c.toNat?))}"
  | ["R", v, r] => do return s!"{l};{b (rezervaStaci (← v.toNat?) (← r.toNat?))}"
  | ["V", r, m] => do
    let r ← r.toNat?; let m ← m.toNat?
    return s!"{l};{vykladCelyRozpocet r};{vykladMesicniUkazatele r m}"
  | _ => none

def main (a : List String) : IO UInt32 := do
  for l in (← IO.FS.lines a.head!) do
    match radek l with
    | some r => IO.println r
    | none => IO.eprintln s!"nečitelný řádek {l}"; return 1
  return 0
