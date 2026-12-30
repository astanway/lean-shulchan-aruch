namespace Machloket.yd_87_3

/- Yam Shel Shlomo, Chullin 8:52, fol. 73a. Compare the printed heading
   (בתוכן או בצידן) with the conjunction in the body (בתוכן ובצידן).
   These are two readings of a poultry example. They do not decide who
   supplied the heading or what Taz intended by his shorter report. -/

def heading (rim inside : Bool) : Answer :=
  if rim || inside then .yes else .no

def conjunction (rim inside : Bool) : Answer :=
  if rim && inside then .yes else .no

theorem onePlacementSeparates (rim inside : Bool) :
    (heading rim inside ≠ conjunction rim inside ↔ rim ≠ inside) ∧
    position4 true rim inside = conjunction rim inside := by
  cases rim <;> cases inside <;> decide

/-- In 8:102 Maharshal revisits the chicken example of 8:52 and names
    the rim. That reference directly concerns poultry. With almonds only
    at the rim this reading also differs from requiring both places. -/
theorem rimReading (rim inside : Bool) :
    position0 true rim inside = (if rim then .yes else .no) ∧
    (position0 true rim inside ≠ heading rim inside ↔ rim = false ∧ inside = true) ∧
    (position0 true rim inside ≠ conjunction rim inside ↔ rim = true ∧ inside = false) := by
  cases rim <;> cases inside <;> decide

/-- Conditional on reading Shakh’s comparison to Be’er Sheva as including
    placement, the rim determines the result for both meats. -/
theorem sharedRim (poultry rim inside : Bool) :
    position0 poultry rim inside = (if rim then .yes else .no) := by
  cases poultry <;> cases rim <;> cases inside <;> decide

theorem insideOnly :
    position0 true false true = .no ∧ position0 false false true = .no ∧
    heading false true = .yes ∧ conjunction false true = .no := by decide

end Machloket.yd_87_3
