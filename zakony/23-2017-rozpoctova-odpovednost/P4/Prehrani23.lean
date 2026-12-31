import Zakon23
/-! Přepočítá případy z P2 modelem v Leanu. Tvar řádků popisuje `P2/kontrola.py`. -/
open Zakon23

def b (p : Prop) [Decidable p] : String := if p then "1" else "0"

def radek (l : String) : Option String :=
  match l.splitOn ";" with
  | ["B", d, o, h, k] => do
    let d ← d.toNat?; let o ← o.toNat?; let h ← h.toNat?
    return s!"{l};{b (brzda d o h)};{b (opatreniPlati d o h (k == "1"))};{b (nadSedesat d h)}"
  | ["D", r, m] => do let (r, m) := zacatek (← r.toNat?) (← m.toNat?); return s!"{l};{r};{m}"
  | _ => none

def main (a : List String) : IO UInt32 := do
  for l in (← IO.FS.lines a.head!) do
    match radek l with
    | some r => IO.println r
    | none => IO.eprintln s!"nečitelný řádek {l}"; return 1
  return 0
