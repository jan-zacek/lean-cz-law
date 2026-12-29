import CzechPropertyTax
open CzechPropertyTax

/-- Argument = výměra bytu v setinách m². Praha 4, s podílem na pozemku.
Další argument = simulovaný místní koeficient v desetinách. -/
def main (args : List String) : IO Unit := do
  let some area := (args[0]?.getD "8200").toNat?
    | throw (IO.userError "Výměra musí být celé číslo v setinách m².")
  let some coeff := (args[1]?.getD "15").toNat?
    | throw (IO.userError "MK musí být celé číslo v desetinách.")
  let sheet : BuildingSheet := { flat area .prague with
    localCfg := {wholeMunicipality := some coeff} }
  match assess2027 { buildings := [("Praha 4",sheet)] } with
  | .error e => throw (IO.userError (reprStr e))
  | .ok result =>
    for (name,t) in result.structures do
      IO.println s!"{name} • základ {t.base} m² • před úpravami {t.gross} Kč"
      IO.println s!"Po IK {t.afterIK} Kč • po podílu {t.afterShare} Kč • MK {t.localTenth}/10"
    IO.println s!"Stanoveno {result.assessed} Kč • předepsáno {result.prescribed} Kč"
    for (due,h) in result.payments do
      let date := match due with
        | .may31 => "31. 5."
        | .august31 => "31. 8."
        | .november30 => "30. 11."
      IO.println s!"Splatnost {date} 2027 • {h/100} Kč a {h%100} hal."
