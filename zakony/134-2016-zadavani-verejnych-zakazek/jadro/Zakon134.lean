/-!
# Kauce, jistota a lhůty obrany dodavatele

Zákon č. 134/2016 Sb. ve znění od 1. 1. 2027: § 255 odst. 1, 2 a 4 (kauce), § 41 odst. 2 (jistota),
§ 245 odst. 1 a § 251 odst. 2 a 3 (rozhodnutí o námitkách a návrh Úřadu).
Režim zakázky podle hodnoty a změny smlouvy počítá situace zadání veřejné zakázky.

Cena je v celých korunách, kauce v haléřích, takže 1 % ceny vyjde bez zaokrouhlení. Lhůty jsou v kalendářních dnech
bez posunu na pracovní den.
-/
namespace Zakon134

/-- § 255 odst. 1 a 2: čeho se návrh týká. U zakázky je základem nabídková cena, u koncese uveřejněná předpokládaná hodnota. -/
inductive Navrh
  | zaklad (kc : Nat)
  | bezZakladu
  | zakazPlneni

/-- § 255 odst. 1 a 2: kauce v haléřích. -/
def kauce : Navrh → Nat
  | .zaklad kc => min (max kc 5000000) 1000000000
  | .bezZakladu => 10000000
  | .zakazPlneni => 20000000

/-- § 255 odst. 4: co propadne při zpětvzetí před rozhodnutím ve věci. V setinách haléře. -/
def propadne (n : Navrh) : Nat := max (35 * kauce n) (100 * 3000000)

/-- § 41 odst. 2: jistota nejvýš 2 % předpokládané hodnoty, s elektronickou aukcí 5 %. -/
abbrev jistotaVMezi (aukce : Bool) (hodnota jistota : Nat) : Prop :=
  100 * jistota ≤ (if aukce then 5 else 2) * hodnota

/-- § 245 odst. 1: poslední den, kdy zadavatel odešle rozhodnutí o námitkách, počítáno ode dne odeslání námitek. -/
def rozhodnutiDo (doruceniPo : Nat) : Nat := doruceniPo + 15

/-- § 251 odst. 2 a 3: poslední den pro návrh Úřadu, počítáno ode dne odeslání námitek. Vstupem je den doručení rozhodnutí, bylo-li nějaké. -/
def navrhDo : Option Nat → Nat
  | some rozhodnutiDoruceno => rozhodnutiDoruceno + 10
  | none => 25

/-- Kolik dnů zbývá na návrh, když zadavatel do konce své lhůty nerozhodl. -/
def zbyvaPriNecinnosti (doruceniPo : Nat) : Nat := navrhDo none - rozhodnutiDo doruceniPo

end Zakon134
