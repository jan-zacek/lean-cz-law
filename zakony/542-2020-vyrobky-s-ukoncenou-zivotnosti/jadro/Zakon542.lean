/-!
# Zpětný odběr, kauce, rezerva, emisní poplatek a pokuty zákona o výrobcích s ukončenou životností

Zákon č. 542/2020 Sb. ve znění od 1. 7. 2025: úroveň zpětného odběru (§ 60 písm. a), § 77 písm. i), § 93 písm. c) a příloha č. 2), úroveň využití
(přílohy č. 3 a 7, § 109 odst. 3), účinnost recyklace baterií (příloha č. 5), kauce (§ 31 a 32), kapitál, podíly a množství výrobků u kolektivního
systému (§ 35 odst. 2), rezerva (§ 48), místa zpětného odběru (§ 65 a 85), solární panely (§ 31 a 72), emisní poplatek (§ 114 až 116)
a přestupky s úřady (§ 121 až 126). Vedle toho jsou tu čísla z předpisů EU, se kterými se zákon porovnává.

Co je elektrozařízení nebo přenosná baterie, do které skupiny výrobek patří a zda je výrobce osvobozený, posuzuje člověk. Do modelu to vstupuje hotové.
Hmotnosti jsou v kilogramech. Podíl se nedělí, porovnává se vynásobený, takže nic nezaokrouhluje.
-/
namespace Zakon542

/-- Druhy výrobků, pro které příloha č. 2 určuje minimální úroveň zpětného odběru. -/
inductive Druh | elektro | baterie | pneumatiky
  deriving DecidableEq, Repr

/-- Příloha č. 2: minimální úroveň zpětného odběru v procentech. -/
def cil (d : Druh) (rok : Nat) : Nat := match d with
  | .elektro => 65 | .baterie => 45 | .pneumatiky => if rok ≤ 2021 then 70 else 80

/-- Hmotnost výrobků uvedených na trh v daném roce a ve třech předchozích letech. -/
structure Prodeje where
  letos : Nat
  loni : Nat
  predloni : Nat
  pred3 : Nat
  deriving DecidableEq, Repr

/-- Kolik z roků v seznamu výrobce výrobky na trh opravdu uváděl. -/
def pocetLet (l : List Nat) : Nat := (l.filter (0 < ·)).length

/-- Základ úrovně zpětného odběru: počet let, kterým se násobí odebraná hmotnost, a celková hmotnost, kterou se dělí.
Elektrozařízení (§ 60 písm. a)) mají tři předchozí roky, a když je v nich nula, daný rok. Baterie (§ 77 písm. i)) a pneumatiky (§ 93 písm. c)) mají daný rok a dva předchozí. -/
def zaklad (d : Druh) (p : Prodeje) : Nat × Nat := match d with
  | .elektro => if p.loni + p.predloni + p.pred3 = 0 then (1, p.letos) else (pocetLet [p.loni, p.predloni, p.pred3], p.loni + p.predloni + p.pred3)
  | _ => (pocetLet [p.letos, p.loni, p.predloni], p.letos + p.loni + p.predloni)

/-- Splnil výrobce minimální úroveň zpětného odběru? `odebrano` je hmotnost odebraná v daném roce. -/
abbrev splneno (d : Druh) (rok : Nat) (p : Prodeje) (odebrano : Nat) : Prop := cil d rok * (zaklad d p).2 ≤ 100 * (odebrano * (zaklad d p).1)

/-- Dělení se zaokrouhlením nahoru. -/
def nahoru (a b : Nat) : Nat := (a + b - 1) / b

/-- Nejmenší hmotnost v celých kilogramech, kterou musí výrobce v daném roce odebrat. -/
def nejmene (d : Druh) (rok : Nat) (p : Prodeje) : Nat := nahoru (cil d rok * (zaklad d p).2) (100 * (zaklad d p).1)

/-- Nařízení (EU) 2023/1542 čl. 59 odst. 3: cíl sběru přenosných baterií v procentech pro konec daného roku. -/
def cilEu (rok : Nat) : Nat := if rok < 2023 then 0 else if rok < 2027 then 45 else if rok < 2030 then 63 else 73

/-- Nařízení (EU) 2023/1542 příloha XI: sebraná hmotnost krát tři děleno hmotností z předchozích tří let. Vrací nejmenší hmotnost v celých kilogramech pro cíl `c`. -/
def nejmeneEu (c : Nat) (p : Prodeje) : Nat := nahoru (c * (p.loni + p.predloni + p.pred3)) 300

/-- § 65 odst. 1 písm. c): výrobce, který dodává jen solární panely, minimální úroveň plnit nemusí. Jinak se počítají všechna elektrozařízení včetně panelů. -/
def nejmeneSPanely (rok : Nat) (panely ostatni : Prodeje) : Nat :=
  if ostatni = ⟨0, 0, 0, 0⟩ then 0
  else nejmene .elektro rok ⟨panely.letos + ostatni.letos, panely.loni + ostatni.loni, panely.predloni + ostatni.predloni, panely.pred3 + ostatni.pred3⟩

/-- Příloha č. 3: minimální využití a minimální recyklace s přípravou k opětovnému použití podle skupiny elektrozařízení. Skupina 3 první cíl nemá. -/
def vyuzitiElektro (skupina : Nat) : Option Nat × Nat := match skupina with
  | 2 => (some 80, 70) | 3 => (none, 80) | 5 | 6 => (some 75, 55) | _ => (some 85, 80)

/-- Příloha č. 7: minimální využití a minimální recyklace odpadních pneumatik. -/
def vyuzitiPneu (rok : Nat) : Nat × Nat := (100, if rok ≤ 2021 then 10 else if rok = 2022 then 15 else if rok = 2023 then 25 else 30)

/-- § 109 odst. 3: splnil první zpracovatel vozidel 95 % opětovného použití a využití a 85 % opětovného použití a recyklace? -/
abbrev vozidla (hmotnost vyuzito recyklovano : Nat) : Prop := 95 * hmotnost ≤ 100 * vyuzito ∧ 85 * hmotnost ≤ 100 * recyklovano

/-! ## Baterie: zákon a nařízení EU -/

inductive Clanek | olovo | niklkadmium | lithium | jine
  deriving DecidableEq, Repr

/-- Příloha č. 5 zákona: minimální účinnost recyklace v procentech. Lithiové baterie vlastní řádek nemají, patří k ostatním. -/
def ucinnostZakon : Clanek → Nat | .olovo => 65 | .niklkadmium => 75 | .lithium | .jine => 50

/-- Nařízení (EU) 2023/1542 příloha XII část B: cíl, kterého musí být dosaženo do konce daného roku. -/
def ucinnostEu (rok : Nat) : Clanek → Nat
  | .olovo => if rok < 2025 then 0 else if rok < 2030 then 75 else 80
  | .niklkadmium => if rok < 2025 then 0 else 80
  | .lithium => if rok < 2025 then 0 else if rok < 2030 then 65 else 70
  | .jine => if rok < 2025 then 0 else 50

/-! ## Solární panely. Datum je číslo rok, měsíc, den, tedy 20130101. -/

/-- § 72 odst. 1: zajišťuje a platí likvidaci panelu provozovatel elektrárny? -/
abbrev platiProvozovatel (datum : Nat) : Prop := datum ≤ 20130101
/-- § 31 odst. 1 věta poslední: skládá za panel kauci výrobce? -/
abbrev kauciDavaVyrobce (datum : Nat) : Prop := 20130101 ≤ datum
/-- Směrnice 2012/19/EU čl. 12 odst. 1 písm. b) a čl. 13 odst. 1 písm. b): má likvidaci panelu financovat výrobce? -/
abbrev platiVyrobceEu (datum : Nat) : Prop := 20120813 ≤ datum

/-! ## Kauce, kolektivní systém a rezerva -/

/-- § 31 odst. 1: dosahuje kauce 20 % ročních nákladů? -/
abbrev kauceStaci (kauce rocniNaklady : Nat) : Prop := 20 * rocniNaklady ≤ 100 * kauce

/-- § 32 odst. 2: smí ministerstvo povolit čerpání? `zbyva` jsou náklady na všechny výrobky, které ještě nebyly odebrány. -/
abbrev lzeCerpat (kauce castka zbyva : Nat) : Prop := castka ≤ kauce ∧ zbyva ≤ kauce - castka

/-- § 35 odst. 2 písm. e): základní kapitál žadatele. Akciová společnost ho může mít i v eurech. -/
abbrev kapital (akciova : Bool) (kc eur : Nat) : Prop := 2000000 ≤ kc ∨ (akciova = true ∧ 80000 ≤ eur)

/-- § 35 odst. 2 písm. h): kolik tun za tři roky musí každý společník uvést na trh. Číslo je pořadí bodu. -/
def tunSpolecnika : Nat → Nat | 1 => 500 | 2 => 200 | 3 => 5 | 4 => 500 | 5 => 1000 | _ => 0

/-- § 35 odst. 2 písm. c): podíl žádného společníka nepřesahuje 34 %. Podíly jsou v procentech a dávají dohromady 100. -/
abbrev podily (l : List Nat) : Prop := l.sum = 100 ∧ ∀ x ∈ l, x ≤ 34

/-- § 48 odst. 3: je rezerva aspoň 50 % nákladů za předcházející účetní období? -/
abbrev rezervaDosazena (rezerva naklady : Nat) : Prop := 50 * naklady ≤ 100 * rezerva

/-- § 48 odst. 3 a 4 pro řadu po sobě jdoucích období: kde rezerva chybí, musí být dosažená v období předtím i potom. První a poslední období v řadě souseda nemá, tam se bere, že chybějící podmínka splněná je. -/
def rezervaPripustna : List Bool → Bool
  | a :: b :: l => (a || b) && rezervaPripustna (b :: l)
  | _ => true

/-! ## Místa zpětného odběru -/

/-- § 65 odst. 2 písm. a): musí být v obci místo pro elektrozařízení? -/
abbrev mistoElektro (obyvatel : Nat) : Prop := 2000 < obyvatel
/-- § 85 odst. 2 písm. a): musí být v obci místo pro baterie? -/
abbrev mistoBaterie (obyvatel : Nat) : Prop := 1500 < obyvatel
/-- § 85 odst. 2 písm. d): má prodejna, která projeví zájem, nárok na místo pro baterie? Hmotnost je v gramech za předchozí rok. -/
abbrev mistoProdejna (kusu gramu : Nat) : Prop := 2000 ≤ kusu ∨ 50000 ≤ gramu

/-! ## Emisní poplatek -/

/-- § 114 odst. 3, § 115 a § 116: poplatek v Kč. `euro` je splněný stupeň (0 = nesplňuje ani EURO 1). -/
def emisni (euro : Nat) (osvobozen uzZaplaceno : Bool) : Nat :=
  if osvobozen || uzZaplaceno || 3 ≤ euro then 0 else if euro = 2 then 3000 else if euro = 1 then 5000 else 10000

/-! ## Přestupky, sazby pokut a příslušné úřady

Sazby i úřady jsou zapsané stejně jako v zákoně, tedy výčtem rozsahů písmen. -/

/-- Skutková podstata: paragraf, odstavec, písmeno. -/
abbrev Prestupek := Nat × Nat × Char

/-- Rozsah písmen jednoho odstavce. -/
structure Rozsah where
  odst : Nat
  od : Char
  do_ : Char

def Rozsah.ma (r : Rozsah) (o : Nat) (p : Char) : Bool := r.odst == o && r.od.toNat ≤ p.toNat && p.toNat ≤ r.do_.toNat

/-- Jedno písmeno. -/
def p (odst : Nat) (c : Char) : Rozsah := ⟨odst, c, c⟩
/-- Rozsah písmen „a) až c)“. -/
def r (odst : Nat) (od do_ : Char) : Rozsah := ⟨odst, od, do_⟩

/-- Horní hranice pokut: § 121 odst. 2, § 122 odst. 2, § 123 odst. 2, § 124 odst. 2 a § 125 odst. 3. -/
def sazbyPokut : List (Nat × Nat × List Rozsah) := [
  (121, 100000, [r 1 'a' 'e']),
  (122, 500000, [r 1 'e' 'h']),
  (122, 1000000, [p 1 'a', p 1 'd', r 1 'j' 'o', p 1 's', p 1 't']),
  (122, 5000000, [p 1 'b', p 1 'c', p 1 'i', r 1 'p' 'r', p 1 'u']),
  (123, 500000, [p 1 'a', p 1 'b']),
  (123, 1000000, [r 1 'c' 'e']),
  (124, 500000, [p 1 'a', p 1 'b']),
  (124, 1000000, [p 1 'k', p 1 'l']),
  (124, 5000000, [p 1 'e', p 1 'i', r 1 'm' 'p']),
  (124, 10000000, [p 1 'c', p 1 'd', r 1 'f' 'h', p 1 'j']),
  (125, 500000, [p 2 'i', p 2 'l', p 2 'n']),
  (125, 1000000, [r 1 'a' 'z', p 2 'a', p 2 'f', p 2 'k', p 2 's', p 2 't']),
  (125, 5000000, [p 2 'b', p 2 'e', p 2 'h', p 2 'j', p 2 'm', r 2 'o' 'r', r 2 'u' 'w']),
  (125, 10000000, [p 2 'c', p 2 'd', p 2 'g'])]

/-- § 126 odst. 1 písm. a) až e): kdo přestupek projednává. První číslo je pořadí písmene: 1 obec s rozšířenou působností, 2 inspekce,
3 inspekce nebo krajský úřad, 4 Česká obchodní inspekce, 5 inspekce nebo Česká obchodní inspekce. -/
def urady : List (Nat × List (Nat × List Rozsah)) := [
  (1, [(121, [r 1 'a' 'z'])]),
  (2, [(122, [r 1 'a' 'n', r 1 'p' 'u']), (123, [p 1 'b', p 1 'd']), (124, [r 1 'a' 'z']), (125, [r 1 'a' 'z', r 2 'a' 'g', r 2 'l' 's'])]),
  (3, [(125, [r 2 't' 'w'])]),
  (4, [(122, [p 1 'o']), (125, [r 2 'h' 'k'])]),
  (5, [(123, [p 1 'a', p 1 'c', p 1 'e'])])]

/-- Horní hranice pokuty, všechny, které na přestupek dopadají. -/
def pokuty (x : Prestupek) : List Nat :=
  sazbyPokut.filterMap fun (par, kc, rs) => if par == x.1 && rs.any (·.ma x.2.1 x.2.2) then some kc else none

/-- Písmena § 126 odst. 1, která na přestupek dopadají. -/
def prislusne (x : Prestupek) : List Nat :=
  urady.filterMap fun (u, ps) => if ps.any (fun (par, rs) => par == x.1 && rs.any (·.ma x.2.1 x.2.2)) then some u else none

/-- Písmena a) až `do_` jednoho odstavce. -/
def odstavec (par odst : Nat) (do_ : Char) : List Prestupek := (List.range (do_.toNat - 96)).map fun i => (par, odst, Char.ofNat (97 + i))

/-- Všechny skutkové podstaty § 121 až 125. -/
def prestupky : List Prestupek :=
  odstavec 121 1 'e' ++ odstavec 122 1 'u' ++ odstavec 123 1 'e' ++ odstavec 124 1 'p' ++ odstavec 125 1 'c' ++ odstavec 125 2 'w'

end Zakon542
