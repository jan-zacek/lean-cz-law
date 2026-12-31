import Zakon134
/-! # Věty o kauci a o lhůtách obrany dodavatele -/
namespace Zakon134.Vety

/-- Kauce je vždy od 50 000 Kč do 10 000 000 Kč. -/
theorem meze_kauce (n : Navrh) : 5000000 ≤ kauce n ∧ kauce n ≤ 1000000000 := by
  cases n <;> simp only [kauce] <;> omega

/-- Procento z ceny rozhoduje jen mezi 5 miliony a 1 miliardou Kč. -/
theorem kdy_rozhoduje_cena (kc : Nat) : kauce (.zaklad kc) = kc ↔ 5000000 ≤ kc ∧ kc ≤ 1000000000 := by
  simp only [kauce]; omega

/-- Při zpětvzetí nikdy nepropadne víc, než kolik bylo složeno. -/
theorem propadne_nejvys_kauce (n : Navrh) : propadne n ≤ 100 * kauce n := by
  have := meze_kauce n; unfold propadne; omega

/-- Skok, který ze zákona plyne: u nejnižší kauce 50 000 Kč propadne při zpětvzetí 30 000 Kč, tedy 60 %, ne 35 %. -/
theorem nejnizsi_kauce_propadne_60_procent : 100 * propadne (.zaklad 0) = 60 * (100 * kauce (.zaklad 0)) := by decide

/-- Sazba 35 % platí teprve od ceny 8 571 429 Kč. Do ní propadá pevných 30 000 Kč. -/
theorem kdy_plati_35_procent (kc : Nat) : 100 * 3000000 < 35 * kauce (.zaklad kc) ↔ 8571429 ≤ kc := by
  simp only [kauce]; omega

/-- Pozorování O3: když zadavatel mlčí, zbývá na návrh 10 dnů bez doby, po kterou se námitky doručovaly. -/
theorem okno_pri_necinnosti (d : Nat) : zbyvaPriNecinnosti d = 10 - d := by
  simp only [zbyvaPriNecinnosti, navrhDo, rozhodnutiDo]; omega

/-- Doručí-li se námitky týž den, má mlčením odmítnutý dodavatel stejně času jako ten, komu přišlo rozhodnutí poslední den. -/
theorem elektronicky_bez_rozdilu : navrhDo (some (rozhodnutiDo 0)) = navrhDo none := by decide

end Zakon134.Vety
