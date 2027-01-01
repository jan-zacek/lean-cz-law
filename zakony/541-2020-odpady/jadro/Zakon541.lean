/-!
# Poplatek za skládkování, rezerva, finanční záruka a pokuty zákona o odpadech

Zákon č. 541/2020 Sb. ve znění od 1. 1. 2027: § 105 odst. 2, § 106 až 108 a § 110 s přílohou č. 9 (poplatek za ukládání odpadů na skládku
a jeho rozdělení), § 157 s přílohou č. 12 (nižší sazba pro komunální odpad obce), § 42 odst. 6 (rezerva), § 59 odst. 3 (cíl třídění),
§ 90 (odborná osoba a školení), § 95 odst. 3 (roční hlášení), příloha č. 8 (finanční záruka), § 117 až 124 (přestupky, pokuty a úřady)
a § 142 odst. 2 a 3 (stanovisko inspekce a domněnka).

Do kterého dílčího základu odpad patří, zda je nebezpečný, komunální nebo využitelný, posuzuje člověk. Do modelu to vstupuje hotové.
Hmotnost je v kilogramech a sazba v korunách za tunu, poplatek proto vychází v tisícinách koruny. Zákon zaokrouhlení poplatku neurčuje.
-/
namespace Zakon541

/-- Dílčí základy poplatku podle § 106 odst. 1 písm. a) až e) a § 157 odst. 3. -/
inductive Druh | vyuzitelny | nebezpecny | technologicky | sanacni | zbytkovy | komunalni
  deriving DecidableEq, Repr

/-- Hodnota pro rok z řady, která začíná rokem 2021 a jejíž poslední sloupec platí i pro všechny další roky. -/
def proRok (rada : List Nat) (rok : Nat) : Nat := rada.getD (min (rok - 2021) (rada.length - 1)) 0

/-- Příloha č. 9 bod 1 a § 157 odst. 4: sazba v Kč za tunu. Nižší sazba pro komunální odpad platí jen do roku 2029, to hlídá `zarazeno`. -/
def sazba (d : Druh) (rok : Nat) : Nat := proRok (match d with
  | .vyuzitelny => [800, 900, 1000, 1250, 1500, 1600, 1700, 1800, 1850, 1850]
  | .zbytkovy => [500, 500, 500, 500, 500, 600, 600, 700, 700, 800]
  | .nebezpecny => [2000] | .technologicky => [45] | .sanacni => [1000] | .komunalni => [500]) rok

/-- Příloha č. 9 bod 2, § 110 odst. 2 a § 157 odst. 5: procento výnosu pro obec, na jejímž území skládka je. Zbytek patří Státnímu fondu životního prostředí. -/
def podilObce (d : Druh) (rok : Nat) : Nat := proRok (match d with
  | .vyuzitelny => [60, 50, 45, 36, 28, 26, 24, 22, 20, 20]
  | .zbytkovy | .komunalni => [80, 75, 75, 75, 75, 60, 60, 50, 50, 40]
  | .nebezpecny => [50] | .technologicky | .sanacni => [100]) rok

/-- § 108: poplatek jako součet dílčích poplatků, v tisícinách koruny. -/
def poplatek (rok : Nat) (zaklady : List (Druh × Nat)) : Nat := (zaklady.map fun (d, kg) => sazba d rok * kg).sum

/-- § 110: část výnosu pro obec se skládkou, ve stotisícinách koruny. -/
def vynosObce (rok : Nat) (zaklady : List (Druh × Nat)) : Nat := (zaklady.map fun (d, kg) => podilObce d rok * (sazba d rok * kg)).sum

/-- § 110: část výnosu pro Státní fond životního prostředí, ve stotisícinách koruny. -/
def vynosFondu (rok : Nat) (zaklady : List (Druh × Nat)) : Nat := (zaklady.map fun (d, kg) => (100 - podilObce d rok) * (sazba d rok * kg)).sum

/-- § 105 odst. 2: technologický materiál, který je osvobozený, ve čtvrtinách kilogramu. Mez je 25 % hmotnosti všech odpadů uložených ve čtvrtletí, materiál v to počítaje. -/
def osvobozenoCtvrtin (material celkem : Nat) : Nat := min (4 * material) celkem

/-- Poplatek za technologický materiál ze dvou dílčích základů, když se z prvního osvobodí `ea` a z druhého `eb` kilogramů. Které tuny to mají být, zákon neříká. -/
def poplatekMaterialu (rok : Nat) (da db : Druh) (a b ea eb : Nat) : Nat := sazba da rok * (a - ea) + sazba db rok * (b - eb)

/-- Příloha č. 12 bod 1: kilogramy na obyvatele, na které se ještě vztahuje nižší sazba. Od roku 2030 žádné. -/
def kgNaObyvatele (rok : Nat) : Nat := [200, 190, 180, 170, 160, 150, 140, 130, 120].getD (rok - 2021) 0

/-- Příloha č. 12 bod 1: roční množství pro obec v kilogramech. -/
def limitObce (rok obyvatel : Nat) : Nat := kgNaObyvatele rok * obyvatel

/-- § 157 odst. 1: kolik z nově uloženého odpadu obce se zařadí do nižší sazby, když od začátku roku už uložila `dosud`. -/
def zarazeno (limit dosud nove : Nat) : Nat := min nove (limit - dosud)

/-- § 157: poplatek za využitelný komunální odpad obce, v tisícinách koruny. -/
def poplatekZaObec (rok limit dosud nove : Nat) : Nat :=
  sazba .komunalni rok * zarazeno limit dosud nove + sazba .vyuzitelny rok * (nove - zarazeno limit dosud nove)

/-- Příloha č. 12 bod 3: počet obyvatel obce po oddělení části, celá část. `o` je počet obyvatel původní obce, `tp` a `tpDruhe` přihlášení k trvalému pobytu.
Vzorec v úplném znění má místo písmene O číslici 0, tady se počítá podle vysvětlivky pod ním. -/
def obyvatelPoOddeleni (o tp tpDruhe : Nat) : Nat := o * tp / (tp + tpDruhe)

/-- Vlastnosti odpadu, podle kterých ho § 106 odst. 1 řadí do dílčích základů. -/
structure Odpad where
  nebezpecny : Bool
  azbest : Bool
  /-- vymezený v § 40 odst. 1, tedy výhřevný, biologicky nestabilní nebo účelně recyklovatelný -/
  podle40 : Bool
  /-- vybraný technologický odpad podle § 106 odst. 2 a vyhlášky -/
  technologicky : Bool
  /-- ze sanace ekologické zátěže hrazené z veřejných prostředků -/
  sanacni : Bool
  deriving DecidableEq, Repr

/-- § 106 odst. 1 čtený doslova: všechny dílčí základy, jejichž popisu odpad odpovídá. -/
def doslova (o : Odpad) : List Druh :=
  let a := o.podle40; let b := o.nebezpecny && !o.azbest && !(o.nebezpecny && o.sanacni)
  let c := o.technologicky; let d := o.nebezpecny && o.sanacni
  (if a then [.vyuzitelny] else []) ++ (if b then [.nebezpecny] else []) ++ (if c then [.technologicky] else []) ++
  (if d then [.sanacni] else []) ++ (if !(a || b || c || d) || o.azbest then [.zbytkovy] else [])

/-- § 42 odst. 6: rezerva na rekultivaci v Kč za tunu. Ostatní komunální odpad se bere podle písmene a), které ho jmenuje. -/
def rezerva (nebezpecny komunalni azbest : Bool) : Nat := if (nebezpecny || komunalni) && !azbest then 145 else 75

/-- § 59 odst. 3: povinný podíl vytříděných složek v procentech. Před rokem 2025 žádný. -/
def cilTrideni (rok : Nat) : Nat := if rok < 2025 then 0 else if rok < 2030 then 60 else if rok < 2035 then 65 else 70

/-- § 59 odst. 3: splnila obec cíl? -/
abbrev cilSplnen (rok trideno celkem : Nat) : Prop := cilTrideni rok * celkem ≤ 100 * trideno

/-- § 95 odst. 3: musí původce poslat roční hlášení? Množství je v kilogramech za rok. -/
abbrev hlaseni (nebezpecne ostatni : Nat) (pops : Bool) : Prop := 600 < nebezpecne ∨ 100000 < ostatni ∨ pops = true

/-- § 90 odst. 1 a 4: 1 = odborně způsobilá osoba, 2 = školení zaměstnanců, 0 = zákon neukládá nic. Množství odpadu ze zdravotní péče je v kilogramech za rok. -/
def rezimZdravotni (kg : Nat) : Nat := if 10000 < kg then 1 else if kg < 10000 then 2 else 0

/-- Dělení se zaokrouhlením nahoru. -/
def nahoru (a b : Nat) : Nat := (a + b - 1) / b

/-- Příloha č. 8 body 1 a 2.3: Z = M × (A + T + S), nahoru na celé tisíce, nejméně 10 000 Kč. `kg` je hmotnost, `a` a `s` částky v Kč za tunu,
`km` vzdálenost a `kurz` tisíciny koruny za euro. T = 10 + 0,1 × (L + 500) eur za tunu, tedy (L + 600) desetin eura. -/
def zaruka (kg a s km kurz : Nat) : Nat := max 10000 (1000 * nahoru (kg * (10000 * (a + s) + (km + 600) * kurz)) 10000000000)

/-- Příloha č. 8 tabulka č. 2: skladování jedné tuny 90 dnů v Kč. Skupenství 0 až 4 je v pořadí tabulky. -/
def skladovani (skupenstvi : Nat) (nebezpecny : Bool) : Nat :=
  (if nebezpecny then [4000, 6000, 8000, 12000, 16000] else [2000, 3000, 4000, 6000, 8000]).getD skupenstvi 0

/-- Den, kdy po `od` uplyne `n` pracovních dnů. `volno` určuje dny pracovního klidu, `zasoba` omezuje délku hledání. -/
def poPracovnich (volno : Nat → Bool) : (zasoba n od : Nat) → Nat
  | 0, _, d => d
  | _, 0, d => d
  | z + 1, n + 1, d => if volno (d + 1) then poPracovnich volno z (n + 1) (d + 1) else poPracovnich volno z n (d + 1)

/-- § 142 odst. 2: poslední den, kdy inspekce odpoví včas, tedy třetí pracovní den po doručení žádosti. -/
def konecStanoviska (volno : Nat → Bool) (doruceno : Nat) : Nat := poPracovnich volno 40 3 doruceno

/-- § 142 odst. 3: poslední den pěti dnů od odeslání. Když celní úřad stanovisko nemá, má se dál za to, že zboží není odpadem. -/
def konecDomnenky (odeslano : Nat) : Nat := odeslano + 5

/-- Sobota a neděle, když den 0 je pondělí. Svátky se přidávají zvlášť. -/
def vikend (d : Nat) : Bool := 5 ≤ d % 7

/-! ## Přestupky, sazby pokut a příslušné úřady

Přestupek je paragraf, odstavec, písmeno a bod (0, když písmeno body nemá). Sazby i úřady jsou zapsané stejně jako v zákoně, tedy výčtem rozsahů písmen. -/

/-- Skutková podstata: paragraf, odstavec, písmeno, bod. -/
abbrev Prestupek := Nat × Nat × Char × Nat

/-- Rozsah písmen jednoho odstavce. Bod 0 znamená celé písmeno. -/
structure Rozsah where
  odst : Nat
  od : Char
  do_ : Char
  bod : Nat := 0

def Rozsah.ma (r : Rozsah) (o : Nat) (p : Char) (b : Nat) : Bool :=
  r.odst == o && r.od.toNat ≤ p.toNat && p.toNat ≤ r.do_.toNat && (r.bod == 0 || r.bod == b)

/-- Jedno písmeno, případně jeho bod. -/
def p (odst : Nat) (c : Char) (bod : Nat := 0) : Rozsah := ⟨odst, c, c, bod⟩
/-- Rozsah písmen „a) až c)“. -/
def r (odst : Nat) (od do_ : Char) : Rozsah := ⟨odst, od, do_, 0⟩

/-- Horní hranice pokut: § 117 odst. 3, § 118 odst. 3, § 119 odst. 3, § 120 odst. 2, § 121 odst. 5 a § 122 odst. 2. -/
def sazbyPokut : List (Nat × Nat × List Rozsah) := [
  (117, 10000, [p 1 'b', p 1 'i', p 1 'j']),
  (117, 50000, [p 1 'd' 2, p 1 't', p 2 'f', p 2 'g']),
  (117, 100000, [p 1 'a', p 1 'd' 1, p 1 'e', p 1 'f', p 1 'k', p 1 'l', r 2 'a' 'c', p 2 'j']),
  (117, 200000, [p 1 'h', r 1 'm' 'q', p 2 'e', p 2 'h']),
  (117, 1000000, [p 1 'c', p 1 'g', p 1 'r', p 1 's', p 2 'd', p 2 'i']),
  (118, 1000000, [r 1 'b' 'e', p 1 'i', p 2 'b', p 2 'd', p 2 'f', p 2 'g']),
  (118, 10000000, [p 1 'a' 1, r 1 'f' 'h', p 2 'a', p 2 'c', p 2 'e']),
  (118, 25000000, [p 1 'a' 2]),
  (119, 500000, [p 1 'g']),
  (119, 1000000, [p 1 'c' 1, p 1 'c' 2, r 1 'd' 'f', r 1 'h' 'j', r 1 'm' 's', p 2 'l', p 2 'r']),
  (119, 10000000, [p 1 'a', p 1 'b', p 1 'c' 3, p 1 'k', p 1 'l', p 1 't', p 1 'u', r 2 'a' 'k', p 2 'm', p 2 'n', p 2 'p', p 2 'q', r 2 's' 'v']),
  (119, 25000000, [p 1 'c' 4, p 1 'c' 5, p 2 'o']),
  (120, 1000000, [p 1 'j', p 1 'l']),
  (120, 10000000, [p 1 'a', p 1 'c', r 1 'd' 'h', p 1 'k']),
  (120, 25000000, [p 1 'b', p 1 'i']),
  (121, 10000, [p 1 'e', p 1 'l', p 1 'm']),
  (121, 1000000, [p 1 'd', p 1 'h', p 1 'q', p 1 'r', p 1 't', p 1 'u', p 2 'a', p 2 'e' 2, p 2 'f', r 2 'h' 'k', p 2 'r', p 2 's',
    p 3 'a', p 3 'b', p 3 'f', p 3 'g', p 3 'm', p 3 'p', r 3 's' 'u', r 4 'b' 'e', p 4 'j']),
  (121, 10000000, [r 1 'a' 'c', p 1 'g' 2, r 1 'i' 'k', r 1 'n' 'p', p 1 's', p 1 'v', r 2 'b' 'd', p 2 'e' 1, p 2 'g', p 2 'l', r 2 'n' 'q', r 2 't' 'z',
    p 3 'd', p 3 'e', r 3 'h' 'l', p 3 'n', p 3 'o', p 3 'r', p 3 'v', p 4 'a', p 4 'f']),
  (121, 25000000, [p 1 'f', p 1 'g' 1, p 2 'm', p 3 'c', p 3 'q', p 4 'g', p 4 'h', p 4 'i']),
  (122, 100000, [p 1 'd']),
  (122, 200000, [p 1 'c', r 1 'e' 'g']),
  (122, 10000000, [p 1 'a', p 1 'b'])]

/-- § 123 odst. 1 písm. a) až f): který úřad přestupek projedná. První číslo je pořadí písmene. -/
def urady : List (Nat × List (Nat × List Rozsah)) := [
  (1, [(117, [r 1 'a' 'j', p 1 'm', p 1 'n', p 1 'o', p 1 'q', p 2 'a', r 2 'd' 'g', p 2 'j'])]),
  (2, [(117, [p 1 'k', p 1 'l', p 1 't']), (121, [p 2 'o'])]),
  (3, [(117, [p 1 'p', p 1 'r', p 1 's', p 2 'b', p 2 'c', p 2 'h', p 2 'i']), (118, [p 1 'a', p 1 'd', p 1 'e', r 2 'a' 'z']),
    (119, [r 1 'a' 'h', p 1 't', p 1 'u', r 2 'a' 'k', p 2 'm', p 2 'n', p 2 'p', p 2 'q']), (120, [r 1 'a' 'z']),
    (121, [r 1 'b' 'd', r 1 'r' 'u', r 2 'b' 'm', p 2 't', p 2 'u', p 2 'v' 2, p 3 'd', p 3 'e', r 3 'i' 'l', p 3 'q', r 3 's' 'u', r 4 'f' 'i'])]),
  (4, [(118, [r 1 'f' 'i']), (119, [r 1 'i' 's', p 2 'l', p 2 'o', r 2 'r' 'v']),
    (121, [p 1 'a', r 1 'e' 'q', p 1 'v', p 2 'a', p 2 'n', p 2 'p', p 2 'q', p 2 'r', p 2 's', p 3 'a', p 3 'b', p 3 'c', p 3 'f', p 3 'g', p 3 'h',
      r 3 'm' 'p', p 3 'r', p 3 'v', r 4 'a' 'e', p 4 'j']), (122, [r 1 'a' 'z'])]),
  (5, [(118, [p 1 'b', p 1 'c'])]),
  (6, [(121, [p 2 'v' 1, p 2 'v' 3, r 2 'w' 'z'])])]

/-- Horní hranice pokuty, všechny, které na přestupek dopadají. -/
def pokuty (x : Prestupek) : List Nat :=
  sazbyPokut.filterMap fun (par, kc, rs) => if par == x.1 && rs.any (·.ma x.2.1 x.2.2.1 x.2.2.2) then some kc else none

/-- Řádky § 123 odst. 1, které na přestupek dopadají. -/
def prislusne (x : Prestupek) : List Nat :=
  urady.filterMap fun (u, ps) => if ps.any (fun (par, rs) => par == x.1 && rs.any (·.ma x.2.1 x.2.2.1 x.2.2.2)) then some u else none

/-- Písmena `od` až `do_` jednoho odstavce; `body` říká, kolik bodů které písmeno má. -/
def odstavec (par odst : Nat) (do_ : Char) (body : List (Char × Nat) := []) : List Prestupek :=
  (List.range (do_.toNat - 96)).flatMap fun i =>
    let c := Char.ofNat (97 + i)
    match body.lookup c with
    | some n => (List.range n).map fun b => (par, odst, c, b + 1)
    | none => [(par, odst, c, 0)]

/-- Všechny skutkové podstaty § 117 až 122. -/
def prestupky : List Prestupek :=
  odstavec 117 1 't' [('d', 2)] ++ odstavec 117 2 'j' ++
  odstavec 118 1 'i' [('a', 2)] ++ odstavec 118 2 'g' [('g', 2)] ++
  odstavec 119 1 'u' [('c', 5), ('s', 2)] ++ odstavec 119 2 'v' [('d', 3), ('f', 3), ('g', 2)] ++
  odstavec 120 1 'l' [('a', 3), ('b', 3), ('c', 2)] ++
  odstavec 121 1 'v' [('g', 2)] ++ odstavec 121 2 'z' [('e', 2), ('r', 4), ('v', 3), ('x', 2)] ++ odstavec 121 3 'v' [('c', 3)] ++ odstavec 121 4 'j' ++
  odstavec 122 1 'g'

/-- § 124 odst. 1 až 4: rozdělení pokuty v procentech na obec místa porušení, obec s rozšířenou působností a Státní fond životního prostředí.
Úřad 1 = obec s rozšířenou působností, 3 = inspekce, 6 = zemědělský ústav. `none` = § 124 rozdělení neurčuje (pokuta uložená obecním úřadem podle písmene b). -/
def deleniPokuty (urad : Nat) (pachatelObec : Bool) : Option (Nat × Nat × Nat) :=
  match urad with
  | 1 => if pachatelObec then some (0, 50, 50) else some (50, 50, 0)
  | 3 => if pachatelObec then some (0, 0, 100) else some (50, 0, 50)
  | 6 => some (0, 0, 100)
  | _ => none

end Zakon541
