import Zakon235
/-! Přepočítá případy z P2 modelem v Leanu. Tvar řádků popisuje `P2/kontrola.py`. -/
open Zakon235

def b (p : Prop) [Decidable p] : String := if p then "1" else "0"
def prestupny (r : Nat) : Bool := r % 4 == 0 && (r % 100 != 0 || r % 400 == 0)

def radek (l : String) : Option String :=
  match l.splitOn ";" with
  | ["R", o, h] => do return s!"{l};{platcemOd (← o.toNat?) (h == "1")}"
  | ["D", s, z] => do return s!"{l};{danZeZakladu (← s.toNat?) (← z.toNat?)}"
  | ["U", s, u] => do return s!"{l};{danZUplaty (← s.toNat?) (← u.toNat?)}"
  | ["N", c, m, s, v] => do return s!"{l};{b (drobnaPohledavka (← c.toNat?) (← m.toNat?) (← s.toNat?) (← v.toNat?))}"
  | ["B", m, q] => do return s!"{l};{zaplatitDoMesice (← m.toNat?) (q == "1")}"
  | ["P", u, c] => do return s!"{l};{procentoNahoru (← u.toNat?) (← c.toNat?)}"
  | ["O", o, s] => do return s!"{l};{b (odhadSeOpravi (← o.toNat?) (← s.toNat?))}"
  | ["K", s, z] => do return s!"{l};{match koeficient (← s.toInt?) (← z.toInt?) with | some k => toString k | none => "neurčeno"}"
  | ["J", n, d, p, q, r] => do
    let n := n == "1"; let d ← d.toNat?; let p ← p.toNat?; let q ← q.toNat?
    return s!"{l};{rocniUprava n d p q};{jednorazovaUprava n d p q (← r.toNat?)}"
  | ["H", k, p, v] => do return s!"{l};{pokuta (← k.toNat?) (p == "1") (v == "1")}"
  | ["Z", r, m, d] => do
    let r ← r.toNat?; let m ← m.toNat?; let d ← d.toNat?; let p := prestupny r; let q := prestupny (r + 1)
    return s!"{l};{(konecB p q m : Int) - konecA p q m d};{b (podminkaB p q m d)}"
  | _ => none

def main (a : List String) : IO UInt32 := do
  for l in (← IO.FS.lines a.head!) do
    match radek l with
    | some r => IO.println r
    | none => IO.eprintln s!"nečitelný řádek {l}"; return 1
  return 0
