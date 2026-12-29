import Std

namespace Vhcn.Protipriklad
-- Days are ordinal days in 2027. filing := date of a participant's motion.
def jan (d : Nat) := d
def mar (d : Nat) := 31 + 28 + d
def apr (d : Nat) := 31 + 28 + 31 + d
def may (d : Nat) := 31 + 28 + 31 + 30 + d

def timely (publication filing : Nat) : Prop :=
  publication < filing ∧ filing ≤ publication + 15

-- This is the time condition only, not a sufficient legal basis for a decision.
def gap (publication cutoff : Nat) : Prop :=
  ∃ filing : Nat, timely publication filing ∧ cutoff < filing

theorem gap_iff (publication cutoff : Nat) :
    gap publication cutoff ↔ cutoff < publication + 15 := by
  unfold gap timely
  constructor
  · rintro ⟨f, ⟨_, h⟩, k⟩
    exact Nat.lt_of_lt_of_le k h
  · intro h
    exact ⟨publication + 15, ⟨by omega, Nat.le_refl _⟩, h⟩

theorem safe_if_aligned (publication cutoff : Nat)
    (h : publication + 15 ≤ cutoff) : ¬ gap publication cutoff := by
  rw [gap_iff]
  omega

-- VHCN §11(4)-(5), fixed March-May calendar instance, not a 60-day
-- replacement for two calendar months. March 5 -> May 5 is 61 days.
def issue := mar 12
def cutoffA := may 5
def publish (delay : Nat) := issue + delay

theorem calendar :
    jan 4 + 60 = mar 5 ∧ mar 5 + 7 = issue ∧
    cutoffA = mar 5 + 61 ∧ publish 45 = apr 26 ∧
    apr 26 + 15 = may 11 ∧ cutoffA + 6 = may 11 := by decide

theorem threshold (delay : Nat) :
    gap (publish delay) cutoffA ↔ 40 ≤ delay := by
  rw [gap_iff]
  unfold publish issue mar cutoffA may
  omega

theorem no_gap_through_39 (d : Nat) (h : d ≤ 39) :
    ¬ gap (publish d) cutoffA := by
  rw [threshold]
  omega

theorem first_gap : gap (publish 40) cutoffA := by
  exact (threshold 40).mpr (Nat.le_refl _)

theorem witness :
    timely (publish 45) (may 11) ∧ cutoffA < may 11 := by
  unfold timely
  decide

-- A trace in the reduced model. The lawfulness of a delay is NOT assumed.
def trace (d f : Nat) : Prop :=
  jan 4 + 60 = mar 5 ∧ mar 5 < issue ∧ issue ≤ publish d ∧
  timely (publish d) f

theorem counterexample :
    ¬ (∀ d f : Nat, trace d f → f ≤ cutoffA) := by
  intro universal
  have t : trace 45 (may 11) := by
    unfold trace timely
    decide
  exact (Nat.not_le_of_lt witness.2) (universal 45 (may 11) t)

-- Extra control: a deadline measured from publication with at least
-- fifteen days available cannot exhibit this particular defect.
theorem publication_based (p span : Nat) (h : 15 ≤ span) :
    ¬ gap p (p + span) :=
  safe_if_aligned p (p + span) (Nat.add_le_add_left h p)

-- A decision issued on or before the limit excludes the time trigger.
inductive Decision where
  | unknown
  | missing
  | issued (onDay : Nat)

def trigger (limit today : Nat) (status : Decision) : Bool :=
  match status with
  | .unknown => false
  | .missing => decide (limit ≤ today)
  | .issued d => decide (limit ≤ today ∧ limit < d)

theorem no_trigger_if_timely (limit today d : Nat) (h : d ≤ limit) :
    trigger limit today (.issued d) = false := by
  simp [trigger, Nat.not_lt_of_ge h]

theorem unknown_blocks (limit today : Nat) :
    trigger limit today .unknown = false := rfl

-- P1: return a fragment ID only if exactly one candidate is present.
def resolve : List Nat → Option Nat
  | [x] => some x
  | _ => none

theorem unique_if_resolved (xs : List Nat) (k : Nat)
    (h : resolve xs = some k) : xs = [k] := by
  cases xs with
  | nil => simp [resolve] at h
  | cons x tail =>
    cases tail with
    | nil => simp [resolve] at h; rw [h]
    | cons y ys => simp [resolve] at h

theorem duplicate_2n : resolve [7529987, 1254562385] = none := rfl

-- Reduced P3 transition system. Constants for the ends of the EU and
-- defect-check windows are supplied by P3 for this one Czech calendar.
inductive Phase where
  | ready | filed | screened | clean | waiting | presumed | certified
  | published (onDay : Nat)
  | submitted (onDay : Nat) (filing : Nat)

inductive Reach : Phase → Prop where
  | start : Reach .ready
  | file : Reach .ready → Reach .filed
  | noRefusal : Reach .filed → Reach .screened
  | noNotice : Reach .screened → Reach .clean
  | noExtension : Reach .clean → Reach .waiting
  | lapse : Reach .waiting → trigger (jan 4 + 60) (mar 5) .missing = true →
      Reach .presumed
  | certify : Reach .presumed → mar 5 < issue → Reach .certified
  | post (p : Nat) : Reach .certified → issue ≤ p → Reach (.published p)
  | submit (p f : Nat) : Reach (.published p) → timely p f → Reach (.submitted p f)

theorem reachable_witness :
    Reach (.submitted (apr 26) (may 11)) ∧ cutoffA < may 11 := by
  have w : Reach .waiting :=
    .noExtension (.noNotice (.noRefusal (.file .start)))
  have a : Reach .presumed := .lapse w (by decide)
  have b : Reach .certified := .certify a (by decide)
  have c : Reach (.published (apr 26)) := .post _ b (by decide)
  exact ⟨.submit _ _ c witness.1, witness.2⟩

theorem reachable_refutation :
    ¬ (∀ p f, Reach (.submitted p f) → f ≤ cutoffA) := by
  intro h
  exact Nat.not_le_of_lt reachable_witness.2 (h _ _ reachable_witness.1)

theorem guarded_safety (p f : Nat) (h : Reach (.submitted p f))
    (guard : p ≤ issue + 39) : f ≤ cutoffA := by
  cases h with
  | submit _ _ _ ht =>
    unfold timely at ht
    unfold cutoffA may
    unfold issue mar at guard
    omega

end Vhcn.Protipriklad
