import ImageCore
open A380415Certificate
namespace A380415Image
inductive Tree where
  | leaf
  | node (v : Nat) (left right : Tree)

def Tree.values : Tree → List Nat
  | .leaf => []
  | .node v l r => l.values ++ v :: r.values

def Tree.has (x : Nat) : Tree → Bool
  | .leaf => false
  | .node v l r => if x=v then true else if x<v then l.has x else r.has x

theorem Tree.sound {x : Nat} {t : Tree} (h : t.has x = true) : x ∈ t.values := by
  induction t with
  | leaf => simp [Tree.has] at h
  | node v l r il ir =>
    simp only [Tree.values,List.mem_append,List.mem_cons]
    by_cases eq : x=v
    · exact Or.inr (Or.inl eq)
    · by_cases lt : x<v
      · exact Or.inl (il (by simpa [Tree.has,eq,lt] using h))
      · exact Or.inr (Or.inr (ir (by simpa [Tree.has,eq,lt] using h)))

def chunk (k : Nat) (t : Tree) (l : List Nat) : Bool :=
  l.all (fun v => t.has (fastPhi (2*k+1+v)))

theorem chunk_append {k t a b} (ha : chunk k t a=true) (hb : chunk k t b=true) :
    chunk k t (a++b)=true := by simpa [chunk,List.all_append] using And.intro ha hb

theorem chunk_cover {k t l} (hc : chunk k t l=true) {v : Nat} (h : v∈l) :
    fastPhi (2*k+1+v) ∈ t.values := Tree.sound (List.all_eq_true.mp hc _ h)
end A380415Image
