import Zakon200
/-! Přepočítá případy z P2 modelem v Leanu. Tvar řádků popisuje `P2/kontrola.py`. -/
open Zakon200
def skupina : String → Option Skupina
  | "17a/1-2" => some .obecny | "17a/3" => some .udajeOSiti | "17b" => some .odborny | _ => none
def duvod : String → Option Duvod
  | "zkouška" => some .dvakratNeuspel | "disciplinární" => some .disciplinarni | "opakovaný" => some .opakovanyPrestupek | _ => none

def radek (l : String) : Option String :=
  match l.splitOn ";" with
  | ["P", s, f, o, p] => do return s!"{l};{if pokutaVMezi (← skupina s) (f == "1") (← o.toNat?) (← p.toNat?) then 1 else 0}"
  | ["L", s] => do let (a, c) := promlceni (← skupina s); return s!"{l};{a};{c}"
  | ["C", d] => do return s!"{l};{cekaciDoba (← duvod d)}"
  | _ => none

def main (a : List String) : IO UInt32 := do
  for l in (← IO.FS.lines a.head!) do
    match radek l with
    | some r => IO.println r
    | none => IO.eprintln s!"nečitelný řádek {l}"; return 1
  return 0
