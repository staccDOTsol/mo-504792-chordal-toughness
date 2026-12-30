import MO504792_Proof

/- Check the reviewed types independently of the compiled dependency inventory. -/
open MO504792

example : ∀ s c : Nat, 2 ≤ c → CutCase s c → 3 * c ≤ 2 * s :=
  attach_simplicial_k3_exact_three_halves

example : ∀ s c : Nat, (2 ≤ c → 3 * c < 2 * s) → 2 ≤ c → 3 * c ≤ 2 * (s + 1) :=
  case1_x_in_S

example : ∀ s c : Nat, (2 ≤ c → 3 * c < 2 * s) → 2 ≤ c → 3 * c ≤ 2 * s :=
  case2_T_not_sub

example : ∀ s : Nat, 3 ≤ s → 3 * 2 ≤ 2 * s := case3_c0_eq_1

example : ∀ s c : Nat, (2 ≤ c → 3 * c < 2 * s) → 2 ≤ c → 3 * (c + 1) ≤ 2 * (s + 1) :=
  case3a_nbr_outside

example : ∀ s c : Nat, (2 ≤ c + 1 → 3 * (c + 1) < 2 * s) → 2 ≤ c →
    3 * (c + 1) ≤ 2 * (s + 1) :=
  case3b_nbr_inside

example : ∀ d : Nat, 3 * 2 < 2 * d → 4 ≤ d := min_deg_ge_four

example : 3 * 2 = 2 * 3 ∧ ∀ p q : Nat, 0 < q → 3 * q < 2 * p → 2 * p > 3 * q :=
  upper_bound_exact_three_halves

-- Check which strict inequalities a caller must supply to construct each case.
variable {s c : Nat}

example : ∀ r : Nat, s = r + 1 → 2 ≤ c → 3 * c < 2 * r → CutCase s c := CutCase.xInS
example : 2 ≤ c → 3 * c < 2 * s → CutCase s c := CutCase.tNotSub
example : c = 1 → CutCase s c := CutCase.c0Zero
example : c = 2 → 3 ≤ s → CutCase s c := CutCase.c0One
example : ∀ r d : Nat, s = r + 1 → c = d + 1 → 2 ≤ d → 3 * d < 2 * r →
    CutCase s c := CutCase.sub3a
example : ∀ r d : Nat, s = r + 1 → c = d + 1 → 2 ≤ d → 3 * (d + 1) < 2 * r →
    CutCase s c := CutCase.sub3b
