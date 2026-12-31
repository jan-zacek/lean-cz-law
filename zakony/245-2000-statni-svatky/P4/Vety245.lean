import Zakon245
/-! # Věty o svátcích a pracovních dnech -/
namespace Zakon245.Vety

/-- Svátků s pevným datem je jedenáct: 1. leden stojí v zákoně dvakrát, jako státní i ostatní svátek. -/
theorem jedenact_pevnych_svatku : (statniSvatky ++ ostatniPevne).eraseDups.length = 11 := by decide

/-- Jediný významný den, který je zároveň svátkem, a není tedy pracovní, je 1. květen. -/
theorem vyznamny_a_svatek : vyznamneDny.filter (fun x => (statniSvatky ++ ostatniPevne).contains x) = [(5, 1)] := by decide

/-- Velikonoční neděle připadne vždy na neděli. -/
theorem velikonoce_jsou_v_nedeli (r : Nat) : denVTydnu (velikonoce r) = 6 := by
  unfold velikonoce denVTydnu; simp only []; omega

/-- Velký pátek je proto vždy pátek a Velikonoční pondělí vždy pondělí. -/
theorem patek_a_pondeli (r n : Nat) :
    (n + 2 = velikonoce r → denVTydnu n = 4) ∧ (n = velikonoce r + 1 → denVTydnu n = 0) := by
  have h := velikonoce_jsou_v_nedeli r
  unfold denVTydnu at *
  constructor <;> intro e <;> omega

/-- Příklad: v roce 2027 je Velký pátek 26. března a Velikonoční pondělí 29. března. -/
theorem velikonoce_2027 : datum (velikonoce 2027 - 2) = ⟨2027, 3, 26⟩ ∧ datum (velikonoce 2027 + 1) = ⟨2027, 3, 29⟩ := by decide

/-- Hledání pracovního dne nikdy nejde zpět. -/
theorem nejde_zpet (p : Nat → Bool) (n k : Nat) : n ≤ odDne p n k := by
  induction k generalizing n with
  | zero => exact Nat.le_refl _
  | succ k ih => have := ih (n + 1); simp only [odDne]; split <;> omega

/-- Najde se nejbližší pracovní den: žádný dřívější ho nepředběhne. -/
theorem nejblizsi (p : Nat → Bool) (n b k : Nat) (h : p b = true) (l : n ≤ b) : odDne p n k ≤ b := by
  induction k generalizing n with
  | zero => exact l
  | succ k ih =>
    simp only [odDne]; split
    · exact l
    · rename_i q
      have : n ≠ b := fun e => q (e ▸ h)
      exact ih (n + 1) (by omega)

/-- Je-li pracovní den nejvýš `k` dnů daleko, výsledek pracovním dnem opravdu je. -/
theorem najde (p : Nat → Bool) (n b k : Nat) (h : p b = true) (l : n ≤ b) (u : b ≤ n + k) : p (odDne p n k) = true := by
  induction k generalizing n with
  | zero => have : n = b := by omega
            subst this; exact h
  | succ k ih =>
    simp only [odDne]; split
    · assumption
    · rename_i q
      have : n ≠ b := fun e => q (e ▸ h)
      exact ih (n + 1) (by omega) (by omega)

end Zakon245.Vety
