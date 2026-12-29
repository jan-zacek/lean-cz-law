import CzechPropertyTax
open CzechPropertyTax

def emitTrace (r : Except Fault Trace) : IO Unit := do
  match r with
  | .error e => throw (IO.userError (reprStr e))
  | .ok t => IO.println s!"{t.base},{t.gross},{t.beforeIK},{t.afterIK},{t.afterShare},{t.localTenth},{t.tax}"

def main : IO Unit := do
  for t in [1:5001] do
    IO.println (String.intercalate "," ((List.range 46).map fun i => toString (scale t (5+i))))
  let opts : List (Option Nat) := [none,some 5,some 8,some 10,some 15,some 20,some 50]
  for w in opts do
   for a in opts do
    for d in opts do
     for g in opts do
      for o in opts do
       for c in [Collision.higher,.groupWins,.districtWins] do
        IO.println (resolveLocalCoeff false ⟨w,a,d,g,o,c⟩)
  for n in [1:1001] do
    let sh : Share := if n%2 == 0 then ⟨1,3,by decide,by decide⟩ else whole
    let cfg : Settings := { municipality := .prague, vkIncreased := n%4 < 2, share := sh, localCfg := {wholeMunicipality := some (5+n%46)}, exemptHaler := n%81 }
    let ik := 10+n%5
    let area := 10000 + n*13
    for g in [LandGroup.selectedAgricultural,.permanentGrassland,.commercialForest,
              .pavedAgricultural,.pavedBusiness,.buildingPlot,.unusableOtherArea,
              .otherArea,.selectedOtherArea,.builtUpAndCourtyard] do
      emitTrace (landTrace { toSettings := cfg, group := g, areasH := [area], pricePerM2Haler := 1118 } ik)
    let p := withBay area 0 {}
    let floors := [area/3+n%3,2*area/3+n%3]
    for k in [BuildingKind.house,.accessory,.recreation,.recreationalAccessory,
              .garage,.business .agriculture,.business .industry,.business .other,.other] do
      let extra := if k == .house then n else 0
      let b := Asset.building k p floors (n%2 == 1) extra
      emitTrace (buildingTrace {toSettings := cfg, first := b} 2027 ik)
    for k in [UnitKind.other,.garage,.business .agriculture,.business .industry,.business .other] do
      let u : UnitArea := {actualH := area, apartmentBuilding := true, landPart := n%3 == 0}
      let extra := if k == .other || k == .garage then n else 0
      emitTrace (buildingTrace {toSettings := cfg, first := .unit k u extra} 2027 ik)
