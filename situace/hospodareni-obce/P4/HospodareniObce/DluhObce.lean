/-!
# Dluhové pravidlo obcí a krajů

Zákon č. 23/2017 Sb., § 17, a zákon č. 243/2000 Sb., § 6a odst. 1, obojí ve znění od 29. 8. 2026.

Částky jsou celé koruny. Zákon počítá s 60 % průměru příjmů za čtyři roky a s 5 % z rozdílu.
Aby se nic nezaokrouhlovalo, pracuje model s násobky: překročení je v dvacetinách koruny
a povinné snížení i pozastavená částka ve čtyřsetinách koruny.

Vstupem je i úsudek ministerstva, zda platí některá z výjimek § 6a odst. 1. Zákon je nepopisuje čísly.
-/
namespace Obec.Dluh

/-- Stav k rozvahovému dni: dluh podle § 17 odst. 5 a součet příjmů za poslední 4 rozpočtové roky (§ 17 odst. 4). -/
structure Stav where
  dluh : Int
  prijmy4 : Int
  deriving Repr, DecidableEq

/-- Dvacetinásobek rozdílu mezi dluhem a 60 % průměru příjmů: 20 · (D − 60/100 · S/4) = 20 D − 3 S. -/
def rozdil20 (s : Stav) : Int := 20 * s.dluh - 3 * s.prijmy4

/-- § 17 odst. 1 a 2: dluh překročil 60 % průměru příjmů. -/
def prekroceno (s : Stav) : Prop := 0 < rozdil20 s

instance (s : Stav) : Decidable (prekroceno s) := inferInstanceAs (Decidable (0 < rozdil20 s))

/-- § 17 odst. 2: dluh klesl nejméně o 5 % z rozdílu. Obě strany jsou vynásobené 400. -/
def snizeno (pred po : Stav) : Prop := rozdil20 pred ≤ 400 * (pred.dluh - po.dluh)

instance (a b : Stav) : Decidable (snizeno a b) := inferInstanceAs (Decidable (rozdil20 a ≤ 400 * (a.dluh - b.dluh)))

/-- § 17 odst. 3 a § 6a odst. 1: čtyřsetinásobek částky, jejíž převod ministerstvo pozastaví.
Počítá se z dosaženého dluhu, tedy ze stavu `po`. `vyjimka` je úsudek ministerstva podle části věty za „ledaže“. -/
def pozastaveno400 (pred po : Stav) (vyjimka : Bool) : Int :=
  if prekroceno pred ∧ ¬ snizeno pred po ∧ prekroceno po ∧ vyjimka = false then rozdil20 po else 0

/-! ## Obecné vlastnosti -/

/-- Pozastavená částka není nikdy záporná. -/
theorem pozastaveno_nezaporne (a b : Stav) (v : Bool) : 0 ≤ pozastaveno400 a b v := by
  unfold pozastaveno400 prekroceno; split <;> omega

/-- Kdo snížil dluh aspoň o 5 % rozdílu, tomu se nic nepozastaví, i když zůstává nad limitem. -/
theorem splnil_bez_pozastaveni (a b : Stav) (v : Bool) (h : snizeno a b) : pozastaveno400 a b v = 0 := by
  unfold pozastaveno400; simp [h]

/-- Kdo se dostal pod limit, tomu se nic nepozastaví, ať splatil jakkoli málo. -/
theorem pod_limitem_bez_pozastaveni (a b : Stav) (v : Bool) (h : ¬ prekroceno b) : pozastaveno400 a b v = 0 := by
  unfold pozastaveno400; simp [h]

/-- Uznaná výjimka pozastavení vždy vyloučí. -/
theorem vyjimka_bez_pozastaveni (a b : Stav) : pozastaveno400 a b true = 0 := by
  unfold pozastaveno400; simp

/-- Dluh se nezměnil, a přesto obec překročila limit. Pak musel klesnout součet příjmů za čtyři roky. -/
theorem prekroceni_beze_zmeny_dluhu (a b : Stav) (hd : b.dluh = a.dluh) (ha : ¬ prekroceno a) (hb : prekroceno b) :
    b.prijmy4 < a.prijmy4 := by
  unfold prekroceno rozdil20 at *; omega

/-- Při nezměněných příjmech a nerostoucím dluhu není pozastavená částka vyšší než povinné snížení. -/
theorem pozastaveno_nejvys_povinnost (a b : Stav) (v : Bool) (hs : b.prijmy4 = a.prijmy4) (hd : b.dluh ≤ a.dluh)
    (ha : prekroceno a) : pozastaveno400 a b v ≤ rozdil20 a := by
  unfold pozastaveno400 prekroceno rozdil20 at *; split <;> omega

/-! ## Skok o jednu korunu -/

/-- Při nezměněných příjmech se tomu, kdo povinné snížení nesplnil, pozastaví víc než 95 % povinné splátky.
Nezáleží na tom, jestli ke splnění chybí jedna koruna, nebo celá splátka. Horní mez dává `pozastaveno_nejvys_povinnost`. -/
theorem pozastaveno_aspon_95_procent (a b : Stav) (hs : b.prijmy4 = a.prijmy4) (ha : prekroceno a)
    (h : ¬ snizeno a b) : 19 * rozdil20 a < 20 * pozastaveno400 a b false := by
  have hb : 19 * rozdil20 a < 20 * rozdil20 b := by
    unfold snizeno rozdil20 at *; omega
  have hp : prekroceno b := by unfold prekroceno at *; omega
  have e : pozastaveno400 a b false = rozdil20 b := ite_eq_left ⟨ha, h, hp, rfl⟩
  omega

/-! ## Povinné tempo splácení -/

/-- Kdo při stejných příjmech splácí přesně povinných 5 % rozdílu, tomu zbude 95 % rozdílu. -/
theorem povinne_tempo (a b : Stav) (hs : b.prijmy4 = a.prijmy4) (h : 400 * (a.dluh - b.dluh) = rozdil20 a) :
    20 * rozdil20 b = 19 * rozdil20 a := by
  unfold rozdil20 at *; omega

/-- Při stejných příjmech a přesně povinném tempu zůstane obec nad limitem po libovolném počtu let `n`. -/
theorem povinne_tempo_nestaci (f : Nat → Stav) (n : Nat) (h0 : prekroceno (f 0))
    (hs : ∀ i, i < n → (f (i + 1)).prijmy4 = (f i).prijmy4)
    (h : ∀ i, i < n → 400 * ((f i).dluh - (f (i + 1)).dluh) = rozdil20 (f i)) : prekroceno (f n) := by
  induction n with
  | zero => exact h0
  | succ m ih =>
    have p := ih (fun i hi => hs i (by omega)) (fun i hi => h i (by omega))
    have t := povinne_tempo _ _ (hs m (by omega)) (h m (by omega))
    unfold prekroceno at *; omega

/-- Polovina rozdílu zmizí až ve čtrnáctém roce. -/
theorem polovina_za_ctrnact_let : (20 : Nat) ^ 13 < 2 * 19 ^ 13 ∧ 2 * 19 ^ 14 < (20 : Nat) ^ 14 := by decide

/-! ## Modelové případy (částky v Kč, žádná skutečná obec) -/

/-- Příjmy 140, 100, 100 a 100 milionů, dluh 65 milionů: obec je v limitu. -/
def rok0 : Stav := ⟨65000000, 440000000⟩
/-- Rok se 140 miliony vypadl ze čtyřletého okna, dluh je stejný. -/
def rok1 : Stav := ⟨65000000, 400000000⟩

theorem okno : ¬ prekroceno rok0 ∧ prekroceno rok1 ∧ rozdil20 rok1 = 400 * 250000 := by decide

/-- Splátka 250 000 Kč splní povinnost. Splátka o korunu nižší znamená pozastavení 237 500,05 Kč. -/
theorem skok_o_korunu :
    pozastaveno400 rok1 ⟨65000000 - 250000, 400000000⟩ false = 0 ∧
    pozastaveno400 rok1 ⟨65000000 - 249999, 400000000⟩ false = 95000020 ∧
    (95000020 : Int) * 100 = 400 * 23750005 := by decide

/-- Totéž se splátkou o korunu nižší, ale s uznanou výjimkou. -/
theorem skok_s_vyjimkou : pozastaveno400 rok1 ⟨65000000 - 249999, 400000000⟩ true = 0 := by decide

/-- Povinnost může být nepatrná a pozastavení vysoké: rozdíl 20 Kč znamená povinnost splatit 1 Kč.
Když obec nesplatí nic a z okna vypadne silný rok, pozastaví se jí 300 001 Kč. -/
theorem mala_povinnost_velke_pozastaveni :
    rozdil20 ⟨66000020, 440000000⟩ = 400 * 1 ∧
    pozastaveno400 ⟨66000020, 440000000⟩ ⟨66000020, 400000000⟩ false = 400 * 300001 := by decide

end Obec.Dluh
