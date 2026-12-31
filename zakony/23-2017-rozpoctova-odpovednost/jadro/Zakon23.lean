/-!
# Dluhová brzda a hranice 60 % HDP

Zákon č. 23/2017 Sb. ve znění od 29. 8. 2026: § 13 a 14 (zadlužení po odečtech a opatření od 55 %), § 15 odst. 1 (výjimky),
§ 16 (dluh nad 60 % HDP). Dluh obcí a krajů podle § 17 počítá situace hospodaření obce.

Částky mají stejnou jednotku, například miliony korun. Odečty podle § 13 odst. 1 písm. a) bodů 1 až 3 jsou vstup.
-/
namespace Zakon23

/-- § 13 a § 14: dluh po odečtech je aspoň 55 % hrubého domácího produktu. -/
abbrev brzda (dluh odecty hdp : Nat) : Prop := 55 * hdp ≤ 100 * (dluh - odecty)

/-- § 15 odst. 1: v nouzovém stavu, stavu ohrožení státu a válečném stavu se opatření neuplatní. -/
abbrev opatreniPlati (dluh odecty hdp : Nat) (krizovyStav : Bool) : Prop := brzda dluh odecty hdp ∧ krizovyStav = false

/-- § 16: dluh bez odečtů je víc než 60 % hrubého domácího produktu. -/
abbrev nadSedesat (dluh hdp : Nat) : Prop := 60 * hdp < 100 * dluh

/-- § 14: opatření začínají prvním dnem druhého měsíce po dni vyhlášení. Vrací rok a měsíc. -/
def zacatek (rok mesic : Nat) : Nat × Nat := if mesic ≤ 10 then (rok, mesic + 2) else (rok + 1, mesic - 10)

end Zakon23
