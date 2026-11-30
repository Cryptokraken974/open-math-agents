import Mathlib.Tactic.Ring
namespace MatrixCount
inductive Cap where | zero | one | two
open Cap

-- A consumed unit of column capacity. An unavailable unit contributes zero.
def spend (c : Cap) (f : Cap → ℚ) : ℚ :=
  match c with
  | zero => 0
  | one => f zero
  | two => f one

-- Partition by the first row: 000, 100, 010, 001, 110, 101, 011.
def count : ℕ → Cap → Cap → Cap → ℚ
  | 0, _, _, _ => 1
  | n+1, a, b, c =>
    count n a b c +
    spend a (fun i => count n i b c) +
    spend b (fun j => count n a j c) +
    spend c (fun k => count n a b k) +
    spend a (fun i => spend b (fun j => count n i j c)) +
    spend a (fun i => spend c (fun k => count n i b k)) +
    spend b (fun j => spend c (fun k => count n a j k))

def poly (x : ℚ) : Cap → Cap → Cap → ℚ
  | zero, zero, zero => (1)*x^0
  | zero, zero, one => (1)*x^1 + (1)*x^0
  | zero, zero, two => (1/2)*x^2 + (1/2)*x^1 + (1)*x^0
  | zero, one, zero => (1)*x^1 + (1)*x^0
  | zero, one, one => (1)*x^2 + (2)*x^1 + (1)*x^0
  | zero, one, two => (1/2)*x^3 + (1)*x^2 + (3/2)*x^1 + (1)*x^0
  | zero, two, zero => (1/2)*x^2 + (1/2)*x^1 + (1)*x^0
  | zero, two, one => (1/2)*x^3 + (1)*x^2 + (3/2)*x^1 + (1)*x^0
  | zero, two, two => (1/4)*x^4 + (1/2)*x^3 + (5/4)*x^2 + (1)*x^1 + (1)*x^0
  | one, zero, zero => (1)*x^1 + (1)*x^0
  | one, zero, one => (1)*x^2 + (2)*x^1 + (1)*x^0
  | one, zero, two => (1/2)*x^3 + (1)*x^2 + (3/2)*x^1 + (1)*x^0
  | one, one, zero => (1)*x^2 + (2)*x^1 + (1)*x^0
  | one, one, one => (1)*x^3 + (3)*x^2 + (2)*x^1 + (1)*x^0
  | one, one, two => (1/2)*x^4 + (3/2)*x^3 + (3/2)*x^2 + (5/2)*x^1 + (1)*x^0
  | one, two, zero => (1/2)*x^3 + (1)*x^2 + (3/2)*x^1 + (1)*x^0
  | one, two, one => (1/2)*x^4 + (3/2)*x^3 + (3/2)*x^2 + (5/2)*x^1 + (1)*x^0
  | one, two, two => (1/4)*x^5 + (3/4)*x^4 + (3/4)*x^3 + (9/4)*x^2 + (2)*x^1 + (1)*x^0
  | two, zero, zero => (1/2)*x^2 + (1/2)*x^1 + (1)*x^0
  | two, zero, one => (1/2)*x^3 + (1)*x^2 + (3/2)*x^1 + (1)*x^0
  | two, zero, two => (1/4)*x^4 + (1/2)*x^3 + (5/4)*x^2 + (1)*x^1 + (1)*x^0
  | two, one, zero => (1/2)*x^3 + (1)*x^2 + (3/2)*x^1 + (1)*x^0
  | two, one, one => (1/2)*x^4 + (3/2)*x^3 + (3/2)*x^2 + (5/2)*x^1 + (1)*x^0
  | two, one, two => (1/4)*x^5 + (3/4)*x^4 + (3/4)*x^3 + (9/4)*x^2 + (2)*x^1 + (1)*x^0
  | two, two, zero => (1/4)*x^4 + (1/2)*x^3 + (5/4)*x^2 + (1)*x^1 + (1)*x^0
  | two, two, one => (1/4)*x^5 + (3/4)*x^4 + (3/4)*x^3 + (9/4)*x^2 + (2)*x^1 + (1)*x^0
  | two, two, two => (1/8)*x^6 + (3/8)*x^5 + (1/8)*x^4 + (13/8)*x^3 + (11/4)*x^2 + (1)*x^1 + (1)*x^0

theorem exactCount (n : ℕ) (a b c : Cap) : count n a b c = poly n a b c := by
  induction n generalizing a b c with
  | zero => cases a <;> cases b <;> cases c <;> norm_num [count, poly]
  | succ n ih =>
    cases a <;> cases b <;> cases c <;>
      simp only [count, spend, ih, poly, Nat.cast_succ] <;> ring

theorem twoColumns (n : ℕ) : count n two two zero =
    (1 + (n:ℚ)*(n+1)/2)^2 := by rw [exactCount]; unfold poly; ring

theorem threeColumns (n : ℕ) : count n two two two =
    (8 + 8*(n:ℚ) + 22*(n:ℚ)^2 + 13*(n:ℚ)^3 + (n:ℚ)^4 +
      3*(n:ℚ)^5 + (n:ℚ)^6)/8 := by rw [exactCount]; unfold poly; ring

#print axioms twoColumns
#print axioms threeColumns
end MatrixCount
