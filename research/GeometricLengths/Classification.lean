import Dyadic
import Complement

open Polynomial Finset
namespace CentralDyadic

/-- A positive geometric length obeys the even central coefficient valuation law at every
exponent if and only if its length is a power of two. -/
theorem classification (L : ℕ) (hL : 0 < L) :
    (∀ m : ℕ, padicValNat 2
      (((∑ i ∈ range L, (X : ℕ[X])^i)^(2*m)).coeff ((L-1)*m))
      = (Nat.digits 2 ((L-1)*m)).sum) ↔ ∃ r : ℕ, L = 2^r := by
  constructor
  · exact length_dyadic_of_central_law L hL
  · rintro ⟨r,rfl⟩ m
    exact (all_dyadic r m).2

#print axioms classification
end CentralDyadic
