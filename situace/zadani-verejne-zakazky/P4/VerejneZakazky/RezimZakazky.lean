/-!
# Režim veřejné zakázky podle předpokládané hodnoty

Zákon č. 134/2016 Sb., § 18 odst. 3, § 24 až 27 a § 52 písm. a), ve znění od 1. 1. 2027.
Finanční limity a částky: nařízení vlády č. 172/2016 Sb., § 2 až 5, ve znění od 1. 1. 2026.

Částky jsou celé koruny bez daně z přidané hodnoty (§ 16 odst. 1 zákona).

Vstupem je předpokládaná hodnota, kterou stanoví zadavatel, a zařazení zakázky a zadavatele.
Model neřeší koncese (§ 174 až 178) ani výjimky (§ 29 až 30). Sociální a jiné zvláštní služby se zadávají
ve zjednodušeném režimu (§ 129), ať je hodnota jakákoli. U nich model říká jen to, zda je zakázka podle
§ 25 až 27 nadlimitní, podlimitní, nebo malého rozsahu.
-/
namespace Zakazky

/-- Druh veřejné zakázky, § 14 zákona. -/
inductive Druh where
  | dodavky | sluzby | stavebniPrace
  deriving Repr, DecidableEq

/-- Skupina zadavatelů, mezi kterými nařízení rozlišuje. -/
inductive Zadavatel where
  /-- § 4 odst. 1 písm. a) až c) zákona: stát, Česká národní banka, státní příspěvková organizace. -/
  | ustredni
  /-- § 4 odst. 1 písm. d) a e), odst. 2 a odst. 5 zákona: obce, kraje a další. -/
  | ostatni
  deriving Repr, DecidableEq

structure Zakazka where
  druh : Druh
  zadavatel : Zadavatel
  /-- Sektorová veřejná zakázka. -/
  sektorova : Bool
  /-- Veřejná zakázka v oblasti obrany nebo bezpečnosti. -/
  obranaBezpecnost : Bool
  /-- § 2 odst. 1 písm. b) bod 1 nařízení: zadavatel působí v oblasti obrany a předmět nezahrnuje výrobky z přílohy nařízení. -/
  obranaBezVyrobkuPrilohy : Bool
  /-- § 3 odst. 4 nařízení: více než 50 % předpokládané hodnoty tvoří sociální a jiné zvláštní služby. -/
  socialniSluzby : Bool
  /-- Předpokládaná hodnota v Kč bez DPH, § 16 zákona. -/
  hodnota : Nat
  deriving Repr, DecidableEq

/-- § 27 zákona: nejvyšší hodnota veřejné zakázky malého rozsahu. -/
def malyRozsah : Druh → Nat
  | .stavebniPrace => 9000000
  | _ => 3000000

/-- § 3 odst. 2 nařízení: limit pro služby u sektorové zakázky a zakázky v oblasti obrany nebo bezpečnosti. -/
def limitSluzbySektorObrana : Nat := 10773000

/-- § 3 odst. 4 nařízení: limit pro sociální a jiné zvláštní služby mimo sektorové zakázky. -/
def limitSocialni : Nat := 18703000

/-- § 2 až 4 nařízení: finanční limit, od kterého je zakázka nadlimitní.
U sociálních služeb v oblasti obrany nebo bezpečnosti platí podle textu § 3 odst. 2 i odst. 4. Model bere odstavec 4,
protože jeho výjimky jsou vyjmenované a obrana mezi nimi není. Druhé čtení ukazuje věta `socialni_obrana_dve_cteni`. -/
def limit (z : Zakazka) : Nat :=
  match z.druh with
  | .stavebniPrace => 134764000
  | .dodavky =>
    if z.sektorova || z.obranaBezpecnost then 10773000
    else if z.zadavatel = .ustredni && !z.obranaBezVyrobkuPrilohy then 3491000
    else 5386000
  | .sluzby =>
    if z.socialniSluzby then (if z.sektorova then 24938000 else limitSocialni)
    else if z.sektorova || z.obranaBezpecnost then limitSluzbySektorObrana
    else if z.zadavatel = .ustredni then 3491000
    else 5386000

/-- § 25 zákona: hodnota je rovna limitu nebo jej přesahuje. -/
def nadlimitni (z : Zakazka) : Prop := limit z ≤ z.hodnota
/-- § 27 zákona: hodnota je rovna stanovené částce nebo je nižší. -/
def malehoRozsahu (z : Zakazka) : Prop := z.hodnota ≤ malyRozsah z.druh
/-- § 26 odst. 1 zákona: hodnota nedosahuje limitu podle § 25 a přesahuje hodnoty v § 27. -/
def podlimitni (z : Zakazka) : Prop := z.hodnota < limit z ∧ malyRozsah z.druh < z.hodnota

instance (z : Zakazka) : Decidable (nadlimitni z) := inferInstanceAs (Decidable (_ ≤ _))
instance (z : Zakazka) : Decidable (malehoRozsahu z) := inferInstanceAs (Decidable (_ ≤ _))
instance (z : Zakazka) : Decidable (podlimitni z) := inferInstanceAs (Decidable (_ ∧ _))

inductive Rezim where
  | malehoRozsahu | podlimitni | nadlimitni
  deriving Repr, DecidableEq

/-- Režim podle § 24 zákona. Nadlimitní zakázka má přednost, limit zapracovává předpisy Evropské unie. -/
def rezim (z : Zakazka) : Rezim :=
  if nadlimitni z then .nadlimitni else if malehoRozsahu z then .malehoRozsahu else .podlimitni

/-- § 52 písm. a) zákona: zjednodušené podlimitní řízení lze použít v podlimitním režimu,
ne však pro stavební práce s hodnotou nad 50 000 000 Kč. -/
def lzeZjednodusenePodlimitni (z : Zakazka) : Bool :=
  rezim z = .podlimitni && !(z.druh = .stavebniPrace && 50000000 < z.hodnota)

/-- § 5 nařízení: částka, pod kterou musí být hodnota vyčleněné části. -/
def castkaCasti : Druh → Nat
  | .stavebniPrace => 24938000
  | _ => 1995000

/-- § 18 odst. 3 zákona: části lze zadat podle jejich vlastní hodnoty, pokud jejich součet nepřesáhne 20 %
souhrnné předpokládané hodnoty a každá je nižší než částka z nařízení. Každá část má svůj druh. -/
def lzeVyclenit (souhrn : Nat) (casti : List (Druh × Nat)) : Prop :=
  5 * (casti.map (·.2)).sum ≤ souhrn ∧ ∀ c ∈ casti, c.2 < castkaCasti c.1

instance (s : Nat) (c : List (Druh × Nat)) : Decidable (lzeVyclenit s c) := inferInstanceAs (Decidable (_ ∧ _))

/-! ## Obecné vlastnosti -/

/-- Částka pro zakázku malého rozsahu je u všech druhů zakázek a zadavatelů pod limitem z nařízení. -/
theorem maly_pod_limitem (z : Zakazka) : malyRozsah z.druh < limit z := by
  obtain ⟨d, zad, s, o, b, soc, h⟩ := z
  cases d <;> cases zad <;> cases s <;> cases o <;> cases b <;> cases soc <;> simp [limit, malyRozsah, limitSocialni, limitSluzbySektorObrana]

/-- Každá zakázka je právě jedním z druhů podle § 25 až 27: tři definice se nepřekrývají a nic nevynechávají. -/
theorem prave_jeden (z : Zakazka) :
    (nadlimitni z ∧ ¬ podlimitni z ∧ ¬ malehoRozsahu z) ∨ (¬ nadlimitni z ∧ podlimitni z ∧ ¬ malehoRozsahu z)
      ∨ (¬ nadlimitni z ∧ ¬ podlimitni z ∧ malehoRozsahu z) := by
  have h := maly_pod_limitem z
  unfold nadlimitni podlimitni malehoRozsahu
  omega

/-- Vyšší hodnota nikdy nevede k volnějšímu režimu. -/
theorem vyssi_hodnota_prisnejsi (z : Zakazka) (h : Nat) (hh : z.hodnota ≤ h) :
    (nadlimitni z → nadlimitni { z with hodnota := h }) ∧ (malehoRozsahu { z with hodnota := h } → malehoRozsahu z) := by
  unfold nadlimitni malehoRozsahu
  have : limit { z with hodnota := h } = limit z := rfl
  constructor <;> intro g <;> simp_all <;> omega

/-- Definice v § 25 a § 27 se nevylučují samy, drží je od sebe jen čísla. Kdyby limit některé zakázky klesl
na částku pro malý rozsah nebo pod ni, byla by zakázka s hodnotou rovnou limitu současně nadlimitní i malého rozsahu.
S dnešními částkami předpoklad nenastává, to říká věta `maly_pod_limitem`. -/
theorem prekryv_pri_poklesu_limitu (z : Zakazka) (h : limit z ≤ malyRozsah z.druh) :
    nadlimitni { z with hodnota := limit z } ∧ malehoRozsahu { z with hodnota := limit z } := by
  have : limit { z with hodnota := limit z } = limit z := rfl
  unfold nadlimitni malehoRozsahu; simp_all

/-- Odstup mezi oběma částkami u dodávek ústředního zadavatele je 491 000 Kč, méně než 15 % limitu. -/
theorem odstup_ustredni :
    let z : Zakazka := ⟨.dodavky, .ustredni, false, false, false, false, 0⟩
    limit z - malyRozsah z.druh = 491000 ∧ 100 * (limit z - malyRozsah z.druh) < 15 * limit z := by decide

/-- Pásmo podlimitního režimu u dodávek ústředního zadavatele: hodnoty 3 000 001 až 3 490 999 Kč. -/
theorem pasmo_podlimitni_ustredni (h : Nat) :
    podlimitni ⟨.dodavky, .ustredni, false, false, false, false, h⟩ ↔ 3000000 < h ∧ h < 3491000 := by
  unfold podlimitni; simp [limit, malyRozsah]; omega

/-- Sociální služby v oblasti obrany nebo bezpečnosti: § 3 odst. 2 nařízení dává 10 773 000 Kč, odst. 4 dává 18 703 000 Kč.
Model bere odstavec 4. Zakázka mezi oběma částkami podle něj nadlimitní není, podle odstavce 2 by byla:
stejná zakázka bez příznaku sociálních služeb nadlimitní je. -/
theorem socialni_obrana_dve_cteni (zad : Zadavatel) (h : Nat) (h1 : limitSluzbySektorObrana ≤ h) (h2 : h < limitSocialni) :
    ¬ nadlimitni ⟨.sluzby, zad, false, true, false, true, h⟩ ∧ nadlimitni ⟨.sluzby, zad, false, true, false, false, h⟩ := by
  unfold nadlimitni; simp [limit]; exact ⟨h2, h1⟩

/-- Vyčleněná část na dodávky nebo služby je podle své vlastní hodnoty vždy zakázkou malého rozsahu,
i když je celek nadlimitní: částka 1 995 000 Kč z nařízení je pod 3 000 000 Kč z § 27. -/
theorem vyclenena_cast_je_maleho_rozsahu (souhrn : Nat) (casti : List (Druh × Nat)) (h : lzeVyclenit souhrn casti)
    (c : Druh × Nat) (hc : c ∈ casti) (hd : c.1 ≠ .stavebniPrace) : c.2 ≤ malyRozsah c.1 := by
  have := h.2 c hc
  obtain ⟨d, v⟩ := c
  cases d <;> simp_all [castkaCasti, malyRozsah] <;> omega

/-- Příklad: stavba za 100 000 000 Kč, vyčleněná stavební část za 20 000 000 Kč. Celek je podlimitní,
část sama také, ale na rozdíl od celku ji lze zadat ve zjednodušeném podlimitním řízení. -/
theorem priklad_vycleneni :
    lzeVyclenit 100000000 [(.stavebniPrace, 20000000)]
    ∧ lzeZjednodusenePodlimitni ⟨.stavebniPrace, .ostatni, false, false, false, false, 100000000⟩ = false
    ∧ lzeZjednodusenePodlimitni ⟨.stavebniPrace, .ostatni, false, false, false, false, 20000000⟩ = true := by decide

end Zakazky
