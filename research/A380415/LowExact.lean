import Low53
open OMA.S_oeis_a380415 A380415Certificate
namespace A380415Low
private theorem attains (v : Nat) (hv : v ∈ ([1,2,6,12,18,20,22,36,42,48] : List Nat)) :
    ∃ n, 1 ≤ n ∧ a n = v := by
  let pairs : List (Nat × Nat) := [(1,1),(2,2),(6,3),(12,4),(18,5),(20,10),
    (22,6),(36,20),(42,7),(48,11)]
  have tested : pairs.all (fun p => decide (1 ≤ p.2) && (run p.2 0 == p.1)) = true := by
    decide +kernel
  have mem : v ∈ pairs.map Prod.fst := hv
  obtain ⟨p,hp,rfl⟩ := List.mem_map.mp mem
  have facts := List.all_eq_true.mp tested p hp
  simp only [Bool.and_eq_true,decide_eq_true_eq,beq_iff_eq] at facts
  exact ⟨p.2,facts.1,(eval_a _).trans facts.2⟩

theorem exactBelow54 (v : Nat) (hv : v ≤ 53) :
    (∃ n, 1 ≤ n ∧ a n = v) ↔ v ∈ ([1,2,6,12,18,20,22,36,42,48] : List Nat) := by
  constructor
  · rintro ⟨n,hn,rfl⟩
    exact classification n hn hv
  · exact attains v
end A380415Low
