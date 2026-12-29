import CzechPropertyTax
open CzechPropertyTax

/-! # P4 • nové věty nad beze změny převzatým jádrem
Část A platí obecně (všechna přirozená čísla). Část B jsou protipříklady na pevných hodnotách.
Bez sorry, bez native_decide, bez vlastních axiomů. -/
namespace Overeni

/-! ## A. Obecné vlastnosti -/

theorem ceil_le (n d q : Nat) (hd : 0 < d) (h : n ≤ d*q) : ceilDiv n d ≤ q := by
  have b := (ceiling_bounds n d hd).2
  have : d * ceilDiv n d < d * (q+1) := by rw [Nat.mul_add, Nat.mul_one]; omega
  exact Nat.le_of_lt_succ (Nat.lt_of_mul_lt_mul_left this)

/-- Tarif s koeficientem velikosti vychází vždy na celé haléře: ř. 316 nikdy nezaokrouhluje. -/
theorem sazba_presna (m : MunicipalitySize) (z : Bool) (k : Nat) :
    10 * roundHalfUpDiv ((350+140*k) * sizeCoeffTenth m z) 10 = (350+140*k) * sizeCoeffTenth m z := by
  cases m <;> cases z <;> simp [sizeCoeffTenth, roundHalfUpDiv] <;> omega

/-- Zaokrouhlení zvýšení zvlášť (vzor, EPO) proti zaokrouhlení součtu (§ 11d odst. 3):
před inflačním koeficientem se liší nejvýš o 1 Kč, a to vždy nahoru. m = 10^6 dílků koruny. -/
theorem zvyseni_rozdil (g i e m : Nat) (hm : 0 < m) (he : e ≤ g*m) :
    ceilDiv (g*m + i - e) m ≤ ceilDiv ((g + ceilDiv i m)*m - e) m ∧
    ceilDiv ((g + ceilDiv i m)*m - e) m ≤ ceilDiv (g*m + i - e) m + 1 := by
  have b := ceiling_bounds i m hm
  have c := ceiling_bounds (g*m + i - e) m hm
  have k : (g + ceilDiv i m)*m = g*m + m * ceilDiv i m := by rw [Nat.add_mul, Nat.mul_comm (ceilDiv i m)]
  constructor
  · apply ceilDiv_mono; omega
  · apply ceil_le _ _ _ hm; rw [Nat.mul_add, Nat.mul_one]; omega

/-- Bez zvýšení (i = 0) dávají zákon a vzor totéž. -/
theorem bez_zvyseni_shoda (g e m : Nat) (hm : 0 < m) :
    ceilDiv ((g + ceilDiv 0 m)*m - e) m = ceilDiv (g*m + 0 - e) m := by
  have : ceilDiv 0 m = 0 := Nat.le_zero.mp (ceil_le 0 m 0 hm (by omega))
  rw [this]; simp

/-- Bez nároku na osvobození (e = 0) dávají zákon a vzor totéž. -/
theorem bez_osvobozeni_shoda (g i m : Nat) (hm : 0 < m) :
    ceilDiv ((g + ceilDiv i m)*m) m = ceilDiv (g*m + i) m := by
  have h := zvyseni_rozdil g i 0 m hm (Nat.zero_le _)
  simp only [Nat.sub_zero] at h
  have b := ceiling_bounds i m hm
  have c := ceiling_bounds (g*m + i) m hm
  apply Nat.le_antisymm _ h.1
  apply ceil_le _ _ _ hm
  have k : (g + ceilDiv i m)*m = m*(g + ceilDiv i m) := Nat.mul_comm _ _
  rw [k]; apply Nat.mul_le_mul_left
  apply Nat.le_of_not_gt; intro hn
  have q := Nat.mul_le_mul_left m (show ceilDiv (g*m+i) m + 1 ≤ g + ceilDiv i m from hn)
  rw [Nat.mul_add, Nat.mul_one, Nat.mul_add, Nat.mul_comm m g] at q
  omega

/-- Přepis settle s obecnými jednotkami. Rovnost s jádrem je doložena větou settle_eq. -/
def settleG (H M : Nat) (cfg : Settings) (restricted : Bool) (ik : Tenth)
    (base gross increaseMicro : Nat) : Except Fault Trace := do
  if ik < 10 then throw .badInflation
  if !validMK restricted cfg.localCfg then throw .invalidLocal
  let amount := (gross + ceilDiv increaseMicro M)*M
  let relief := cfg.exemptHaler * H
  if relief > gross*M then throw .overExemption
  let before := ceilDiv (amount - relief) M
  let inflated := scale before ik
  let owned := cfg.share.portion inflated
  let mk := resolveLocalCoeff restricted cfg.localCfg
  return ⟨base,gross,increaseMicro,cfg.exemptHaler,before,ik,inflated,owned,mk,scale owned mk⟩
theorem settle_eq : settle = settleG 10000 1000000 := rfl
/-- Co přesně počítá settle, když uspěje. -/
theorem settleG_dan (H M : Nat) (c : Settings) (r : Bool) (ik b g i : Nat) (t : Trace)
    (h : settleG H M c r ik b g i = .ok t) :
    t.tax = scale (c.share.portion (scale (ceilDiv ((g + ceilDiv i M)*M - c.exemptHaler*H) M) ik))
      (resolveLocalCoeff r c.localCfg) := by
  unfold settleG at h
  simp only [bind, Except.bind, pure, Except.pure, throw, throwThe, MonadExceptOf.throw] at h
  repeat (split at h <;> try contradiction)
  simp only [Except.ok.injEq] at h
  subst h
  rfl

theorem portion_mono (s : Share) (a b : Nat) (h : a ≤ b) : s.portion a ≤ s.portion b :=
  ceilDiv_mono _ _ _ (Nat.mul_le_mul_right _ h)

/-- Vyšší výchozí daň nikdy nevede k nižší výsledné dani (stejný list, stejné koeficienty). -/
theorem dan_neklesa_s_vychozi (c : Settings) (r : Bool) (ik b1 b2 g1 g2 i : Nat) (t1 t2 : Trace)
    (hg : g1 ≤ g2) (h1 : settle c r ik b1 g1 i = .ok t1) (h2 : settle c r ik b2 g2 i = .ok t2) :
    t1.tax ≤ t2.tax := by
  rw [settle_eq] at h1 h2
  rw [settleG_dan _ _ _ _ _ _ _ _ _ h1, settleG_dan _ _ _ _ _ _ _ _ _ h2]
  apply scale_mono; apply portion_mono; apply scale_mono; apply ceilDiv_mono
  exact Nat.sub_le_sub_right (Nat.mul_le_mul_right _ (Nat.add_le_add_right hg _)) _

/-- Vyšší nárok na osvobození nikdy daň nezvýší. -/
theorem osvobozeni_nezvysuje (c : Settings) (r : Bool) (ik b g i e : Nat) (t1 t2 : Trace)
    (he : c.exemptHaler ≤ e) (h1 : settle c r ik b g i = .ok t1)
    (h2 : settle { c with exemptHaler := e } r ik b g i = .ok t2) : t2.tax ≤ t1.tax := by
  rw [settle_eq] at h1 h2
  rw [settleG_dan _ _ _ _ _ _ _ _ _ h1, settleG_dan _ _ _ _ _ _ _ _ _ h2]
  apply scale_mono; apply portion_mono; apply scale_mono; apply ceilDiv_mono
  exact Nat.sub_le_sub_left (Nat.mul_le_mul_right _ he) _

/-- Vyšší inflační koeficient nikdy daň nesníží. -/
theorem inflace_nesnizuje (c : Settings) (r : Bool) (k1 k2 b g i : Nat) (t1 t2 : Trace)
    (hk : k1 ≤ k2) (h1 : settle c r k1 b g i = .ok t1) (h2 : settle c r k2 b g i = .ok t2) :
    t1.tax ≤ t2.tax := by
  rw [settle_eq] at h1 h2
  rw [settleG_dan _ _ _ _ _ _ _ _ _ h1, settleG_dan _ _ _ _ _ _ _ _ _ h2]
  apply scale_mono; apply portion_mono; exact local_mono _ _ _ hk

def mez (hi v : Nat) : Prop := 5 ≤ v ∧ v ≤ hi
theorem mez_max {hi a b : Nat} (x : mez hi a) (y : mez hi b) : mez hi (max a b) := by
  unfold mez at *; omega
theorem mez_co (hi v : Nat) : validCoeff hi (some v) = true ↔ mez hi v := by
  simp [validCoeff, mez]
/-- Použitý místní koeficient leží vždy v zákonných mezích, pokud prošla validace vstupu. -/
theorem mk_v_mezich (c : LocalCoeffConfig) (h : validMK false c = true) :
    5 ≤ resolveLocalCoeff false c ∧ resolveLocalCoeff false c ≤ 50 := by
  change mez 50 _
  obtain ⟨w,a,d,g,o,k⟩ := c
  have z : mez 50 10 := by unfold mez; omega
  simp only [validMK, List.all_cons, List.all_nil, Bool.and_eq_true, Bool.false_eq_true, ite_false] at h
  obtain ⟨hg,hw,ha,hd,ho,-⟩ := h
  cases w <;> cases a <;> cases d <;> cases g <;> cases o <;> cases k <;>
    (try simp only [mez_co] at hg hw ha hd ho) <;>
    first | assumption | exact mez_max ‹_› ‹_› | exact mez_max hd hg | exact mez_max ha hg | exact mez_max hg hg
/-- U vybrané zemědělské půdy, trvalých travních porostů a nevyužitelných ploch nejvýš 1,5 (§ 12 odst. 2). -/
theorem mk_omezeny (c : LocalCoeffConfig) (h : validMK true c = true) :
    5 ≤ resolveLocalCoeff true c ∧ resolveLocalCoeff true c ≤ 15 := by
  change mez 15 _
  obtain ⟨w,a,d,g,o,k⟩ := c
  simp only [validMK, Bool.and_eq_true, ite_true] at h
  cases g
  · show mez 15 10; unfold mez; omega
  · exact (mez_co _ _).mp h.1

/-- Samostatné podání nikdy nezlevní: minimum jen přidává. -/
theorem samostatne_ne_levneji (t k : Nat) (hk : 0 < k) : t ≤ k * branchTax (ceilDiv t k) .separate := by
  have h := coowner_superadditive_rounding t k hk
  have m : ceilDiv t k ≤ branchTax (ceilDiv t k) .separate := by
    show ceilDiv t k ≤ max 90 (ceilDiv t k); omega
  exact Nat.le_trans h (Nat.mul_le_mul_left k m)

/-! ## B. Protipříklady -/
set_option maxRecDepth 8192
set_option maxHeartbeats 1600000

def dum (plocha : Nat) (podlazi : List Nat) (nebyt : Nat := 0) : Asset :=
  .building .house (withBay plocha 0 {oldCompletion := true}) podlazi false nebyt
def praha4 (a : Asset) : BuildingSheet :=
  { municipality := .prague, first := a, localCfg := { wholeMunicipality := some 15 } }

/-- Větší dům, nižší daň: 120 m² s patrem 80,10 m² platí 3 969 Kč, 121 m² se stejným patrem 2 859 Kč. -/
theorem vetsi_dum_nizsi_dan :
    computeBuildingTaxKc (praha4 (dum 12000 [8010])) = .ok 3969 ∧
    computeBuildingTaxKc (praha4 (dum 12100 [8010])) = .ok 2859 := by constructor <;> rfl

/-- Tisící první obyvatel zvedne daň z bytu 70 m² o 40 %. -/
theorem tisici_prvni_obyvatel :
    computeBuildingTaxKc (flat 7000 (category 1000 .ordinary)) = .ok 301 ∧
    computeBuildingTaxKc (flat 7000 (category 1001 .ordinary)) = .ok 422 := by constructor <;> rfl

/-- Vyšší nárok zvýšení s osvobozením: zákon 357 Kč, jádro (a vzor) 358 Kč. -/
def zv_osv : BuildingSheet := { municipality := .upTo1k, first := dum 10100 [] 100, exemptHaler := 60 }
theorem zakon_vs_vzor : computeBuildingTaxKc zv_osv = .ok 358 ∧
    ceilDiv (354*1000000 + 3500000 - 60*10000) 1000000 = 357 := by constructor <;> rfl

/-- Garáž-budova (L) a garáž-jednotka (V) na jednom listu projdou, vzor vyžaduje stejný předmět daně. -/
theorem garaz_L_a_V_projde : (computeBuildingTaxKc { municipality := .upTo1k, first := .building .garage (withBay 2000 0 {oldCompletion := true}) [] false 0, more := [.unit .garage {actualH := 2000} 0] }) = .ok 638 := by rfl
/-- Totéž dům (H) a příslušenství (I). -/
theorem dum_a_prislusenstvi_projde : (computeBuildingTaxKc { municipality := .upTo1k, first := dum 10000 [], more := [.building .accessory (withBay 2600 0 {oldCompletion := true}) [] false 0] }) = .ok 385 := by rfl

/-- Zemědělská jednotka s prostorem pro jiné podnikání: § 11a odst. 2 dává rozdíl 14,50 Kč/m², jádro vstup odmítne. -/
theorem zemedelska_jednotka_odmitnuta : (computeBuildingTaxKc { municipality := .upTo1k, first := .unit (.business .agriculture) {actualH := 10000} 2000 }) = .error .invalidSurcharge ∧
    businessRate .other - unitRate (.business .agriculture) 10 = 1450 := by constructor <;> rfl

/-- Plně osvobozený podíl s volbou .separate: jádro vyměří 90 Kč, § 15 odst. 4 osvobozené podíly vyjímá. -/
theorem osvobozeny_podil_90 : (assess { landMode := .separate, land := [("p",{ reliefExample with exemptHaler := 35000 })] }).map Assessment.prescribed = .ok 90 := by rfl

/-- Prázdná historie je dvojznačná: buď chybí údaj, nebo se stavba začala užívat až po 1. 1. 2027 a není dokončená.
Pro období 2027 taková stavba předmětem daně není (§ 7 odst. 1 písm. a)), jádro přesto vrátí novou plochu. -/
theorem prazdna_historie : (withBay 10000 400 {}).area 2027 = 10000 := by rfl

/-- § 12 odst. 6: nízký koeficient městské části vyřadí vyšší koeficient katastru. -/
theorem mc_vyradi_vyssi_ku :
    resolveLocalCoeff false { cadastralArea := some 50 } = 50 ∧
    resolveLocalCoeff false { cadastralArea := some 50, cityDistrict := some 5 } = 5 := by constructor <;> rfl
/-- § 12 odst. 5: koeficient skupiny pod úrovní obce snižuje, nad katastrem se bere vyšší. -/
theorem skupina_proti_obci_a_ku :
    resolveLocalCoeff false { wholeMunicipality := some 15, propertyGroup := some 5 } = 5 ∧
    resolveLocalCoeff false { cadastralArea := some 15, propertyGroup := some 5 } = 15 := by constructor <;> rfl

/-- Zemědělec: daň 5 000 Kč je splatná 31. 5., daň 5 001 Kč až od 31. 8. -/
theorem zemedelec_splatnost : (schedule 5000 true false).map Prod.fst = [.may31] ∧
    (schedule 5001 true false).map Prod.fst = [.august31,.november30] := by decide

/-- Čtyři spoluvlastníci pozemku (50 Kč) a domu (200 Kč): společně 250 Kč, samostatně 720 Kč. -/
theorem ctyri_spoluvlastnici : branchTax 50 .common + branchTax 200 .common = 250 ∧
    4 * (branchTax (ceilDiv 50 4) .separate + branchTax (ceilDiv 200 4) .separate) = 720 := by decide

/-- Přístavba s lhůtou: změna dokončená 1. 1. přepne pravidla týž rok, 2. 1. až další rok. -/
theorem den_dokonceni : oldRules 2028 ⟨true,true,some 20280101⟩ = false ∧
    oldRules 2028 ⟨true,true,some 20280102⟩ = true := by decide

end Overeni
