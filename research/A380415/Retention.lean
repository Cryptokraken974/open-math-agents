import Global
import Mathlib.Tactic.FieldSimp
namespace TotientBlocks

def retain (x : ℕ) : ℚ := if x=0 then 1 else (x.totient : ℚ)/x

theorem retain_spec (x : ℕ) :
    0 ≤ retain x ∧ retain x ≤ 1 ∧ retain x * x = x.totient := by
  by_cases hz : x=0
  · simp [hz,retain]
  · have hp : (0:ℚ)<x := by exact_mod_cast Nat.pos_of_ne_zero hz
    have ht : (x.totient:ℚ) ≤ x := by exact_mod_cast Nat.totient_le x
    simp only [retain,if_neg hz]
    exact ⟨div_nonneg (Nat.cast_nonneg _) hp.le,(div_le_iff₀ hp).mpr (by simpa using ht),div_mul_cancel₀ _ hp.ne'⟩

def ratio : List ℕ → ℕ → ℚ
  | [], _ => 1
  | x::xs, s => retain (x+eval xs s) * ratio xs s

theorem ratio_bound (xs : List ℕ) (s : ℕ) :
    (eval xs s : ℚ) ≤ ratio xs s*s + xs.sum := by
  induction xs with
  | nil => simp [eval,ratio]
  | cons x xs ih =>
    let q := retain (x+eval xs s)
    obtain ⟨hq0,hq1,he⟩ := retain_spec (x+eval xs s)
    change (Nat.totient (x+eval xs s):ℚ) ≤
      (q*ratio xs s)*s+((x+xs.sum:ℕ):ℚ)
    rw [←he]
    simp only [Nat.cast_add]
    change q*((x:ℚ)+eval xs s) ≤ (q*ratio xs s)*s+((x:ℚ)+xs.sum)
    have hm := mul_le_mul_of_nonneg_left ih hq0
    have hx := mul_le_mul_of_nonneg_right hq1 (show (0:ℚ)≤x by positivity)
    have ht := mul_le_mul_of_nonneg_right hq1 (show (0:ℚ)≤xs.sum by positivity)
    change q*(eval xs s:ℚ) ≤ _ at hm
    change q*x ≤ _ at hx
    change q*(xs.sum:ℚ) ≤ _ at ht
    linarith only [hm,hx,ht]

-- The test is only needed on the upper part of the starting interval.
def ProductCriterion : Prop := ∀ b : ℕ, 400 ≤ b → ∀ s : ℕ,
    s ≤ 4*(b+b/6)^2 → 5*b^2 < s+(b+b/6)^2 →
    ratio (odds b (b/6)) s ≤ 131/196

theorem product_block {b s : ℕ} (hb : 400 ≤ b) (hs : s ≤ 4*(b+b/6)^2)
    (h : ProductCriterion) : eval (odds b (b/6)) s ≤ 4*b^2 := by
  let c := b+b/6
  let xs := odds b (b/6)
  have ht : xs.sum+b^2=c^2 := oddsSum _ _
  by_cases easy : s+c^2 ≤ 5*b^2
  · have := eval_le xs s
    change eval xs s ≤ _
    omega
  have hr := h b hb s hs (by change 5*b^2 < s+c^2; omega)
  change ratio xs s ≤ _ at hr
  have hscale : 6*c ≤ 7*b := by dsimp [c]; omega
  have hsq := Nat.pow_le_pow_left hscale 2
  have hh : 36*c^2 ≤ 49*b^2 := by nlinarith only [hsq]
  have hd := ratio_bound xs s
  have hm := mul_le_mul_of_nonneg_right hr (show (0:ℚ)≤s by positivity)
  change s ≤ 4*c^2 at hs
  have ht' : (xs.sum:ℚ)+(b:ℚ)^2=(c:ℚ)^2 := by exact_mod_cast ht
  have hh' : 36*(c:ℚ)^2 ≤ 49*(b:ℚ)^2 := by exact_mod_cast hh
  have hs' : (s:ℚ) ≤ 4*(c:ℚ)^2 := by exact_mod_cast hs
  have result : (eval xs s:ℚ) ≤ 4*(b:ℚ)^2 := by linarith only [hd,hm,ht',hh',hs']
  exact_mod_cast result

theorem uniformProduct (h : ProductCriterion) (d b : ℕ) (hb : 400 ≤ b) :
    eval (odds b d) 0 ≤ 4*b^2 := by
  induction d using Nat.strong_induction_on generalizing b with
  | h d ih =>
    have hd := oddsSum b d
    by_cases short : d ≤ b/6
    · have hl : b+d ≤ 2*b := by omega
      have hs := Nat.pow_le_pow_left hl 2
      have hv := eval_le (odds b d) 0
      nlinarith only [hd,hs,hv,Nat.zero_le (b^2)]
    · let k := b/6
      have hk : 0 < k := by dsimp [k]; omega
      have hk' : k ≤ d := by dsimp [k]; omega
      have hi := ih (d-k) (by omega) (b+k) (by omega)
      have hab := product_block hb hi h
      have split : odds b d = odds b k ++ odds (b+k) (d-k) := by
        unfold odds
        rw [← List.map_append, List.range'_append_1, Nat.add_sub_of_le hk']
      rw [split]; exact (by simpa only [eval,List.foldr_append] using hab)

theorem productImpliesH3 (h : ProductCriterion) : OMA.R_oeis_a380415_R1.H3 := by
  intro n hn
  have hu := uniformProduct h (n-400) 400 (by decide)
  rw [nestEval,List.range_eq_range',List.drop_range']
  norm_num only [Nat.mul_one,Nat.zero_add]
  exact hu.trans (by decide)
end TotientBlocks
