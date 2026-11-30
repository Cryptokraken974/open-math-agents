import OMAReductions.R_oeis_a380415_R1
open OMA.S_oeis_a380415

namespace A380415Certificate

def fastPhi (n : ℕ) : ℕ :=
  (n / ∏ p ∈ n.primeFactors, p) * ∏ p ∈ n.primeFactors, (p - 1)

def run : ℕ → ℕ → ℕ
  | 0, s => s
  | k+1, s => run k (fastPhi (2*k+1+s))

theorem run_eq (k s : ℕ) :
    run k s = (List.range k).foldr (fun i v : ℕ => (2*i+1+v).totient) s := by
  induction k generalizing s with
  | zero => rfl
  | succ k ih =>
    simp [run, ih, List.range_succ, fastPhi, Nat.totient_eq_div_primeFactors_mul]

theorem eval_a (k : ℕ) : a k = run k 0 := by
  rw [run_eq]
  unfold a
  generalize List.range k = l
  induction l with
  | nil => rfl
  | cons x l ih => simpa only [List.map_cons,nest,List.foldr_cons,ih]

def good (n : ℕ) : Bool :=
  let v := run n 0
  [1,2,6,12,18,20,22,36,42,48,72,96,108].contains v && (n < 320 || v == 20)

def batch (b : ℕ) : Bool :=
  (List.range 10).all (fun i => good (10*b+i+1))

set_option maxRecDepth 30000 in
set_option maxHeartbeats 10000000 in
theorem block0 : batch 0 = true := by decide +kernel

set_option maxRecDepth 30000 in
set_option maxHeartbeats 10000000 in
theorem block1 : batch 1 = true := by decide +kernel

set_option maxRecDepth 30000 in
set_option maxHeartbeats 10000000 in
theorem block2 : batch 2 = true := by decide +kernel

set_option maxRecDepth 30000 in
set_option maxHeartbeats 10000000 in
theorem block3 : batch 3 = true := by decide +kernel

set_option maxRecDepth 30000 in
set_option maxHeartbeats 10000000 in
theorem block4 : batch 4 = true := by decide +kernel

set_option maxRecDepth 30000 in
set_option maxHeartbeats 10000000 in
theorem block5 : batch 5 = true := by decide +kernel

set_option maxRecDepth 30000 in
set_option maxHeartbeats 10000000 in
theorem block6 : batch 6 = true := by decide +kernel

set_option maxRecDepth 30000 in
set_option maxHeartbeats 10000000 in
theorem block7 : batch 7 = true := by decide +kernel

set_option maxRecDepth 30000 in
set_option maxHeartbeats 10000000 in
theorem block8 : batch 8 = true := by decide +kernel

set_option maxRecDepth 30000 in
set_option maxHeartbeats 10000000 in
theorem block9 : batch 9 = true := by decide +kernel

set_option maxRecDepth 30000 in
set_option maxHeartbeats 10000000 in
theorem block10 : batch 10 = true := by decide +kernel

set_option maxRecDepth 30000 in
set_option maxHeartbeats 10000000 in
theorem block11 : batch 11 = true := by decide +kernel

set_option maxRecDepth 30000 in
set_option maxHeartbeats 10000000 in
theorem block12 : batch 12 = true := by decide +kernel

set_option maxRecDepth 30000 in
set_option maxHeartbeats 10000000 in
theorem block13 : batch 13 = true := by decide +kernel

set_option maxRecDepth 30000 in
set_option maxHeartbeats 10000000 in
theorem block14 : batch 14 = true := by decide +kernel

set_option maxRecDepth 30000 in
set_option maxHeartbeats 10000000 in
theorem block15 : batch 15 = true := by decide +kernel

set_option maxRecDepth 30000 in
set_option maxHeartbeats 10000000 in
theorem block16 : batch 16 = true := by decide +kernel

set_option maxRecDepth 30000 in
set_option maxHeartbeats 10000000 in
theorem block17 : batch 17 = true := by decide +kernel

set_option maxRecDepth 30000 in
set_option maxHeartbeats 10000000 in
theorem block18 : batch 18 = true := by decide +kernel

set_option maxRecDepth 30000 in
set_option maxHeartbeats 10000000 in
theorem block19 : batch 19 = true := by decide +kernel

set_option maxRecDepth 30000 in
set_option maxHeartbeats 10000000 in
theorem block20 : batch 20 = true := by decide +kernel

set_option maxRecDepth 30000 in
set_option maxHeartbeats 10000000 in
theorem block21 : batch 21 = true := by decide +kernel

set_option maxRecDepth 30000 in
set_option maxHeartbeats 10000000 in
theorem block22 : batch 22 = true := by decide +kernel

set_option maxRecDepth 30000 in
set_option maxHeartbeats 10000000 in
theorem block23 : batch 23 = true := by decide +kernel

set_option maxRecDepth 30000 in
set_option maxHeartbeats 10000000 in
theorem block24 : batch 24 = true := by decide +kernel

set_option maxRecDepth 30000 in
set_option maxHeartbeats 10000000 in
theorem block25 : batch 25 = true := by decide +kernel

set_option maxRecDepth 30000 in
set_option maxHeartbeats 10000000 in
theorem block26 : batch 26 = true := by decide +kernel

set_option maxRecDepth 30000 in
set_option maxHeartbeats 10000000 in
theorem block27 : batch 27 = true := by decide +kernel

set_option maxRecDepth 30000 in
set_option maxHeartbeats 10000000 in
theorem block28 : batch 28 = true := by decide +kernel

set_option maxRecDepth 30000 in
set_option maxHeartbeats 10000000 in
theorem block29 : batch 29 = true := by decide +kernel

set_option maxRecDepth 30000 in
set_option maxHeartbeats 10000000 in
theorem block30 : batch 30 = true := by decide +kernel

set_option maxRecDepth 30000 in
set_option maxHeartbeats 10000000 in
theorem block31 : batch 31 = true := by decide +kernel

set_option maxRecDepth 30000 in
set_option maxHeartbeats 10000000 in
theorem block32 : batch 32 = true := by decide +kernel

set_option maxRecDepth 30000 in
set_option maxHeartbeats 10000000 in
theorem block33 : batch 33 = true := by decide +kernel

set_option maxRecDepth 30000 in
set_option maxHeartbeats 10000000 in
theorem block34 : batch 34 = true := by decide +kernel

set_option maxRecDepth 30000 in
set_option maxHeartbeats 10000000 in
theorem block35 : batch 35 = true := by decide +kernel

set_option maxRecDepth 30000 in
set_option maxHeartbeats 10000000 in
theorem block36 : batch 36 = true := by decide +kernel

set_option maxRecDepth 30000 in
set_option maxHeartbeats 10000000 in
theorem block37 : batch 37 = true := by decide +kernel

set_option maxRecDepth 30000 in
set_option maxHeartbeats 10000000 in
theorem block38 : batch 38 = true := by decide +kernel

set_option maxRecDepth 30000 in
set_option maxHeartbeats 10000000 in
theorem block39 : batch 39 = true := by decide +kernel

theorem dispatch (b : ℕ) (hb : b < 40) : batch b = true := by
  match b with
  | 0 => exact block0
  | 1 => exact block1
  | 2 => exact block2
  | 3 => exact block3
  | 4 => exact block4
  | 5 => exact block5
  | 6 => exact block6
  | 7 => exact block7
  | 8 => exact block8
  | 9 => exact block9
  | 10 => exact block10
  | 11 => exact block11
  | 12 => exact block12
  | 13 => exact block13
  | 14 => exact block14
  | 15 => exact block15
  | 16 => exact block16
  | 17 => exact block17
  | 18 => exact block18
  | 19 => exact block19
  | 20 => exact block20
  | 21 => exact block21
  | 22 => exact block22
  | 23 => exact block23
  | 24 => exact block24
  | 25 => exact block25
  | 26 => exact block26
  | 27 => exact block27
  | 28 => exact block28
  | 29 => exact block29
  | 30 => exact block30
  | 31 => exact block31
  | 32 => exact block32
  | 33 => exact block33
  | 34 => exact block34
  | 35 => exact block35
  | 36 => exact block36
  | 37 => exact block37
  | 38 => exact block38
  | 39 => exact block39
  | k+40 => omega

theorem good_range (n : ℕ) (lo : 1 ≤ n) (hi : n < 400) : good n = true := by
  let b := (n-1)/10
  let r := (n-1)%10
  have hb : b < 40 := by dsimp [b]; omega
  have hr : r < 10 := Nat.mod_lt _ (by decide)
  have hn : 10*b+r+1=n := by dsimp [b,r]; omega
  have h := dispatch b hb
  have v := List.all_eq_true.mp h r (List.mem_range.mpr hr)
  simpa only [hn] using v

end A380415Certificate

theorem OMA.solution : OMA.R_oeis_a380415_R1.H1 := by
  intro n lo hi
  have h := A380415Certificate.good_range n lo hi
  rw [A380415Certificate.eval_a]
  simp only [A380415Certificate.good, Bool.and_eq_true, Bool.or_eq_true,
    decide_eq_true_eq, beq_iff_eq] at h
  constructor
  · simpa [List.contains_iff_mem] using h.1
  · intro hn
    rcases h.2 with h | h
    · omega
    · exact h
