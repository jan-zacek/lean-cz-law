/-!
# Meze, koeficienty a lhůty daně z přidané hodnoty

Zákon č. 235/2004 Sb. ve znění od 1. 1. 2027: § 6 odst. 1 a 2 (kdy se osoba stane plátcem), § 37 a § 47 odst. 1 (výpočet daně),
§ 46 odst. 1 písm. i) (drobná nedobytná pohledávka), § 74b odst. 3 (oprava odpočtu dlužníka), § 75 odst. 3 a 5 (poměrný koeficient),
§ 76 odst. 3 a 5 (koeficient pro krácení odpočtu), § 78 odst. 3, § 78a a § 78d odst. 2 (úprava odpočtu), § 101b odst. 4 (přiznání za zemřelého),
§ 101h odst. 1 a 2 (pokuty za kontrolní hlášení).

Zda jde o zdanitelné plnění, do které sazby patří, co se počítá do obratu a do koeficientu, posuzuje člověk. Do modelu to vstupuje hotové.
-/
namespace Zakon235

/-- Procentní podíl zaokrouhlený na celé procento nahoru (§ 75 odst. 3 a § 76 odst. 3). Celek musí být kladný. -/
def procentoNahoru (cast celek : Nat) : Nat := (100 * cast + celek - 1) / celek

/-- § 6 odst. 1 a 2: 0 = plátcem se nestane, 1 = od 1. ledna dalšího roku, 2 = den po překročení 2 000 000 Kč, 3 = den po překročení 2 536 500 Kč.
Vstup `hned` říká, že to osoba sdělila ve včas podané přihlášce. -/
def platcemOd (obrat : Nat) (hned : Bool) : Nat :=
  if obrat ≤ 2000000 then 0 else if hned then 2 else if 2536500 < obrat then 3 else 1

/-- § 37 písm. a): daň ze základu, v setinách jednotky, ve které je zapsaný základ. -/
def danZeZakladu (sazba zaklad : Nat) : Nat := sazba * zaklad

/-- § 37 písm. b): daň z úplaty včetně daně jako rozdíl úplaty a jejího podílu koeficientem 1,21 nebo 1,12. Celá část, zákon zaokrouhlení neurčuje. -/
def danZUplaty (sazba uplata : Nat) : Nat := uplata * sazba / (100 + sazba)

/-- § 46 odst. 1 písm. i) body 1 až 3: číselné podmínky pro drobnou pohledávku. `souhrn` jsou opravené pohledávky za dlužníkem v kalendářním roce i s touto. -/
abbrev drobnaPohledavka (castka mesicuPoSplatnosti souhrn vyzev : Nat) : Prop :=
  castka ≤ 20000 ∧ 3 ≤ mesicuPoSplatnosti ∧ souhrn ≤ 100000 ∧ 2 ≤ vyzev

/-- § 74b odst. 3: měsíc, do jehož konce musí dlužník zaplatit, aby nesnižoval odpočet. Měsíce se číslují průběžně, leden má zbytek 0 po dělení dvanácti. -/
def zaplatitDoMesice (splatnost : Nat) (ctvrtletni : Bool) : Nat :=
  if ctvrtletni then (splatnost + 3) / 3 * 3 + 2 else splatnost + 3

/-- § 75 odst. 5: odhadnutý poměrný koeficient se opravuje, jen když se od skutečného liší o víc než 10 procentních bodů. -/
abbrev odhadSeOpravi (odhad skutecny : Nat) : Prop := odhad + 10 < skutecny ∨ skutecny + 10 < odhad

/-- § 76 odst. 3 a 5: koeficient v procentech. `s` je součet plnění s nárokem na odpočet, `bez` součet osvobozených plnění bez nároku.
Oba mohou být po opravách a dobropisech záporné. `none` znamená, že zákon koeficient neurčuje. -/
def koeficient (s bez : Int) : Option Nat :=
  if 0 < s + bez ∧ s ≤ 0 then some 0
  else if s + bez ≤ 0 ∧ 0 ≤ s then some 100
  else if s + bez = 0 then none
  else if 95 ≤ procentoNahoru s.natAbs (s + bez).natAbs then some 100
  else some (procentoNahoru s.natAbs (s + bez).natAbs)

/-- § 78 odst. 3: lhůta pro úpravu odpočtu v letech. -/
def lhutaUpravy (nemovitost : Bool) : Nat := if nemovitost then 10 else 5

/-- § 78a odst. 1 a 3: roční úprava odpočtu v tisícinách koruny, kladná ve prospěch plátce. Rozdíl ukazatelů do 10 procentních bodů se neupravuje. -/
def rocniUprava (nemovitost : Bool) (dan puvodni novy : Nat) : Int :=
  if odhadSeOpravi puvodni novy then (dan : Int) * ((novy : Int) - puvodni) * (10 / lhutaUpravy nemovitost : Nat) else 0

/-- § 78d odst. 2: jednorázová úprava při prodeji. `rok` je pořadí roku ve lhůtě, rok pořízení je první a rok prodeje se počítá. -/
def jednorazovaUprava (nemovitost : Bool) (dan puvodni novy rok : Nat) : Int :=
  rocniUprava nemovitost dan puvodni novy * (lhutaUpravy nemovitost + 1 - rok : Nat)

/-- § 101h odst. 1 a 2: pokuta za kontrolní hlášení podle písmene a) až d) = 1 až 4. `polovicni` jsou okolnosti z odstavce 2, `vyloucena` prominutí ze zákona podle § 101j. -/
def pokuta (pismeno : Nat) (polovicni vyloucena : Bool) : Nat :=
  if vyloucena && pismeno ≤ 2 then 0
  else match pismeno with
    | 1 => 1000
    | 2 => if polovicni then 5000 else 10000
    | 3 => if polovicni then 15000 else 30000
    | 4 => if polovicni then 25000 else 50000
    | _ => 0

/-- Délka měsíce 1 až 15, kde 13 až 15 je leden až březen dalšího roku. `p` a `q` říkají, zda je letošní a příští rok přestupný. -/
def delka (p q : Bool) (m : Nat) : Nat :=
  if m = 2 then (if p then 29 else 28) else if m = 14 then (if q then 29 else 28)
  else if m = 4 ∨ m = 6 ∨ m = 9 ∨ m = 11 then 30 else 31

/-- Pořadí dne od začátku roku. -/
def poradi (p q : Bool) (m d : Nat) : Nat := ((List.range (m - 1)).map (fun i => delka p q (i + 1))).sum + d

/-- § 101b odst. 4 písm. a): konec lhůty 3 měsíců ode dne smrti. Končí dnem stejného čísla, případně posledním dnem měsíce. Posun kvůli víkendu model nepočítá. -/
def konecA (p q : Bool) (m d : Nat) : Nat := poradi p q (m + 3) (min d (delka p q (m + 3)))

/-- § 101b odst. 4 písm. b): 25. den po skončení čtvrtletí, ve kterém došlo ke smrti. -/
def konecB (p q : Bool) (m : Nat) : Nat := poradi p q ((m - 1) / 3 * 3 + 4) 25

/-- § 101b odst. 4 písm. b), podmínka: od konce lhůty podle písmene a) do 25. dne po čtvrtletí uplynulo méně než 25 dnů. Když lhůta podle písmene b) skončí dřív, je rozdíl záporný a podmínka se bere jako splněná. To je výklad, text o tom mlčí. -/
abbrev podminkaB (p q : Bool) (m d : Nat) : Prop := (konecB p q m : Int) - konecA p q m d < 25

end Zakon235
