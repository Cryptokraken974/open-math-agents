import ImageCore
open A380415Certificate
namespace A380415Image

def part (b d v : Nat) := (List.range' b d).foldr (fun i w : Nat => (2*i+1+w).totient) v

theorem reductionAt {k : Nat} {s : List Nat} (hk : k ≤ 400)
    (outer : ∀ v ∈ s, run k v = 20)
    (inner : ∀ v ≤ 2000000, part k (400-k) v ∈ s) : OMA.R_oeis_a380415_R1.H2 := by
  intro v hv
  have split : List.range 400 = List.range k ++ List.range' k (400-k) := by
    simp only [List.range_eq_range']
    simpa [Nat.add_sub_of_le hk] using
      (List.range'_append_1 (s := 0) (m := k) (n := 400-k)).symm
  rw [split, List.foldr_append, ← run_eq]
  exact outer _ (inner v hv)
end A380415Image
