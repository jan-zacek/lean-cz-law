/-!
# Cena pozemku a cesta k vyvlastnění

Zákon č. 416/2009 Sb. ve znění od 1. 1. 2027: § 3b odst. 1, 4 a 5 (kupní cena, platnost posudku, věcné břemeno),
§ 3 odst. 6 (kdy lze podat žádost o vyvlastnění). Lhůtu podle § 2i počítá situace výstavba sítí.

Cena podle posudku je v korunách, kupní cena v polovinách koruny, aby koeficient 1,5 vyšel bez zaokrouhlení.
Druh pozemku a to, zda jde o stavbu dopravní infrastruktury, je vstup: na sítě a energetiku se § 3b nevztahuje (odst. 9).
-/
namespace Zakon416

/-- § 3b odst. 1: co se kupuje. -/
inductive Vec | pozemek | stavebniPozemekNeboStavba
  deriving DecidableEq

/-- § 3b odst. 1: osminásobek, u stavebního pozemku a stavby jedenapůlnásobek. V polovinách koruny. -/
def kupniCena : Vec → Nat → Nat
  | .pozemek, posudek => 16 * posudek
  | .stavebniPozemekNeboStavba, posudek => 3 * posudek

/-- § 3b odst. 4: kolik let lze cenu z posudku použít. -/
def platnostPosudku : Vec → Nat
  | .pozemek => 3
  | .stavebniPozemekNeboStavba => 1

/-- § 3b odst. 5: úplata za věcné břemeno nebo právo stavby v korunách. Při nesouhlasu se počítá podle odstavce 1. -/
def vecneBremeno : Nat := 10000

/-- § 3 odst. 6: první den, kdy lze žádat o vyvlastnění. Musí uplynout 60 dnů od doručení návrhu a 30 dnů od pokusu o jednání. -/
def zadostNejdrive (doruceniNavrhu jednani : Nat) : Nat := max (doruceniNavrhu + 61) (jednani + 30)

end Zakon416
