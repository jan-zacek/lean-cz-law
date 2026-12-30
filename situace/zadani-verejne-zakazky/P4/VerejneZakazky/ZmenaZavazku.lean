/-!
# Změna závazku ze smlouvy na veřejnou zakázku

Zákon č. 134/2016 Sb., § 222 odst. 4 a 9, ve znění od 1. 1. 2027.

Částky jsou celé koruny. Procenta se porovnávají po vynásobení stem, nic se nezaokrouhluje.

Vstupem je původní hodnota závazku podle § 222 odst. 9 a hodnoty změn, jak je určil zadavatel.
Zda změna mění celkovou povahu zakázky, zda je nezbytná nebo nepředvídatelná (odst. 4 až 6), posuzuje člověk.
Model počítá jen číselné podmínky.
-/
namespace Zakazky.Zmena

structure Smlouva where
  /-- Původní hodnota závazku, § 222 odst. 9 věta první. -/
  puvodni : Nat
  /-- Smlouva na veřejnou zakázku na stavební práce, která není koncesí. -/
  stavebni : Bool
  /-- Finanční limit pro nadlimitní veřejnou zakázku, § 222 odst. 4 písm. a). -/
  limit : Nat
  deriving Repr, DecidableEq

/-- § 222 odst. 4: součet hodnot změn je nižší než finanční limit a nižší než 10 % původní hodnoty,
u stavebních prací nižší než 15 %. Rozhodný je součet všech změn. -/
def malaZmena (s : Smlouva) (zmeny : List Nat) : Prop :=
  zmeny.sum < s.limit ∧ (100 * zmeny.sum < 10 * s.puvodni ∨ (s.stavebni = true ∧ 100 * zmeny.sum < 15 * s.puvodni))

instance (s : Smlouva) (z : List Nat) : Decidable (malaZmena s z) := inferInstanceAs (Decidable (_ ∧ _))

/-- Změna podle § 222 odst. 5 nebo 6: co přibylo a co se kvůli změně nerealizovalo. -/
structure Dodatek where
  pridano : Nat
  nerealizovano : Nat
  deriving Repr, DecidableEq

/-- § 222 odst. 9 věta druhá: cenový nárůst po odečtení nerealizovaného plnění, součet za všechny změny. -/
def narust (d : List Dodatek) : Int := (d.map (fun x => (x.pridano : Int) - x.nerealizovano)).sum

/-- § 222 odst. 9: cenový nárůst nesmí přesáhnout 30 % původní hodnoty závazku. -/
def dodrzen30 (s : Smlouva) (d : List Dodatek) : Prop := 100 * narust d ≤ 30 * (s.puvodni : Int)

instance (s : Smlouva) (d : List Dodatek) : Decidable (dodrzen30 s d) := inferInstanceAs (Decidable (_ ≤ _))

/-- Součet všeho, co podle § 222 odst. 5 a 6 přibylo, bez odečtu. -/
def pridanoCelkem (d : List Dodatek) : Nat := (d.map (·.pridano)).sum

/-! ## Obecné vlastnosti -/

/-- U stavebních prací stačí podmínka 15 %, podmínka 10 % je v ní obsažená. -/
theorem stavebni_15 (s : Smlouva) (z : List Nat) (h : s.stavebni = true) :
    malaZmena s z ↔ z.sum < s.limit ∧ 100 * z.sum < 15 * s.puvodni := by
  unfold malaZmena; simp [h]; intro _; omega

/-- Další změna už dovolené změny nezachrání: co nevyhovělo, nevyhoví ani po přidání. -/
theorem dalsi_zmena_nepomuze (s : Smlouva) (z : List Nat) (x : Nat) (h : malaZmena s (x :: z)) : malaZmena s z := by
  unfold malaZmena at *; simp only [List.sum_cons] at h
  obtain ⟨h1, h2⟩ := h
  refine ⟨by omega, ?_⟩
  rcases h2 with h2 | ⟨hs, h2⟩
  · left; omega
  · right; exact ⟨hs, by omega⟩

/-- Změny se sčítají: dvě změny, z nichž každá sama vyhoví, spolu vyhovět nemusí. -/
theorem zmeny_se_scitaji :
    let s : Smlouva := ⟨10000000, false, 5386000⟩
    malaZmena s [600000] ∧ malaZmena s [500000] ∧ ¬ malaZmena s [600000, 500000] := by decide

/-- U velkých smluv rozhoduje pevná částka, ne procento. Stavba za 1 000 000 000 Kč: změna za 140 000 000 Kč
je 14 %, ale přesahuje limit 134 764 000 Kč. -/
theorem u_velke_stavby_rozhoduje_limit :
    ¬ malaZmena ⟨1000000000, true, 134764000⟩ [140000000] ∧ 100 * 140000000 < 15 * 1000000000 := by decide

/-- Zlom je u původní hodnoty 898 426 666 Kč: do ní včetně rozhoduje u stavby jen podmínka 15 %,
limit 134 764 000 Kč je splněný vždy, když je splněná ona. -/
theorem zlom_stavby (x : Nat) : malaZmena ⟨898426666, true, 134764000⟩ [x] ↔ 100 * x < 15 * 898426666 := by
  unfold malaZmena; simp; omega

/-- Když se nic neodečítá, je cenový nárůst součtem všeho, co přibylo. -/
theorem narust_bez_odectu (d : List Dodatek) (h0 : ∀ x ∈ d, x.nerealizovano = 0) : narust d = pridanoCelkem d := by
  induction d with
  | nil => rfl
  | cons a t ih =>
    have ha := h0 a (List.mem_cons_self ..)
    have := ih (fun x hx => h0 x (List.mem_cons_of_mem _ hx))
    unfold narust pridanoCelkem at *
    simp_all

/-- Bez odečtů je strop 30 % stropem na všechno, co přibylo. -/
theorem bez_odectu_strop_plati (s : Smlouva) (d : List Dodatek) (h : dodrzen30 s d) (h0 : ∀ x ∈ d, x.nerealizovano = 0) :
    100 * pridanoCelkem d ≤ 30 * s.puvodni := by
  have := narust_bez_odectu d h0
  unfold dodrzen30 at h; omega

/-- S odečty strop 30 % rozsah výměny neomezuje. Pro každou smlouvu s hodnotou 10·k lze podle odst. 5 nebo 6
přidat plnění za 13·k, tedy 130 % původní hodnoty, a strop dodržet, pokud se původní plnění za 10·k nerealizuje. -/
theorem vymena_az_130_procent (k : Nat) (stavebni : Bool) (limit : Nat) :
    dodrzen30 ⟨10 * k, stavebni, limit⟩ [⟨13 * k, 10 * k⟩] ∧ pridanoCelkem [⟨13 * k, 10 * k⟩] = 13 * k := by
  unfold dodrzen30 narust pridanoCelkem; simp; omega

/-- Strop 30 % a malé změny podle odst. 4 se počítají zvlášť. Stavba za 100 000 000 Kč může bez nového
zadávacího řízení zdražit o 44 999 999 Kč: 14 999 999 Kč jako malá změna a 30 000 000 Kč podle odst. 5 nebo 6. -/
theorem obe_cesty_se_scitaji :
    let s : Smlouva := ⟨100000000, true, 134764000⟩
    malaZmena s [14999999] ∧ dodrzen30 s [⟨30000000, 0⟩] ∧ 14999999 + 30000000 = 44999999 := by decide

/-- Záporný nárůst jedné změny uvolní místo pro další: po úspoře 10 % lze přidat 40 %. -/
theorem uspora_uvolni_misto :
    dodrzen30 ⟨100000000, true, 134764000⟩ [⟨0, 10000000⟩, ⟨40000000, 0⟩] := by decide

end Zakazky.Zmena
