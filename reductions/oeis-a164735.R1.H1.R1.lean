import OMAReductions.R_oeis_a164735_R1

/- A164735, balanced Kaprekar cycles. Split dynamical classification from the
weighted lattice count. Family coordinates follow billylubanski and the
registered reduction of Mapika. -/
namespace OMA.R_oeis_a164735_R1_H1_R1
open OMA.S_oeis_a164735
open scoped Classical

def H1 : Prop := ∀ n : ℕ,
  let output (h : Fin 10 → ℕ) :=
    let ds := (∑ i : Fin 10, Multiset.replicate (h i) i.val).sort (· ≤ ·)
    Nat.ofDigits 10 ds - Nat.ofDigits 10 ds.reverse
  let step (h : Fin 10 → ℕ) (i : Fin 10) := (Nat.digits 10 (output h)).count i.val
  let live (h : Fin 10 → ℕ) := step (step (step h))=h ∧ step h≠h ∧
    numDigits (output (step (step h)))=n ∧ numDigits (output h)=n ∧ numDigits (output (step h))=n
  let ind (i j : ℕ) : ℤ := if j=i then 1 else 0
  let cor (H L i : ℕ) := ind i (10-H) - ind i (9-H) + ind i (L-1) - ind i L
  let sig (H L : ℕ) (i : Fin 4) := cor H L (9-(i.val+1)) - cor H L (i.val+1)
  let domain (h : Fin 10 → ℕ) :=
    (fun i : Fin 4 => (h ⟨9-(i.val+1),by omega⟩ : ℤ) - h ⟨i.val+1,by omega⟩) ∈
      (Finset.Icc 1 9).biUnion (fun H => (Finset.Icc 1 H).image (sig H)) ∧ (-2 : ℤ) ≤ (h 9 : ℤ) - h 0
  let balanced (h : Fin 10 → ℕ) := h 1 = h 8 ∧ h 2 = h 7 ∧ h 3 = h 6 ∧ h 4 = h 5
  let S (p : ℕ × ℕ × ℕ × ℕ × ℕ × ℕ) :=
    let (m,Q,T,U,V,W) := p
    8+9*m+2*(Q+T+U+V+W)=n ∧ ¬(T=U ∧ U=W)
  let draw (p : ℕ × ℕ × ℕ × ℕ × ℕ × ℕ) : Fin 10 → ℕ :=
    let (m,Q,T,U,V,W) := p
    ![Q+1,m+T+1,m+U+1,m+V,m+W+1,m+W+1,m+V,m+U+1,m+T+1,Q+1+m]
  ∀ h, (domain h ∧ live h ∧ balanced h) ↔ ∃ p, S p ∧ h=draw p

def H2 : Prop := ∀ n : ℕ,
  let W (ds : List ℕ) := if 8 ≤ n then
    ds.foldr (fun d (next : ℕ → ℕ) m => ∑ i ∈ Finset.range (m+1),
      if d ∣ i then next (m-i) else 0) (fun m => if m=0 then 1 else 0) (n-8) else 0
  let S (p : ℕ × ℕ × ℕ × ℕ × ℕ × ℕ) :=
    let (m,Q,T,U,V,W) := p
    8+9*m+2*(Q+T+U+V+W)=n ∧ ¬(T=U ∧ U=W)
  Nat.card {p // S p} + W [9,2,2,6] = W [9,2,2,2,2,2]

private theorem image_count {α β : Type} (S : α → Prop) (R : β → Prop) (f : α → β)
    (inj : Function.Injective f) (cover : ∀ y, R y ↔ ∃ x, S x ∧ y=f x) :
    Nat.card {y // R y} = Nat.card {x // S x} := by
  classical
  let g (x : {x // S x}) : {y // R y} := ⟨f x, (cover _).2 ⟨x.val,x.property,rfl⟩⟩
  have bij : Function.Bijective g := by
    constructor
    · intro x z e
      exact Subtype.ext (inj (congrArg Subtype.val e))
    · rintro ⟨y,hy⟩
      obtain ⟨x,hx,e⟩ := (cover y).1 hy
      exact ⟨⟨x,hx⟩, Subtype.ext e.symm⟩
  exact Nat.card_congr (Equiv.ofBijective g bij).symm

theorem main : H1 → H2 → OMA.R_oeis_a164735_R1.H1 := by
  intro hc hn n
  let S (p : ℕ × ℕ × ℕ × ℕ × ℕ × ℕ) :=
    let (m,Q,T,U,V,W) := p
    8+9*m+2*(Q+T+U+V+W)=n ∧ ¬(T=U ∧ U=W)
  let draw (p : ℕ × ℕ × ℕ × ℕ × ℕ × ℕ) : Fin 10 → ℕ :=
    let (m,Q,T,U,V,W) := p
    ![Q+1,m+T+1,m+U+1,m+V,m+W+1,m+W+1,m+V,m+U+1,m+T+1,Q+1+m]
  have hi : Function.Injective draw := by
    rintro ⟨m,Q,T,U,V,W⟩ ⟨m',Q',T',U',V',W'⟩ e
    have e0 := congrFun e 0
    have e1 := congrFun e 1
    have e2 := congrFun e 2
    have e3 := congrFun e 3
    have e4 := congrFun e 4
    have e9 := congrFun e 9
    simp [draw] at e0 e1 e2 e3 e4 e9
    simp only [Prod.mk.injEq]; omega
  have count := image_count S _ draw hi (hc n)
  exact (congrArg (fun k => k + _) count).trans (hn n)

end OMA.R_oeis_a164735_R1_H1_R1
