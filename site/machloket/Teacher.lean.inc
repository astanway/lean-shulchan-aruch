namespace Machloket.cm_334_4

/- The second column models Chatam Sofer. Mask 1 sets preference for rest,
   no knowledge of the risk and no continuing group lesson. The statements
   below test only what follows from the encoded constraints. Neither
   completion is an attribution or an additional vote. -/

def recorded (i : Nat) := position1 (i.testBit 0) (i.testBit 1) (i.testBit 2)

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
    The two unresolved comparisons stay open when the risk was unknown. -/
theorem continuingClass (prefersRest knewRisk : Bool) :
    position5 prefersRest knewRisk true = (if knewRisk then .no else .yes) ∧
    position1 prefersRest false true = .unknown ∧
    position4 prefersRest false true = .unknown := by
  cases prefersRest <;> cases knewRisk <;> decide

end Machloket.cm_334_4
