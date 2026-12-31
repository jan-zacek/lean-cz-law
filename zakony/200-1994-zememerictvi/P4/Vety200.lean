import Zakon200
/-! # Věty o pokutách v zeměměřictví -/
namespace Zakon200.Vety

/-- Procento z obratu rozhoduje teprve nad obratem 200 milionů Kč. Do něj platí pevná hranice. -/
theorem obrat_rozhoduje_nad_200_mil (o p : Nat) (h : o ≤ 200000000) :
    pokutaVMezi .udajeOSiti true o p = true ↔ p ≤ 10000000 := by
  simp only [pokutaVMezi, decide_eq_true_eq]; omega

/-- Nad 200 milionů Kč obratu je pokuta 10 milionů a 1 Kč možná od obratu 200 000 020 Kč. -/
theorem prvni_vyssi_pokuta (o : Nat) : pokutaVMezi .udajeOSiti true o 10000001 = true ↔ 200000020 ≤ o := by
  simp only [pokutaVMezi, decide_eq_true_eq]; omega

/-- Co smí být uloženo menší firmě, smí být uloženo i větší. -/
theorem vyssi_obrat_mez_nesnizi (o q p : Nat) (h : o ≤ q) (k : pokutaVMezi .udajeOSiti true o p = true) :
    pokutaVMezi .udajeOSiti true q p = true := by
  simp only [pokutaVMezi, decide_eq_true_eq] at *; omega

/-- U autorizované osoby nerozhoduje, zda podniká: mez 250 000 Kč je stejná. -/
theorem odborny_bez_rozdilu (a c : Bool) (o p : Nat) : pokutaVMezi .odborny a o p = pokutaVMezi .odborny c o p := rfl

/-- Neohlášený údaj o síti má proti odborné chybě nejméně čtyřicetkrát vyšší mez pokuty, ale promlčí se o dva roky dřív. -/
theorem prisnejsi_pokuta_kratsi_promlceni : 10000000 = 40 * 250000 ∧
    (promlceni .udajeOSiti).1 + 2 = (promlceni .odborny).1 := by decide

end Zakon200.Vety
