import Zakon127
/-! Přepočítá případy z P2 modelem v Leanu. Tvar řádků popisuje `P2/kontrola.py`. -/
open Zakon127
def skupina : String → Option Skupina
  | "a" => some .a | "b" => some .b | "c" => some .c | _ => none

def b (p : Prop) [Decidable p] : String := if p then "1" else "0"

def radek (l : String) : Option String :=
  match l.splitOn ";" with
  | ["P", s, o, p] => do return s!"{l};{b (pokutaVMezi (← skupina s) (← o.toNat?) (← p.toNat?))}"
  | ["T", m] => do return s!"{l};{b (dobaUrcitaPlati (← m.toNat?))}"
  | ["U", d, z, u] => do return s!"{l};{b (uhradaVMezi (d == "1") (← z.toNat?) (← u.toNat?))}"
  | ["Z", h, z] => do return s!"{l};{uhradaZaZarizeni (← h.toNat?) (← z.toNat?)}"
  | ["N", x] => do return s!"{l};{b (nahradaVMezi (← x.toNat?))}"
  | _ => none

def main (a : List String) : IO UInt32 := do
  for l in (← IO.FS.lines a.head!) do
    match radek l with
    | some r => IO.println r
    | none => IO.eprintln s!"nečitelný řádek {l}"; return 1
  return 0
