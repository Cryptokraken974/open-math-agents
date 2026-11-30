import Horizon
open HorizonCollision TotientBlocks OMA.S_oeis_a380415
namespace A380415Ratio

private theorem transfer {a b u : ℕ} (au : a.gcd u = b.gcd u) (hu : 0<u) :
    (a*u).totient*b.totient = (b*u).totient*a.totient := by
  have hpos := Nat.totient_pos.mpr (Nat.gcd_pos_of_pos_right a hu)
  apply Nat.eq_of_mul_eq_mul_left hpos
  calc
    _ = ((a.gcd u).totient*(a*u).totient)*b.totient := by ring
    _ = ((a.totient*u.totient)*(a.gcd u))*b.totient := by rw [Nat.totient_gcd_mul_totient_mul]
    _ = ((b.totient*u.totient)*(b.gcd u))*a.totient := by rw [au];ring
    _ = ((b.gcd u).totient*(b*u).totient)*a.totient := by rw [Nat.totient_gcd_mul_totient_mul]
    _ = _ := by rw [au];ring

theorem collision_iff {a b u v : ℕ} (ha : 0<a) (hb : 0<b) (hu : 0<u) (hv : 0<v)
    (eu : a.gcd u=b.gcd u) (ev : a.gcd v=b.gcd v) :
    (a*u).totient=(a*v).totient ↔ (b*u).totient=(b*v).totient := by
  have U := transfer eu hu
  have V := transfer ev hv
  constructor
  · intro h
    exact Nat.eq_of_mul_eq_mul_right (Nat.totient_pos.mpr ha) (U.symm.trans (by rw [h,V]))
  · intro h
    exact Nat.eq_of_mul_eq_mul_right (Nat.totient_pos.mpr hb) (U.trans (by rw [h,←V]))

theorem normalize (g u v : ℕ) (hg : 0<g) (hu : 0<u) (hv : 0<v) :
    let h := g.gcd (u*v)
    (g*u).totient=(g*v).totient ↔ (h*u).totient=(h*v).totient := by
  dsimp only
  apply collision_iff hg (Nat.gcd_pos_of_pos_left _ hg) hu hv
  · rw [Nat.gcd_assoc,Nat.gcd_eq_right (dvd_mul_right u v)]
  · rw [Nat.gcd_assoc,Nat.gcd_eq_right (dvd_mul_left v u)]
end A380415Ratio
