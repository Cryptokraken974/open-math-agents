import Mathlib.Tactic

namespace ConwayInvolutions
set_option maxRecDepth 200000
set_option maxHeartbeats 0

/-- Scalar image of the two mate-transposition bounds for the fixed degree. -/
def fixedDegrees (f : Nat) : List Nat :=
  ((List.range 8).map (fun a => 2*a)).filter
    (fun d => 1 + d*d/2 ≤ f && f ≤ 8 + d*(d-1)/2)

/-- For the two possible degrees, k counts fixed vertices of the lower degree. -/
def survives (f d₀ d₁ k : Nat) : Bool :=
  let n := f - k
  let e : Int := (f : Int)*(8-(f : Int)) +
      (k*(d₀*(d₀-1)/2) + n*(d₁*(d₁-1)/2) : Nat)
  0 ≤ e && 2*e ≤ 99-(f : Int) &&
  (k*d₀+n*d₁)%6 == 0 && (2*e+4*(f : Int)-18)%7 == 0

def compatible (f : Nat) : Bool :=
  match fixedDegrees f with
  | [d]   => survives f d d f
  | [d,e] => (List.range (f+1)).any (fun k => survives f d e k)
  | _     => false

/-- No possible fixed count has three different locally allowed degrees. -/
theorem atMostTwoDegrees :
    ((List.range 49).map (fun j => 2*j+1)).all
      (fun f => (fixedDegrees f).length ≤ 2) = true := by decide +kernel

/-- The unique odd positive proper order passing all four integer checks is one. -/
theorem fixedCountCensus :
    ((List.range 49).map (fun j => 2*j+1)).filter compatible = [1] := by decide +kernel
#print axioms fixedCountCensus
end ConwayInvolutions
