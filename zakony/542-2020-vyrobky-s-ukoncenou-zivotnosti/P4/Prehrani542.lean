import Zakon542
/-! Přepočítá případy z P2 modelem v Leanu. Tvar řádků popisuje `P2/kontrola.py`. -/
open Zakon542

def b (x : Prop) [Decidable x] : String := if x then "1" else "0"
def cisla (s : String) : List Nat := (s.splitOn ",").filterMap String.toNat?
def seznam (l : List Nat) : String := ",".intercalate (l.map toString)
def druh : String → Option Druh | "e" => some .elektro | "b" => some .baterie | "p" => some .pneumatiky | _ => none
def clanek : String → Option Clanek | "o" => some .olovo | "n" => some .niklkadmium | "l" => some .lithium | "j" => some .jine | _ => none
def prodeje (a c d e : String) : Option Prodeje := do return ⟨← a.toNat?, ← c.toNat?, ← d.toNat?, ← e.toNat?⟩

def radek (l : String) : Option String :=
  match l.splitOn ";" with
  | ["U", d, r, u0, u1, u2, u3, m] => do
    let d ← druh d; let r ← r.toNat?; let p ← prodeje u0 u1 u2 u3; return s!"{l};{nejmene d r p};{b (splneno d r p (← m.toNat?))}"
  | ["E", r, u0, u1, u2, u3] => do let c := cilEu (← r.toNat?); return s!"{l};{c};{nejmeneEu c (← prodeje u0 u1 u2 u3)}"
  | ["L", r, a0, a1, a2, a3, o0, o1, o2, o3] => do return s!"{l};{nejmeneSPanely (← r.toNat?) (← prodeje a0 a1 a2 a3) (← prodeje o0 o1 o2 o3)}"
  | ["V", s] => do let (x, y) := vyuzitiElektro (← s.toNat?); return s!"{l};{match x with | some x => toString x | none => "-"};{y}"
  | ["T", r] => do let (x, y) := vyuzitiPneu (← r.toNat?); return s!"{l};{x};{y}"
  | ["A", h, x, y] => do return s!"{l};{b (vozidla (← h.toNat?) (← x.toNat?) (← y.toNat?))}"
  | ["B", r, k] => do let k ← clanek k; return s!"{l};{ucinnostZakon k};{ucinnostEu (← r.toNat?) k}"
  | ["S", d] => do let d ← d.toNat?; return s!"{l};{b (platiProvozovatel d)};{b (kauciDavaVyrobce d)};{b (platiVyrobceEu d)}"
  | ["K", k, n] => do return s!"{l};{b (kauceStaci (← k.toNat?) (← n.toNat?))}"
  | ["C", k, c, z] => do return s!"{l};{b (lzeCerpat (← k.toNat?) (← c.toNat?) (← z.toNat?))}"
  | ["F", a, k, e] => do return s!"{l};{b (kapital (a == "1") (← k.toNat?) (← e.toNat?))}"
  | ["D", x] => do return s!"{l};{tunSpolecnika (← x.toNat?)}"
  | ["O", p] => some s!"{l};{b (podily (cisla p))}"
  | ["R", s] => some s!"{l};{b (rezervaPripustna ((cisla s).map (· == 1)) = true)}"
  | ["N", k, n] => do return s!"{l};{b (rezervaDosazena (← k.toNat?) (← n.toNat?))}"
  | ["M", o] => do let o ← o.toNat?; return s!"{l};{b (mistoElektro o)};{b (mistoBaterie o)}"
  | ["P", k, g] => do return s!"{l};{b (mistoProdejna (← k.toNat?) (← g.toNat?))}"
  | ["Q", e, o, z] => do return s!"{l};{emisni (← e.toNat?) (o == "1") (z == "1")}"
  | ["X", p, o, c] => do
    let x : Prestupek := (← p.toNat?, ← o.toNat?, ← c.toList.head?)
    return s!"{l};{b (x ∈ prestupky)};{seznam (pokuty x)};{seznam (prislusne x)}"
  | ["Y", _] => some s!"{l};{prestupky.length}"
  | _ => none

def main (a : List String) : IO UInt32 := do
  for l in (← IO.FS.lines a.head!) do
    match radek l with
    | some r => IO.println r
    | none => IO.eprintln s!"nečitelný řádek {l}"; return 1
  return 0
