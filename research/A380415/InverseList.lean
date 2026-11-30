import LowCore
open A380415Certificate
namespace LowCertificate

def invList : Nat → Nat → List Nat
  | 0, t => if t = 0 then [] else [1]
  | fuel+1,t =>
    if t ≤ 1 then [1] else (List.range (t+2)).flatMap fun p =>
      if 3 ≤ p ∧ p % 2 = 1 then
        [p-1,p].flatMap fun d =>
          if d ∣ t then ((invList fuel (t/d)).map (p*·)).filter
            (fun x => fastPhi x == t) else []
      else []

theorem invComplete (fuel n : Nat) (hn : Odd n) (ht : n.totient ≤ fuel) :
    n ∈ invList fuel n.totient := by
  induction fuel generalizing n with
  | zero =>
    have hh := A380415Inverse.odd_le_phi_sq n hn
    have hz : n.totient=0 := by omega
    rw [hz] at hh; simp at hh; subst n; simp at hn
  | succ f ih =>
    by_cases small : n.totient ≤ 1
    · have hh := A380415Inverse.odd_le_phi_sq n hn
      have one := Nat.pow_le_pow_left small 2
      have n1 : n=1 := by obtain ⟨a,ha⟩ := hn;omega
      simp [invList,small,n1]
    · have hn1 : n ≠ 1 := by rintro rfl; simp at small
      let p := n.minFac
      have hp : p.Prime := Nat.minFac_prime hn1
      obtain ⟨m,hm⟩ := Nat.minFac_dvd n
      change n=p*m at hm
      have op : Odd (p*m) := hm ▸ hn
      obtain ⟨hop,hom⟩ := Nat.odd_mul.mp op
      have h2 := hp.one_lt
      have h3 : 3 ≤ p := by obtain ⟨a,ha⟩ := hop; omega
      have hmod : p%2=1 := by obtain ⟨a,ha⟩ := hop; omega
      have mp : 0 < m.totient := Nat.totient_pos.mpr (by obtain ⟨a,ha⟩ := hom; omega)
      let d := if p ∣ m then p else p-1
      have eq : n.totient = d*m.totient := by
        by_cases h : p∣m
        · simpa [d,h,hm] using Nat.totient_mul_of_prime_of_dvd hp h
        · simpa [d,h,hm] using Nat.totient_mul_of_prime_of_not_dvd hp h
      have dl : 2 ≤ d := by dsimp [d]; split <;> omega
      have pl : p ≤ d+1 := by dsimp [d]; split <;> omega
      have div : d ∣ n.totient := ⟨_,eq⟩
      have quotient : n.totient/d = m.totient := by rw [eq,Nat.mul_div_cancel_left _ (by omega)]
      have smaller : m.totient ≤ f := by nlinarith [eq]
      have pp : p ∈ List.range (n.totient+2) := List.mem_range.mpr (by nlinarith [eq])
      rw [invList, if_neg small]
      apply List.mem_flatMap.mpr
      refine ⟨p,pp,?_⟩
      rw [if_pos ⟨h3,hmod⟩]
      apply List.mem_flatMap.mpr
      have dm : d ∈ [p-1,p] := by dsimp [d];split <;> simp
      refine ⟨d,dm,?_⟩
      rw [if_pos div,quotient,List.mem_filter]
      refine ⟨List.mem_map.mpr ⟨m,ih m hom smaller,hm.symm⟩,?_⟩
      simp [← phiFast]
end LowCertificate
