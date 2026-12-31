import Zakon283
/-! # Věty o druhu stavby, lhůtě a platnosti povolení -/
namespace Zakon283.Vety

/-- Drobná stavba potřebuje pozemek aspoň dvakrát větší, než je její zastavěná plocha: na 60 m² je to nejméně 120 m². -/
theorem pozemek_dvakrat (s : Stavba) (h : druh .doplnkova s = .drobna) (v : s.vsak + s.plocha ≤ s.pozemek) :
    2 * s.plocha ≤ s.pozemek := by
  unfold druh at h; simp only at h
  split at h
  · rename_i q; have := q.2; unfold vsakOk at this; omega
  · cases h

/-- O6: komu chybí jen odstup od hranice, ten má stavbu jednoduchou. -/
theorem o6_chybi_odstup (s : Stavba) (r : rozmeryDrobne s) (v : vsakOk s) (o : ¬ odstupOk s) :
    druh .doplnkova s = .jednoducha := by simp [druh, r, v, o]

/-- O6: komu chybí jen vsakování, tomu žádná ze tří modelovaných položek druh stavby neurčí. -/
theorem o6_chybi_vsak (s : Stavba) (v : ¬ vsakOk s) : druh .doplnkova s = .neurceno := by simp [druh, v]

/-- O6 příklad: garáž 40 m² na pozemku 400 m². S odstupem 1 m a vsakem 200 m² je jednoduchá, s odstupem 2 m a vsakem 199 m² určená není. -/
theorem o6_priklad :
    druh .doplnkova ⟨4000, 400, 1, 0, 100, 20000, 40000⟩ = .jednoducha ∧
    druh .doplnkova ⟨4000, 400, 1, 0, 200, 19900, 40000⟩ = .neurceno := by decide

/-- Stavba pro bydlení není podle těchto položek nikdy drobná, i kdyby měla jen pár metrů. -/
theorem bydleni_neni_drobne (s : Stavba) : druh .bydleni s ≠ .drobna := by
  unfold druh; simp only; split <;> simp

/-- Úřad má na rozhodnutí nejméně 30 a nejvýš 120 dnů. -/
theorem lhuta_meze (j : Bool) (p : Prodlouzeni) : 30 ≤ lhuta j p ∧ lhuta j p ≤ 120 := by
  cases j <;> cases p <;> decide

/-- Jednoduchá stavba s velkým počtem účastníků může trvat déle než ostatní stavba bez prodloužení. -/
theorem jednoducha_muze_trvat_dele : lhuta false .zadne < lhuta true .velkyPocet := by decide

/-- Povolení neplatí před zahájením stavby bez prodloužení nikdy déle než 7 let. -/
theorem platnost_nejvys (i : Bool) (u : Option Nat) : platnost i u ≤ 7 := by
  unfold platnost; cases i <;> cases u <;> simp <;> omega

end Zakon283.Vety
