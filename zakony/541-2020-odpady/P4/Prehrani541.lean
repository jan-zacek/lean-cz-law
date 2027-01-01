import Zakon541
/-! Přepočítá případy z P2 modelem v Leanu. Tvar řádků popisuje `P2/kontrola.py`. -/
open Zakon541

def b (x : Prop) [Decidable x] : String := if x then "1" else "0"
def druh : String → Option Druh
  | "a" => some .vyuzitelny | "b" => some .nebezpecny | "c" => some .technologicky | "d" => some .sanacni | "e" => some .zbytkovy | "k" => some .komunalni | _ => none
def pismeno : Druh → String
  | .vyuzitelny => "a" | .nebezpecny => "b" | .technologicky => "c" | .sanacni => "d" | .zbytkovy => "e" | .komunalni => "k"
def cisla (s : String) : List Nat := (s.splitOn ",").filterMap String.toNat?
def zaklady (l : List Nat) : List (Druh × Nat) := [Druh.vyuzitelny, .nebezpecny, .technologicky, .sanacni, .zbytkovy, .komunalni].zip l
def seznam (l : List Nat) : String := ",".intercalate (l.map toString)

def radek (l : String) : Option String :=
  match l.splitOn ";" with
  | ["S", d, r] => do let d ← druh d; let r ← r.toNat?; return s!"{l};{sazba d r};{podilObce d r}"
  | ["P", r, z] => do let r ← r.toNat?; let z := zaklady (cisla z); return s!"{l};{poplatek r z};{vynosObce r z};{vynosFondu r z}"
  | ["T", m, c] => do return s!"{l};{osvobozenoCtvrtin (← m.toNat?) (← c.toNat?)}"
  | ["K", r, o, d, n] => do
    let r ← r.toNat?; let lim := limitObce r (← o.toNat?); let d ← d.toNat?; let n ← n.toNat?
    return s!"{l};{lim};{zarazeno lim d n};{poplatekZaObec r lim d n}"
  | ["O", o, x, y] => do let o ← o.toNat?; let x ← x.toNat?; let y ← y.toNat?; return s!"{l};{obyvatelPoOddeleni o x y};{obyvatelPoOddeleni o y x}"
  | ["D", n, a, v, t, s] => some s!"{l};{String.join ((doslova ⟨n == "1", a == "1", v == "1", t == "1", s == "1"⟩).map pismeno)}"
  | ["R", n, k, a] => some s!"{l};{rezerva (n == "1") (k == "1") (a == "1")}"
  | ["C", r, t, c] => do let r ← r.toNat?; return s!"{l};{cilTrideni r};{b (cilSplnen r (← t.toNat?) (← c.toNat?))}"
  | ["H", n, o, x] => do return s!"{l};{b (hlaseni (← n.toNat?) (← o.toNat?) (x == "1"))}"
  | ["V", k] => do return s!"{l};{rezimZdravotni (← k.toNat?)}"
  | ["Z", m, a, s, n, km, k] => do
    let s := skladovani (← s.toNat?) (n == "1"); return s!"{l};{s};{zaruka (← m.toNat?) (← a.toNat?) s (← km.toNat?) (← k.toNat?)}"
  | ["I", o, d, sv] => do
    let o ← o.toNat?; let d ← d.toNat?; let sv := cisla sv
    return s!"{l};{konecStanoviska (fun x => vikend x || sv.contains x) d};{konecDomnenky o}"
  | ["X", p, o, c, bod] => do
    let x : Prestupek := (← p.toNat?, ← o.toNat?, ← c.toList.head?, ← bod.toNat?)
    return s!"{l};{b (x ∈ prestupky)};{seznam (pokuty x)};{seznam (prislusne x)}"
  | ["N", _] => some s!"{l};{prestupky.length}"
  | ["F", u, o] => do return s!"{l};{match deleniPokuty (← u.toNat?) (o == "1") with | some (x, y, z) => s!"{x},{y},{z}" | none => "neurčeno"}"
  | _ => none

def main (a : List String) : IO UInt32 := do
  for l in (← IO.FS.lines a.head!) do
    match radek l with
    | some r => IO.println r
    | none => IO.eprintln s!"nečitelný řádek {l}"; return 1
  return 0
