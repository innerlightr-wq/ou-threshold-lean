import OUCorridor.SinglePair

/-!
# The three-node centre-noise onset, in closed form

For the three-node path with noise on the centre node, `DERIVATION.md` §5 derives the onset
condition `(r - 1/r)² > F κ` with

    F κ = 8/κ + 30 + 36κ + 27κ²/2,

records that the minimizing coupling is "the unique positive root of `27κ³ + 36κ² - 8 = 0`,
`κ_* = 0.4120226592…`, `r_* = 8.2780690232…`", and certifies `r_*` only inside the bracket
`[8.278000767, 8.278100768]`.

The cubic is reducible:

    27κ³ + 36κ² - 8 = (3κ + 2)(9κ² + 6κ - 4),

and `3κ + 2` has no positive root, so the minimizer is the positive root of a *quadratic*:

    κ_* = (√5 - 1)/3,     F κ_* = 45 κ_* + 48 = 33 + 15√5,
    r_* = (√(37 + 15√5) + √(33 + 15√5))/2.

This file proves those closed forms and, in place of a second-derivative test, the exact
global certificate

    F κ - F_* = (κ - κ_*)² (27/2 + 9(3 + √5)/κ),

whose bracket is strictly positive on `(0, ∞)`.  This sharpens an existing numerical fact of
the development; it introduces no new model and no new mechanism, and in particular the
appearance of `√5` here is an artefact of this one Laplacian, not a golden-ratio law.
-/

namespace OUCorridor

noncomputable section

open Real

/-- Onset cost for the three-node path with centre-node noise: expansion at coupling `κ`
is `(r - 1/r)² > centreCost κ`. -/
def centreCost (κ : ℝ) : ℝ := 8/κ + 30 + 36*κ + 27/2*κ^2

/-- The minimizing coupling. -/
def centreKappaStar : ℝ := (Real.sqrt 5 - 1)/3

/-- The minimal onset cost. -/
def centreCostStar : ℝ := 33 + 15*Real.sqrt 5

private theorem sqrt5_sq : Real.sqrt 5 ^ 2 = 5 := Real.sq_sqrt (by norm_num)

private theorem sqrt5_gt_two : 2 < Real.sqrt 5 := by
  nlinarith [sqrt5_sq, Real.sqrt_nonneg 5]

private theorem sqrt5_lt_three : Real.sqrt 5 < 3 := by
  nlinarith [sqrt5_sq, Real.sqrt_nonneg 5]

/-- The onset cubic factors over the rationals. -/
theorem centre_cubic_factors (κ : ℝ) :
    27*κ^3 + 36*κ^2 - 8 = (3*κ + 2) * (9*κ^2 + 6*κ - 4) := by ring

theorem centreKappaStar_pos : 0 < centreKappaStar := by
  unfold centreKappaStar
  have := sqrt5_gt_two
  linarith

theorem centreKappaStar_ne_zero : centreKappaStar ≠ 0 := ne_of_gt centreKappaStar_pos

/-- `κ_*` is a root of the quadratic factor. -/
theorem centreKappaStar_quadratic : 9*centreKappaStar^2 + 6*centreKappaStar - 4 = 0 := by
  unfold centreKappaStar
  have h := sqrt5_sq
  field_simp
  nlinarith [h]

/-- …hence of the cubic. -/
theorem centreKappaStar_cubic : 27*centreKappaStar^3 + 36*centreKappaStar^2 - 8 = 0 := by
  rw [centre_cubic_factors, centreKappaStar_quadratic, mul_zero]

/-- `F_*` written linearly in `κ_*`, which is what makes the certificate rational. -/
theorem centreCostStar_eq_linear : centreCostStar = 45*centreKappaStar + 48 := by
  unfold centreCostStar centreKappaStar; ring

/-- The exact global-minimum certificate.  The bracket is `27/2 + 9(3 + √5)/κ`, rewritten
`√5 = 3κ_* + 1` so that no surd appears. -/
theorem centreCost_sub_star {κ : ℝ} (hκ : κ ≠ 0) :
    centreCost κ - centreCostStar
      = (κ - centreKappaStar)^2 * (27/2 + (27*centreKappaStar + 36)/κ) := by
  have ht : 9*centreKappaStar^2 + 6*centreKappaStar - 4 = 0 := centreKappaStar_quadratic
  unfold centreCost
  rw [centreCostStar_eq_linear]
  field_simp
  linear_combination (9*κ - 6*centreKappaStar - 4) * ht

theorem centre_bracket_eq {κ : ℝ} (hκ : κ ≠ 0) :
    27/2 + (27*centreKappaStar + 36)/κ = 27/2 + 9*(3 + Real.sqrt 5)/κ := by
  unfold centreKappaStar
  field_simp
  ring

/-- The bracket of the certificate is strictly positive on `(0, ∞)`. -/
theorem centre_bracket_pos {κ : ℝ} (hκ : 0 < κ) :
    0 < 27/2 + (27*centreKappaStar + 36)/κ := by
  have h : 0 < (27*centreKappaStar + 36)/κ := by
    apply div_pos _ hκ
    have := centreKappaStar_pos
    linarith
  linarith

/-- The minimum value, in closed form. -/
theorem centreCost_at_star : centreCost centreKappaStar = centreCostStar := by
  have h := centreCost_sub_star centreKappaStar_ne_zero
  have hz : (centreKappaStar - centreKappaStar)^2 = 0 := by ring
  rw [hz, zero_mul] at h
  linarith

/-- `κ_*` is a *global* minimizer on `(0, ∞)`, strictly. -/
theorem centreCost_gt_star {κ : ℝ} (hκ : 0 < κ) (hne : κ ≠ centreKappaStar) :
    centreCostStar < centreCost κ := by
  have hsub := centreCost_sub_star (ne_of_gt hκ)
  have hbr := centre_bracket_pos hκ
  have hsq : 0 < (κ - centreKappaStar)^2 := by
    apply sq_pos_of_ne_zero
    exact sub_ne_zero_of_ne hne
  nlinarith [hsub, hbr, hsq]

theorem centreCost_ge_star {κ : ℝ} (hκ : 0 < κ) : centreCostStar ≤ centreCost κ := by
  rcases eq_or_ne κ centreKappaStar with h | h
  · rw [h, centreCost_at_star]
  · exact le_of_lt (centreCost_gt_star hκ h)

theorem centreCost_isMinOn :
    IsMinOn centreCost (Set.Ioi (0:ℝ)) centreKappaStar := by
  intro κ hκ
  simp only [Set.mem_Ioi] at hκ
  simpa [centreCost_at_star] using centreCost_ge_star hκ

/-- The closed form agrees with the repository's `thresholdFn` instance, scaled by `9/2`
(the factor converting the `η` scale to the `(r - 1/r)²` scale for this model). -/
theorem centreCost_eq_thresholdFn {κ : ℝ} (hκ : κ ≠ 0) :
    centreCost κ =
      (9/2) * thresholdFn (16/9) {0, 1, 2}
        (fun j => if j = 0 then 20/3 else if j = 1 then 8 else 3) κ := by
  rw [centre_thresholdFn_eq hκ]
  unfold centreCost
  field_simp
  ring

/-- Numeric sanity: the closed form lands inside the repository's certified bracket. -/
theorem centreCostStar_bounds : 66 < centreCostStar ∧ centreCostStar < 67 := by
  unfold centreCostStar
  constructor
  · nlinarith [sqrt5_gt_two, sqrt5_sq, Real.sqrt_nonneg 5]
  · nlinarith [sqrt5_lt_three, sqrt5_sq, Real.sqrt_nonneg 5]

theorem centreKappaStar_ne_one : centreKappaStar ≠ 1 := by
  unfold centreKappaStar
  intro h
  have := sqrt5_lt_three
  rw [div_eq_one_iff_eq (by norm_num)] at h
  linarith

end

end OUCorridor
