namespace Machloket.cm_67_20

/- A scholar's own written declaration reaches willing judges in time.
   Paz §4 treats its delivery as addressing them in person. Compare the
   stricter hypothesis that R. Yechiel requires physical presence even
   when the court receives the letter. This is a sensitivity test only. -/
def physicalPresence (present written : Bool) : Answer :=
  if present then position0 present written else .no

theorem remoteWritingOnly (present written : Bool) :
    (position0 present written ≠ physicalPresence present written ↔
        present = false ∧ written = true) ∧
    (position0 present written ≠ position1 present written ↔
        present = false ∧ written = false) := by
  cases present <;> cases written <;> decide

end Machloket.cm_67_20
