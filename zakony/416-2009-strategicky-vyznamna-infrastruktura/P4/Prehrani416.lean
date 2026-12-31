import Zakon416
/-! Přepočítá případy z P2 modelem v Leanu. Tvar řádků popisuje `P2/kontrola.py`. -/
open Zakon416
def vec : String → Option Vec
  | "pozemek" => some .pozemek | "stavební" => some .stavebniPozemekNeboStavba | _ => none

def radek (l : String) : Option String :=
  match l.splitOn ";" with
  | ["C", v, p] => do let v ← vec v; return s!"{l};{kupniCena v (← p.toNat?)};{platnostPosudku v}"
  | ["B"] => some s!"{l};{vecneBremeno}"
  | ["Z", d, j] => do return s!"{l};{zadostNejdrive (← d.toNat?) (← j.toNat?)}"
  | _ => none

def main (a : List String) : IO UInt32 := do
  for l in (← IO.FS.lines a.head!) do
    match radek l with
    | some r => IO.println r
    | none => IO.eprintln s!"nečitelný řádek {l}"; return 1
  return 0
