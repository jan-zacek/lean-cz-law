/-!
# Pokuty, promlčení a čekací doby v zeměměřictví

Zákon č. 200/1994 Sb. ve znění od 1. 1. 2027: § 17a odst. 4 až 6 a § 17b odst. 3 a 5 (pokuty a promlčení),
§ 16g odst. 3 a § 16i odst. 4 a 5 (kdy lze znovu žádat o autorizaci).

Zda se přestupek stal a kdo ho spáchal, je vstup.
-/
namespace Zakon200

/-- Skupiny přestupků podle toho, jakou pokutu a promlčení pro ně zákon stanoví. -/
inductive Skupina
  /-- § 17a odst. 1 a 2 -/ | obecny
  /-- § 17a odst. 3 -/ | udajeOSiti
  /-- § 17b odst. 1 a 2 -/ | odborny
  deriving DecidableEq

/-- Zda pokuta nepřekročí nejvyšší výši. U údajů o síti platí vyšší z 10 milionů Kč a 5 % čistého obratu. -/
def pokutaVMezi (s : Skupina) (podnikatel : Bool) (obrat pokuta : Nat) : Bool :=
  match s with
  | .obecny => decide (pokuta ≤ if podnikatel then 250000 else 25000)
  | .udajeOSiti => decide (pokuta ≤ 10000000 ∨ 100 * pokuta ≤ 5 * obrat)
  | .odborny => decide (pokuta ≤ 250000)

/-- Po kolika letech od spáchání odpovědnost zanikne, a po kolika nejpozději, byla-li doba přerušena. -/
def promlceni : Skupina → Nat × Nat
  | .odborny => (5, 8)
  | _ => (3, 5)

/-- Proč uchazeč autorizaci nemá. -/
inductive Duvod | dvakratNeuspel | disciplinarni | opakovanyPrestupek
  deriving DecidableEq

/-- Kolik let musí uplynout, než lze znovu žádat. -/
def cekaciDoba : Duvod → Nat
  | .dvakratNeuspel => 2
  | .disciplinarni => 3
  | .opakovanyPrestupek => 5

end Zakon200
