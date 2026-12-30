namespace Machloket.eh_119_7

/- Two hypothetical ways to apply the visibility rationale of §243.
   They test what the single suspicion flag leaves unspecified.
   Neither completion is attributed to Terumat HaDeshen.
   A negative answer means no clear permission in this test. -/
def residenceTest (distant suspicion evidenceOfFrequentContact : Bool) : Answer :=
  if distant && !(suspicion && evidenceOfFrequentContact) then .yes else .no

theorem agreesWhereKnown (distant suspicion contact : Bool)
    (known : position0 distant suspicion ≠ .unknown) :
    residenceTest distant suspicion contact = position0 distant suspicion := by
  cases distant <;> cases suspicion <;> cases contact <;> first | rfl | exact absurd rfl known

theorem missingDistinction (distant suspicion : Bool) :
    (residenceTest distant suspicion false ≠ residenceTest distant suspicion true ↔
     position0 distant suspicion = .unknown) := by
  cases distant <;> cases suspicion <;> decide

end Machloket.eh_119_7
