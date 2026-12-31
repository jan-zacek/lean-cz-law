import Zakon23
/-! # Věty o vztahu hranic 55 % a 60 % -/
namespace Zakon23.Vety

/-- Hranice se počítají z různých čísel: dluh 61 % HDP s odečty 7 % HDP překročí hranici 60 %, a brzdu přitom nespustí. -/
theorem nad_60_bez_brzdy : nadSedesat 6100 10000 ∧ ¬ brzda 6100 700 10000 := by decide

/-- Nad 60 % HDP platí brzda vždy, jen když odečty nepřesáhnou 5 % HDP. -/
theorem brzda_pri_malych_odectech (d o h : Nat) (a : nadSedesat d h) (b : 100 * o ≤ 5 * h) : brzda d o h := by
  unfold nadSedesat at a; unfold brzda; omega

/-- Vyšší odečty brzdu nikdy nespustí, jen ji mohou vypnout. -/
theorem odecty_brzdu_vypinaji (d o p h : Nat) (a : o ≤ p) (b : brzda d p h) : brzda d o h := by
  unfold brzda at *; omega

/-- Přesně 55 % brzdu spouští, přesně 60 % povinnost podle § 16 nezakládá. -/
theorem hranice : brzda 5500 0 10000 ∧ ¬ brzda 5499 0 10000 ∧ ¬ nadSedesat 6000 10000 ∧ nadSedesat 6001 10000 := by decide

/-- V krizovém stavu se opatření neuplatní, ať je dluh jakýkoli. Povinnosti podle § 16 se výjimka netýká. -/
theorem krizovy_stav (d o h : Nat) : ¬ opatreniPlati d o h true := by
  unfold opatreniPlati; simp

/-- Opatření začne vždy v platném měsíci. -/
theorem zacatek_je_mesic (r m : Nat) (a : 1 ≤ m) (b : m ≤ 12) : 1 ≤ (zacatek r m).2 ∧ (zacatek r m).2 ≤ 12 := by
  unfold zacatek; split <;> simp <;> omega

end Zakon23.Vety
