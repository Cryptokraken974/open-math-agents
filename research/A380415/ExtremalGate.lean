import GateCore
import Gap3
import Gap9
open LowCertificate A380415Certificate HorizonCollision OMA.S_oeis_a380415 A380415Shared
namespace Gate415

def walk (b : Nat) : Nat → Nat → Nat
  | 0,s => s
  | d+1,s => walk b d (fastPhi (2*(b+d)+1+s))

theorem peel (b d n : Nat) (h : b+d≤n) : tail b n=walk b d (tail (b+d) n) := by
  induction d with
  | zero => rfl
  | succ d ih =>
    rw [ih (by omega),step (k:=b+d) (by omega),phiFast]
    rfl

theorem gate11 (n : Nat) (hn : 21≤n) : a n=20 ↔ tail 11 n=120 := by
  refine ⟨gateLong n hn,?_⟩
  intro h
  rw [cutRun 11 n (by omega),h]
  decide +kernel

theorem upper3 (n : Nat) (hn : 23≤n) : a n=20 ↔ tail 3 n<40 := by
  constructor
  · intro h
    have t := (gate11 n (by omega)).mp h
    rw [peel 3 8 n (by omega),show 3+8=11 by decide,t]
    decide +kernel
  · intro small
    have g := Gap3.gap n hn
    have eq : tail 3 n=32 := by omega
    rw [cutRun 3 n (by omega),eq]
    decide +kernel

theorem upper9 (n : Nat) (hn : 23≤n) : a n=20 ↔ tail 9 n<78 := by
  constructor
  · intro h
    have t := (gate11 n (by omega)).mp h
    rw [peel 9 2 n (by omega),show 9+2=11 by decide,t]
    decide +kernel
  · intro small
    have g := Gap9.gap n hn
    have eq : tail 9 n=72 := by omega
    rw [cutRun 9 n (by omega),eq]
    decide +kernel

theorem witness36 : tail 3 36=40 ∧ a 36=18 := by
  rw [peel 3 33 36 (by decide),show 3+33=36 by decide,tail_self,eval_a]
  decide +kernel

theorem parent_iff : (type_of% @OMA.S_oeis_a380415.main) ↔
    ∀ n, 320≤n → tail 3 n<40 := by
  constructor
  · intro h n hn
    exact (upper3 n (by omega)).mp (h.2 n hn)
  · intro h
    have stable (n : Nat) (hn : 320≤n) : a n=20 :=
      (upper3 n (by omega)).mpr (h n hn)
    refine ⟨?_,stable⟩
    intro n hn
    by_cases small : n<320
    · exact (OMA.solution n hn (by omega)).1
    · rw [stable n (by omega)];decide

end Gate415
