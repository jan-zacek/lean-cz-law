import Zakon90
/-! # Věty o obsazení výborů a o většinách v jednacím řádu -/
namespace Zakon90.Vety

theorem rozklad (n c : Nat) : 200 * podil n c + zbytek n c = c * (n + 1) := Nat.div_add_mod _ 200

/-- Součet přidělených míst a zbytků odpovídá počtu poslanců v klubech. -/
theorem soucet (n : Nat) (k : List Nat) :
    200 * rozdeleno n k + (k.map (zbytek n)).sum = k.sum * (n + 1) := by
  induction k with
  | nil => simp [rozdeleno]
  | cons c k ih =>
    have := rozklad n c
    simp only [rozdeleno, List.map_cons, List.sum_cons] at *
    rw [Nat.add_mul]; omega

/-- Při prvním dělení se nerozdělí víc než jedno místo navíc. -/
theorem nejvys_jedno_navic (n : Nat) (k : List Nat) (h : k.sum ≤ 200) : rozdeleno n k ≤ n + 1 := by
  have s := soucet n k
  have : k.sum * (n + 1) ≤ 200 * (n + 1) := Nat.mul_le_mul_right _ h
  omega

theorem nula_v_souctu (l : List Nat) (h : l.sum = 0) : ∀ x ∈ l, x = 0 := by
  induction l with
  | nil => simp
  | cons a l ih =>
    simp only [List.sum_cons] at h
    intro x hx
    rcases List.mem_cons.mp hx with e | e
    · omega
    · exact ih (by omega) x e

/-- Nález N1: jedno místo přebývá, jen když jsou všechny zbytky nulové. Pravidlo o nejmenším zbytku tak klub nikdy neurčí. -/
theorem n1_prebyva_jen_beze_zbytku (n : Nat) (k : List Nat) (h : k.sum ≤ 200) (r : n < rozdeleno n k) :
    ∀ c ∈ k, zbytek n c = 0 := by
  have s := soucet n k
  have a : k.sum * (n + 1) ≤ 200 * (n + 1) := Nat.mul_le_mul_right _ h
  have z : (k.map (zbytek n)).sum = 0 := by omega
  intro c hc
  exact nula_v_souctu _ z _ (List.mem_map_of_mem hc)

/-- N1 na čísle: výbor o 19 členech a kluby se 100, 60 a 40 členy. Rozdělí se 20 míst a zákon neříká, komu jedno vzít. -/
theorem n1_priklad : rozdeleno 19 [100, 60, 40] = 20 ∧ [100, 60, 40].map (zbytek 19) = [0, 0, 0] ∧
    rozdel 19 [100, 60, 40] = none := by decide

/-- Podle písmene d) by tentýž výbor měl 20 členů, ne 19. -/
theorem n1_vybor_se_zvetsi : ustav [100, 60, 40] 5 19 = some (20, [10, 6, 4]) := by decide

theorem zbytky_pod (n : Nat) (k : List Nat) : (k.map (zbytek n)).sum ≤ 199 * k.length := by
  induction k with
  | nil => simp
  | cons c k ih =>
    have : zbytek n c < 200 := Nat.mod_lt _ (by decide)
    simp only [List.map_cons, List.sum_cons, List.length_cons]; omega

/-- Jsou-li všichni poslanci v klubech, zbylých míst je méně než klubů: žádný klub nedostane ze zbytků víc než jedno. -/
theorem zbylych_mist_je_malo (n : Nat) (k : List Nat) (h : k.sum = 200) : n < rozdeleno n k + k.length := by
  have s := soucet n k
  have z := zbytky_pod n k
  rw [h] at s; omega

/-- S nezařazenými poslanci to neplatí: dva kluby po 50 členech nedokážou obsadit výbor o 19 místech, ani když se zvětšuje. -/
theorem nezarazeni_a_malo_klubu : rozdel 19 [50, 50] = none ∧ ustav [50, 50] 30 19 = none := by decide

/-- K přijetí běžného usnesení stačí 34 hlasů, méně nikdy. -/
theorem nejmene_34_hlasu (p h : Nat) (u : prijatoBezne p h) : 34 ≤ h := by
  unfold prijatoBezne schopna at u; omega

theorem hlasu_34_staci : prijatoBezne 67 34 := by decide

/-- Hranice většin: 101 ze všech, 120 u ústavního zákona. -/
theorem hranice_vetsin (h : Nat) : (prijatoVsemi h ↔ 101 ≤ h) ∧ (prijatoUstavni h ↔ 120 ≤ h) := by
  unfold prijatoVsemi prijatoUstavni; constructor <;> omega

/-- Tři pětiny všech splňují i obě nižší většiny. -/
theorem ustavni_splni_vse (p h : Nat) (a : h ≤ p) (b : p ≤ 200) (u : prijatoUstavni h) :
    prijatoVsemi h ∧ prijatoBezne p h := by
  unfold prijatoUstavni at u; unfold prijatoVsemi prijatoBezne schopna; omega

end Zakon90.Vety
