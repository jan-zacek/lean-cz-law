import HlavniMestoPraha
/-! Přepočítá případy z P2 modelem v Leanu. Vstupní řádky a tvar výstupu popisuje `P2/kontrola.py`. -/
open Praha.Organy Praha.Rozhodovani

def b (p : Prop) [Decidable p] : String := if p then "1" else "0"

def jednani : String → Option Jednani
  | "ucast" => some .ucast | "uver" => some .uver | "dluh" => some .dluh | "dotace" => some .dotace
  | "postoupeni" => some .postoupeni | "vklad" => some .vklad | "dar" => some .dar
  | "prominuti" => some .prominuti | "zastava" => some .zastava | _ => none

def kdo : Kdo → String
  | .zastupitelstvo => "Z" | .rada => "R" | .zbytkova => "O"

def radek (l : String) : Option String :=
  match l.splitOn ";" with
  | ["Z", ob] => do
    let ob ← ob.toNat?
    return s!"{l};{(rozpetiZMC ob).1};{(rozpetiZMC ob).2}"
  | ["R", n, r] => do return s!"{l};{b (radaMCPlatna (← n.toNat?) (← r.toNat?))}"
  | ["U", n, p] => do return s!"{l};{b (prijato (← n.toNat?) (← p.toNat?))}"
  | ["T", n, k] => do return s!"{l};{b (tretina (← n.toNat?) (← k.toNat?))}"
  | ["F", s, a] => do
    let s ← s.toNat?; let a ← a.toNat?
    return s!"{l};{b (radaMCVykonava s a)};{b (prijato s a)}"
  | ["H", a] => do
    let a ← a.toNat?
    return s!"{l};{b (radaHMPVykonava a)};{b (prijato pocetRadyHMP a)}"
  | ["K", j, h] => do return s!"{l};{kdo (hmp (← jednani j) (← h.toNat?))}"
  | ["M", j, h] => do return s!"{l};{kdo (mc (← jednani j) (← h.toNat?))}"
  | _ => none

def main (a : List String) : IO UInt32 := do
  for l in (← IO.FS.lines a.head!) do
    match radek l with
    | some r => IO.println r
    | none => IO.eprintln s!"nečitelný řádek {l}"; return 1
  return 0
