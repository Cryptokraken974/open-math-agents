import ExtremalGate
import Mathlib.Tactic.IntervalCases
open HorizonCollision A380415Certificate OMA.S_oeis_a380415 A380415Shared
namespace Gate415

theorem numeric (b n : Nat) (hn : b≤n) : tail b n=walk b (n-b) 0 := by
  have e := peel b (n-b) n (by omega)
  rw [show b+(n-b)=n by omega,tail_self] at e
  exact e

theorem sharp3 (n : Nat) (hn : 14≤n) : a n=20 ↔ tail 3 n<40 := by
  by_cases large : 23≤n
  · exact upper3 n large
  rw [numeric 3 n (by omega),eval_a]
  interval_cases n <;> decide +kernel

theorem floor3 (n : Nat) (hn : 14≤n) : tail 3 n=32 ∨ 40≤tail 3 n := by
  by_cases large : 23≤n
  · exact Gap3.gap n large
  rw [numeric 3 n (by omega)]
  interval_cases n <;> decide +kernel

theorem sharp9 (n : Nat) (hn : 15≤n) : a n=20 ↔ tail 9 n<78 := by
  by_cases large : 23≤n
  · exact upper9 n large
  rw [numeric 9 n (by omega),eval_a]
  interval_cases n <;> decide +kernel

theorem sharp11 (n : Nat) (hn : 18≤n) : a n=20 ↔ tail 11 n=120 := by
  by_cases large : 21≤n
  · exact gate11 n large
  rw [numeric 11 n (by omega),eval_a]
  interval_cases n <;> decide +kernel

theorem boundary : a 13=12 ∧ tail 3 13=18 ∧ a 14=108 ∧ tail 9 14=36 ∧
    a 17=20 ∧ tail 11 17=60 := by
  rw [numeric 3 13 (by decide),numeric 9 14 (by decide),numeric 11 17 (by decide),
    eval_a,eval_a,eval_a]
  decide +kernel
end Gate415
