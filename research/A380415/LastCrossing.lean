import CrossingDensity
import LowCore
open HorizonCollision A380415Shared LowCertificate OMA.S_oeis_a380415
namespace A380415Crossing

def lastAt (b n : ℕ) : Prop :=
  400≤b ∧ b<n ∧ 4*b^2<tail b n ∧ ∀ k, b<k → k≤n → tail k n≤4*k^2

theorem locate {n : ℕ} (hn : 400≤n) (high : 4*400^2<tail 400 n) : ∃ b, lastAt b n := by
  let S := (Finset.range (n+1)).filter (fun k => 400≤k ∧ 4*k^2<tail k n)
  have first : 400∈S := Finset.mem_filter.mpr ⟨Finset.mem_range.mpr (by omega),le_rfl,high⟩
  let b := S.max' ⟨400,first⟩
  have member := S.max'_mem ⟨400,first⟩
  have hb := Finset.mem_filter.mp member
  change b∈Finset.range (n+1) ∧ 400≤b ∧ 4*b^2<tail b n at hb
  have le := Finset.mem_range.mp hb.1
  have diff : b≠n := by
    intro eq
    have neg := hb.2.2
    rw [eq,tail_self] at neg
    omega
  refine ⟨b,hb.2.1,by omega,hb.2.2,?_⟩
  intro k above kn
  by_contra over
  have mem : k∈S := Finset.mem_filter.mpr ⟨Finset.mem_range.mpr (by omega),by omega,by omega⟩
  have mx : k≤b := Finset.le_max' S k mem
  omega

theorem from_failure (base : OMA.R_oeis_a380415_R1.H2) {n : ℕ}
    (hn : 400≤n) (wrong : a n≠20) : ∃ b, lastAt b n := by
  apply locate hn
  by_contra inside
  have he := base (tail 400 n) (by norm_num at inside ⊢; omega)
  apply wrong
  rw [cutRun 400 n hn,A380415Certificate.run_eq]
  exact he

theorem enough_length {b n L : ℕ} (h : lastAt b n) (narrow : 5*L≤b) : b+L≤n := by
  obtain ⟨_,lt,over,_⟩ := h
  have bound := potential b n n lt.le le_rfl
  rw [tail_self] at bound
  by_contra short
  have upper := Nat.pow_le_pow_left (show n≤b+L by omega) 2
  have bl := Nat.mul_le_mul_right b narrow
  have ll := Nat.mul_le_mul_right L narrow
  nlinarith

theorem requirements {b n L : ℕ} (h : lastAt b n) (hl : 0<L) (narrow : 5*L≤b) :
    3*count b n L<L ∧ (216*L^3≤b → ∀ k, b≤k → k<b+L →
      (input k n).Prime ∨ ∃ p q : ℕ, p.Prime ∧ q.Prime ∧ input k n=p*q) := by
  have hn := enough_length h narrow
  obtain ⟨bb,_,over,stay⟩ := h
  have inside := stay (b+L) (by omega) hn
  refine ⟨density hl narrow hn over inside,?_⟩
  intro size k lo hi
  have huge := (local_bounds hl narrow hn over inside lo hi).1
  apply prime_or_pair (by nlinarith only [bb,huge] : 1 < input k n)
  exact thin_window hl narrow size hn over inside lo hi

theorem parent (base : OMA.R_oeis_a380415_R1.H2)
    (many : ∀ b n : ℕ, lastAt b n → b/5≤3*count b n (b/5)) :
    type_of% @OMA.S_oeis_a380415.main := by
  have stable (n : ℕ) (lo : 320≤n) : a n=20 := by
    by_cases small : n<400
    · exact (OMA.solution n (by omega) small).2 lo
    by_contra wrong
    obtain ⟨b,h⟩ := from_failure base (by omega) wrong
    have hb := h.1
    have countLt := (requirements (L:=b/5) h (by omega) (by omega)).1
    have countGe := many b n h
    omega
  refine ⟨?_,stable⟩
  intro n hn
  by_cases small : n<400
  · exact (OMA.solution n hn small).1
  · rw [stable n (by omega)];decide
end A380415Crossing
