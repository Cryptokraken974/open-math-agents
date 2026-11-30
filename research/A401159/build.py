from itertools import product
from functools import cache
from sympy import Symbol, interpolate, Poly
from pathlib import Path

rows = [r for r in product(range(2), repeat=3) if sum(r) <= 2]
@cache
def count(n,c):
    if n == 0:
        return 1
    return sum(count(n-1, tuple(x-y for x,y in zip(c,r))) for r in rows
               if all(x >= y for x,y in zip(c,r)))

x=Symbol('x')
src = '''import Mathlib.Tactic.Ring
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
'''
names=['zero','one','two']
for c in product(range(3),repeat=3):
    d=sum(c)
    p=Poly(interpolate([(i,count(i,c)) for i in range(d+1)],x),x)
    terms=[f'({v})*x^{e}' for (e,),v in p.terms()]
    src += '  | '+', '.join(names[i] for i in c)+' => '+' + '.join(terms)+'\n'
src += '''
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
'''
Path('Columns.lean').write_text(src)
