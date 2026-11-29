import Std

namespace Nine

/-- Each list is a strict preference ranking, read from left to right. -/
def preferences : List (List Nat) :=
  [[7,5,2,8,1,3,4,6], [4,8,0,3,6,7,5,2], [8,7,1,0,4,5,6,3],
   [7,2,5,0,4,6,8,1], [8,0,1,5,2,6,7,3], [2,1,4,0,7,3,8,6],
   [5,0,1,4,8,3,7,2], [1,4,2,0,5,6,8,3], [0,7,5,2,6,4,3,1]]

def agents := List.range 9

def choose : Nat → List Nat → List (List Nat)
  | 0, _ => [[]]
  | _ + 1, [] => []
  | k + 1, x :: xs => (choose k xs).map (x :: ·) ++ choose (k+1) xs

/-- Canonical partitions. Put the first remaining agent with two partners, then recurse. -/
def split : Nat → List Nat → List (List (List Nat))
  | 0, xs => if xs.isEmpty then [[]] else []
  | _+1, [] => []
  | k+1, x :: xs => (choose 2 xs).flatMap fun ab =>
      (split k (xs.filter (fun y => !ab.contains y))).map ((x :: ab) :: ·)

def matchings := split 3 agents

def best (i : Nat) (group : List Nat) : Nat :=
  (preferences[i]?.getD []).findIdx (fun j => group.contains j)

def blocking (m : List (List Nat)) (group : List Nat) : Bool :=
  group.all fun i =>
    let current := (m.find? (fun t => t.contains i)).getD []
    decide (best i group < best i current)

def hasBlocker (m : List (List Nat)) : Bool :=
  (choose 3 agents).any (blocking m)

set_option maxRecDepth 100000 in
set_option maxHeartbeats 5000000 in
theorem count_partitions : matchings.length = 280 := by decide

set_option maxRecDepth 100000 in
set_option maxHeartbeats 30000000 in
theorem certificate : matchings.all hasBlocker = true := by decide

theorem every_generated_matching_has_blocker (m : List (List Nat)) (hm : m ∈ matchings) :
    ∃ t ∈ choose 3 agents, blocking m t = true :=
  List.any_eq_true.mp (List.all_eq_true.mp certificate m hm)

#print axioms count_partitions
#print axioms certificate
#print axioms every_generated_matching_has_blocker
end Nine
