/-!
# Složení orgánů a hlasování

Zákon č. 131/2000 Sb., o hlavním městě Praze, ve znění od 1. 1. 2027: § 48, § 60 až 62, § 69 až 71, § 88, § 90 a § 94 až 96.

Model počítá jen s počty: kolik členů má orgán mít, kolik hlasů stačí a kdy radu nahrazuje zastupitelstvo.
Kdo je členem, zda mandát trvá a zda bylo zasedání řádně svoláno, je vstup, který musí posoudit člověk.

„Všemi členy“ model rozumí stanovený počet členů orgánu, ne počet právě obsazených míst.
-/
namespace Praha.Organy

/-- § 88 odst. 2: rozpětí počtu členů zastupitelstva městské části podle počtu obyvatel. -/
def rozpetiZMC (obyvatel : Nat) : Nat × Nat :=
  if obyvatel ≤ 500 then (5, 9)
  else if obyvatel ≤ 3000 then (7, 15)
  else if obyvatel ≤ 10000 then (11, 25)
  else if obyvatel ≤ 30000 then (15, 25)
  else if obyvatel ≤ 70000 then (25, 35)
  else (35, 45)

/-- § 88 odst. 2: stanovený počet členů leží v rozpětí. -/
abbrev pocetZMCPlatny (obyvatel clenu : Nat) : Prop :=
  (rozpetiZMC obyvatel).1 ≤ clenu ∧ clenu ≤ (rozpetiZMC obyvatel).2

/-- § 88 odst. 1: neurčí-li zastupitelstvo počet včas, volí se dolní hranice rozpětí. -/
def pocetZMCBezUrceni (obyvatel : Nat) : Nat := (rozpetiZMC obyvatel).1

/-- § 48 odst. 1: zastupitelstvo hlavního města Prahy má 55 až 70 členů. -/
abbrev pocetZHMPPlatny (clenu : Nat) : Prop := 55 ≤ clenu ∧ clenu ≤ 70

/-- § 69 odst. 1: rada hlavního města Prahy má 11 členů. -/
def pocetRadyHMP : Nat := 11

/-- § 95 odst. 1 věta druhá: rada městské části se volí, má-li zastupitelstvo aspoň 15 členů. -/
abbrev radaSeVoli (zastupitelu : Nat) : Prop := 15 ≤ zastupitelu

/-- § 95 odst. 1: rada městské části má 5 až 9 členů a nejvýše třetinu počtu členů zastupitelstva. -/
abbrev radaMCPlatna (zastupitelu radnich : Nat) : Prop :=
  radaSeVoli zastupitelu ∧ 5 ≤ radnich ∧ radnich ≤ 9 ∧ 3 * radnich ≤ zastupitelu

/-- § 62, § 70 odst. 2 a § 90: usnesení je přijato, souhlasí-li nadpoloviční většina všech členů. -/
abbrev prijato (vsech pro : Nat) : Prop := vsech < 2 * pro

/-- § 60 odst. 2: o svolání zasedání žádá alespoň třetina všech členů zastupitelstva. -/
abbrev tretina (vsech zadajicich : Nat) : Prop := vsech ≤ 3 * zadajicich

/-- § 71: rada hlavního města Prahy vykonává své funkce, má-li po nejbližším zasedání zastupitelstva
aspoň 6 členů. Jinak její funkce vykonává zastupitelstvo. -/
abbrev radaHMPVykonava (clenu : Nat) : Prop := 6 ≤ clenu

/-- § 96 odst. 1: rada městské části vykonává své funkce, má-li po nejbližším zasedání zastupitelstva
aspoň polovinu stanoveného počtu členů. Jinak její funkce vykonává zastupitelstvo. -/
abbrev radaMCVykonava (stanoveno clenu : Nat) : Prop := stanoveno ≤ 2 * clenu

end Praha.Organy
