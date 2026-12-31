import Zakon283
/-! Přepočítá případy z P2 modelem v Leanu. Tvar řádků popisuje `P2/kontrola.py`. -/
open Zakon283
def ucel : String → Option Ucel | "D" => some .doplnkova | "B" => some .bydleni | _ => none
def prod : String → Option Prodlouzeni | "0" => some .zadne | "a" => some .slozityPripad | "b" => some .velkyPocet | _ => none
def jm : Druh → String | .drobna => "drobná" | .jednoducha => "jednoduchá" | .neurceno => "neurčeno"

def radek (l : String) : Option String :=
  match l.splitOn ";" with
  | ["S", u, p, v, n, s, o, w, z] => do return s!"{l};{jm (druh (← ucel u) ⟨← p.toNat?, ← v.toNat?, ← n.toNat?, ← s.toNat?, ← o.toNat?, ← w.toNat?, ← z.toNat?⟩)}"
  | ["L", j, p] => do return s!"{l};{lhuta (j == "1") (← prod p)}"
  | ["P", i, u] => return s!"{l};{platnost (i == "1") u.toNat?}"
  | ["K", v] => return s!"{l};{match naDokonceni (v == "1") with | some r => toString r | none => "bez omezení"}"
  | ["R", v] => return s!"{l};{prodlouzeniPlatnosti (v == "1")}"
  | _ => none

def main (a : List String) : IO UInt32 := do
  for l in (← IO.FS.lines a.head!) do
    match radek l with
    | some r => IO.println r
    | none => IO.eprintln s!"nečitelný řádek {l}"; return 1
  return 0
