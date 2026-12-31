import Zakon235
/-! # Věty o koeficientech, mezích a lhůtách zákona o dani z přidané hodnoty -/
namespace Zakon235.Vety

/-- Nález N2: koeficient není určen právě tehdy, když je součet plnění s nárokem záporný a osvobozená plnění ho přesně vyrovnají na nulu. -/
theorem koeficient_neurcen (s b : Int) : koeficient s b = none ↔ s < 0 ∧ s + b = 0 := by
  unfold koeficient
  constructor
  · intro h
    split at h
    · cases h
    · split at h
      · cases h
      · split at h
        · constructor <;> omega
        · split at h <;> cases h
  · intro ⟨h, k⟩
    rw [ite_eq_right (by omega), ite_eq_right (by omega), ite_eq_left k]

/-- Skok u nálezu N2: při záporném součtu −100 000 Kč dá osvobozené plnění 99 999 Kč koeficient 100 %, 100 000 Kč žádný a 100 001 Kč koeficient 0 %. -/
theorem koeficient_skok : koeficient (-100000) 99999 = some 100 ∧ koeficient (-100000) 100000 = none ∧ koeficient (-100000) 100001 = some 0 := by decide

/-- Plný odpočet má plátce už při podílu nad 94 %, ne až od 95 %: nejdřív se zaokrouhluje nahoru, potom se porovnává s 95 %. -/
theorem plny_odpocet_nad_94 (s b : Nat) (h : 0 < s) : koeficient s b = some 100 ↔ 94 * (s + b) < 100 * s := by
  have e : ((s : Int) + b).natAbs = s + b := by omega
  have e' : (s : Int).natAbs = s := by omega
  have k : 95 ≤ procentoNahoru s (s + b) ↔ 94 * (s + b) < 100 * s := by
    unfold procentoNahoru
    rw [Nat.le_div_iff_mul_le (by omega)]
    omega
  unfold koeficient
  rw [ite_eq_right (by omega), ite_eq_right (by omega), ite_eq_right (by omega), e, e']
  split
  · rename_i h95; exact ⟨fun _ => k.mp h95, fun _ => rfl⟩
  · rename_i h95
    constructor
    · intro x
      have : procentoNahoru s (s + b) = 100 := Option.some.inj x
      omega
    · intro x; exact absurd (k.mpr x) h95

/-- Nález N3: lhůta podle § 101b odst. 4 písm. b) skončí nejvýš 24 dnů po lhůtě podle písmene a), v přestupném i nepřestupném roce. Hranice 25 dnů tedy nevyřadí žádný den úmrtí. Záporný rozdíl se tu bere jako menší než 25. -/
theorem podminka_plati_vzdy : ∀ p q : Bool, ∀ m : Fin 12, ∀ d : Fin 31, d.val + 1 ≤ delka p q (m.val + 1) → podminkaB p q (m.val + 1) (d.val + 1) := by
  decide +kernel

/-- K nálezu N3: lhůta podle písmene b) je delší než podle písmene a) jen při úmrtí v prvních 24 dnech čtvrtletí. Jindy je stejná nebo kratší. -/
theorem lhuta_b_delsi_jen_na_zacatku : ∀ p q : Bool, ∀ m : Fin 12, ∀ d : Fin 31, d.val + 1 ≤ delka p q (m.val + 1) →
    (konecA p q (m.val + 1) (d.val + 1) < konecB p q (m.val + 1) ↔ m.val % 3 = 0 ∧ d.val + 1 ≤ 24) := by
  decide +kernel

/-- Daň spočtená ze základu a daň spočtená z úplaty včetně daně jsou stejné, pokud se nic nezaokrouhluje. -/
theorem oba_vypocty_dane_shodne (sazba zaklad : Nat) : danZUplaty sazba ((100 + sazba) * zaklad) = danZeZakladu sazba zaklad := by
  unfold danZUplaty danZeZakladu
  rw [Nat.mul_assoc, Nat.mul_div_cancel_left _ (by omega), Nat.mul_comm]

/-- Kdo nic nesdělí, je plátcem už během roku jen při obratu nad 2 536 500 Kč. Při obratu nad 2 000 000 Kč do této částky až od ledna. -/
theorem platcem_behem_roku (o : Nat) : (platcemOd o false = 3 ↔ 2536500 < o) ∧ (platcemOd o false = 1 ↔ 2000000 < o ∧ o ≤ 2536500) := by
  unfold platcemOd
  constructor <;> (repeat' split) <;> simp_all <;> omega

/-- Čtvrtletní plátce má na zaplacení stejně dlouhou dobu jako měsíční, nebo o jeden či dva měsíce delší. -/
theorem ctvrtletni_ma_dele (m : Nat) : zaplatitDoMesice m false ≤ zaplatitDoMesice m true ∧ zaplatitDoMesice m true ≤ zaplatitDoMesice m false + 2 := by
  simp only [zaplatitDoMesice, ite_true, Bool.false_eq_true, ite_false]; omega

/-- Skok, který plyne ze zákona: u stavby s daní 2 100 000 Kč se změna využití o 10 procentních bodů neupravuje, změna o 11 bodů znamená 23 100 Kč ročně. -/
theorem skok_upravy_odpoctu : rocniUprava true 2100000 100 90 = 0 ∧ rocniUprava true 2100000 100 89 = -23100 * 1000 := by decide

/-- Prodej hned v prvním roce vrátí odpočet přesně podle rozdílu ukazatelů: jednorázová úprava se rovná celému rozdílu, ať je lhůta 5, nebo 10 let. -/
theorem prodej_v_prvnim_roce (n : Bool) (dan p q : Nat) (h : odhadSeOpravi p q) : jednorazovaUprava n dan p q 1 = (dan : Int) * ((q : Int) - p) * 10 := by
  unfold jednorazovaUprava rocniUprava
  rw [ite_eq_left h]
  cases n <;> simp [lhutaUpravy, Int.mul_assoc]

/-- Skok u drobné pohledávky: 20 000 Kč včetně daně opravit lze, 20 001 Kč ne. -/
theorem skok_drobne_pohledavky : drobnaPohledavka 20000 3 100000 2 ∧ ¬ drobnaPohledavka 20001 3 100000 2 ∧ ¬ drobnaPohledavka 20000 3 100001 2 := by decide

end Zakon235.Vety
