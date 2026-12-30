import VerejneZakazky.RezimZakazky
import VerejneZakazky.ZmenaZavazku
/-! Přepočítá případy z P2 modelem v Leanu. Řádky vstupu:
`R;druh;zadavatel;sektorová;obrana;bezVýrobků;sociální;hodnota`, `V;souhrn;druh:hodnota,…`,
`M;původní;stavební;limit;změna,…` a `N;původní;přidáno:nerealizováno,…`. -/
open Zakazky

def druh? : String → Option Druh
  | "D" => some .dodavky | "S" => some .sluzby | "P" => some .stavebniPrace | _ => none

def pary (s : String) : Option (List (String × String)) :=
  if s.isEmpty then some [] else (s.splitOn ",").mapM fun x => match x.splitOn ":" with
    | [a, b] => some (a, b)
    | _ => none

def b01 (b : Bool) : String := if b then "1" else "0"

def radek (l : String) : Option String :=
  match l.splitOn ";" with
  | ["R", d, zad, s, o, b, soc, h] => do
    let z : Zakazka := ⟨← druh? d, if zad == "U" then .ustredni else .ostatni, s == "1", o == "1", b == "1", soc == "1", ← h.toNat?⟩
    let r := match rezim z with | .malehoRozsahu => "M" | .podlimitni => "P" | .nadlimitni => "N"
    return s!"{l};{limit z};{r};{b01 (lzeZjednodusenePodlimitni z)}"
  | ["V", s, c] => do
    let c ← (← pary c).mapM fun (d, h) => do return ((← druh? d), (← h.toNat?))
    return s!"{l};{b01 (decide (lzeVyclenit (← s.toNat?) c))}"
  | ["M", p, st, lim, z] => do
    let z ← (if z.isEmpty then some [] else (z.splitOn ",").mapM (·.toNat?))
    return s!"{l};{b01 (decide (Zmena.malaZmena ⟨← p.toNat?, st == "1", ← lim.toNat?⟩ z))}"
  | ["N", p, d] => do
    let d ← (← pary d).mapM fun (a, b) => do return (⟨← a.toNat?, ← b.toNat?⟩ : Zmena.Dodatek)
    return s!"{l};{b01 (decide (Zmena.dodrzen30 ⟨← p.toNat?, false, 0⟩ d))};{Zmena.narust d}"
  | _ => none

def main (a : List String) : IO UInt32 := do
  for l in (← IO.FS.lines a.head!) do
    match radek l with
    | some r => IO.println r
    | none => IO.eprintln s!"nečitelný řádek {l}"; return 1
  return 0
