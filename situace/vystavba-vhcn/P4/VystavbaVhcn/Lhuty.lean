import Std
namespace Vhcn.Lhuty

-- Day 0 = Friday 2027-01-01. Use offsets, never YYYYMMDD arithmetic.
def starts : List Nat := [0,31,59,90,120,151,181,212,243,273,304,334,
  365,396,425,456,486,517,547,578,609,639,670,700,731]
def base (i : Nat) := starts[i]?.getD 731
def mi (d : Nat) := (starts.takeWhile (· ≤ d)).length - 1
def months (d n : Nat) :=
  let i := mi d
  min (base (i+n) + (d - base i)) (base (i+n+1) - 1)
def fixed := [(1,1),(5,1),(5,8),(7,5),(7,6),(9,28),(10,28),(11,17),(12,24),(12,25),(12,26)]
def holidays := [84,87,469,472] ++ [0,12].flatMap fun y =>
  fixed.map fun (m,d) => base (y+m-1)+d-1
def work (d : Nat) : Bool := (d+4)%7 < 5 && !holidays.contains d
def seek (d : Nat) : Nat → Nat
 | 0 => d
 | k+1 => if work d then d else seek (d+1) k
def roll (adj : Bool) (d : Nat) := if adj then seek d 7 else d
def wd (d : Nat) : Nat → Nat
 | 0 => d
 | k+1 => seek (wd d k + 1) 7

theorem seek_bounds (d k : Nat) : d ≤ seek d k ∧ seek d k ≤ d+k := by
 induction k generalizing d with
 | zero => simp [seek]
 | succ k ih =>
   have h := ih (d+1)
   simp only [seek]
   split <;> omega

theorem seek_first (d b k : Nat) (h : work b = true) (hle : d ≤ b) :
    seek d k ≤ b := by
 induction k generalizing d with
 | zero => exact hle
 | succ k ih =>
   simp only [seek]
   split
   · exact hle
   · rename_i hn
     have : d ≠ b := by intro e; subst d; contradiction
     exact ih (d+1) (by omega)

theorem seek_success (d b k : Nat) (h : work b = true) (hl : d ≤ b)
    (hu : b ≤ d+k) : work (seek d k) = true := by
 induction k generalizing d with
 | zero =>
   have : d = b := by omega
   subst d; exact h
 | succ k ih =>
   simp only [seek]
   split
   · assumption
   · rename_i hn
     have : d ≠ b := by intro e; subst d; contradiction
     exact ih (d+1) (by omega) (by omega)

theorem roll_ge (a : Bool) (d : Nat) : d ≤ roll a d := by
 cases a
 · exact Nat.le_refl _
 · exact (seek_bounds d 7).1

theorem roll_cross (a : Bool) (d b : Nat) (hb : a = true → work b = true) :
    b < roll a d ↔ b < d := by
 constructor
 · intro h
   by_cases e : d ≤ b
   · cases a
     · exact False.elim ((Nat.not_lt.mpr e) h)
     · exact False.elim ((Nat.not_lt.mpr (seek_first d b 7 (hb rfl) e)) h)
   · omega
 · intro h; exact Nat.lt_of_lt_of_le h (roll_ge a d)

def critical (issue bound window : Nat) := bound + 1 - (issue + window)
theorem threshold (a : Bool) (i b w n : Nat) (hb : a = true → work b = true) :
    b < roll a (i+n+w) ↔ critical i b w ≤ n := by
 rw [roll_cross a _ b hb]
 unfold critical
 omega

theorem sharp (a : Bool) (i b w : Nat) (hb : a = true → work b = true) :
    b < roll a (i+critical i b w+w) ∧
    ∀ n < critical i b w, roll a (i+n+w) ≤ b := by
 constructor
 · exact (threshold a i b w _ hb).2 (Nat.le_refl _)
 · intro n hn
   exact Nat.not_lt.mp (fun h => (Nat.not_le.mpr hn) ((threshold a i b w n hb).1 h))

theorem safe_iff (z b w : Nat) :
    (∀ p : Nat, z ≤ p → p ≤ z+w → p ≤ b) ↔ z+w ≤ b := by
 constructor
 · intro h; exact h (z+w) (by omega) (by omega)
 · intro h p _ hp; omega

theorem wd_strict (d : Nat) : ∀ {i j : Nat}, i < j → wd d i < wd d j := by
 intro i j h
 induction j with
 | zero => omega
 | succ j ih =>
   have a := (seek_bounds (wd d j + 1) 7).1
   change wd d i < seek (wd d j + 1) 7
   by_cases e : i = j
   · subst i; omega
   · have := ih (by omega); omega

theorem wd_add (d i j : Nat) : wd (wd d i) j = wd d (i+j) := by
 induction j with
 | zero => rfl
 | succ j ih =>
   change seek (wd (wd d i) j + 1) 7 = seek (wd d (i+j) + 1) 7
   rw [ih]

theorem overlap (d lag : Nat) :
    (wd (wd d lag) 15 < wd d 20 ↔ lag < 5) ∧
    (wd (wd d lag) 15 = wd d 20 ↔ lag = 5) ∧
    (wd (wd d lag) 15 > wd d 20 ↔ lag > 5) := by
 rw [wd_add]
 have h1 := wd_strict d (i:=lag+15) (j:=20)
 have h2 := wd_strict d (i:=20) (j:=lag+15)
 by_cases h : lag+15 = 20
 · rw [h]; omega
 · rcases Nat.lt_or_gt_of_ne h with h | h
   · have := h1 h; omega
   · have := h2 h; omega

def classify (special : Bool) (last bound : Nat) (motion : Option Nat) : String :=
 match motion with
 | none => if last > bound then "BEZ_PODNETU_PO_MEZI" else
     if special then "BEZ_PODNETU_NELZE" else "MOZNO_EX_OFFICIO"
 | some p => if p > last then "POZDNI_PODNET" else
     if p > bound then "VCASNY_PO_MEZI" else
     if p = bound then "NULOVA_REZERVA" else "KLADNA_REZERVA"

theorem gap_iff (s : Bool) (l b p : Nat) :
    classify s l b (some p) = "VCASNY_PO_MEZI" ↔ b < p ∧ p ≤ l := by
 simp only [classify]
 by_cases x : p > l
 · simp [x]
 · by_cases y : p > b
   · simp [x,y]; omega
   · have h : ¬ b < p := y
     by_cases z : p = b
     · subst p; simp [show ¬ l < b from x]
     · simp [x,y,z]

theorem no_gap (s : Bool) (l b p : Nat) (h : l ≤ b) :
    classify s l b (some p) ≠ "VCASNY_PO_MEZI" := by
 rw [Ne, gap_iff]; omega

inductive State where
 | pending | decided | fiction | issued | published | closed
 deriving DecidableEq, Repr
open State
inductive Edge (m : Nat) : State → Nat → State → Nat → Prop where
 | decide (t u : Nat) : t ≤ u → u ≤ m → Edge m pending t decided u
 | expire (t : Nat) : t ≤ m → Edge m pending t fiction m
 | certify (u : Nat) : m < u → Edge m fiction m issued u
 | publish (t u : Nat) : t ≤ u → Edge m issued t published u
 | finish (t u : Nat) : t ≤ u → Edge m published t closed u

inductive Path (m : Nat) : State → Nat → State → Nat → Prop where
 | refl (s t) : Path m s t s t
 | step {s t a b u v} : Edge m s t a b → Path m a b u v → Path m s t u v

theorem chronology {m s t a b} (p : Path m s t a b) : t ≤ b := by
 induction p with
 | refl => exact Nat.le_refl _
 | step e _ ih => cases e <;> omega

theorem terminal {m s t a b} (h : s = decided ∨ s = closed)
    (p : Path m s t a b) : s = a ∧ t = b := by
 cases p with
 | refl => exact ⟨rfl,rfl⟩
 | step e _ => cases e <;> simp_all

theorem exclusion {m t u} : ¬ Path m decided t fiction u := by
 intro p
 have := (terminal (Or.inl rfl) p).1
 contradiction

theorem reachable (m i n p : Nat) (hi : m < i) (hp : i+n ≤ p) :
    Path m pending 0 closed p :=
 .step (.expire 0 (Nat.zero_le _)) (.step (.certify i hi)
   (.step (.publish i (i+n) (by omega)) (.step (.finish (i+n) p hp) (.refl _ _))))

theorem reachable_gap (m i n b w : Nat) (a : Bool)
    (hi : m < i) (hb : a = true → work b = true) :
    (∃ p, Path m pending 0 closed p ∧ i+n ≤ p ∧
      classify true (roll a (i+n+w)) b (some p) = "VCASNY_PO_MEZI") ↔
      critical i b w ≤ n := by
 rw [← threshold a i b w n hb]
 constructor
 · rintro ⟨p, _, _, h⟩
   exact Nat.lt_of_lt_of_le ((gap_iff _ _ _ _).1 h).1 ((gap_iff _ _ _ _).1 h).2
 · intro h
   have le : i+n ≤ roll a (i+n+w) := Nat.le_trans (by omega : i+n ≤ i+n+w) (roll_ge _ _)
   exact ⟨_, reachable _ _ _ _ hi le, le, (gap_iff _ _ _ _).2 ⟨h,Nat.le_refl _⟩⟩

theorem zero_reserve (s : Bool) (l b p : Nat) :
    classify s l b (some p) = "NULOVA_REZERVA" ↔ p = b ∧ p ≤ l := by
 by_cases x : p = b
 · subst p; by_cases h : l < b <;> simp [classify,h] <;> omega
 · by_cases h : l < p <;> by_cases k : b < p <;> simp [classify,x,h,k]

end Vhcn.Lhuty
