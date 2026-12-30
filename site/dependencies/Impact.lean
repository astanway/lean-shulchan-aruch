/- Each intervention replaces one principle at fixed facts. A wire selects the
   conclusion it governs. Projections translate a local fact mask into the
   premises of that principle. Unwired positions keep their original reading. -/
namespace DependencyGraph
open CrossBook

structure Wire where
  column : Nat
  project : Nat → Nat
  replacement : Nat → Answer

def propagate (before : Nat → List Answer) (wires : List Wire) (mask : Nat) :=
  wires.foldl (fun row w => row.set w.column (w.replacement (w.project mask))) (before mask)

/-- The intervention leaves every unrelated column intact for all fact masks,
    including masks outside the published examples. -/
theorem preserves_unrelated (before : Nat → List Answer) (wires : List Wire)
    (mask column : Nat) (untouched : ∀ w ∈ wires, w.column ≠ column) :
    (propagate before wires mask)[column]? = (before mask)[column]? := by
  unfold propagate
  generalize before mask = row
  induction wires generalizing row with
  | nil => rfl
  | cons head tail ih =>
    rw [List.foldl_cons, ih (fun w hw => untouched w (List.mem_cons_of_mem _ hw))]
    exact List.getElem?_set_ne (untouched head (by simp))

def changedColumns (before after : List Answer) :=
  (List.range before.length).filter fun j => before[j]? != after[j]?

def verified (width : Nat) (before : Nat → List Answer) (wires : List Wire)
    (rows : List (List Answer)) (changes : List (List Nat)) (flips : List Nat) : Bool :=
  let masks := List.range (2 ^ width)
  let after := propagate before wires
  rows == masks.map after &&
    changes == masks.map (fun i => changedColumns (before i) (after i)) &&
    flips == masks.filter (fun i => compareAnswers (before i) != compareAnswers (after i)) &&
    masks.all fun i => wires.all fun w => w.column < (before i).length

end DependencyGraph
