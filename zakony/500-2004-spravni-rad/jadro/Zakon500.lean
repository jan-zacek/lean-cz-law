import Zakon245
/-!
# Počítání lhůt ve správním řízení

Zákon č. 500/2004 Sb. ve znění od 1. 7. 2025: § 40 odst. 1 (počítání času), § 71 odst. 3 (lhůta pro rozhodnutí),
§ 83 a § 84 odst. 1 (odvolací lhůta), § 88 odst. 1 (předání spisu), § 96 odst. 1 (zahájení přezkumu).

Den je pořadové číslo ze zákona o svátcích. Vstupem je den, kdy nastala rozhodná skutečnost.
-/
namespace Zakon500
open Zakon245

/-- § 40 odst. 1 písm. c): konec lhůty v sobotu, neděli nebo svátek se posouvá na nejbližší příští pracovní den. -/
def posun (n : Nat) : Nat := odDne pracovni n 7

/-- § 40 odst. 1 písm. a): den rozhodné skutečnosti se nepočítá. -/
def dny (od n : Nat) : Nat := od + n

def prestupny (r : Nat) : Bool := (r % 4 == 0 && r % 100 != 0) || r % 400 == 0

def dnuVMesici (r m : Nat) : Nat :=
  if m = 2 then (if prestupny r then 29 else 28) else if m = 4 ∨ m = 6 ∨ m = 9 ∨ m = 11 then 30 else 31

/-- § 40 odst. 1 písm. b): stejně označený den, a když v měsíci není, poslední den měsíce. -/
def mesice (od n : Nat) : Nat :=
  let d := datum od
  let i := d.mesic - 1 + n
  let r := d.rok + i / 12
  let m := i % 12 + 1
  cislo ⟨r, m, min d.den (dnuVMesici r m)⟩

/-- § 71 odst. 3: 30 dnů od zahájení, a až 30 dnů navíc podle písmene a). Dobu podle písmene b) zákon neomezuje. -/
def rozhodnout (zahajeni pridano : Nat) : Nat := posun (dny zahajeni (30 + min pridano 30))

/-- § 83 odst. 1: odvolání do 15 dnů od oznámení. -/
def odvolani (oznameni : Nat) : Nat := posun (dny oznameni 15)

/-- § 83 odst. 2: při vadném poučení 15 dnů od oznámení opravy, nejpozději 90 dnů od oznámení rozhodnutí. -/
def odvolaniVadnePouceni (oznameni : Nat) : Option Nat → Nat
  | some oprava => posun (min (dny oprava 15) (dny oznameni 90))
  | none => posun (dny oznameni 90)

/-- § 84 odst. 1: opomenutý účastník 30 dnů od chvíle, kdy se dozvěděl, nejpozději rok od oznámení poslednímu z ostatních. -/
def odvolaniOpomenuteho (dozvedel posledni : Nat) : Nat := posun (min (dny dozvedel 30) (mesice posledni 12))

/-- § 88 odst. 1: předání spisu do 30 dnů, u opožděného nebo nepřípustného odvolání do 10 dnů. -/
def predaniSpisu (doruceno : Nat) (opozdene : Bool) : Nat := posun (dny doruceno (if opozdene then 10 else 30))

/-- § 96 odst. 1: přezkum do 2 měsíců od zjištění důvodu, nejpozději rok od právní moci. -/
def prezkum (zjisteni pravniMoc : Nat) : Nat := posun (min (mesice zjisteni 2) (mesice pravniMoc 12))

end Zakon500
