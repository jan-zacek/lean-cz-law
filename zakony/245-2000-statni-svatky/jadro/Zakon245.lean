/-!
# Svátky a pracovní dny

Zákon č. 245/2000 Sb. ve znění od 13. 5. 2026: § 1 (státní svátky), § 2 (ostatní svátky), § 3 (dny pracovního klidu),
§ 4 (významné dny). Datum Velikonoc zákon nepočítá, model používá Gaussův výpočet pro gregoriánský kalendář.

Den je pořadové číslo od 1. 3. 0000, takže se s ním dá počítat jako s celým číslem.
-/
namespace Zakon245

structure Datum where
  rok : Nat
  mesic : Nat
  den : Nat
  deriving DecidableEq, Repr

/-- Pořadové číslo dne. Rok začíná březnem, proto je přestupný den poslední. -/
def cislo (d : Datum) : Nat :=
  let r := if d.mesic ≤ 2 then d.rok - 1 else d.rok
  let m := if d.mesic ≤ 2 then d.mesic + 9 else d.mesic - 3
  365 * r + r / 4 - r / 100 + r / 400 + (153 * m + 2) / 5 + d.den - 1

/-- Datum podle pořadového čísla. -/
def datum (n : Nat) : Datum :=
  let e := n / 146097
  let z := n % 146097
  let a := (z - z / 1460 + z / 36524 - z / 146096) / 365
  let y := z - (365 * a + a / 4 - a / 100)
  let m := (5 * y + 2) / 153
  let d := y - (153 * m + 2) / 5 + 1
  let mes := if m < 10 then m + 3 else m - 9
  ⟨400 * e + a + (if mes ≤ 2 then 1 else 0), mes, d⟩

/-- Den v týdnu: 0 je pondělí, 6 je neděle. -/
def denVTydnu (n : Nat) : Nat := (n + 2) % 7

/-- Velikonoční neděle podle Gausse. -/
def velikonoce (rok : Nat) : Nat :=
  let a := rok % 19
  let k := rok / 100
  let m := (15 + k - (13 + 8 * k) / 25 - k / 4) % 30
  let d := (19 * a + m) % 30
  let d' := if d = 29 ∨ (d = 28 ∧ 10 < a) then d - 1 else d
  let n := cislo ⟨rok, 3, 21⟩ + d'
  n + (7 - (denVTydnu n + 1) % 7)

/-- § 1: státní svátky jako dvojice měsíc a den. -/
def statniSvatky : List (Nat × Nat) := [(1, 1), (5, 8), (7, 5), (7, 6), (9, 28), (10, 28), (11, 17)]

/-- § 2: ostatní svátky s pevným datem. Velký pátek a Velikonoční pondělí jsou zvlášť. -/
def ostatniPevne : List (Nat × Nat) := [(1, 1), (5, 1), (12, 24), (12, 25), (12, 26)]

/-- § 4 odst. 1: významné dny. -/
def vyznamneDny : List (Nat × Nat) :=
  [(1, 16), (1, 27), (3, 8), (3, 9), (3, 12), (3, 28), (3, 30), (4, 7), (5, 1), (5, 5), (5, 15), (5, 27),
   (6, 10), (6, 18), (6, 25), (6, 27), (8, 21), (10, 8), (10, 12), (11, 11)]

/-- § 1 a § 2: zda je den svátek. -/
def svatek (n : Nat) : Bool :=
  let d := datum n
  statniSvatky.contains (d.mesic, d.den) || ostatniPevne.contains (d.mesic, d.den) ||
    n + 2 == velikonoce d.rok || n == velikonoce d.rok + 1

/-- Pracovní den: není sobota, neděle ani svátek. -/
def pracovni (n : Nat) : Bool := decide (denVTydnu n < 5) && !svatek n

/-- Nejbližší pracovní den od daného dne, včetně něho. Hledá nejvýš `k` dnů dopředu. -/
def odDne (prac : Nat → Bool) (n : Nat) : Nat → Nat
  | 0 => n
  | k + 1 => if prac n then n else odDne prac (n + 1) k

end Zakon245
