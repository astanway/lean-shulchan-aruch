namespace Machloket.oc_587_2

/- Mishnah Berurah 585:5 distinguishes the days for a genuine doubt.
   This comparison changes only the ground for repetition. A known
   invalid blast is outside its domain. The table uses the first day. -/
def repeatForDoubt (firstDay doubt : Bool) : Answer :=
  if firstDay && doubt then .yes else .no

theorem dayAndHearing (stayed doubt : Bool) :
    position1 stayed doubt = repeatForDoubt true doubt ∧
    repeatForDoubt false doubt = .no ∧
    (repeatForDoubt true doubt ≠ repeatForDoubt false doubt ↔ doubt = true) := by
  cases stayed <;> cases doubt <;> decide

end Machloket.oc_587_2
