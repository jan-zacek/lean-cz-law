import Zakon218
import Zakon250
/-! # Věty o rozpočtových pravidlech státu a jejich srovnání s pravidly pro obce a kraje -/
namespace Zakon218.Vety

/-- Penále nikdy nepřekročí odvod. -/
theorem penale_nejvys_odvod (o d : Nat) : penale o d ≤ 10000 * o := by
  unfold penale; omega

/-- Sazba i strop penále jsou u státní dotace stejné jako u dotace od obce nebo kraje. -/
theorem stejne_penale (o d : Nat) : penale o d = Zakon250.penale o d := rfl

/-- Co se uloží u dotace od obce, vyměří se i u dotace od státu. -/
theorem stat_neni_mirnejsi (o d : Nat) (h : Zakon250.penaleSeUlozi o d) : penaleSeVymeri o d := by
  unfold Zakon250.penaleSeUlozi at h; unfold penaleSeVymeri; rw [stejne_penale]; omega

/-- Obráceně to neplatí: penále 1 000 Kč z odvodu 100 000 Kč za 25 dnů se u státní dotace vyměří, u obecní neuloží. -/
theorem prah_se_lisi : penaleSeVymeri 100000 25 ∧ ¬ Zakon250.penaleSeUlozi 100000 25 := by decide

/-- Odvod ve výši 501 až 1 000 Kč by na penále dosáhnout mohl, samotný odvod se ale neuloží. -/
theorem penale_bez_odvodu : ¬ odvodSeUlozi 800 ∧ penaleSeVymeri 800 2500 := by decide

/-- Nález N1: po m měsících provizoria je překročení podle prvního výkladu 12/m krát větší než podle druhého. -/
theorem n1_pomer_vykladu (r m : Nat) : m * vykladCelyRozpocet r = 12 * vykladMesicniUkazatele r m := by
  unfold vykladCelyRozpocet vykladMesicniUkazatele prekroceni
  rw [Nat.mul_left_comm]

/-- Oba výklady dají totéž až po celém roce provizoria. -/
theorem n1_shoda_po_roce (r m : Nat) (h : 0 < r) : vykladCelyRozpocet r = vykladMesicniUkazatele r m ↔ m = 12 := by
  unfold vykladCelyRozpocet vykladMesicniUkazatele prekroceni
  constructor
  · intro k; exact (Nat.eq_of_mul_eq_mul_right h k).symm
  · intro k; subst k; rfl

/-- N1 na čísle: rozpočet 1 200 miliard Kč, dva měsíce provizoria, 120 proti 20 miliardám Kč. -/
theorem n1_priklad : vykladCelyRozpocet 1200000000000 = 120 * 120000000000 ∧
    vykladMesicniUkazatele 1200000000000 2 = 120 * 20000000000 := by decide

/-- Nevyčerpaný měsíc provizoria nepropadá: co se vešlo do m měsíců, vejde se i do delšího období. -/
theorem provizorium_se_scita (r m n c : Nat) (h : m ≤ n) (k : provizoriumVMezi r m c) : provizoriumVMezi r n c := by
  unfold provizoriumVMezi at *
  exact Nat.le_trans k (Nat.mul_le_mul_right r h)

end Zakon218.Vety
