/-!
# Druh stavby u domu, lhůta pro povolení a platnost povolení

Zákon č. 283/2021 Sb. ve znění od 1. 1. 2027: příloha č. 1 odst. 1 písm. a) bod 1 (drobná stavba u domu),
příloha č. 2 odst. 1 písm. n) a odst. 2 písm. h) (jednoduchá stavba), § 196 (lhůta pro rozhodnutí), § 198 (platnost povolení).

Plochy jsou v dm², délky v cm. Model platí pro stavbu na pozemku zázemí domu nebo rekreační stavby, která neslouží podnikání.
Zda to tak je a co je podkroví, posuzuje člověk. Ostatní položky příloh č. 1 až 3 model nepočítá.
-/
namespace Zakon283

inductive Ucel | doplnkova | bydleni
  deriving DecidableEq

/-- Rozměry stavby a pozemku. `vsak` je plocha schopná vsakovat déšť po umístění stavby. -/
structure Stavba where
  plocha : Nat
  vyska : Nat
  nadzemnich : Nat
  sklep : Nat
  odstup : Nat
  vsak : Nat
  pozemek : Nat

/-- Rozměry podle přílohy č. 1 odst. 1 písm. a) bodu 1: 60 m², 5 m, jedno nadzemní podlaží, sklep do 3 m. -/
def rozmeryDrobne (s : Stavba) : Prop := s.plocha ≤ 6000 ∧ s.vyska ≤ 500 ∧ s.nadzemnich ≤ 1 ∧ s.sklep ≤ 300

/-- Odstup od hranic pozemků nejméně 2 m. -/
def odstupOk (s : Stavba) : Prop := 200 ≤ s.odstup

/-- Aspoň 50 % pozemku dál vsakuje. -/
def vsakOk (s : Stavba) : Prop := s.pozemek ≤ 2 * s.vsak

/-- Příloha č. 2 odst. 1 písm. n): stavba pro bydlení do 80 m², 5 m, jedno nadzemní podlaží, bez sklepa. -/
def maleBydleni (s : Stavba) : Prop :=
  s.plocha ≤ 8000 ∧ s.vyska ≤ 500 ∧ s.nadzemnich ≤ 1 ∧ s.sklep = 0 ∧ odstupOk s ∧ vsakOk s

inductive Druh | drobna | jednoducha | neurceno
  deriving DecidableEq

instance (s : Stavba) : Decidable (rozmeryDrobne s) := by unfold rozmeryDrobne; infer_instance
instance (s : Stavba) : Decidable (odstupOk s) := by unfold odstupOk; infer_instance
instance (s : Stavba) : Decidable (vsakOk s) := by unfold vsakOk; infer_instance
instance (s : Stavba) : Decidable (maleBydleni s) := by unfold maleBydleni; infer_instance

/-- Druh stavby podle tří modelovaných položek. Stavba pro bydlení není drobná nikdy (příloha č. 1 odst. 2 písm. a).
Drobná stavba, které chybí jen odstup, je jednoduchá (příloha č. 2 odst. 2 písm. h). `neurceno` znamená, že rozhodne jiná položka. -/
def druh (u : Ucel) (s : Stavba) : Druh :=
  match u with
  | .bydleni => if maleBydleni s then .jednoducha else .neurceno
  | .doplnkova =>
    if rozmeryDrobne s ∧ vsakOk s then (if odstupOk s then .drobna else .jednoducha) else .neurceno

/-- § 196 odst. 2: důvod prodloužení. -/
inductive Prodlouzeni | zadne | slozityPripad | velkyPocet
  deriving DecidableEq

/-- § 196 odst. 1 a 2: nejdelší lhůta pro rozhodnutí ve dnech od zahájení řízení nebo od odstranění vad. -/
def lhuta (jednoducha : Bool) (p : Prodlouzeni) : Nat :=
  (if jednoducha then 30 else 60) + (match p with | .zadne => 0 | .slozityPripad => 30 | .velkyPocet => 60)

/-- § 198 odst. 1: roky platnosti povolení. Úřad může určit delší dobu, nejvýš 7 let. -/
def platnost (infrastruktura : Bool) (urcena : Option Nat) : Nat :=
  let zaklad := if infrastruktura then 4 else 2
  match urcena with
  | none => zaklad
  | some r => max zaklad (min r 7)

/-- § 198 odst. 1 a 3: roky na dokončení, když stavba začala včas. `none` znamená bez omezení. -/
def naDokonceni (verejneProspesnaNeboVyhrazena : Bool) : Option Nat :=
  if verejneProspesnaNeboVyhrazena then none else some 10

/-- § 198 odst. 4: o kolik let lze platnost najednou prodloužit. -/
def prodlouzeniPlatnosti (vyhrazena : Bool) : Nat := if vyhrazena then 5 else 2

end Zakon283
