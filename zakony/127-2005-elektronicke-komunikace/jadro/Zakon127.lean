/-!
# Pokuty, předčasné ukončení smlouvy a náhrady

Zákon č. 127/2005 Sb. ve znění od 3. 12. 2026: § 118 odst. 26 (pokuty), § 63b odst. 1, 7 a 8 (doba určitá a úhrada
při předčasném ukončení), § 34 odst. 11 (paušální náhrada).

Částky jsou v celých korunách. Zda se přestupek stal, kdo je účastník a proč smlouva skončila, je vstup.
-/
namespace Zakon127

/-- § 118 odst. 26: skupiny přestupků podle písmen a), b) a c). -/
inductive Skupina | a | b | c
  deriving DecidableEq

def pevnaMez : Skupina → Nat
  | .a => 5000000
  | .b => 15000000
  | .c => 50000000

/-- Procento z čistého obratu; u písmene a) zákon žádné nestanoví. -/
def procento : Skupina → Nat
  | .a => 0
  | .b => 5
  | .c => 10

/-- Pokuta nesmí překročit vyšší z pevné částky a procenta z obratu. -/
abbrev pokutaVMezi (s : Skupina) (obrat pokuta : Nat) : Prop :=
  pokuta ≤ pevnaMez s ∨ 100 * pokuta ≤ procento s * obrat

/-- § 63b odst. 1: smlouva se spotřebitelem na dobu určitou smí trvat nejvýš 24 měsíců, jinak je na dobu neurčitou. -/
abbrev dobaUrcitaPlati (mesicu : Nat) : Prop := mesicu ≤ 24

/-- § 63b odst. 8: úhrada při ukončení z jiných důvodů. Jen když smlouva skončí do 3 měsíců, a nejvýš dvacetina zbývajících plateb. -/
abbrev uhradaVMezi (doTriMesicu : Bool) (zbyva uhrada : Nat) : Prop :=
  if doTriMesicu then 20 * uhrada ≤ zbyva else uhrada = 0

/-- § 63b odst. 7: za ponechané dotované zařízení nejvýš nižší z poměrné hodnoty zařízení a zbývající ceny služeb. -/
def uhradaZaZarizeni (pomernaHodnota zbyvaCeny : Nat) : Nat := min pomernaHodnota zbyvaCeny

/-- § 34 odst. 11: náhrada stanovená vyhláškou musí být od 100 do 1 000 Kč za den. -/
abbrev nahradaVMezi (zaDen : Nat) : Prop := 100 ≤ zaDen ∧ zaDen ≤ 1000

end Zakon127
