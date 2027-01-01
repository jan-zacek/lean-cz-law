import Zakon541
/-! # Věty o poplatku, lhůtách a pokutách zákona o odpadech -/
namespace Zakon541.Vety

/-- Podíl obce na výnosu nikdy nepřesáhne 100 %. -/
theorem podil_do_sta (d : Druh) (rok : Nat) : podilObce d rok ≤ 100 := by
  have h : ∀ i : Fin 10, ∀ e : Druh, podilObce e (2021 + i.val) ≤ 100 := by
    intro i e; cases e <;> revert i <;> decide
  by_cases k : rok - 2021 < 10
  · by_cases m : 2021 ≤ rok
    · have := h ⟨rok - 2021, k⟩ d
      rwa [show 2021 + (rok - 2021) = rok by omega] at this
    · have := h 0 d
      have e : podilObce d rok = podilObce d 2021 := by simp [podilObce, proRok, show rok - 2021 = 0 by omega]
      rw [e]; exact this
  · have := h 9 d
    have e : podilObce d rok = podilObce d 2030 := by
      cases d <;> simp [podilObce, proRok, show 9 ≤ rok - 2021 by omega]
    rw [e]; exact this

/-- Rozdělení výnosu nic neztratí: obec a fond dostanou dohromady přesně 100 % poplatku, ať je rok a skladba odpadu jakákoli. -/
theorem vynos_je_cely (rok : Nat) (z : List (Druh × Nat)) : vynosObce rok z + vynosFondu rok z = 100 * poplatek rok z := by
  induction z with
  | nil => simp [vynosObce, vynosFondu, poplatek]
  | cons x xs ih =>
    obtain ⟨d, kg⟩ := x
    simp only [vynosObce, vynosFondu, poplatek, List.map_cons, List.sum_cons] at ih ⊢
    have e : podilObce d rok * (sazba d rok * kg) + (100 - podilObce d rok) * (sazba d rok * kg) = 100 * (sazba d rok * kg) := by
      rw [← Nat.add_mul, Nat.add_sub_cancel' (podil_do_sta d rok)]
    omega

/-- Obec se skládkou dostane z tuny využitelného odpadu rok od roku stejně nebo méně: 480 Kč v roce 2021, 408 Kč v roce 2027 a 370 Kč od roku 2029, i když sazba roste. -/
theorem obci_z_tuny : (List.range 10).map (fun i => podilObce .vyuzitelny (2021 + i) * sazba .vyuzitelny (2021 + i) / 100) = [480, 450, 450, 450, 420, 416, 408, 396, 370, 370] := by decide

/-- Nález N3: odpad, který je nebezpečný a zároveň vymezený v § 40 odst. 1, patří podle slov zákona do dvou dílčích základů. -/
theorem dva_zaklady_nebezpecny : doslova ⟨true, false, true, false, false⟩ = [.vyuzitelny, .nebezpecny] := by decide

/-- Nález N3: totéž platí pro vybraný technologický odpad, který je zároveň účelně recyklovatelný. -/
theorem dva_zaklady_technologicky : doslova ⟨false, false, true, true, false⟩ = [.vyuzitelny, .technologicky] := by decide

/-- Nález N3: poplatek za jednu tunu takového odpadu v roce 2027 v korunách. Technologický vychází na 45, 1 700 nebo 1 745 Kč, nebezpečný na 1 700, 2 000 nebo 3 700 Kč. -/
theorem sazby_prekryvu : poplatek 2027 [(.technologicky, 1000)] = 45 * 1000 ∧ poplatek 2027 [(.vyuzitelny, 1000)] = 1700 * 1000 ∧
    poplatek 2027 [(.vyuzitelny, 1000), (.technologicky, 1000)] = 1745 * 1000 ∧ poplatek 2027 [(.nebezpecny, 1000)] = 2000 * 1000 ∧
    poplatek 2027 [(.vyuzitelny, 1000), (.nebezpecny, 1000)] = 3700 * 1000 := by decide

/-- Každý odpad aspoň do jednoho dílčího základu patří, mezera v § 106 odst. 1 není. -/
theorem zaklad_vzdy_je : ∀ n a v t s : Bool, doslova ⟨n, a, v, t, s⟩ ≠ [] := by decide

/-- Dva a víc dílčích základů může mít jen odpad podle § 40 odst. 1, technologický nebo azbestový. Ostatní odpad má základ právě jeden. -/
theorem prekryv_jen_tady : ∀ n a v t s : Bool, (doslova ⟨n, a, v, t, s⟩).length ≠ 1 → v = true ∨ t = true ∨ a = true := by decide

/-- Nález N4: skládka uloží 10 000 tun, z toho 3 000 tun technologického materiálu. Osvobozeno je 2 500 tun. -/
theorem osvobozeni_2500 : osvobozenoCtvrtin 3000000 10000000 = 4 * 2500000 := by decide

/-- Nález N4: materiál tvoří 1 000 tun nebezpečného a 2 000 tun zbytkového odpadu. Podle toho, které tuny se osvobodí, vyjde za stejný materiál v roce 2027 poplatek 300 000 Kč, nebo 1 000 000 Kč. -/
theorem osvobozeni_dva_vysledky : poplatekMaterialu 2027 .nebezpecny .zbytkovy 1000000 2000000 1000000 1500000 = 300000 * 1000 ∧
    poplatekMaterialu 2027 .nebezpecny .zbytkovy 1000000 2000000 500000 2000000 = 1000000 * 1000 := by decide

/-- Nálezu N4 se vyhne materiál jedné sazby: u něj na výběru osvobozených tun nezáleží. -/
theorem stejna_sazba_bez_rozdilu (rok : Nat) (d e : Druh) (a b ea eb fa fb : Nat) (s : sazba d rok = sazba e rok) (h : ea + eb = fa + fb)
    (h1 : ea ≤ a) (h2 : eb ≤ b) (h3 : fa ≤ a) (h4 : fb ≤ b) : poplatekMaterialu rok d e a b ea eb = poplatekMaterialu rok d e a b fa fb := by
  unfold poplatekMaterialu
  rw [s, ← Nat.mul_add, ← Nat.mul_add]
  congr 1
  omega

/-- Roční množství obce se dá čerpat po čtvrtletích: výsledek nezávisí na tom, jak se uložený odpad rozdělí mezi vyúčtování. -/
theorem cerpani_po_castech (l d a b : Nat) : zarazeno l d a + zarazeno l (d + a) b = zarazeno l d (a + b) := by unfold zarazeno; omega

/-- Překročení ročního množství není skok: každý další kilogram stojí obec buď sazbu 500 Kč za tunu, nebo sazbu za využitelný odpad. Nižší sazba se nikdy neztrácí zpětně. -/
theorem sleva_bez_skoku (rok l d n : Nat) :
    poplatekZaObec rok l d (n + 1) = poplatekZaObec rok l d n + sazba .komunalni rok ∨ poplatekZaObec rok l d (n + 1) = poplatekZaObec rok l d n + sazba .vyuzitelny rok := by
  unfold poplatekZaObec zarazeno
  by_cases h : n + 1 ≤ l - d
  · left
    rw [Nat.min_eq_left h, Nat.min_eq_left (by omega), Nat.sub_self, Nat.sub_self, Nat.mul_succ]
    omega
  · right
    rw [Nat.min_eq_right (by omega), Nat.min_eq_right (by omega), show n + 1 - (l - d) = (n - (l - d)) + 1 by omega, Nat.mul_succ]
    omega

/-- Od roku 2030 nižší sazba pro komunální odpad obce neplatí. -/
theorem sleva_konci (rok o d n : Nat) (h : 2030 ≤ rok) : zarazeno (limitObce rok o) d n = 0 := by
  have : kgNaObyvatele rok = 0 := by simp [kgNaObyvatele, List.getD, show 9 ≤ rok - 2021 by omega]
  simp [zarazeno, limitObce, this]

/-- Oddělení části obce nikdy nepřidá obyvatele: součet obou obcí nepřevýší původní počet a zaokrouhlením dolů ztratí nejvýš jednoho. -/
theorem oddeleni (o a b : Nat) (h : 0 < a + b) : obyvatelPoOddeleni o a b + obyvatelPoOddeleni o b a ≤ o ∧ o ≤ obyvatelPoOddeleni o a b + obyvatelPoOddeleni o b a + 1 := by
  unfold obyvatelPoOddeleni
  rw [Nat.add_comm b a]
  have e : o * a + o * b = o * (a + b) := (Nat.mul_add o a b).symm
  have h1 := Nat.div_add_mod (o * a) (a + b)
  have h2 := Nat.div_add_mod (o * b) (a + b)
  have m1 := Nat.mod_lt (o * a) h
  have m2 := Nat.mod_lt (o * b) h
  generalize o * a / (a + b) = x at *
  generalize o * b / (a + b) = y at *
  have k : (a + b) * (x + y) = (a + b) * x + (a + b) * y := Nat.mul_add ..
  have c : o * (a + b) = (a + b) * o := Nat.mul_comm ..
  constructor
  · apply Nat.le_of_mul_le_mul_left _ h; omega
  · have t : (a + b) * (x + y + 2) = (a + b) * (x + y) + (a + b) * 2 := Nat.mul_add ..
    have q : (a + b) * o < (a + b) * (x + y + 2) := by omega
    have := Nat.lt_of_mul_lt_mul_left q
    omega

/-- Nález N7: přesně při 10 tunách odpadu ze zdravotní péče ročně zákon neukládá ani odbornou osobu, ani školení. Je to jediné takové množství. -/
theorem mezera_10_tun (kg : Nat) : rezimZdravotni kg = 0 ↔ kg = 10000 := by
  unfold rezimZdravotni
  split
  · constructor <;> omega
  · split <;> constructor <;> omega

/-- Bez svátků a při doručení žádosti v den odeslání skončí lhůta inspekce nejpozději pátý den, tedy ne později než doba pro domněnku. Platí pro každý den v týdnu. -/
theorem stanovisko_vcas_bez_svatku : ∀ d : Fin 7, konecStanoviska vikend d.val ≤ konecDomnenky d.val := by decide

/-- Nález N5: žádost odeslaná ve čtvrtek (den 3) a doručená v pátek. Inspekce má čas do středy (den 9), ale pět dnů od odeslání uplyne už v úterý (den 8). -/
theorem domnenka_predbehne : konecStanoviska vikend 4 = 9 ∧ konecDomnenky 3 = 8 := by decide

/-- Nález N5: stačí i jediný svátek. Žádost odeslaná a doručená ve čtvrtek, pondělí je svátek: inspekce má čas do středy, pět dnů uplyne v úterý. -/
theorem domnenka_predbehne_svatek : konecStanoviska (fun d => vikend d || d == 7) 3 = 9 ∧ konecDomnenky 3 = 8 := by decide

/-- Finanční záruka je vždy celý násobek tisíce a nejméně 10 000 Kč. -/
theorem zaruka_tvar (m a s km k : Nat) : zaruka m a s km k % 1000 = 0 ∧ 10000 ≤ zaruka m a s km k := by
  unfold zaruka
  constructor <;> omega

/-- Finanční záruka nikdy nepokryje méně, než kolik vychází ze vzorce. Obě strany jsou vynásobené 10 000 000. -/
theorem zaruka_kryje (m a s km k : Nat) : m * (10000 * (a + s) + (km + 600) * k) ≤ 10000000 * zaruka m a s km k := by
  unfold zaruka nahoru
  generalize m * (10000 * (a + s) + (km + 600) * k) = x
  omega

/-- Každý přestupek z § 117 až 122 má právě jednu horní hranici pokuty. -/
theorem pokuta_prave_jedna : ∀ x ∈ prestupky, (pokuty x).length = 1 := by decide +kernel

/-- Každý přestupek z § 117 až 122 má v § 123 právě jedno písmeno, které určuje příslušný úřad. -/
theorem urad_prave_jeden : ∀ x ∈ prestupky, (prislusne x).length = 1 := by decide +kernel

/-- Počet skutkových podstat § 117 až 122, když se body počítají zvlášť. Žádná se neopakuje. -/
theorem pocet_prestupku : prestupky.length = 216 ∧ prestupky.Nodup := by decide +kernel

/-- Tam, kde § 124 dělení pokuty určuje, se rozdělí celá. -/
theorem deleni_je_cele : ∀ u : Fin 7, ∀ o : Bool, ∀ x ∈ deleniPokuty u.val o, x.1 + x.2.1 + x.2.2 = 100 := by decide

end Zakon541.Vety
