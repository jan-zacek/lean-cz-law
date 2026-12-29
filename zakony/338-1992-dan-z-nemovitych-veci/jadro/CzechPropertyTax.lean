import Std

/-!
# CzechPropertyTax • 338/1992 Sb. • výpočet pro 1. 1. 2027
Lean 4.19.0. Vstupy jsou již právně kvalifikované k 1. lednu.
Veřejné rozhraní: computeLandTaxKc, computeBuildingTaxKc, assess.
Plochy ve 1/100 m², peníze v Kč, sazby v haléřích nebo bazických bodech,
MK a IK v desetinách. Rozlišení přesného mezivýsledku je 1/10^6 Kč.
-/
namespace CzechPropertyTax

abbrev AreaH := Nat
abbrev Haler := Nat
abbrev Tenth := Nat
abbrev Bps := Nat

def ceilDiv (n d : Nat) : Nat := (n + d - 1) / d
def roundHalfUpDiv (n d : Nat) : Nat := (2*n + d) / (2*d)
def scale (kc : Nat) (k : Tenth) := ceilDiv (kc*k) 10

structure Share where
  num : Nat
  den : Nat
  positive : 0 < num := by decide
  bounded : num ≤ den := by decide
  deriving Repr

def whole : Share := ⟨1,1,by decide,by decide⟩
def Share.portion (s : Share) (kc : Nat) := ceilDiv (kc*s.num) s.den

inductive MunicipalitySize where
  | upTo1k | upTo6k | upTo10k | upTo25k | upTo50k | over50kOrStat | prague
  deriving Repr, DecidableEq, BEq

inductive Status where
  | ordinary | statutory | namedSpa | prague
  deriving Repr, DecidableEq, BEq

/-- § 12f. Počet dle vyhlášky k RUD. namedSpa = Františkovy Lázně,
Luhačovice, Mariánské Lázně nebo Poděbrady. -/
def category (n : Nat) (kind : Status) : MunicipalitySize :=
  if kind == .prague then .prague
  else if kind != .ordinary || n > 50000 then .over50kOrStat
  else if n > 25000 then .upTo50k
  else if n > 10000 then .upTo25k
  else if n > 6000 then .upTo10k
  else if n > 1000 then .upTo6k else .upTo1k

def sizeCoeffTenth (sz : MunicipalitySize) (raised : Bool) : Tenth :=
  match sz with
  | .upTo1k => if raised then 14 else 10
  | .upTo6k => if raised then 16 else 14
  | .upTo10k => if raised then 20 else 16
  | .upTo25k => if raised then 25 else 20
  | .upTo50k => if raised then 35 else 25
  | .over50kOrStat => if raised then 45 else 35
  | .prague => if raised then 50 else 45

/-- § 11f. Index 109,99 % se zadá jako 10999. -/
def nextInflationCoeff (prev : Tenth) (cpiHundredths : Nat) : Tenth :=
  max prev (min (cpiHundredths / 1000) (prev * 12 / 10))

/-- Datum jako pořadové číslo YYYYMMDD, kalendářní platnost ověřuje zdroj. -/
def firstDay (y : Nat) := y * 10000 + 101

def ozvApplies (y validFrom effectiveFrom : Nat) (remedy : Bool) : Bool :=
  validFrom ≤ (y-1)*10000 + (if remedy then 1217 else 1001) &&
  effectiveFrom ≤ firstDay y

def oopApplies (y sent effectiveFrom : Nat) (identified : Bool) : Bool :=
  identified && sent ≤ (y-1)*10000 + 630 && effectiveFrom ≤ firstDay y

inductive Collision where
  | higher | groupWins | districtWins
  deriving Repr, BEq, DecidableEq

/-- Pouze místně a časově použitelné předpisy. Hodnoty se neořezávají. -/
structure LocalCoeffConfig where
  wholeMunicipality : Option Tenth := none
  cadastralArea : Option Tenth := none
  cityDistrict : Option Tenth := none
  propertyGroup : Option Tenth := none
  oopSpecific : Option Tenth := none
  collision : Collision := .higher
  deriving Repr

def validCoeff (hi : Nat) : Option Tenth → Bool
  | none => true
  | some v => 5 ≤ v && v ≤ hi

def validMK (restricted : Bool) (c : LocalCoeffConfig) : Bool :=
  validCoeff (if restricted then 15 else 50) c.propertyGroup &&
  [c.wholeMunicipality,c.cadastralArea,c.cityDistrict,c.oopSpecific].all (validCoeff 50)

/-- § 12 odst. 4–8, § 12ab odst. 6. Výjimka OZV se týká pouze MČ/obvodu. -/
def resolveLocalCoeff (restricted : Bool) (c : LocalCoeffConfig) : Tenth :=
  if restricted then c.propertyGroup.getD 10
  else match c.oopSpecific with
    | some v => v
    | none =>
      match c.cityDistrict, c.propertyGroup with
      | some d, some g =>
        match c.collision with
        | .higher => max d g
        | .groupWins => g
        | .districtWins => d
      | some d, none => d
      | none, some g => max (c.cadastralArea.getD g) g
      | none, none => c.cadastralArea.getD (c.wholeMunicipality.getD 10)

structure Settings where
  municipality : MunicipalitySize
  vkIncreased : Bool := false
  localCfg : LocalCoeffConfig := {}
  share : Share := whole
  exemptHaler : Haler := 0
  deriving Repr

inductive Fault where
  | invalidLocal | missingPrice | invalidArea | invalidSurcharge
  | overExemption | mixedRate | badInflation | duplicateId | invalidFiling
  deriving Repr, DecidableEq, BEq

structure Trace where
  base : Nat
  gross : Nat
  increaseMicro : Nat
  exemptHaler : Nat
  beforeIK : Nat
  ik : Tenth
  afterIK : Nat
  afterShare : Nat
  localTenth : Tenth
  tax : Nat
  deriving Repr, DecidableEq

/-- § 11c–d. Gross je již zaokrouhleno. Nároky jsou za celý list před podílem. -/
def settle (cfg : Settings) (restricted : Bool) (ik : Tenth)
    (base gross increaseMicro : Nat) : Except Fault Trace := do
  if ik < 10 then throw .badInflation
  if !validMK restricted cfg.localCfg then throw .invalidLocal
  -- DNEDP6 ř. 319 a 322
  let amount := (gross + ceilDiv increaseMicro 1000000)*1000000
  let relief := cfg.exemptHaler * 10000
  if relief > gross*1000000 then throw .overExemption
  let before := ceilDiv (amount - relief) 1000000
  let inflated := scale before ik
  let owned := cfg.share.portion inflated
  let mk := resolveLocalCoeff restricted cfg.localCfg
  return ⟨base,gross,increaseMicro,cfg.exemptHaler,before,ik,inflated,owned,mk,scale owned mk⟩

inductive LandGroup where
  | selectedAgricultural | permanentGrassland | commercialForest
  | pavedAgricultural | pavedBusiness | buildingPlot | unusableOtherArea
  | otherArea | selectedOtherArea | builtUpAndCourtyard
  deriving Repr, DecidableEq, BEq

def agricultural (g : LandGroup) : Bool :=
  g == .selectedAgricultural || g == .permanentGrassland

def restrictedLand (g : LandGroup) : Bool := agricultural g || g == .unusableOtherArea
def effectiveLandInflation (g : LandGroup) (ik : Tenth) := if agricultural g then 10 else ik

/-- § 5. Plochy až po vyloučení nezdanitelných částí dle § 2. -/
structure LandSheet extends Settings where
  group : LandGroup
  areasH : List AreaH
  pricePerM2Haler : Haler := 0
  deriving Repr

def landRateHaler (g : LandGroup) (vk : Tenth) : Haler :=
  match g with
  | .pavedAgricultural => 180
  | .pavedBusiness => 900
  | .buildingPlot => roundHalfUpDiv (350*vk) 10
  | .unusableOtherArea => 8
  | .builtUpAndCourtyard | .otherArea | .selectedOtherArea => 35
  | _ => 0 -- procentní sazby vyřizuje landTrace

def landTrace (s : LandSheet) (ik : Tenth := 10) : Except Fault Trace := do
  if ik < 10 then throw .badInflation
  let a := s.areasH.sum
  if a == 0 || s.areasH.contains 0 then throw .invalidArea
  if agricultural s.group && s.pricePerM2Haler == 0 then throw .missingPrice
  let vk := sizeCoeffTenth s.municipality s.vkIncreased
  let priced := agricultural s.group || s.group == .commercialForest
  let price := if s.group == .commercialForest then 380 else s.pricePerM2Haler
  let base := if priced then ceilDiv (a*price) 10000 else ceilDiv a 100
  let bps : Bps := if s.group == .selectedAgricultural then 135 else 45
  let gross := if priced then ceilDiv (base*bps) 10000
               else ceilDiv (base*landRateHaler s.group vk) 100
  settle s.toSettings (restrictedLand s.group) (effectiveLandInflation s.group ik) base gross 0

def computeLandTaxKc (s : LandSheet) (ik : Tenth := 10) :=
  (landTrace s ik).map Trace.tax

/-! ## Stavby a jednotky -/

/-- § 19c. Dokončení se kvalifikuje podle rozhodného práva.
Datum změny patří jen kvalifikované dokončené změně dle odst. 2.
Užívání zahrnuje případ odst. 3. Pro starou a novou definici lze zadat
odlišné geometrie, není vyžadováno, aby jediným rozdílem byl arkýř. -/
structure History where
  oldCompletion : Bool := false
  useBefore2027 : Bool := false
  newCompletionOrChange : Option Nat := none
  deriving Repr

def oldRules (year : Nat) (h : History) : Bool :=
  if year < 2027 then true
  else (h.oldCompletion || h.useBefore2027) &&
    !(h.newCompletionOrChange.any (fun d => d ≤ firstDay year))

structure Footprint where
  oldH : AreaH
  newH : AreaH
  history : History
  deriving Repr

def withBay (core bay : AreaH) (h : History) : Footprint := ⟨core+bay,core,h⟩
def Footprint.area (p : Footprint) (y : Nat) :=
  if oldRules y p.history then p.oldH else p.newH

inductive Business where
  | agriculture | industry | other
  deriving Repr, DecidableEq, BEq

inductive BuildingKind where
  | house | accessory | recreation | recreationalAccessory | garage
  | business (sector : Business) | other
  deriving Repr, DecidableEq, BEq

inductive UnitKind where
  | garage | business (sector : Business) | other
  deriving Repr, DecidableEq, BEq

/-- § 10 odst. 3–5. Bez společných částí, uvedené výměry se nesčítají. -/
structure UnitArea where
  actualH : AreaH
  cadastreH : Option AreaH := none
  declarationH : Option AreaH := none
  apartmentBuilding : Bool := false
  landPart : Bool := false
  otherSharedLand : Bool := false
  deriving Repr

def UnitArea.value (u : UnitArea) := u.cadastreH.getD (u.declarationH.getD u.actualH)
def UnitArea.factor (u : UnitArea) : Nat :=
  if u.apartmentBuilding && (u.landPart || u.otherSharedLand) then 122 else 120

/-- Příplatková plocha obsahuje jen prostory po výjimkách § 11a.
U jednotek se uplatní kladný rozdíl pro průmysl i ostatní podnikání (18 Kč). -/
inductive Asset where
  | building (kind : BuildingKind) (footprint : Footprint) (extraFloorsH : List AreaH)
      (inPark : Bool) (surchargeH : AreaH)
  | unit (kind : UnitKind) (area : UnitArea) (surchargeH : AreaH)
  deriving Repr

def businessRate : Business → Haler
  | .agriculture => 350
  | .industry | .other => 1800

def buildingRate : BuildingKind → Haler
  | .house | .accessory | .recreationalAccessory => 350
  | .recreation | .other => 1100
  | .garage => 1450
  | .business s => businessRate s

def unitRate (k : UnitKind) (vk : Tenth) : Haler :=
  match k with
  | .garage => 1450
  | .business s => businessRate s
  | .other => roundHalfUpDiv (350*vk) 10

def threshold : BuildingKind → Nat
  | .business _ => 1
  | _ => 2

def floorCount (k : BuildingKind) (area : AreaH) (floors : List AreaH) : Nat :=
  (floors.filter (fun f => 3*f > threshold k * area)).length

def rateFactor (k : BuildingKind) (park : Bool) (vk : Tenth) : Tenth :=
  match k with
  | .house | .accessory => vk
  | .recreation | .recreationalAccessory => if park then 20 else 10
  | _ => 10

/-- Osm skupin § 10a. Odlišné skupiny nelze sloučit ani při shodě sazeb. -/
inductive Group where
  | residential | recreation | garage | business (sector : Business)
  | otherBuilding | otherUnit
  deriving Repr, DecidableEq, BEq

def buildingGroup : BuildingKind → Group
  | .house | .accessory => .residential
  | .recreation | .recreationalAccessory => .recreation
  | .garage => .garage
  | .business s => .business s
  | .other => .otherBuilding

def unitGroup : UnitKind → Group
  | .garage => .garage
  | .business s => .business s
  | .other => .otherUnit

structure Item where
  group : Group
  rateHaler : Haler
  base10000 : Nat
  extraArea10000 : Nat
  extraRate : Haler
  deriving Repr

def item (y : Nat) (vk : Tenth) (a : Asset) : Except Fault Item := do
  match a with
  | .building k p floors park extra =>
    let area := p.area y
    if area == 0 then throw .invalidArea
    if k != .house && extra != 0 then throw .invalidSurcharge
    let base := if k == .accessory then area - 1600 else area
    let rate := buildingRate k + 140 * floorCount k area floors
    let applied := roundHalfUpDiv (rate * rateFactor k park vk) 10
    return ⟨buildingGroup k,applied,base*100,extra*100,350⟩
  | .unit k u extra =>
    if u.value == 0 then throw .invalidArea
    if extra > u.value then throw .invalidSurcharge
    if (match k with | .business _ => true | _ => false) && extra != 0 then throw .invalidSurcharge
    let rate := unitRate k vk
    return ⟨unitGroup k,rate,u.value*u.factor,extra*u.factor,1800-rate⟩

structure BuildingSheet extends Settings where
  first : Asset
  more : List Asset := []
  deriving Repr

def buildingTrace (s : BuildingSheet) (year : Nat := 2027) (ik : Tenth := 10) :
    Except Fault Trace := do
  let vk := sizeCoeffTenth s.municipality s.vkIncreased
  let a ← item year vk s.first
  let rest ← s.more.mapM (item year vk)
  if rest.any (fun b => b.group != a.group || b.rateHaler != a.rateHaler) then
    throw .mixedRate
  let rows := a :: rest
  let base := ceilDiv (rows.map Item.base10000).sum 10000
  let gross := ceilDiv (base * a.rateHaler) 100
  if rest.any (fun b => b.extraRate != a.extraRate) then throw .mixedRate
  let row318 := roundHalfUpDiv (rows.map Item.extraArea10000).sum 100
  settle s.toSettings false ik base gross (row318 * a.extraRate * 100)

def computeBuildingTaxKc (s : BuildingSheet) (year : Nat := 2027) (ik : Tenth := 10) :=
  (buildingTrace s year ik).map Trace.tax

/-! ## § 11e a § 15 • jeden správce, jeden poplatník a jedno období -/

inductive Filing where
  | common | separate | separateAllExempt
  deriving Repr, DecidableEq, BEq

def branchTax (raw : Nat) (filing : Filing) :=
  if filing == .separate then max 90 raw else raw

inductive Due where
  | may31 | august31 | november30
  deriving Repr, DecidableEq, BEq

/-- Částky splátek v haléřích umožňují dvě přesné poloviny i pro lichou daň. -/
def schedule (total : Nat) (farmer payAll : Bool) : List (Due × Haler) :=
  if total < 50 then []
  else if total ≤ 5000 || payAll then [(.may31,total*100)]
  else [(if farmer then .august31 else .may31,total*50),(.november30,total*50)]

structure Portfolio where
  land : List (String × LandSheet) := []
  buildings : List (String × BuildingSheet) := []
  landMode : Filing := .common
  buildingMode : Filing := .common
  year : Nat := 2027
  ik : Tenth := 10
  farmer : Bool := false
  payAll : Bool := false
  deriving Repr

structure Assessment where
  parcels : List (String × Trace)
  structures : List (String × Trace)
  landTax : Nat
  buildingTax : Nat
  assessed : Nat
  prescribed : Nat
  payments : List (Due × Haler)
  deriving Repr

def finishBranch (rows : List (String × Trace)) (mode : Filing) : Except Fault Nat := do
  let raw := (rows.map (fun x => x.2.tax)).sum
  if rows.isEmpty && mode != .common then throw .invalidFiling
  return branchTax raw mode

def assess (p : Portfolio) : Except Fault Assessment := do
  if p.ik < 10 then throw .badInflation
  let ids := p.land.map Prod.fst ++ p.buildings.map Prod.fst
  if ids.eraseDups.length != ids.length then throw .duplicateId
  let l ← p.land.mapM fun (id,s) => do
    return (id, ← landTrace s p.ik)
  let b ← p.buildings.mapM fun (id,s) => do
    return (id, ← buildingTrace s p.year p.ik)
  let sharedL := p.land.map (fun t => decide (t.2.share.num < t.2.share.den))
  let sharedB := p.buildings.map (fun t => decide (t.2.share.num < t.2.share.den))
  if sharedL.contains true != (p.landMode != .common) then throw .invalidFiling
  if sharedB.contains true != (p.buildingMode != .common) then throw .invalidFiling
  if p.landMode == .separateAllExempt &&
      (sharedL.zip l).any (fun t => t.1 && t.2.2.tax != 0) then throw .invalidFiling
  if p.buildingMode == .separateAllExempt &&
      (sharedB.zip b).any (fun t => t.1 && t.2.2.tax != 0) then throw .invalidFiling
  let x ← finishBranch l p.landMode
  let y ← finishBranch b p.buildingMode
  let total := x+y
  return ⟨l,b,x,y,total,if total < 50 then 0 else total,schedule total p.farmer p.payAll⟩

/-! ## Obecné věty. Všechny proměnné rozsahu Nat jsou neomezené. -/

theorem ceiling_bounds (n d : Nat) (hd : 0 < d) :
    n ≤ d * ceilDiv n d ∧ d * ceilDiv n d < n + d := by
  unfold ceilDiv
  have h := Nat.div_add_mod (n+d-1) d
  have hm := Nat.mod_lt (n+d-1) hd
  omega

theorem ceilDiv_mono (a b d : Nat) (h : a ≤ b) : ceilDiv a d ≤ ceilDiv b d := by
  by_cases hd : d = 0
  · simp [hd, ceilDiv]
  have ha := ceiling_bounds a d (by omega)
  have hb := ceiling_bounds b d (by omega)
  apply Nat.le_of_not_gt
  intro hn
  have hm := Nat.mul_le_mul_left d (show ceilDiv b d + 1 ≤ ceilDiv a d by omega)
  rw [Nat.mul_add, Nat.mul_one] at hm
  omega

theorem coowner_superadditive_rounding (tax k : Nat) (hk : k > 0) :
    tax ≤ k * ceilDiv tax k := (ceiling_bounds tax k hk).1

theorem scale_mono (t u k : Nat) (h : t ≤ u) : scale t k ≤ scale u k :=
  ceilDiv_mono _ _ 10 (Nat.mul_le_mul_right k h)

theorem local_mono (t a b : Nat) (h : a ≤ b) : scale t a ≤ scale t b :=
  ceilDiv_mono _ _ 10 (Nat.mul_le_mul_left t h)

/-- Stejný MK, stejná výchozí částka, stejné podíly. Tvrzení se týká listu. -/
theorem split_with_local (t k m : Nat) (hk : k > 0) :
    scale t m ≤ k * scale (ceilDiv t k) m := by
  have h := Nat.mul_le_mul_right m (coowner_superadditive_rounding t k hk)
  rw [Nat.mul_assoc] at h
  have b := Nat.mul_le_mul_left k (ceiling_bounds (ceilDiv t k*m) 10 (by decide)).1
  rw [Nat.mul_left_comm k 10] at b
  have bound := Nat.le_trans h b
  unfold scale ceilDiv at *
  omega

theorem oop_overrides_all_ozv (c : LocalCoeffConfig) (v : Tenth)
    (h : c.oopSpecific = some v) : resolveLocalCoeff false c = v := by
  simp [resolveLocalCoeff,h]

theorem restricted_only_group (c : LocalCoeffConfig) :
    resolveLocalCoeff true c = c.propertyGroup.getD 10 := by rfl

theorem cadastral_max (c : LocalCoeffConfig) (k g : Tenth)
    (o : c.oopSpecific = none) (d : c.cityDistrict = none)
    (a : c.cadastralArea = some k) (p : c.propertyGroup = some g) :
    resolveLocalCoeff false c = max k g := by
  simp [resolveLocalCoeff,o,d,a,p]

theorem district_first (c : LocalCoeffConfig) (v : Tenth)
    (o : c.oopSpecific = none) (d : c.cityDistrict = some v)
    (p : c.propertyGroup = none) : resolveLocalCoeff false c = v := by
  simp [resolveLocalCoeff,o,d,p]

theorem agricultural_inflation_always_one (ik : Tenth) :
    effectiveLandInflation .selectedAgricultural ik = 10 ∧
    effectiveLandInflation .permanentGrassland ik = 10 := by exact ⟨rfl,rfl⟩

theorem inflation_monotonic_and_capped (prev cpi : Nat) :
    prev ≤ nextInflationCoeff prev cpi ∧
    nextInflationCoeff prev cpi ≤ prev * 12 / 10 := by
  constructor
  · exact Nat.le_max_left _ _
  · exact Nat.max_le.mpr ⟨by omega, Nat.min_le_right _ _⟩

theorem size_strict (m : MunicipalitySize) :
    sizeCoeffTenth m false < sizeCoeffTenth m true := by cases m <;> decide

theorem floor_exact (k : BuildingKind) (a f : Nat) :
    floorCount k a [f] = 1 ↔ threshold k * a < 3*f := by
  by_cases h : threshold k * a < 3*f <;> simp [floorCount,List.filter,h]

theorem old_use_then_completion (y d : Nat) (after : 2027 ≤ y) :
    oldRules y ⟨false,true,some d⟩ = true ↔ firstDay y < d := by
  simp [oldRules, Nat.not_lt.mpr after, Option.any]

theorem both_minima (a b : Nat) :
    180 ≤ branchTax a .separate + branchTax b .separate := by
  change 180 ≤ max 90 a + max 90 b
  exact Nat.add_le_add (Nat.le_max_left 90 a) (Nat.le_max_left 90 b)

theorem common_no_floor (a : Nat) : branchTax a .common = a := by rfl

theorem payments_conserve (t : Nat) (farmer allNow : Bool) :
    ((schedule t farmer allNow).map Prod.snd).sum = (if t < 50 then 0 else t * 100) := by
  unfold schedule
  by_cases h : t < 50
  · simp [h]
  · simp only [if_neg h]
    split
    · change t*100 + 0 = t*100
      rfl
    · change t*50 + (t*50 + 0) = t*100
      omega

set_option maxRecDepth 4096
set_option maxHeartbeats 800000

/-! ## Regresní případy a protipříklady. Výsledek každého testu je pevná konstanta. -/

def flat (area : Nat) (m : MunicipalitySize) : BuildingSheet :=
  { municipality := m, first := .unit .other
      { actualH := area, apartmentBuilding := true, landPart := true } 0 }

def house (area : Nat) (floors : List AreaH := []) : Asset :=
  .building .house (withBay area 0 {}) floors false 0

def prague24 : BuildingSheet :=
  { flat 8200 .prague with localCfg := { wholeMunicipality := some 15 } }

def prague6 : BuildingSheet :=
  { prague24 with vkIncreased := true, localCfg := { wholeMunicipality := some 15, cityDistrict := some 20 } }

theorem tv1_prague2_and4 : (buildingTrace prague24).toOption =
    some ⟨101,1591,0,0,1591,10,1591,1591,15,2387⟩ := by decide

theorem tv2_prague6 : computeBuildingTaxKc prague6 = .ok 3536 := by rfl

/-- TV3: 403 je vstup těsně před místním koeficientem. -/
theorem tv3_ricany_scenario :
    scale 403 (resolveLocalCoeff false { propertyGroup := some 50 }) = 2015 ∧
    scale 403 (resolveLocalCoeff false { propertyGroup := some 8 }) = 323 := by decide

def familyHouse : BuildingSheet :=
  { municipality := .upTo6k, first := house 12000 [10000], localCfg := { wholeMunicipality := some 15 } }

def court : LandSheet :=
  { group := .builtUpAndCourtyard, areasH := [40000], municipality := .upTo6k, localCfg := { wholeMunicipality := some 15 } }

def garden : LandSheet :=
  { court with group := .selectedAgricultural, areasH := [50000], pricePerM2Haler := 1118 }

def estate : Portfolio :=
  { land := [("court",court),("garden",garden)], buildings := [("house",familyHouse)] }

theorem tv4_house : computeBuildingTaxKc familyHouse = .ok 1236 := by rfl
theorem tv4_court : computeLandTaxKc court = .ok 210 := by rfl
theorem tv4_garden : computeLandTaxKc garden = .ok 76 := by rfl
theorem tv4_assessed : (assess estate).map Assessment.assessed = .ok 1522 := by rfl
theorem tv5_city : computeBuildingTaxKc (flat 7000 .over50kOrStat) = .ok 1054 := by rfl
theorem tv6_no_local : computeBuildingTaxKc (flat 6000 .prague) = .ok 1166 := by rfl

def stepHouse (f : Nat) : BuildingSheet := { prague24 with first := house 12000 [f] }

theorem threshold_low : computeBuildingTaxKc (stepHouse 8000) = .ok 2835 := by rfl
theorem threshold_high : computeBuildingTaxKc (stepHouse 8010) = .ok 3969 := by rfl
theorem business_threshold :
    floorCount (.business .industry) 12000 [3999,4000,4001] = 1 := by decide

theorem inflation_step :
    nextInflationCoeff 10 10999 = 10 ∧ nextInflationCoeff 10 11000 = 11 ∧
    nextInflationCoeff 11 17000 = 13 ∧ nextInflationCoeff 14 9000 = 14 := by decide

theorem no_float_error : scale 25 22 = 55 ∧ scale 50 11 = 55 ∧ scale 45 44 = 198 := by decide
theorem agri_excludes_oop : resolveLocalCoeff true {oopSpecific := some 50} = 10 := by rfl
theorem reject_bad_mk : computeLandTaxKc { garden with localCfg := {propertyGroup := some 16} }
    = .error .invalidLocal := by rfl
theorem reject_missing_price : computeLandTaxKc { garden with pricePerM2Haler := 0 }
    = .error .missingPrice := by rfl

theorem wrong_override_counterexample :
    resolveLocalCoeff false { cadastralArea := some 35, propertyGroup := some 8, collision := .groupWins } = 35 := by rfl
theorem district_override :
    resolveLocalCoeff false { cityDistrict := some 35, propertyGroup := some 8, collision := .groupWins } = 8 := by rfl
theorem district_below_group :
    resolveLocalCoeff false { cadastralArea := some 50, cityDistrict := some 8, propertyGroup := some 15 } = 15 := by rfl

def half : Share := ⟨1,2,by decide,by decide⟩
def reliefExample : LandSheet :=
  { municipality := .upTo1k, group := .builtUpAndCourtyard, areasH := [100000],
    exemptHaler := 10000, share := half }

theorem relief_before_share : computeLandTaxKc reliefExample = .ok 125 := by rfl
theorem relief_before_ik : computeLandTaxKc reliefExample 12 = .ok 150 := by rfl
theorem draft_order_refuted : half.portion (scale 350 10) - 100 = 75 ∧
    half.portion (scale (350-100) 10) = 125 := by decide

theorem building_relief : computeBuildingTaxKc
    { municipality := .upTo1k, first := house 10000, exemptHaler := 10000, share := half }
    = .ok 125 := by rfl

theorem unit_surcharge : computeBuildingTaxKc
    { municipality := .prague, vkIncreased := true, first := .unit .other {actualH := 20000, apartmentBuilding := true, otherSharedLand := true} 5000 }
    = .ok 4301 := by rfl

theorem two_roundings : computeBuildingTaxKc
    { municipality := .upTo1k, first := .building .house (withBay 10100 0 {}) [] false 100 }
    = .ok 358 := by rfl

theorem accessory_boundary : computeBuildingTaxKc
    { municipality := .upTo1k, first := .building .accessory (withBay 1600 0 {}) [] false 0 }
    = .ok 0 := by rfl
theorem park_doubles : computeBuildingTaxKc
    { municipality := .prague, first := .building .recreation (withBay 5000 0 {}) [] true 0 }
    = .ok 1100 := by rfl

theorem not_apartment_house :
    UnitArea.factor {actualH := 9000, landPart := true} = 120 := by rfl
theorem area_source_priority :
    UnitArea.value {actualH := 9000, cadastreH := some 8100, declarationH := some 8200}
      = 8100 := by rfl
theorem aggregate_before_rounding : computeBuildingTaxKc
    { municipality := .upTo1k, first := house 10001, more := [house 10001] } = .ok 704 := by rfl
theorem incompatible_rows : computeBuildingTaxKc
    { familyHouse with more := [house 12000] } = .error .mixedRate := by rfl
theorem duplicated_sheet : (assess {land := [("p",court),("p",garden)]}).toOption = none := by rfl

theorem forest_fixed : (computeLandTaxKc
    { court with group := .commercialForest, areasH := [100000], localCfg := {} }).toOption = some 18 := by decide
theorem forest_round_base : (landTrace
    { court with group := .commercialForest, areasH := [100] }).map Trace.base = .ok 4 := by rfl
theorem unusable_inflated : computeLandTaxKc
    { court with group := .unusableOtherArea, areasH := [100000] } 12 = .ok 96 := by rfl

def mixedHistory : History := ⟨false,true,some 20270215⟩
def extension : History := ⟨true,true,some 20280701⟩
theorem gfr_old : oldRules 2027 ⟨true,false,none⟩ = true := by rfl
theorem gfr_new : oldRules 2028 ⟨false,false,some 20270215⟩ = false := by rfl
theorem gfr_case3 : (withBay 10000 400 mixedHistory).area 2027 = 10400 ∧
    (withBay 10000 400 mixedHistory).area 2028 = 10000 := by decide
theorem gfr_case4 : oldRules 2028 extension = true ∧ oldRules 2029 extension = false := by decide
theorem extension_drop :
    (withBay 10000 1200 ⟨true,true,none⟩).area 2028 = 11200 ∧
    (withBay 11000 1200 extension).area 2029 = 11000 := by decide

theorem deadline_ozv :
    ozvApplies 2027 20261001 20270101 false = true ∧
    ozvApplies 2027 20261002 20270101 false = false ∧
    ozvApplies 2027 20261217 20270101 true = true ∧
    ozvApplies 2027 20261218 20270101 true = false := by decide
theorem deadline_oop :
    oopApplies 2027 20260630 20270101 true = true ∧
    oopApplies 2027 20260701 20270101 true = false ∧
    oopApplies 2027 20260630 20270101 false = false := by decide

def small (area : Nat) : Portfolio :=
  {land := [("p",{court with areasH := [area]})]}

theorem small_assessed : (assess (small 9300)).map Assessment.prescribed = .ok 50 := by rfl
theorem below_limit : (assess (small 9100)).map Assessment.prescribed = .ok 0 := by rfl
theorem below_retained : (assess (small 9100)).map Assessment.assessed = .ok 48 := by rfl
theorem mixed_minima : (assess
    { land := [("p",{court with areasH := [2000], share := half})],
      buildings := [("s",{municipality := .upTo1k, first := house 2500, share := half})],
      landMode := .separate, buildingMode := .separate }).map Assessment.prescribed
      = .ok 180 := by rfl
theorem all_exempt : branchTax 0 .separateAllExempt = 0 := by rfl
theorem split_four : 4 * branchTax (ceilDiv 200 4) .separate = 360 := by rfl
theorem deadlines :
    schedule 49 false false = [] ∧ schedule 50 true false = [(.may31,5000)] ∧
    schedule 5000 true false = [(.may31,500000)] ∧
    schedule 5001 true false = [(.august31,250050),(.november30,250050)] ∧
    schedule 5001 false true = [(.may31,500100)] := by decide

/-- Zafixování rozhodného období a vyhlášeného inflačního koeficientu. -/
def assess2027 (p : Portfolio) := assess { p with year := 2027, ik := 10 }

theorem forest_counterexample :
    (computeLandTaxKc { municipality := .upTo1k, group := .commercialForest, areasH := [99400] }).toOption = some 18 ∧ ceilDiv (994*380*45) 1000000 = 17 := by decide

theorem separate_only_when_filed :
    (assess {land := [("x",reliefExample)]}).toOption = none := by rfl

theorem zero_shared_and_single_owner :
    (assess { landMode := .separateAllExempt, land := [("share",{ reliefExample with exemptHaler := 35000 }),
               ("whole",{ court with areasH := [9100] })] }).map Assessment.assessed = .ok 48 := by rfl

theorem normal_2027 : (assess2027 estate).map Assessment.prescribed = .ok 1522 := by rfl

def excessive : LandSheet := {reliefExample with exemptHaler := 35001}
theorem overclaimed : (landTrace excessive).toOption = none := by decide

theorem share_den_positive (s : Share) : 0 < s.den := Nat.lt_of_lt_of_le s.positive s.bounded

theorem unit_nonnegative_difference (rate : Nat) (h : 1800 ≤ rate) :
    1800 - rate = 0 := Nat.sub_eq_zero_of_le h

theorem split_excess_bound (t k : Nat) (h : 0 < k) :
    k * ceilDiv t k - t < k := by
  have b := ceiling_bounds t k h
  omega

end CzechPropertyTax
