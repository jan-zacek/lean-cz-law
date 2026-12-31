/-!
# Odvod, penále, provizorium a rezerva státního rozpočtu

Zákon č. 218/2000 Sb. ve znění od 1. 1. 2027: § 44a odst. 6, 9 a 10 (odvod a penále za porušení rozpočtové kázně),
§ 9 odst. 3 (provizorium), § 27 odst. 1 (vládní rozpočtová rezerva), § 31 odst. 1 a 4 (překročení výdajů o 10 %).

Částky jsou v celých korunách, penále v desetitisícinách koruny. Zda byla kázeň porušena, je vstup.
-/
namespace Zakon218

/-- § 44a odst. 6: odvod do 1 000 Kč v souhrnu u jedné dotace se neuloží. -/
abbrev odvodSeUlozi (odvod : Nat) : Prop := 1000 < odvod

/-- § 44a odst. 9: odvod není vyšší než dotace vyplacená ke dni porušení. -/
def odvodNejvys (vyplaceno odvod : Nat) : Nat := min odvod vyplaceno

/-- § 44a odst. 10: 0,4 promile z odvodu za každý den prodlení, nejvýš do výše odvodu. V desetitisícinách koruny. -/
def penale (odvod dni : Nat) : Nat := min (4 * odvod * dni) (10000 * odvod)

/-- § 44a odst. 10, poslední věta: penále do 500 Kč se nevyměří. -/
abbrev penaleSeVymeri (odvod dni : Nat) : Prop := 500 * 10000 < penale odvod dni

/-- § 9 odst. 3: měsíční ukazatel je nejvýš dvanáctina posledního rozpočtu a ukazatele se sčítají. -/
abbrev provizoriumVMezi (rozpocet mesicu cerpano : Nat) : Prop := 12 * cerpano ≤ mesicu * rozpocet

/-- § 27 odst. 1: rezerva je nejméně 0,3 % výdajů státního rozpočtu. -/
abbrev rezervaStaci (vydaje rezerva : Nat) : Prop := 3 * vydaje ≤ 1000 * rezerva

/-- § 31 odst. 1: překročení výdajů nejvýš o 10 % základu. V desetinách koruny, takže se rovná základu. -/
def prekroceni (zaklad : Nat) : Nat := zaklad

/-- § 31 odst. 4, první výklad: základem je celý poslední schválený rozpočet. V 120tinách koruny. -/
def vykladCelyRozpocet (rozpocet : Nat) : Nat := 12 * prekroceni rozpocet

/-- § 31 odst. 4, druhý výklad: základem je součet měsíčních ukazatelů provizoria. V 120tinách koruny. -/
def vykladMesicniUkazatele (rozpocet mesicu : Nat) : Nat := mesicu * prekroceni rozpocet

end Zakon218
