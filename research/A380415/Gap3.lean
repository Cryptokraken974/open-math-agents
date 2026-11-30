import InverseStep
import SharedCut
open LowCertificate A380415Certificate HorizonCollision OMA.S_oeis_a380415
namespace Gap3
set_option maxHeartbeats 0
set_option maxRecDepth 40000
def row3 : List Nat := [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 33, 34, 35, 36, 37, 38, 39]
def row4 : List Nat := [0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 38, 50, 56]
theorem ok4 : test 3 row3 row4=true := by decide +kernel
def row5 : List Nat := [0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 30, 36, 42, 78]
theorem ok5 : test 4 row4 row5=true := by decide +kernel
def row6 : List Nat := [0, 2, 4, 6, 8, 10, 12, 14, 16, 20, 22, 24, 26, 28, 32, 34, 38, 46, 52, 68]
theorem ok6 : test 5 row5 row6=true := by decide +kernel
def row7 : List Nat := [0, 2, 4, 8, 10, 12, 16, 20, 22, 26, 32, 34, 38, 40]
theorem ok7 : test 6 row6 row7=true := by decide +kernel
def row8 : List Nat := [0, 2, 6, 8, 10, 18, 26, 36, 40, 60]
theorem ok8 : test 7 row7 row8=true := by decide +kernel
def row9 : List Nat := [2, 10, 20, 24, 38, 40, 44, 46, 58, 60, 76, 82]
theorem ok9 : test 8 row8 row9=true := by decide +kernel
def row10 : List Nat := [6, 14, 16, 20, 22, 26, 28, 36, 40, 42, 50, 56, 58, 64, 74, 80]
theorem ok10 : test 9 row9 row10=true := by decide +kernel
def row11 : List Nat := [2, 4, 8, 12, 16, 20, 22, 28, 34, 36, 38, 42, 54, 64, 66, 102, 144]
theorem ok11 : test 10 row10 row11=true := by decide +kernel
def row12 : List Nat := [0, 2, 6, 10, 14, 20, 26, 34, 40, 44, 58, 62, 80, 162, 196, 250, 262, 292]
theorem ok12 : test 11 row11 row12=true := by decide +kernel
def row13 : List Nat := [0, 8, 16, 30, 34, 44, 50, 98, 138, 140, 172, 218, 226, 238, 268]
theorem ok13 : test 12 row12 row13=true := by decide +kernel
def row14 : List Nat := [4, 42, 112, 146, 186, 200, 212, 242]
theorem ok14 : test 13 row13 row14=true := by decide +kernel
def row15 : List Nat := [14, 20, 84, 116, 246, 274, 292, 346]
theorem ok15 : test 14 row14 row15=true := by decide +kernel
def row16 : List Nat := [2, 98, 116, 146, 262, 316]
theorem ok16 : test 15 row15 row16=true := by decide +kernel
def row17 : List Nat := [144, 230, 284]
theorem ok17 : test 16 row16 row17=true := by decide +kernel
def row18 : List Nat := [150, 184, 238, 250, 280]
theorem ok18 : test 17 row17 row18=true := by decide +kernel
def row19 : List Nat := [114, 198, 202, 214, 244, 282, 318]
theorem ok19 : test 18 row18 row19=true := by decide +kernel
def row20 : List Nat := [160, 244]
theorem ok20 : test 19 row19 row20=true := by decide +kernel
def row21 : List Nat := [146, 164]
theorem ok21 : test 20 row20 row21=true := by decide +kernel
def row22 : List Nat := [206]
theorem ok22 : test 21 row21 row22=true := by decide +kernel
def row23 : List Nat := []
theorem ok23 : test 22 row22 row23=true := by decide +kernel
theorem gap (n : Nat) (hn : 23≤n) : tail 3 n=32 ∨ 39<tail 3 n := by
  by_contra fail
  have low : tail 3 n < 40 := by omega
  have ne : tail 3 n ≠ 32 := by omega
  let v := tail 3 n
  have incl : (List.range 40).all (fun t => (t == 32) || row3.contains t)=true := by decide
  have c3 : tail 3 n ∈ row3 := by
    have h := List.all_eq_true.mp incl _ (List.mem_range.mpr low)
    simpa [List.contains_iff_mem,ne] using h
  have c4 := backList ok4 (tailEven 4 n (by decide)) (by
    rw [←phiFast,←A380415Shared.step (k:=3) (n:=n) (by omega)]
    exact c3)
  have c5 := backList ok5 (tailEven 5 n (by decide)) (by
    rw [←phiFast,←A380415Shared.step (k:=4) (n:=n) (by omega)]
    exact c4)
  have c6 := backList ok6 (tailEven 6 n (by decide)) (by
    rw [←phiFast,←A380415Shared.step (k:=5) (n:=n) (by omega)]
    exact c5)
  have c7 := backList ok7 (tailEven 7 n (by decide)) (by
    rw [←phiFast,←A380415Shared.step (k:=6) (n:=n) (by omega)]
    exact c6)
  have c8 := backList ok8 (tailEven 8 n (by decide)) (by
    rw [←phiFast,←A380415Shared.step (k:=7) (n:=n) (by omega)]
    exact c7)
  have c9 := backList ok9 (tailEven 9 n (by decide)) (by
    rw [←phiFast,←A380415Shared.step (k:=8) (n:=n) (by omega)]
    exact c8)
  have c10 := backList ok10 (tailEven 10 n (by decide)) (by
    rw [←phiFast,←A380415Shared.step (k:=9) (n:=n) (by omega)]
    exact c9)
  have c11 := backList ok11 (tailEven 11 n (by decide)) (by
    rw [←phiFast,←A380415Shared.step (k:=10) (n:=n) (by omega)]
    exact c10)
  have c12 := backList ok12 (tailEven 12 n (by decide)) (by
    rw [←phiFast,←A380415Shared.step (k:=11) (n:=n) (by omega)]
    exact c11)
  have c13 := backList ok13 (tailEven 13 n (by decide)) (by
    rw [←phiFast,←A380415Shared.step (k:=12) (n:=n) (by omega)]
    exact c12)
  have c14 := backList ok14 (tailEven 14 n (by decide)) (by
    rw [←phiFast,←A380415Shared.step (k:=13) (n:=n) (by omega)]
    exact c13)
  have c15 := backList ok15 (tailEven 15 n (by decide)) (by
    rw [←phiFast,←A380415Shared.step (k:=14) (n:=n) (by omega)]
    exact c14)
  have c16 := backList ok16 (tailEven 16 n (by decide)) (by
    rw [←phiFast,←A380415Shared.step (k:=15) (n:=n) (by omega)]
    exact c15)
  have c17 := backList ok17 (tailEven 17 n (by decide)) (by
    rw [←phiFast,←A380415Shared.step (k:=16) (n:=n) (by omega)]
    exact c16)
  have c18 := backList ok18 (tailEven 18 n (by decide)) (by
    rw [←phiFast,←A380415Shared.step (k:=17) (n:=n) (by omega)]
    exact c17)
  have c19 := backList ok19 (tailEven 19 n (by decide)) (by
    rw [←phiFast,←A380415Shared.step (k:=18) (n:=n) (by omega)]
    exact c18)
  have c20 := backList ok20 (tailEven 20 n (by decide)) (by
    rw [←phiFast,←A380415Shared.step (k:=19) (n:=n) (by omega)]
    exact c19)
  have c21 := backList ok21 (tailEven 21 n (by decide)) (by
    rw [←phiFast,←A380415Shared.step (k:=20) (n:=n) (by omega)]
    exact c20)
  have c22 := backList ok22 (tailEven 22 n (by decide)) (by
    rw [←phiFast,←A380415Shared.step (k:=21) (n:=n) (by omega)]
    exact c21)
  have c23 := backList ok23 (tailEven 23 n (by decide)) (by
    rw [←phiFast,←A380415Shared.step (k:=22) (n:=n) (by omega)]
    exact c22)
  exact List.not_mem_nil c23
end Gap3
