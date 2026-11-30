import DyadicEscape
import ExtremalGate
open HorizonCollision A380415Shared LowCertificate OMA.S_oeis_a380415
namespace A380415Crossing

def SeedDip (b : ℕ) : Prop := ∀ s : ℕ, Even s → s≤4*(2*b)^2 →
  ∃ k, b≤k ∧ k<2*b ∧ 2*k+1+Gate415.walk (k+1) (2*b-(k+1)) s≤b^2

theorem transfer {b n : ℕ} (cert : SeedDip b) (bp : 0<b) (time : 2*b≤n)
    (enter : tail (2*b) n≤4*(2*b)^2) : tail b n≤4*b^2 := by
  obtain ⟨k,lo,hi,low⟩ := cert _ (tailEven (2*b) n (by omega)) enter
  have eq := Gate415.peel (k+1) (2*b-(k+1)) n (by omega)
  rw [show k+1+(2*b-(k+1))=2*b by omega] at eq
  rw [←eq] at low
  have arg : tail k n=(2*k+1+tail (k+1) n).totient := step (by omega)
  have max := Nat.totient_le (2*k+1+tail (k+1) n)
  have pass := potential b k n lo (by omega)
  have sq := Nat.pow_le_pow_left hi.le 2
  nlinarith only [pass,sq,low,max,arg]

theorem finite_aperture (base : OMA.R_oeis_a380415_R1.H2)
    (d400 : SeedDip 400) (d800 : SeedDip 800) (d1600 : SeedDip 1600)
    (n : ℕ) (hn : 3200≤n) (seed : tail 3200 n≤40960000) : a n=20 := by
  have h1 := transfer (n:=n) d1600 (by decide) hn seed
  have h2 := transfer (n:=n) d800 (by decide) (by omega) h1
  have h3 := transfer (n:=n) d400 (by decide) (by omega) h2
  rw [cutRun 400 n (by omega),A380415Certificate.run_eq]
  exact base _ (h3.trans (by decide))

theorem seeded_reduction (base : OMA.R_oeis_a380415_R1.H2)
    (windows : ∀ j, SeedDip (scale j)) : type_of% @OMA.S_oeis_a380415.main := by
  apply parent_from_dips base
  intro j n
  dsimp only
  intro hn enter
  let b := scale j
  have bpos : 0<b := by dsimp [b,scale];positivity
  obtain ⟨k,lo,hi,low⟩ := windows j _ (tailEven (2*b) n (by omega)) enter
  refine ⟨k,lo,hi,?_⟩
  change 2*k+1+tail (k+1) n≤b^2
  have eq := Gate415.peel (k+1) (2*b-(k+1)) n (by change 2*b<n at hn;change k<2*b at hi;omega)
  have hh : k<2*b := hi
  rw [show k+1+(2*b-(k+1))=2*b by omega] at eq
  rw [eq]
  exact low
end A380415Crossing
