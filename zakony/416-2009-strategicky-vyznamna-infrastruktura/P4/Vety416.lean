import Zakon416
/-! # Věty o kupní ceně a o cestě k vyvlastnění -/
namespace Zakon416.Vety

/-- Skok, který ze zákona plyne: vlastník obyčejného pozemku dostane víc než vlastník stavebního, jakmile je cena podle posudku
aspoň nad třemi šestnáctinami (18,75 %) ceny stavebního pozemku. -/
theorem kdy_je_pole_drazsi (p s : Nat) :
    kupniCena .stavebniPozemekNeboStavba s < kupniCena .pozemek p ↔ 3 * s < 16 * p := Iff.rfl

/-- Příklad: pozemek za 1 000 000 Kč. Nestavební se vykoupí za 8 000 000 Kč, stavební za 1 500 000 Kč. -/
theorem priklad : kupniCena .pozemek 1000000 = 2 * 8000000 ∧ kupniCena .stavebniPozemekNeboStavba 1000000 = 2 * 1500000 := by decide

/-- Při stejném posudku dostane vlastník nestavebního pozemku vždy víc než pětinásobek. -/
theorem pomer (x : Nat) : 3 * kupniCena .pozemek x = 16 * kupniCena .stavebniPozemekNeboStavba x := by
  simp only [kupniCena]; omega

/-- Kdo začne jednat do 31 dnů od doručení návrhu, o žádost o vyvlastnění se tím nezdrží. -/
theorem jednani_nezdrzi (d j : Nat) (h : j ≤ d + 31) : zadostNejdrive d j = d + 61 := by
  unfold zadostNejdrive; omega

/-- Později zahájené jednání posouvá žádost den za den. -/
theorem pozdni_jednani (d j : Nat) (h : d + 31 ≤ j) : zadostNejdrive d j = j + 30 := by
  unfold zadostNejdrive; omega

end Zakon416.Vety
