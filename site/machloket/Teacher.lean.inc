namespace Machloket.cm_334_4

/- The second column models Chatam Sofer. Mask 1 sets preference for rest,
   no knowledge of the risk and no continuing group lesson. The statements
   below test only what follows from the encoded constraints. Neither
   completion is an attribution or an additional vote. -/

def current (i : Nat) := position1 (i.testBit 0) (i.testBit 1) (i.testBit 2)

/-- Prior to the Sema cross-reference, masks 1 and 4 were also open. -/
def recorded (i : Nat) := if i = 1 ∨ i = 4 then .unknown else current i

def compatible (candidate : Nat → Answer) : Prop :=
  ∀ i, recorded i ≠ .unknown → candidate i = recorded i

def fillOne (a : Answer) (i : Nat) := if i = 1 then a else recorded i

theorem preservesRecorded (a : Answer) : compatible (fillOne a) := by
  intro i known
  by_cases h : i = 1
  · subst i
    exact (known rfl).elim
  · simp [fillOne, h]

theorem preferenceUnderdetermined :
    recorded 0 = .yes ∧ recorded 1 = .unknown ∧
    compatible (fillOne .yes) ∧ compatible (fillOne .no) ∧
    fillOne .yes 1 ≠ fillOne .no 1 :=
  ⟨rfl, rfl, preservesRecorded _, preservesRecorded _, by decide⟩

/-- The disagreement on the usual facts persists even if this one gap
    is filled either way. It compares Riva and R. Yoel as reported. -/
theorem ordinaryRate :
    position4 false false false = .no ∧
    position5 false false false = .yes ∧ opposition (run 0) = true := by decide

/-- Test our extension of R. Yoel via Tashbetz I §64. On a continuing
    lesson of unchanged effort, only prior knowledge changes this rate.
    We read Riva's assessment as following the individual pupil’s loss
    of instruction. The amount deducted could be zero. Chatam Sofer’s
    combined case remains open when work continues despite a wish to rest. -/
theorem continuingClass (prefersRest knewRisk : Bool) :
    position5 prefersRest knewRisk true = (if knewRisk then .no else .yes) ∧
    position1 prefersRest false true = (if prefersRest then .unknown else .yes) ∧
    position4 prefersRest false true = .no := by
  cases prefersRest <;> cases knewRisk <;> decide

/-- The two conditional inferences leave the combined setting undecided.
    These are possible completions, not additional attributed positions. -/
def groupReading (a : Answer) (i : Nat) := if i = 5 then a else current i

theorem preservesCurrent (a : Answer) (i : Nat) (known : current i ≠ .unknown) :
    groupReading a i = current i := by
  by_cases h : i = 5
  · subst i
    exact (known rfl).elim
  · simp [groupReading, h]

theorem combinedPreference :
    current 1 = .no ∧ current 4 = .yes ∧ current 5 = .unknown ∧
    groupReading .yes 5 ≠ groupReading .no 5 := by decide

end Machloket.cm_334_4
