import Zakon250
/-! Přepočítá případy z P2 modelem v Leanu. Tvar řádků popisuje `P2/kontrola.py`. -/
open Zakon250

def b (p : Prop) [Decidable p] : String := if p then "1" else "0"

def radek (l : String) : Option String :=
  match l.splitOn ";" with
  | ["O", o] => do return s!"{l};{b (odvodSeUlozi (← o.toNat?))}"
  | ["P", o, d] => do
    let o ← o.toNat?; let d ← d.toNat?
    return s!"{l};{penale o d};{b (penaleSeUlozi o d)}"
  | ["R", r] => do return s!"{l};{posledniRokUlozeni (← r.toNat?)}"
  | ["M", r, m] => do return s!"{l};{b (mesicniVydajeVMezi (← r.toNat?) (← m.toNat?))}"
  | ["S", c] => do return s!"{l};{b (smlouvaSeZverejni (← c.toNat?))}"
  | ["F", v, p] => do return s!"{l};{fondOdmen (← v.toNat?) (← p.toNat?)}"
  | _ => none

def main (a : List String) : IO UInt32 := do
  for l in (← IO.FS.lines a.head!) do
    match radek l with
    | some r => IO.println r
    | none => IO.eprintln s!"nečitelný řádek {l}"; return 1
  return 0
