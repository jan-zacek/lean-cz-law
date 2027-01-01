import Zakon542
/-! # Věty o zpětném odběru, kauci, rezervě a pokutách zákona o výrobcích s ukončenou životností -/
namespace Zakon542.Vety

/-! ## Solární panely (nález N1) -/

/-- Nález N1: za panel uvedený na trh od 13. 8. 2012 do 1. 1. 2013 platí podle zákona provozovatel elektrárny a podle směrnice výrobce. -/
theorem panely_mezera (d : Nat) (h1 : 20120813 ≤ d) (h2 : d ≤ 20130101) : platiProvozovatel d ∧ platiVyrobceEu d := ⟨h2, h1⟩

/-- Mimo toto období se zákon a směrnice nerozcházejí: provozovatel platí právě tehdy, když směrnice výrobci povinnost neukládá. -/
theorem panely_jinak_shoda (d : Nat) (h : d < 20120813 ∨ 20130101 < d) : platiProvozovatel d ↔ ¬ platiVyrobceEu d := by
  unfold platiProvozovatel platiVyrobceEu; omega

/-- Den 1. 1. 2013 patří do obou režimů zákona: platí provozovatel a výrobce zároveň skládá kauci. Jiný takový den není. -/
theorem panely_spolecny_den (d : Nat) : (platiProvozovatel d ∧ kauciDavaVyrobce d) ↔ d = 20130101 := by
  unfold platiProvozovatel kauciDavaVyrobce; omega

/-! ## Baterie (nálezy N3 a N4) -/

/-- Nález N3: u olova, niklkadmia a lithia zákon žádá méně než nařízení, a to v každém roce od konce roku 2025. U ostatních baterií se shodují. -/
theorem ucinnost_nizsi (rok : Nat) (h : 2025 ≤ rok) : ucinnostZakon .olovo < ucinnostEu rok .olovo ∧ ucinnostZakon .niklkadmium < ucinnostEu rok .niklkadmium ∧
    ucinnostZakon .lithium < ucinnostEu rok .lithium ∧ ucinnostZakon .jine = ucinnostEu rok .jine := by
  simp only [ucinnostZakon, ucinnostEu, show ¬ rok < 2025 by omega, ite_false]
  refine ⟨?_, by decide, ?_, trivial⟩ <;> split <;> decide

/-- Nález N4: výrobci klesá prodej, 120, 100 a 100 tun v předchozích letech a 40 tun letos. Zákonu stačí odebrat 36 tun, nařízení při stejném cíli 45 % chce 48 tun. -/
theorem sber_klesajici : nejmene .baterie 2026 ⟨40000, 100000, 100000, 120000⟩ = 36000 ∧ nejmeneEu 45 ⟨40000, 100000, 100000, 120000⟩ = 48000 := by decide

/-- Nález N4 obráceně: když prodej roste ze 40 na 120 tun, chce víc zákon. -/
theorem sber_rostouci : nejmene .baterie 2026 ⟨120000, 100000, 100000, 40000⟩ = 48000 ∧ nejmeneEu 45 ⟨120000, 100000, 100000, 40000⟩ = 36000 := by decide

/-- Oba výpočty dají totéž, když se letos prodalo stejně jako před třemi lety a prodávalo se každý rok. -/
theorem sber_stejne (rok : Nat) (p : Prodeje) (h : p.letos = p.pred3) (h1 : 0 < p.letos) (h2 : 0 < p.loni) (h3 : 0 < p.predloni) : nejmene .baterie rok p = nejmeneEu 45 p := by
  have e : zaklad .baterie p = (3, p.letos + p.loni + p.predloni) := by simp [zaklad, pocetLet, h1, h2, h3]
  have s : p.letos + p.loni + p.predloni = p.loni + p.predloni + p.pred3 := by omega
  simp only [nejmene, e, cil, nejmeneEu, s]

/-- Cíl 45 % v příloze č. 2 je v rozporu s nařízením až od konce roku 2027. -/
theorem cil_sberu (rok : Nat) (h : 2023 ≤ rok) : cil .baterie rok < cilEu rok ↔ 2027 ≤ rok := by
  simp only [cil, cilEu, show ¬ rok < 2023 by omega, ite_false]
  split
  · omega
  · split <;> omega

/-! ## Kauce (nález N7) -/

/-- Nález N7: dokud náklady na neodebrané výrobky nejsou nižší než kauce, povolit čerpání nelze. -/
theorem kauce_zamcena (kauce castka zbyva : Nat) (h : kauce ≤ zbyva) (c : 0 < castka) : ¬ lzeCerpat kauce castka zbyva := by unfold lzeCerpat; omega

/-- Nález N7: kauce ve výši zákonného minima se proto nedá čerpat, dokud zbývá odebrat výrobky za víc než 20 % ročních nákladů. -/
theorem kauce_minimum (naklady castka zbyva : Nat) (h : 20 * naklady ≤ 100 * zbyva) (c : 0 < castka) : ¬ lzeCerpat (20 * naklady / 100) castka zbyva := by
  unfold lzeCerpat; omega

/-- Totéž platí i při výkladu příznivém pro výrobce, kdy se od zbývajících nákladů odečte to, co se z kauce právě platí. -/
theorem kauce_prizniva (kauce castka zbyva : Nat) (c : castka ≤ kauce) (d : castka ≤ zbyva) : lzeCerpat kauce castka (zbyva - castka) ↔ zbyva ≤ kauce := by
  unfold lzeCerpat; omega

/-! ## Skoky a vlastnosti, které ze zákona plynou -/

/-- Minimální úroveň se počítá správně: nejmenší hmotnost stačí a o kilogram míň už ne. -/
theorem nejmene_staci (d : Druh) (rok : Nat) (p : Prodeje) (h : 0 < (zaklad d p).1) (m : Nat) : splneno d rok p m ↔ nejmene d rok p ≤ m := by
  unfold splneno nejmene nahoru
  generalize (zaklad d p).1 = n at *
  generalize cil d rok * (zaklad d p).2 = a
  have e : 100 * (m * n) = m * (100 * n) := by rw [← Nat.mul_assoc, Nat.mul_comm 100 m, Nat.mul_assoc]
  rw [e, Nat.div_le_iff_le_mul_add_pred (by omega)]
  have f : 100 * n * m = m * (100 * n) := Nat.mul_comm _ _
  omega

/-- Výrobce elektra, který loni prodal jednu tunu a letos sto tun, musí odebrat 650 kg. Kdo loni neprodal nic, musí odebrat 65 tun. -/
theorem skok_prvniho_roku : nejmene .elektro 2026 ⟨100000, 1000, 0, 0⟩ = 650 ∧ nejmene .elektro 2026 ⟨100000, 0, 0, 0⟩ = 65000 := by decide

/-- Dodavatel tisíce tun panelů ročně nemusí dosáhnout žádné úrovně. Přidá-li tunu jiného elektrozařízení, musí odebrat 650,65 tuny. -/
theorem skok_u_panelu : nejmeneSPanely 2026 ⟨0, 1000000, 1000000, 1000000⟩ ⟨0, 0, 0, 0⟩ = 0 ∧
    nejmeneSPanely 2026 ⟨0, 1000000, 1000000, 1000000⟩ ⟨0, 1000, 1000, 1000⟩ = 650650 := by decide

/-- Podíl nejvýš 34 % znamená, že kolektivní systém musí mít aspoň tři společníky. -/
theorem aspon_tri_spolecnici (l : List Nat) (h : podily l) : 3 ≤ l.length := by
  have g : ∀ l : List Nat, (∀ x ∈ l, x ≤ 34) → l.sum ≤ 34 * l.length := by
    intro l; induction l with
    | nil => simp
    | cons x xs ih =>
      intro k
      have a := k x (by simp)
      have b := ih fun y hy => k y (by simp [hy])
      simp only [List.sum_cons, List.length_cons]; omega
  have := g l h.2
  have := h.1
  omega

/-- Řada, ve které se dosažená a chybějící rezerva střídají. -/
def strida : Nat → List Bool | 0 => [] | 1 => [true] | n + 2 => true :: false :: strida n

/-- § 48 odst. 4 dovoluje, aby rezerva chyběla každé druhé období bez časového omezení. -/
theorem rezerva_obden : ∀ n, rezervaPripustna (strida n) = true
  | 0 => rfl
  | 1 => rfl
  | 2 => rfl
  | 3 => rfl
  | n + 4 => by
    have h := rezerva_obden (n + 2)
    simp only [strida, rezervaPripustna] at h ⊢
    simpa using h

/-- Dvě období po sobě rezerva chybět nesmí. -/
theorem rezerva_dvakrat (l : List Bool) : rezervaPripustna (false :: false :: l) = false := by simp [rezervaPripustna]

/-- Emisní poplatek se zvyšujícím se stupněm EURO nikdy neroste. -/
theorem emisni_klesa (a c : Nat) (o z : Bool) (h : a ≤ c) : emisni c o z ≤ emisni a o z := by
  unfold emisni; cases o <;> cases z <;> simp only [Bool.or_true, Bool.true_or, Bool.or_false, Bool.false_or, ite_true, decide_eq_true_eq, Nat.le_refl]
  repeat' split
  all_goals omega

/-! ## Přestupky -/

/-- Každá skutková podstata má právě jednu horní hranici pokuty a právě jedno písmeno § 126 odst. 1. -/
theorem prestupky_uplne : ∀ x ∈ prestupky, (pokuty x).length = 1 ∧ (prislusne x).length = 1 := by decide

/-- Skutkových podstat je 73 a žádná se neopakuje. -/
theorem prestupku_73 : prestupky.length = 73 ∧ prestupky.Nodup := by decide

/-- Nález N9: oddělené uvádění nákladů u baterií trestá inspekce, chybějícího pověřeného zástupce Česká obchodní inspekce. -/
theorem kdo_tresta : prislusne (125, 2, 'l') = [2] ∧ prislusne (125, 2, 'q') = [2] ∧ prislusne (125, 2, 'h') = [4] := by decide

end Zakon542.Vety
