/-!
# Odvod, penále a číselné meze územních rozpočtů

Zákon č. 250/2000 Sb. ve znění od 1. 1. 2027: § 22 odst. 7, 8 a 13 (odvod a penále za porušení rozpočtové kázně),
§ 13 odst. 4 (provizorium při dluhové brzdě), § 10d odst. 1 (zveřejnění smlouvy o dotaci), § 32 odst. 1 (fond odměn).

Částky jsou v celých korunách. Penále je v desetitisícinách koruny, aby 0,4 promile vyšlo bez zaokrouhlení:
zákon zaokrouhlení neupravuje. Zda byla kázeň porušena, jak vysoký je odvod a zda platí výjimka, je vstup.
-/
namespace Zakon250

/-- § 22 odst. 7: odvod do 1 000 Kč za všechna porušení u téže dotace se neuloží. -/
abbrev odvodSeUlozi (odvod : Nat) : Prop := 1000 < odvod

/-- § 22 odst. 8: 0,4 promile z odvodu za každý den prodlení, nejvýš do výše odvodu. V desetitisícinách koruny. -/
def penale (odvod dni : Nat) : Nat := min (4 * odvod * dni) (10000 * odvod)

/-- § 22 odst. 8, poslední věta: penále do 1 000 Kč se neuloží. -/
abbrev penaleSeUlozi (odvod dni : Nat) : Prop := 1000 * 10000 < penale odvod dni

/-- § 22 odst. 13: poslední kalendářní rok, ve kterém lze odvod a penále uložit. -/
def posledniRokUlozeni (rokPoruseni : Nat) : Nat := rokPoruseni + 10

/-- § 13 odst. 4: při opatřeních podle zákona o rozpočtové odpovědnosti jsou měsíční výdaje nejvýš dvanáctina loňského rozpočtu. -/
abbrev mesicniVydajeVMezi (lonskyRozpocet mesicne : Nat) : Prop := 12 * mesicne ≤ lonskyRozpocet

/-- § 10d odst. 1: smlouva o dotaci do 50 000 Kč se nezveřejňuje. -/
abbrev smlouvaSeZverejni (dotace : Nat) : Prop := 50000 < dotace

/-- § 32 odst. 1: nejvyšší příděl do fondu odměn, v desetinách koruny: 20 % zlepšeného výsledku, nejvýš 10 % objemu platů. -/
def fondOdmen (vysledek platy : Nat) : Nat := min (2 * vysledek) platy

end Zakon250
