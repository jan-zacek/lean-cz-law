import CzechPropertyTax
open CzechPropertyTax

/-! P2 • dávkové spuštění beze změny převzatého jádra. Řádek = případ, výstup = stopa nebo chyba. -/
deriving instance Inhabited for MunicipalitySize, LandGroup, BuildingKind, UnitKind, Collision
def munis : Array MunicipalitySize := #[.upTo1k,.upTo6k,.upTo10k,.upTo25k,.upTo50k,.over50kOrStat,.prague]
def lands : Array LandGroup := #[.selectedAgricultural,.permanentGrassland,.commercialForest,.pavedAgricultural,
  .pavedBusiness,.buildingPlot,.unusableOtherArea,.otherArea,.selectedOtherArea,.builtUpAndCourtyard]
def kinds : Array BuildingKind := #[.house,.accessory,.recreation,.recreationalAccessory,.garage,
  .business .agriculture,.business .industry,.business .other,.other]
def units : Array UnitKind := #[.other,.garage,.business .agriculture,.business .industry,.business .other]
def cols : Array Collision := #[.higher,.groupWins,.districtWins]
def n (s : String) : Nat := s.toNat!
def o (s : String) : Option Nat := if s == "-" then none else some (n s)
def list (s : String) (c : Char) : List String := if s == "" then [] else s.splitOn (String.singleton c)
def mkShare (a b : Nat) : Share := if h : 0 < a ∧ a ≤ b then ⟨a,b,h.1,h.2⟩ else whole
def cfg (f : Array String) : Settings :=
  { municipality := munis[n f[1]!]!, vkIncreased := f[2]! == "1",
    localCfg := ⟨o f[3]!,o f[4]!,o f[5]!,o f[6]!,o f[7]!,cols[n f[8]!]!⟩,
    share := mkShare (n f[9]!) (n f[10]!), exemptHaler := n f[11]! }
def asset (s : String) : Asset :=
  let a := (s.splitOn ":").toArray
  if a[0]! == "B" then
    .building kinds[n a[1]!]! ⟨n a[2]!,n a[3]!,⟨a[4]! == "1",a[5]! == "1",o a[6]!⟩⟩
      ((list a[9]! '+').map n) (a[7]! == "1") (n a[8]!)
  else
    .unit units[n a[1]!]! ⟨n a[2]!,o a[3]!,o a[4]!,a[5]! == "1",a[6]! == "1",a[7]! == "1"⟩ (n a[8]!)
def show' (r : Except Fault Trace) : String := match r with
  | .error e => "E " ++ ((reprStr e).splitOn ".").getLast!
  | .ok t => s!"{t.base} {t.gross} {t.beforeIK} {t.afterIK} {t.afterShare} {t.localTenth} {t.tax}"
def run (l : String) : String :=
  let f := (l.splitOn ";").toArray
  if f[0]! == "L" then
    let plochy : List Nat := (list f[15]! '+').map n
    let s : LandSheet := { toSettings := cfg f, group := lands[n f[13]!]!, areasH := plochy, pricePerM2Haler := (n f[14]!) }
    show' (landTrace s (n f[12]!))
  else match (list f[14]! '|').map asset with
    | [] => "E prazdny"
    | a :: r => show' (buildingTrace { toSettings := cfg f, first := a, more := r } (n f[13]!) (n f[12]!))
def main (args : List String) : IO Unit := do
  let ls ← IO.FS.lines args[0]!
  let mut acc := #[]
  for l in ls do acc := acc.push (run l)
  IO.FS.writeFile args[1]! (String.intercalate "\n" acc.toList ++ "\n")
