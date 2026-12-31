import Zakon90
/-! Přepočítá případy z P2 modelem v Leanu. Tvar řádků popisuje `P2/kontrola.py`. -/
open Zakon90
def cisla (s : String) : Option (List Nat) := (s.splitOn " ").mapM (·.toNat?)
def vypis (l : List Nat) : String := " ".intercalate (l.map toString)
def ano (s : String) : Bool := s == "1"

def b (p : Prop) [Decidable p] : String := if p then "1" else "0"

def radek (l : String) : Option String :=
  match l.splitOn ";" with
  | ["V", n, k] => do
    let n ← n.toNat?; let k ← cisla k
    let r := match rozdel n k with | some v => vypis v | none => "nelze"
    let u := match ustav k 12 n with | some (m, v) => s!"{m} míst: {vypis v}" | none => "nelze"
    return s!"{l};{rozdeleno n k};{r};{u}"
  | ["H", p, h] => do
    let p ← p.toNat?; let h ← h.toNat?
    return s!"{l};{b (schopna p)};{b (prijatoBezne p h)};{b (prijatoVsemi h)};{b (prijatoUstavni h)}"
  | ["Z", o, n] => do return s!"{l};{b (lzeZkratit (← o.toNat?) (ano n))}"
  | ["P", o, s, z] => do return s!"{l};{b (lzeProdlouzit (← o.toNat?) (ano s) (ano z))}"
  | _ => none

def main (a : List String) : IO UInt32 := do
  for l in (← IO.FS.lines a.head!) do
    match radek l with
    | some r => IO.println r
    | none => IO.eprintln s!"nečitelný řádek {l}"; return 1
  return 0
