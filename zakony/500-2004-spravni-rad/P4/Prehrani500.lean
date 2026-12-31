import Zakon500
/-! Přepočítá případy z P2 modelem v Leanu. Tvar řádků popisuje `P2/kontrola.py`. -/
open Zakon245 Zakon500
def dat (s : String) : Option Nat := do
  match (s.splitOn "-").mapM (·.toNat?) with
  | some [r, m, d] => return cislo ⟨r, m, d⟩
  | _ => none
def pis (n : Nat) : String := let d := datum n; s!"{d.rok}-{d.mesic}-{d.den}"

def radek (l : String) : Option String :=
  match l.splitOn ";" with
  | ["M", d, n] => do return s!"{l};{pis (mesice (← dat d) (← n.toNat?))};{pis (posun (mesice (← dat d) (← n.toNat?)))}"
  | ["R", d, p] => do return s!"{l};{pis (rozhodnout (← dat d) (← p.toNat?))}"
  | ["O", d] => do return s!"{l};{pis (odvolani (← dat d))};{pis (odvolaniVadnePouceni (← dat d) none)}"
  | ["V", d, c] => do return s!"{l};{pis (odvolaniVadnePouceni (← dat d) (some (← dat c)))}"
  | ["N", d, c] => do return s!"{l};{pis (odvolaniOpomenuteho (← dat d) (← dat c))}"
  | ["S", d] => do return s!"{l};{pis (predaniSpisu (← dat d) false)};{pis (predaniSpisu (← dat d) true)}"
  | ["P", d, c] => do return s!"{l};{pis (prezkum (← dat d) (← dat c))}"
  | _ => none

def main (a : List String) : IO UInt32 := do
  for l in (← IO.FS.lines a.head!) do
    match radek l with
    | some r => IO.println r
    | none => IO.eprintln s!"nečitelný řádek {l}"; return 1
  return 0
