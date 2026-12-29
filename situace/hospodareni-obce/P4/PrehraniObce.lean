import HospodareniObce.DluhObce
import HospodareniObce.RozdeleniDani
/-! Přepočítá případy z P2 modelem v Leanu. Vstup: soubor s řádky `D;dluh0;příjmy0;dluh1;příjmy1;výjimka` a `N;obyvatel`. -/
open Obec

def spoj (l : List Nat) : String := ";".intercalate (l.map toString)

def radek (l : String) : Option String :=
  match (l.splitOn ";") with
  | ["D", a, b, c, d, v] => do
    let a ← a.toInt?; let b ← b.toInt?; let c ← c.toInt?; let d ← d.toInt?
    return s!"{l};{Dluh.pozastaveno400 ⟨a, b⟩ ⟨c, d⟩ (v == "1")}"
  | ["N", n] => do return s!"{l};{Dane.nasobek (← n.toNat?)}"
  | ["V"] => some s!"V;{spoj Dane.vahyObci}"
  | ["K"] => some s!"K;{spoj Dane.vahyKraju}"
  | ["P"] => some s!"P;{spoj Dane.procentaKraju}"
  | _ => none

def main (a : List String) : IO UInt32 := do
  for l in (← IO.FS.lines a.head!) do
    match radek l with
    | some r => IO.println r
    | none => IO.eprintln s!"nečitelný řádek {l}"; return 1
  return 0
