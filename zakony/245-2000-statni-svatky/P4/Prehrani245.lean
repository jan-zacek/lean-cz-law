import Zakon245
/-! Přepočítá případy z P2 modelem v Leanu. Tvar řádků popisuje `P2/kontrola.py`. -/
open Zakon245

def radek (l : String) : Option String :=
  match l.splitOn ";" with
  | ["D", r, m, d] => do
    let n := cislo ⟨← r.toNat?, ← m.toNat?, ← d.toNat?⟩
    let z := datum n
    return s!"{l};{z.rok}-{z.mesic}-{z.den};{denVTydnu n};{if svatek n then 1 else 0};{if pracovni n then 1 else 0};{odDne pracovni n 7 - n}"
  | ["V", r] => do let z := datum (velikonoce (← r.toNat?)); return s!"{l};{z.mesic}-{z.den}"
  | ["Y", m, d] => do return s!"{l};{if vyznamneDny.contains (← m.toNat?, ← d.toNat?) then 1 else 0}"
  | _ => none

def main (a : List String) : IO UInt32 := do
  for l in (← IO.FS.lines a.head!) do
    match radek l with
    | some r => IO.println r
    | none => IO.eprintln s!"nečitelný řádek {l}"; return 1
  return 0
