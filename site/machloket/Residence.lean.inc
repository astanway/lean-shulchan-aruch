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

/- Separate comparison of preventive distance rules. This does not supply
   an answer in Terumat HaDeshen's name. "yes" concerns geography alone.
   No inference about misconduct, permission to visit or authority to evict. -/
inductive Grounds where
  | indications | courtFindsSeclusion | specificPair

inductive Area where
  | roadOnly | sameNeighborhood | separateWithNoContact

def distanceRule (g : Grounds) (a : Area) : Answer :=
  match g, a with
  | .indications, _ | _, .roadOnly => .unknown
  | _, .sameNeighborhood => .no
  | _, .separateWithNoContact => .yes

def distances : List Answer :=
  [Grounds.indications, .courtFindsSeclusion, .specificPair].flatMap fun g =>
    [Area.roadOnly, .sameNeighborhood, .separateWithNoContact].map (distanceRule g)

theorem roadInsufficient (g : Grounds) :
    distanceRule g .roadOnly = .unknown ∧ homes true true .independentConcern = .unknown := by
  cases g <;> decide

theorem separateQuestions :
    distanceRule .specificPair .separateWithNoContact = .yes ∧
    homes true true .independentConcern = .unknown ∧
    dealings .independentConcern = .unknown := by decide

/-- In Nachalat Avot EH §31, assuming his corroborating circumstances
    and denial, can the man be displaced from the shared neighborhood?
    Bareli's reading permits earlier action when the court finds risk. -/
inductive Tenancy where
  | unexpired | renewal

def displacement : Tenancy → Answer
  | .unexpired => .no
  | .renewal => .yes

theorem leaseBoundary :
    displacement .unexpired = .no ∧ displacement .renewal = .yes := by decide

/- First question: does this precedent direct separate neighborhoods?
   Second question: a different, narrower proposition in each example.
   The complaint rows assume EH 178:20. Its application to former spouses
   is an analogy. No row supplies a new answer for §243. -/
inductive EvidenceCase where
  | pursuit | neighbors | reputation | eyewitness | stigma | retelling | entry
  | lock | bypass | warning | familiarity | meals
  deriving DecidableEq

namespace EvidenceCase

def separation : EvidenceCase → Answer
  | .pursuit | .neighbors | .reputation | .eyewitness => .yes
  | _ => .unknown

def localQuestion : EvidenceCase → Answer
  | .pursuit => .no       -- punish on her statement alone
  | .neighbors => .no     -- compel him to leave on the denied report alone
  | .reputation => .yes   -- compel him when already established as suspect
  | .eyewitness => .yes   -- court acted on one witness in the reported Be’i Chayei case
  | .stigma => .no        -- disputed report suffices for the order in Mayim HaChayim
  | .retelling => .no     -- independent second source
  | .entry => .no         -- compromising on Eiger’s proposed distinction
  | .lock => .no          -- consensus on the lock alone
  | .bypass => .no        -- all crossings must be public
  | .warning => .yes      -- private warning to the husband in OC §35
  | .familiarity => .no   -- new evidence after full marriage
  | .meals => .no         -- meals alone under Maharam Lublin’s reported view

def outcomes (e : EvidenceCase) : List Answer := [e.separation, e.localQuestion]

theorem scopeOfSeparation (e : EvidenceCase) :
    (e.separation = .yes ↔ e = .pursuit ∨ e = .neighbors ∨ e = .reputation ∨ e = .eyewitness) ∧
    e.separation ≠ .no ∧
    homes true true .independentConcern = .unknown := by
  cases e <;> decide

theorem changeInBurden :
    neighbors.separation = reputation.separation ∧
    neighbors.localQuestion = .no ∧ reputation.localQuestion = .yes ∧
    eyewitness.separation = .yes ∧ stigma.separation = .unknown ∧
    warning.localQuestion = .yes ∧ warning.separation = .unknown := by decide

end EvidenceCase

end Machloket.eh_119_7
