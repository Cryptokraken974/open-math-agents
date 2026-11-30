import H1
open A380415Certificate
namespace A380415Image

def present (n : Nat) : List Nat → Bool
  | [] => false
  | a :: l => if n = a then true else if n < a then false else present n l

theorem present_sound {n : Nat} {l : List Nat} (h : present n l = true) : n ∈ l := by
  induction l with
  | nil => simp [present] at h
  | cons a l ih =>
    by_cases he : n = a
    · simp [he]
    · have hh : present n l = true := by
        by_cases hlt : n < a <;> simp_all [present]
      exact List.mem_cons_of_mem _ (ih hh)

def links (k : Nat) (pre post : List Nat) : Bool :=
  pre.all (fun v => present (fastPhi (2*k+1+v)) post)

theorem covers {k v : Nat} {pre post : List Nat} (h : links k pre post = true)
    (hv : v ∈ pre) : fastPhi (2*k+1+v) ∈ post :=
  present_sound (List.all_eq_true.mp h _ hv)
end A380415Image
