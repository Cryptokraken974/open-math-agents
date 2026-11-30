import InverseStep
open LowCertificate A380415Certificate HorizonCollision OMA.S_oeis_a380415
namespace A380415Low
set_option maxRecDepth 30000
set_option maxHeartbeats 0
def s0 : List Nat := [0, 3, 4, 5, 7, 8, 9, 10, 11, 13, 14, 15, 16, 17, 19, 21, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 37, 38, 39, 40, 41, 43, 44, 45, 46, 47, 49, 50, 51, 52, 53]
def s1 : List Nat := [4, 10, 14, 16, 28, 30, 34, 38, 40, 44, 46, 50, 52, 54, 68, 74]
theorem ok1 : test 0 s0 s1 = true := by decide +kernel
theorem close1 (v : Nat) (ev : Even v) (h : run 1 v ∈ s0) : v ∈ s1 := backList ok1 ev h
def s2 : List Nat := [2, 8, 14, 26, 28, 38, 44, 50, 52, 66, 72, 78]
theorem ok2 : test 1 s1 s2 = true := by decide +kernel
theorem close2 (v : Nat) (ev : Even v) (h : run 2 v ∈ s0) : v ∈ s2 := stepList (by decide) ok2 close1 ev h
def s3 : List Nat := [10, 24, 48, 62, 64, 68, 74, 86, 90, 106, 112, 130]
theorem ok3 : test 2 s2 s3 = true := by decide +kernel
theorem close3 (v : Nat) (ev : Even v) (h : run 3 v ∈ s0) : v ∈ s3 := stepList (by decide) ok3 close2 ev h
def s4 : List Nat := [4, 28, 32, 38, 58, 78, 98, 100, 106, 124, 138]
theorem ok4 : test 3 s3 s4 = true := by decide +kernel
theorem close4 (v : Nat) (ev : Even v) (h : run 4 v ∈ s0) : v ∈ s4 := stepList (by decide) ok4 close3 ev h
def s5 : List Nat := [20, 42, 50, 70, 92, 98, 116, 130]
theorem ok5 : test 4 s4 s5 = true := by decide +kernel
theorem close5 (v : Nat) (ev : Even v) (h : run 5 v ∈ s0) : v ∈ s5 := stepList (by decide) ok5 close4 ev h
def s6 : List Nat := [14, 22, 32, 38, 60, 120, 130, 166]
theorem ok6 : test 5 s5 s6 = true := by decide +kernel
theorem close6 (v : Nat) (ev : Even v) (h : run 6 v ∈ s0) : v ∈ s6 := stepList (by decide) ok6 close5 ev h
def s7 : List Nat := [10, 38, 48, 64, 80, 86, 118, 130, 142, 154, 162, 170, 212, 218]
theorem ok7 : test 6 s6 s7 = true := by decide +kernel
theorem close7 (v : Nat) (ev : Even v) (h : run 7 v ∈ s0) : v ∈ s7 := stepList (by decide) ok7 close6 ev h
def s8 : List Nat := [50, 70, 90, 108, 116, 148, 150, 228, 306]
theorem ok8 : test 7 s7 s8 = true := by decide +kernel
theorem close8 (v : Nat) (ev : Even v) (h : run 8 v ∈ s0) : v ∈ s8 := stepList (by decide) ok8 close7 ev h
def s9 : List Nat := [54, 92, 116, 132, 134, 154, 160, 172, 212, 290]
theorem ok9 : test 8 s8 s9 = true := by decide +kernel
theorem close9 (v : Nat) (ev : Even v) (h : run 9 v ∈ s0) : v ∈ s9 := stepList (by decide) ok9 close8 ev h
def s10 : List Nat := [62, 122, 142, 154, 158, 168, 182, 186, 188, 302]
theorem ok10 : test 9 s9 s10 = true := by decide +kernel
theorem close10 (v : Nat) (ev : Even v) (h : run 10 v ∈ s0) : v ∈ s10 := stepList (by decide) ok10 close9 ev h
def s11 : List Nat := [182, 194, 224, 240]
theorem ok11 : test 10 s10 s11 = true := by decide +kernel
theorem close11 (v : Nat) (ev : Even v) (h : run 11 v ∈ s0) : v ∈ s11 := stepList (by decide) ok11 close10 ev h
def s12 : List Nat := [218, 264, 282, 302, 316, 346, 362, 406, 412, 442, 472, 502]
theorem ok12 : test 11 s11 s12 = true := by decide +kernel
theorem close12 (v : Nat) (ev : Even v) (h : run 12 v ∈ s0) : v ∈ s12 := stepList (by decide) ok12 close11 ev h
def s13 : List Nat := [258, 274, 292, 310, 322, 418, 458, 478]
theorem ok13 : test 12 s12 s13 = true := by decide +kernel
theorem close13 (v : Nat) (ev : Even v) (h : run 13 v ∈ s0) : v ∈ s13 := stepList (by decide) ok13 close12 ev h
def s14 : List Nat := [266, 284, 392, 452]
theorem ok14 : test 13 s13 s14 = true := by decide +kernel
theorem close14 (v : Nat) (ev : Even v) (h : run 14 v ∈ s0) : v ∈ s14 := stepList (by decide) ok14 close13 ev h
def s15 : List Nat := [562, 652]
theorem ok15 : test 14 s14 s15 = true := by decide +kernel
theorem close15 (v : Nat) (ev : Even v) (h : run 15 v ∈ s0) : v ∈ s15 := stepList (by decide) ok15 close14 ev h
def s16 : List Nat := [532, 622]
theorem ok16 : test 15 s15 s16 = true := by decide +kernel
theorem close16 (v : Nat) (ev : Even v) (h : run 16 v ∈ s0) : v ∈ s16 := stepList (by decide) ok16 close15 ev h
def s17 : List Nat := []
theorem ok17 : test 16 s16 s17 = true := by decide +kernel
theorem close17 (v : Nat) (ev : Even v) (h : run 17 v ∈ s0) : v ∈ s17 := stepList (by decide) ok17 close16 ev h
theorem classification (n : Nat) (hn : 1 ≤ n) (hsmall : a n ≤ 53) :
    a n ∈ ([1,2,6,12,18,20,22,36,42,48] : List Nat) := by
  have hbad : a n ∉ s0 := by
    intro h
    by_cases short : n < 17
    · have orig := (OMA.solution n hn (by omega)).1
      simp [s0] at h
      simp at orig
      omega
    · have e := close17 (tail 17 n) (tailEven 17 n (by decide))
          (by rwa [← cutRun 17 n (by omega)])
      simpa [s17] using e
  have all : (List.range 54).all (fun v =>
      ([1,2,6,12,18,20,22,36,42,48] : List Nat).contains v || s0.contains v) = true := by decide
  have r := List.all_eq_true.mp all (a n) (List.mem_range.mpr (by omega))
  simpa only [Bool.or_eq_true,List.contains_iff_mem,or_iff_left hbad] using r
end A380415Low
