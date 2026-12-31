import Zakon250
/-! # Věty o odvodu a penále podle zákona o rozpočtových pravidlech územních rozpočtů -/
namespace Zakon250.Vety

/-- Penále nikdy nepřekročí odvod. -/
theorem penale_nejvys_odvod (o d : Nat) : penale o d ≤ 10000 * o := by
  unfold penale; omega

/-- Penále dosáhne výše odvodu právě po 2 500 dnech prodlení, tedy za necelých sedm let, bez ohledu na částku. -/
theorem strop_po_2500_dnech (o d : Nat) (h : 0 < o) : penale o d = 10000 * o ↔ 2500 ≤ d := by
  unfold penale
  have e : 4 * o * d = o * (4 * d) := by rw [Nat.mul_comm 4 o, Nat.mul_assoc]
  rw [e, Nat.mul_comm 10000 o]
  constructor
  · intro k
    have : o * 10000 ≤ o * (4 * d) := by omega
    have := Nat.le_of_mul_le_mul_left this h
    omega
  · intro k
    have : o * 10000 ≤ o * (4 * d) := Nat.mul_le_mul_left o (by omega)
    omega

/-- Delší prodlení penále nikdy nesníží. -/
theorem penale_roste (o d e : Nat) (h : d ≤ e) : penale o d ≤ penale o e := by
  unfold penale
  have : 4 * o * d ≤ 4 * o * e := Nat.mul_le_mul_left _ h
  omega

/-- Kdo nemá odvod, nemá ani penále: u odvodu do 1 000 Kč se penále neuloží po libovolně dlouhé době. -/
theorem bez_odvodu_bez_penale (o d : Nat) (h : ¬ odvodSeUlozi o) : ¬ penaleSeUlozi o d := by
  have := penale_nejvys_odvod o d
  unfold odvodSeUlozi at h; unfold penaleSeUlozi; omega

/-- Skok, který plyne ze zákona: odvod 1 000 Kč se neuloží, odvod 1 001 Kč se uloží celý. -/
theorem skok_odvodu : ¬ odvodSeUlozi 1000 ∧ odvodSeUlozi 1001 := by decide

/-- Totéž u penále: při odvodu 100 000 Kč se po 25 dnech neuloží nic, po 26 dnech celých 1 040 Kč. -/
theorem skok_penale : ¬ penaleSeUlozi 100000 25 ∧ penaleSeUlozi 100000 26 ∧ penale 100000 26 = 1040 * 10000 := by decide

/-- Fond odměn: o tom, která z obou mezí platí, rozhoduje, zda je zlepšený výsledek větší než polovina objemu platů. -/
theorem fond_odmen_mez (v p : Nat) : fondOdmen v p = p ↔ p ≤ 2 * v := by
  unfold fondOdmen; omega

end Zakon250.Vety
