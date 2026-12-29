import Std
namespace Vhcn.Pravidla
-- Age is the number of completed working days after receipt.
-- Checked absence includes the operator identity check. No grant/refusal output.
inductive Evidence where
  | available | absent | unknown | exempt
  deriving DecidableEq, Repr
inductive Step where
  | checkFacts | consider | outside | noSignal
  deriving DecidableEq, Repr

def screen (e : Evidence) (age : Nat) : Step :=
  match e with
  | .unknown => .checkFacts
  | .absent => if age ≤ 15 then .consider else .outside
  | _ => .noSignal

theorem afterWindow (e : Evidence) (age : Nat) (h : 15 < age) :
    screen e age ≠ .consider := by
  cases e <;> simp [screen, Nat.not_le_of_lt h]

theorem unknownRequiresCheck (age : Nat) :
    screen .unknown age = .checkFacts := by rfl

-- Known length of the legally assessed unit, in millimetres.
def shortWork (mm : Option Nat) : Bool :=
  match mm with
  | none => false
  | some n => decide (n ≤ 100000)

theorem noMissingLength : shortWork none = false := by rfl
theorem splitCounterexample :
    shortWork (some 80000) = true ∧
    shortWork (some (3 * 80000)) = false := by decide

-- Readiness status on the effective date is a premise.
def transition (startedBefore incomplete oldEntry : Bool) : Bool :=
  startedBefore && incomplete && !oldEntry

theorem priorEntry (a b : Bool) : transition a b true = false := by
  cases a <;> cases b <;> rfl

-- Distinguish the two review mechanisms, assuming all other premises hold.
inductive Track where
  | special | accelerated
def reviewPossible (t : Track) (motion : Bool) : Bool :=
  match t with
  | .special => motion
  | .accelerated => true

theorem differentReview :
    reviewPossible .special false ≠ reviewPossible .accelerated false := by decide

end Vhcn.Pravidla
