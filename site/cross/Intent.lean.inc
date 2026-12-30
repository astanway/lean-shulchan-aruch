/- These conclusions have different local effects. Yes in CM refers to undoing
   a land sale. Only the CM column uses the circumstantial evidence switch. -/
namespace CrossBook.words_and_intent

theorem spoken (evidence : Bool) :
    [oc true evidence, yd true evidence, eh true evidence, cm true evidence] =
    [.yes, .yes, .yes, .yes] := by cases evidence <;> decide

theorem privateIntent (evidence : Bool) :
    oc false evidence = .yes ∧ yd false evidence = .no ∧ eh false evidence = .no ∧
    (cm false evidence = .yes ↔ evidence = true) := by cases evidence <;> decide

end CrossBook.words_and_intent
