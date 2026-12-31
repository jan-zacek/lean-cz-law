import Zakon500
import Vety245
/-! # Věty o počítání lhůt ve správním řízení -/
namespace Zakon500.Vety
open Zakon245 Zakon245.Vety

/-- Pravidlo o víkendu a svátku lhůtu nikdy nezkrátí. -/
theorem posun_nezkrati (n : Nat) : n ≤ posun n := nejde_zpet _ _ _

/-- Co je včas před posunutým koncem a je v pracovní den, bylo včas i podle neposunutého konce. -/
theorem posun_jen_do_pracovniho_dne (n b : Nat) (h : pracovni b = true) (l : n ≤ b) : posun n ≤ b := nejblizsi _ _ _ _ h l

/-- Kdo začne později, neskončí dřív. Platí pro libovolný kalendář pracovních dnů. -/
theorem odDne_roste (p : Nat → Bool) (a b k : Nat) (h : a ≤ b) (q : p (odDne p b k) = true) : odDne p a k ≤ odDne p b k :=
  nejblizsi p a _ k q (Nat.le_trans h (nejde_zpet p b k))

/-- U lhůt „do X, nejpozději však do Y“ nezáleží na tom, zda se na pracovní den posouvá každá zvlášť, nebo až kratší z nich. -/
theorem posun_a_mensi (a b : Nat) (qa : pracovni (posun a) = true) (qb : pracovni (posun b) = true) :
    posun (min a b) = min (posun a) (posun b) := by
  rcases Nat.le_total a b with h | h
  · have : posun a ≤ posun b := odDne_roste pracovni a b 7 h qb
    rw [Nat.min_eq_left h, Nat.min_eq_left this]
  · have : posun b ≤ posun a := odDne_roste pracovni b a 7 h qa
    rw [Nat.min_eq_right h, Nat.min_eq_right this]

/-- Vadné poučení odvolací lhůtu proti řádné nikdy nezkrátí, ať oprava přijde kdykoli po oznámení. -/
theorem vadne_pouceni_neskodi (o c : Nat) (h : o ≤ c) (q : pracovni (posun (min (dny c 15) (dny o 90))) = true) :
    odvolani o ≤ odvolaniVadnePouceni o (some c) := by
  unfold odvolani odvolaniVadnePouceni
  exact odDne_roste pracovni _ _ 7 (by unfold dny; omega) q

/-- Oprava poučení oznámená po 75. dni už lhůtu neprodlouží: strop 90 dnů platí i pro ni. -/
theorem pozdni_oprava (o c : Nat) (h : o + 75 ≤ c) : odvolaniVadnePouceni o (some c) = odvolaniVadnePouceni o none := by
  simp only [odvolaniVadnePouceni]
  rw [Nat.min_eq_right (by unfold dny; omega)]

/-- Oprava oznámená až po 90 dnech lhůtu neobnoví: konec už uplynul dřív, než oprava přišla. -/
theorem oprava_po_lhute : odvolaniVadnePouceni (cislo ⟨2027, 1, 4⟩) (some (cislo ⟨2027, 5, 3⟩)) < cislo ⟨2027, 5, 3⟩ := by decide

/-- Lhůta na měsíce z 31. ledna končí posledním dnem února. -/
theorem konec_unora : datum (mesice (cislo ⟨2027, 1, 31⟩) 1) = ⟨2027, 2, 28⟩ ∧ datum (mesice (cislo ⟨2028, 1, 31⟩) 1) = ⟨2028, 2, 29⟩ := by decide

/-- Vánoce: lhůta s koncem na Štědrý den 2026 končí v pondělí 28. prosince, v roce 2025 se posouvala o pět dnů na 29. prosince. -/
theorem vanoce : datum (posun (cislo ⟨2026, 12, 24⟩)) = ⟨2026, 12, 28⟩ ∧ datum (posun (cislo ⟨2025, 12, 24⟩)) = ⟨2025, 12, 29⟩ := by decide

end Zakon500.Vety
