import Zakon134
/-! Přepočítá případy z P2 modelem v Leanu. Tvar řádků popisuje `P2/kontrola.py`. -/
open Zakon134
def navrh (d x : String) : Option Navrh :=
  if d == "cena" then x.toNat?.map .zaklad else if d == "bez ceny" then some .bezZakladu else if d == "zákaz plnění" then some .zakazPlneni else none

def b (p : Prop) [Decidable p] : String := if p then "1" else "0"

def radek (l : String) : Option String :=
  match l.splitOn ";" with
  | ["K", d, x] => do let n ← navrh d x; return s!"{l};{kauce n};{propadne n}"
  | ["J", a, h, j] => do return s!"{l};{b (jistotaVMezi (a == "1") (← h.toNat?) (← j.toNat?))}"
  | ["L", d] => do let d ← d.toNat?; return s!"{l};{rozhodnutiDo d};{navrhDo none};{zbyvaPriNecinnosti d}"
  | ["R", d] => do return s!"{l};{navrhDo (some (← d.toNat?))}"
  | _ => none

def main (a : List String) : IO UInt32 := do
  for l in (← IO.FS.lines a.head!) do
    match radek l with
    | some r => IO.println r
    | none => IO.eprintln s!"nečitelný řádek {l}"; return 1
  return 0
