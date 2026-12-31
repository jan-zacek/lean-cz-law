import Zakon127
/-! # Věty o pokutách a o ukončení smlouvy -/
namespace Zakon127.Vety

/-- U písmene b) rozhoduje pevná částka do obratu 300 milionů Kč, u písmene c) do 500 milionů Kč. -/
theorem kdy_rozhoduje_obrat (o p : Nat) :
    (o ≤ 300000000 → (pokutaVMezi .b o p ↔ p ≤ 15000000)) ∧ (o ≤ 500000000 → (pokutaVMezi .c o p ↔ p ≤ 50000000)) := by
  simp only [pokutaVMezi, pevnaMez, procento]; omega

/-- Skupiny jsou seřazené: co se vejde do mírnější, vejde se i do přísnější. -/
theorem skupiny_jsou_serazene (o p : Nat) :
    (pokutaVMezi .a o p → pokutaVMezi .b o p) ∧ (pokutaVMezi .b o p → pokutaVMezi .c o p) := by
  simp only [pokutaVMezi, pevnaMez, procento]; omega

/-- U smlouvy na dobu určitou s měsíčním paušálem p je úhrada za předčasné ukončení nejvýš 1,2 paušálu. -/
theorem uhrada_nejvys_1_2_pausalu (z p u : Nat) (d : dobaUrcitaPlati z) (h : uhradaVMezi true (z * p) u) : 5 * u ≤ 6 * p := by
  simp only [uhradaVMezi, ite_true] at h
  have : z * p ≤ 24 * p := Nat.mul_le_mul_right p d
  omega

/-- Příklad: paušál 500 Kč, zbývá 22 měsíců. Úhrada je nejvýš 550 Kč, po třech měsících nulová. -/
theorem uhrada_priklad : uhradaVMezi true (22 * 500) 550 ∧ ¬ uhradaVMezi true (22 * 500) 551 ∧ ¬ uhradaVMezi false (21 * 500) 1 := by decide

/-- Úhrada za zařízení nepřekročí ani jeho poměrnou hodnotu, ani zbývající cenu služeb. -/
theorem zarizeni_obe_meze (h z : Nat) : uhradaZaZarizeni h z ≤ h ∧ uhradaZaZarizeni h z ≤ z :=
  ⟨Nat.min_le_left _ _, Nat.min_le_right _ _⟩

end Zakon127.Vety
