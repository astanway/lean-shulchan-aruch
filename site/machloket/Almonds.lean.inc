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

theorem insideOnly :
    position0 true false true = .unknown ∧
    heading false true = .yes ∧ conjunction false true = .no := by decide

end Machloket.yd_87_3
