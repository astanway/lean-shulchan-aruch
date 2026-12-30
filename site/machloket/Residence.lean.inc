namespace Machloket.eh_119_7

/- The sixth review left the source of suspicion unspecified. The seventh
   tests one narrower reading. A report adds no independent fact when it
   concerns only §243's business visits to the second husband. -/
inductive Basis where
  | visitsOnly | unspecified | independentConcern | directBusiness

/-- Clear permission for the homes alone under the proposed reading.
    Even direct business does not by itself decide a separate housing question. -/
def homes (distant suspicion : Bool) (basis : Basis) : Answer :=
  if !distant then .no
  else if !suspicion then .yes
  else match basis with
    | .visitsOnly => .yes
    | _ => .unknown

/-- Test the dealings separately. The reported visits are with the new husband. -/
def dealings (basis : Basis) : Answer :=
  match basis with
  | .visitsOnly => .yes
  | .directBusiness => .no
  | _ => .unknown

def sixth (distant suspicion : Bool) : Answer :=
  if distant then (if suspicion then .unknown else .yes) else .no

theorem preservesSixth (d s : Bool) :
    homes d s .unspecified = sixth d s ∧
    homes d s .visitsOnly = position0 d s ∧
    (position0 d s ≠ sixth d s ↔ d = true ∧ s = true) := by
  cases d <;> cases s <;> decide

theorem scope :
    homes true true .visitsOnly = .yes ∧
    homes true true .independentConcern = .unknown ∧
    homes true true .directBusiness = .unknown ∧
    dealings .directBusiness = .no ∧ dealings .visitsOnly = .yes ∧
    run 3 = [.yes, .no] := by decide

/-- Without the new premise both possible completions are still distinguishable. -/
theorem alternative :
    homes true true .unspecified = .unknown ∧
    opposition ((run 3).set 0 .yes) = true ∧
    opposition ((run 3).set 0 .no) = false := by decide

end Machloket.eh_119_7
