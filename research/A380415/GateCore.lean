import InverseStep
import SharedCut
open LowCertificate A380415Certificate HorizonCollision OMA.S_oeis_a380415
namespace Gate415
set_option maxHeartbeats 0
set_option maxRecDepth 40000
def row0 : List Nat := [20]
def row1 : List Nat := [24, 32]
theorem check1 : test 0 row0 row1=true := by decide +kernel
def row2 : List Nat := [32, 36, 42, 48]
theorem check2 : test 1 row1 row2=true := by decide +kernel
def row3 : List Nat := [32, 38, 44, 46, 52, 58, 60, 100]
theorem check3 : test 2 row2 row3=true := by decide +kernel
def row4 : List Nat := [40, 44, 46, 52, 54, 62, 70, 86, 92, 94, 118]
theorem check4 : test 3 row3 row4=true := by decide +kernel
def row5 : List Nat := [32, 38, 44, 46, 60, 62, 66, 72, 132]
theorem check5 : test 4 row4 row5=true := by decide +kernel
def row6 : List Nat := [36, 40, 50, 56, 58, 62, 66, 80, 82, 84, 88, 100, 106, 124, 150, 190, 196]
theorem check6 : test 5 row5 row6=true := by decide +kernel
def row7 : List Nat := [24, 28, 42, 44, 46, 50, 54, 62, 70, 74, 76, 88, 94, 102, 110, 112, 116, 134, 138, 152, 178, 184]
theorem check7 : test 6 row6 row7=true := by decide +kernel
def row8 : List Nat := [14, 20, 24, 28, 30, 32, 34, 54, 56, 66, 74, 88, 98, 100, 106, 124, 130, 162, 164, 220]
theorem check8 : test 7 row7 row8=true := by decide +kernel
def row9 : List Nat := [8, 12, 14, 16, 18, 22, 28, 34, 50, 64, 70, 72, 84, 90, 98, 108, 114, 146, 226, 232, 236, 346]
theorem check9 : test 8 row8 row9=true := by decide +kernel
def row10 : List Nat := [0, 2, 4, 8, 10, 52, 54, 66, 72, 76, 90, 92, 98, 110, 114, 116, 128, 152, 170, 208, 214, 276, 328]
theorem check10 : test 9 row9 row10=true := by decide +kernel
def row11 : List Nat := [32, 46, 52, 60, 70, 74, 90, 96, 100, 114, 120, 156, 234, 244, 256, 308, 394, 396, 402]
theorem check11 : test 10 row10 row11=true := by decide +kernel
def bad11 : List Nat := [32, 46, 52, 60, 70, 74, 90, 96, 100, 114, 156, 234, 244, 256, 308, 394, 396, 402]
theorem split11 (v : Nat) (hv : v ∈ row11) (bad : v≠120) : v ∈ bad11 := by
  simp [row11] at hv
  simp [bad11]
  omega
def row12 : List Nat := [24, 28, 30, 38, 48, 54, 70, 74, 76, 78, 96, 102, 130, 134, 146, 172, 214, 234, 374, 414, 446, 574, 580, 598]
theorem check12 : test 11 bad11 row12=true := by decide +kernel
def row13 : List Nat := [4, 6, 10, 14, 20, 40, 46, 54, 56, 72, 78, 80, 94, 106, 128, 148, 170, 574, 624]
theorem check13 : test 12 row12 row13=true := by decide +kernel
def row14 : List Nat := [6, 14, 20, 28, 46, 48, 52, 54, 60, 64, 68, 80, 84, 90, 96, 108, 122, 138, 228, 662, 758, 818, 912, 1086, 1158]
theorem check14 : test 13 row13 row14=true := by decide +kernel
def row15 : List Nat := [0, 4, 18, 24, 32, 36, 48, 52, 56, 64, 68, 70, 76, 80, 90, 94, 100, 104, 110, 118, 124, 136, 142, 160, 166, 200, 1058, 1116, 1342]
theorem check15 : test 14 row14 row15=true := by decide +kernel
def row16 : List Nat := [4, 6, 8, 14, 20, 22, 26, 32, 34, 40, 54, 56, 70, 74, 90, 92, 94, 106, 128, 134, 136, 156, 174, 244, 272, 344, 1086]
theorem check16 : test 15 row15 row16=true := by decide +kernel
def row17 : List Nat := [0, 8, 18, 22, 38, 42, 48, 54, 74, 104, 108, 124, 136, 204, 222, 256, 378, 486, 1054]
theorem check17 : test 16 row16 row17=true := by decide +kernel
def row18 : List Nat := [8, 14, 30, 46, 70, 74, 98, 102, 124, 136, 154, 188, 222, 274, 344, 452, 694]
theorem check18 : test 17 row17 row18=true := by decide +kernel
def row19 : List Nat := [10, 34, 66, 100, 186, 482, 644]
theorem check19 : test 18 row18 row19=true := by decide +kernel
def row20 : List Nat := [28, 62, 86]
theorem check20 : test 19 row19 row20=true := by decide +kernel
def row21 : List Nat := []
theorem check21 : test 20 row20 row21=true := by decide +kernel
theorem gateLong (n : Nat) (hn : 21≤n) (h : a n=20) : tail 11 n=120 := by
  by_contra avoid
  have c0 : tail 0 n ∈ row0 := by
    have a0 := cutRun 0 n (by omega)
    change a n=tail 0 n at a0
    simp [row0,←a0,h]
  have c1 := backList check1 (tailEven 1 n (by decide)) (by
    rw [←phiFast,←A380415Shared.step (k:=0) (n:=n) (by omega)]
    exact c0)
  have c2 := backList check2 (tailEven 2 n (by decide)) (by
    rw [←phiFast,←A380415Shared.step (k:=1) (n:=n) (by omega)]
    exact c1)
  have c3 := backList check3 (tailEven 3 n (by decide)) (by
    rw [←phiFast,←A380415Shared.step (k:=2) (n:=n) (by omega)]
    exact c2)
  have c4 := backList check4 (tailEven 4 n (by decide)) (by
    rw [←phiFast,←A380415Shared.step (k:=3) (n:=n) (by omega)]
    exact c3)
  have c5 := backList check5 (tailEven 5 n (by decide)) (by
    rw [←phiFast,←A380415Shared.step (k:=4) (n:=n) (by omega)]
    exact c4)
  have c6 := backList check6 (tailEven 6 n (by decide)) (by
    rw [←phiFast,←A380415Shared.step (k:=5) (n:=n) (by omega)]
    exact c5)
  have c7 := backList check7 (tailEven 7 n (by decide)) (by
    rw [←phiFast,←A380415Shared.step (k:=6) (n:=n) (by omega)]
    exact c6)
  have c8 := backList check8 (tailEven 8 n (by decide)) (by
    rw [←phiFast,←A380415Shared.step (k:=7) (n:=n) (by omega)]
    exact c7)
  have c9 := backList check9 (tailEven 9 n (by decide)) (by
    rw [←phiFast,←A380415Shared.step (k:=8) (n:=n) (by omega)]
    exact c8)
  have c10 := backList check10 (tailEven 10 n (by decide)) (by
    rw [←phiFast,←A380415Shared.step (k:=9) (n:=n) (by omega)]
    exact c9)
  have c11 := backList check11 (tailEven 11 n (by decide)) (by
    rw [←phiFast,←A380415Shared.step (k:=10) (n:=n) (by omega)]
    exact c10)
  have bad := split11 _ c11 avoid
  have c12 := backList check12 (tailEven 12 n (by decide)) (by
    rw [←phiFast,←A380415Shared.step (k:=11) (n:=n) (by omega)]
    exact bad)
  have c13 := backList check13 (tailEven 13 n (by decide)) (by
    rw [←phiFast,←A380415Shared.step (k:=12) (n:=n) (by omega)]
    exact c12)
  have c14 := backList check14 (tailEven 14 n (by decide)) (by
    rw [←phiFast,←A380415Shared.step (k:=13) (n:=n) (by omega)]
    exact c13)
  have c15 := backList check15 (tailEven 15 n (by decide)) (by
    rw [←phiFast,←A380415Shared.step (k:=14) (n:=n) (by omega)]
    exact c14)
  have c16 := backList check16 (tailEven 16 n (by decide)) (by
    rw [←phiFast,←A380415Shared.step (k:=15) (n:=n) (by omega)]
    exact c15)
  have c17 := backList check17 (tailEven 17 n (by decide)) (by
    rw [←phiFast,←A380415Shared.step (k:=16) (n:=n) (by omega)]
    exact c16)
  have c18 := backList check18 (tailEven 18 n (by decide)) (by
    rw [←phiFast,←A380415Shared.step (k:=17) (n:=n) (by omega)]
    exact c17)
  have c19 := backList check19 (tailEven 19 n (by decide)) (by
    rw [←phiFast,←A380415Shared.step (k:=18) (n:=n) (by omega)]
    exact c18)
  have c20 := backList check20 (tailEven 20 n (by decide)) (by
    rw [←phiFast,←A380415Shared.step (k:=19) (n:=n) (by omega)]
    exact c19)
  have c21 := backList check21 (tailEven 21 n (by decide)) (by
    rw [←phiFast,←A380415Shared.step (k:=20) (n:=n) (by omega)]
    exact c20)
  exact List.not_mem_nil c21
end Gate415
