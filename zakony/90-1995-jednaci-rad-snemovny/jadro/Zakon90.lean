/-!
# Obsazení výborů, většiny a lhůta výboru v Poslanecké sněmovně

Zákon č. 90/1995 Sb. ve znění od 15. 9. 2026: příloha č. 2 čl. 5 bod 5 (výbory podle zásady poměrného zastoupení),
§ 70 odst. 1 až 4 (schopnost usnášet se a potřebné většiny), § 91 odst. 1 až 3 (lhůta výboru).

Vstupem jsou počty členů klubů v pořadí, v jakém jsou zadané. Zákon počítá s 200 poslanci.
-/
namespace Zakon90

/-- čl. 5 bod 5 písm. a) a b): volební číslo je 200 / (míst + 1), klub dostane celou část podílu. -/
def podil (mist clenu : Nat) : Nat := clenu * (mist + 1) / 200

/-- Zbytek při dělení volebním číslem, vynásobený číslem míst + 1, aby byl celý. Pořadí zbytků se tím nemění. -/
def zbytek (mist clenu : Nat) : Nat := clenu * (mist + 1) % 200

/-- Kolik míst připadne při prvním dělení. -/
def rozdeleno (mist : Nat) (kluby : List Nat) : Nat := (kluby.map (podil mist)).sum

/-- Klub `a` má přednost před klubem `b`: větší zbytek, při shodě víc členů. -/
def prednost (mist a b : Nat) : Bool :=
  decide (zbytek mist b < zbytek mist a ∨ zbytek mist a = zbytek mist b ∧ b < a)

/-- čl. 5 bod 5 písm. c): kolik míst má klub po rozdělení zbylých míst. `none`, když shoda nedovolí rozhodnout. -/
def sPridelem (mist zbyva : Nat) (kluby : List Nat) (c : Nat) : Option Nat :=
  let pred := (kluby.filter (prednost mist · c)).length
  let stejne := (kluby.filter (· == c)).length
  if pred + stejne ≤ zbyva then some (podil mist c + 1)
  else if zbyva ≤ pred then some (podil mist c)
  else none

/-- čl. 5 bod 5 písm. a) až c). Jedno přebývající místo se odečte klubu s nejmenším zbytkem; má-li ho víc klubů, nelze rozhodnout. -/
def rozdel (mist : Nat) (kluby : List Nat) : Option (List Nat) :=
  let r := rozdeleno mist kluby
  if mist < r then
    let nejmensi := kluby.filter fun c => kluby.all fun x => decide (zbytek mist c ≤ zbytek mist x)
    if r = mist + 1 ∧ nejmensi.length = 1 then
      some (kluby.map fun c => if nejmensi.contains c then podil mist c - 1 else podil mist c)
    else none
  else if kluby.length < mist - r then none
  else kluby.mapM (sPridelem mist (mist - r) kluby)

/-- čl. 5 bod 5 písm. d): když nelze rozhodnout, přidá se jedno místo a počítá se znovu. Nejvýš `pokusu` krát. -/
def ustav (kluby : List Nat) : Nat → Nat → Option (Nat × List Nat)
  | 0, _ => none
  | pokusu + 1, mist => match rozdel mist kluby with
    | some v => some (mist, v)
    | none => ustav kluby pokusu (mist + 1)

/-- § 70 odst. 1: Sněmovna je způsobilá se usnášet za přítomnosti třetiny všech poslanců. -/
abbrev schopna (pritomno : Nat) : Prop := 200 ≤ 3 * pritomno

/-- § 70 odst. 2: usnesení potřebuje nadpoloviční většinu přítomných. -/
abbrev prijatoBezne (pritomno pro : Nat) : Prop := schopna pritomno ∧ pritomno < 2 * pro

/-- § 70 odst. 4: nadpoloviční většina všech poslanců, například u zákona zamítnutého Senátem. -/
abbrev prijatoVsemi (pro : Nat) : Prop := 200 < 2 * pro

/-- § 70 odst. 3: třípětinová většina všech poslanců, například u ústavního zákona. -/
abbrev prijatoUstavni (pro : Nat) : Prop := 3 * 200 ≤ 5 * pro

/-- § 91 odst. 2: zkrácení lhůty výboru o víc než 30 dnů nelze, vznesou-li námitku dva kluby nebo 50 poslanců. -/
abbrev lzeZkratit (o : Nat) (namitka : Bool) : Prop := o ≤ 60 ∧ (o ≤ 30 ∨ namitka = false)

/-- § 91 odst. 3: prodloužení o víc než 20 dnů jen se souhlasem navrhovatele, zkrácenou lhůtu prodloužit nelze. -/
abbrev lzeProdlouzit (o : Nat) (souhlas zkracena : Bool) : Prop := zkracena = false ∧ (o ≤ 20 ∨ souhlas = true)

end Zakon90
