import ExactBand
import Shared400d769
open HorizonCollision A380415Certificate OMA.S_oeis_a380415
namespace A380415Shared

theorem first_band (n : ℕ) (hl : 400≤n) (hu : n≤800) : tail 31 n=200 := by
  have h := active_covers 400 800 769 n hl hu (by decide) (by omega)
  rw [im400_769] at h
  simpa using h

theorem cut32_values (v : ℕ) :
    (∃ n, 400≤n ∧ n≤800 ∧ tail 32 n=v) ↔ v=312 ∨ v=240 := by
  have h := active_exact 400 800 768 v (by decide) (by decide)
  rw [im400_768] at h
  simp only [List.mem_cons, List.not_mem_nil, or_false] at h
  constructor
  · rintro ⟨n,h1,h2,h3⟩
    exact h.mpr ⟨n,h1,h2,by omega,h3⟩
  · intro hh
    obtain ⟨n,h1,h2,_,h3⟩ := h.mp hh
    exact ⟨n,h1,h2,h3⟩

theorem finite_stable (n : ℕ) (lo : 320≤n) (hi : n≤800) : a n=20 := by
  by_cases short : n<400
  · exact (OMA.solution n (by omega) short).2 lo
  have eq := first_band n (by omega) hi
  have base := first_band 400 (by decide) (by decide)
  have sameOutput := same (m:=400) (by decide : 31≤400) (show 31≤n by omega) (eq.trans base.symm)
  rw [sameOutput,eval_a 400]
  set_option maxRecDepth 10000 in decide +kernel
end A380415Shared
