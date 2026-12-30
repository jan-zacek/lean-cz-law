/-!
# Rozpočtové určení daní: váhy a koeficienty

Zákon č. 243/2000 Sb., § 3 odst. 2, § 4 odst. 2 a 5 a přílohy č. 1 a 2, ve znění od 29. 8. 2026.
Váhy a násobky jsou v desetitisícinách, procenta krajů v miliontinách procenta.
-/
namespace Obec.Dane

/-- § 4 odst. 2 a 5: výměra 0,0280, obyvatelé 0,0932, žáci 0,1515, přechody nebo přepočítací koeficient 0,7273. -/
def vahyObci : List Nat := [280, 932, 1515, 7273]
/-- § 3 odst. 2: procento z přílohy č. 1 s vahou 0,9222, žáci s vahou 0,0778. -/
def vahyKraju : List Nat := [9222, 778]
/-- Příloha č. 1, v pořadí krajů podle zákona. -/
def procentaKraju : List Nat :=
  [3183684, 13774311, 8607201, 7248716, 3772990, 8242502, 4681207, 6442233, 5555168, 7338590, 9526055, 6751705, 5251503, 9624135]

/-- Váhy dávají dohromady přesně jedničku, takže se rozdělí celý podíl. -/
theorem vahy_daji_celek : vahyObci.sum = 10000 ∧ vahyKraju.sum = 10000 := by decide

/-- Procenta čtrnácti krajů dávají přesně 100. -/
theorem kraje_daji_sto : procentaKraju.length = 14 ∧ procentaKraju.sum = 100 * 1000000 := by decide

/-- Příloha č. 2: násobek postupných přechodů pro obec s `n` obyvateli, v desetitisícinách. -/
def nasobek (n : Nat) : Nat :=
  if n ≤ 50 then 10000 * n
  else if n ≤ 2000 then 500000 + 10700 * (n - 50)
  else if n ≤ 30000 then 21365000 + 11523 * (n - 2000)
  else 344009000 + 13663 * (n - 30000)

/-- Pásma na sebe přesně navazují: na hranici dá vyšší pásmo stejný výsledek jako nižší. -/
theorem pasma_navazuji :
    nasobek 50 = 500000 + 10700 * (50 - 50) ∧ nasobek 2000 = 21365000 + 11523 * (2000 - 2000) ∧
    nasobek 30000 = 344009000 + 13663 * (30000 - 30000) := by decide

/-- Jeden obyvatel navíc zvýší násobek vždy aspoň o 1,0000 a nejvýš o 1,3663. Skok na hranici pásma nevzniká. -/
theorem prirustek_bez_skoku (n : Nat) : nasobek n + 10000 ≤ nasobek (n + 1) ∧ nasobek (n + 1) ≤ nasobek n + 13663 := by
  unfold nasobek; repeat' split
  all_goals omega

/-- Větší obec má vždy vyšší násobek. -/
theorem nasobek_roste {m n : Nat} (h : m < n) : nasobek m < nasobek n := by
  induction n with
  | zero => omega
  | succ k ih =>
    have p := (prirustek_bez_skoku k).1
    rcases Nat.lt_succ_iff_lt_or_eq.mp h with q | q
    · have := ih q; omega
    · subst q; omega

end Obec.Dane
