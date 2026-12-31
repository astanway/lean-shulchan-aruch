-- Stated examples can leave the governing reason open. In each passage two
-- readings agree on every case the text names and part on one it omits.
-- Court.joins 9 counts only nine in the larger court. Court.joins 6 counts
-- any majority. Both fit nine and one, one and nine, and five and five.
theorem courtExamplesLeaveCutOpen :
    Court.fits 6 ∧ Court.fits 9 ∧ ∀ n, 0 < n → n < 10 →
      (Court.joins 9 n ≠ Court.joins 6 n ↔ 6 ≤ n ∧ n ≤ 8) := by
  refine ⟨(Court.possible 6).mpr (by omega), (Court.possible 9).mpr (by omega), ?_⟩
  intro n lo hi
  simp [Court.joins]
  omega

-- The four genres of OC 47:2 and its gloss all explain law. Spoken or
-- not, they cannot separate the two reasons. Spoken aggadah does.
theorem blessingExamplesLeaveReasonOpen (spoken : Bool) :
    (Blessing.comparison true spoken).1 = (Blessing.comparison true spoken).2 ∧
    (Blessing.comparison false true).1 ≠ (Blessing.comparison false true).2 := by
  cases spoken <;> decide

-- In both passages the narrower reading never accepts a case that the
-- broader reading rejects.
theorem narrowWithinBroad (n : Nat) (l s : Bool) :
    (Court.joins 9 n = true → Court.joins 6 n = true) ∧
    ((Blessing.comparison l s).1 = true → (Blessing.comparison l s).2 = true) := by
  refine ⟨?_, Blessing.narrowImpliesBroad l s⟩
  simp [Court.joins]
  omega

def pair (answers : Bool × Bool) := [answers.1, answers.2]
#eval [[Court.joins 9 9, Court.joins 6 9], [Court.joins 9 5, Court.joins 6 5],
  [Court.joins 9 7, Court.joins 6 7], pair (Blessing.comparison true true),
  pair (Blessing.comparison true false), pair (Blessing.comparison false true)]
