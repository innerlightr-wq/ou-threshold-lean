import OUCorridor.NormalizedLyapunov

/-!
# Noise alignment: the two-mode threshold for an arbitrarily oriented noise

`NormalizedLyapunov.lean` proves that the two-mode covariance volume improves exactly when
the noise anisotropy `(r - 1/r)²` exceeds the coupling cost `8(1+κ)²/κ`, whose floor `32` at
`κ = 1` gives the threshold `r > 3 + 2√2`.  That model fixes the noise in the *node* basis,
`Q = diag(1, r²)`, while the damping eigenbasis of the two-node path Laplacian sits at 45°
to it.  The orientation is therefore not a free parameter there: it is pinned at the most
misaligned value.

This file restores the orientation.  With damping rates `1, 1 + 2κ`, noise eigenvalues
`1, r²`, and the noise eigenbasis at angle `θ` to the damping eigenbasis, an entrywise
solve of `H Σ + Σ H = Q` gives the covariance determinant ratio against the uncoupled
baseline `H₀ = I`

    ratioAligned κ r q = (1 + (r - 1/r)² q κ² / (4(1+κ)²)) / (1 + 2κ),   q = sin²(2θ).

Everything in the existing development is the slice `q = 1` (`ratioAligned_one_eq`), so the
statements below are a strict generalization, not a restatement.

The *alignment* `q` enters only through the product `(r - 1/r)² q`, so anisotropy and
alignment trade off exactly.  Writing `B_n = 4r/(1+r)²` and `B_κ = 4κ/(1+κ)²` for the two
balance measures, improvement at a given coupling is

    B_κ (1 - B_n) q > 2 B_n²                       (`alignment_condition_iff`)

and, since `B_κ ≤ 1` with equality only at `κ = 1`, improvement at *some* coupling is

    (1 - B_n) q > 2 B_n²                           (`exists_improving_coupling_iff`).

**Scope.**  This is an algebraic statement about the stated function of `(κ, r, q)`.  The
derivation of `ratioAligned` from the Lyapunov equation is analytic and is checked by exact
rational arithmetic in `verification/spectral-corridor/`, not here; the same division of
labour as `SinglePair.lean`.  Nothing here concerns the inertial model.

**Model class.**  `q` is free only in the general SPD-noise setting.  In the original
graph-basis family `Q = diag(1, r²)` the orientation is fixed and `q = 1`.
-/

namespace OUCorridor

noncomputable section

open Real

/-- Covariance determinant ratio `det Σ_κ / det Σ₀` for damping rates `1, 1 + 2κ`, noise
amplitudes `1, r` and alignment `q = sin²(2θ)`. -/
def ratioAligned (κ r q : ℝ) : ℝ :=
  (1 + (r - 1/r)^2 * q * κ^2 / (4*(1+κ)^2)) / (1 + 2*κ)

/-- Balance measure of the noise amplitudes `1, r`. -/
def noiseBalance (r : ℝ) : ℝ := 4*r/(1+r)^2

/-- Balance measure of the pair `1, κ`. -/
def couplingBalance (κ : ℝ) : ℝ := 4*κ/(1+κ)^2

/-- The existing two-mode development is the maximally misaligned slice `q = 1`. -/
theorem ratioAligned_one_eq {κ r : ℝ} (hκ : 0 < κ) (hr : 0 < r) :
    ratioAligned κ r 1 = volume κ r / volume0 r := by
  have h1 : (1:ℝ) + κ ≠ 0 := by positivity
  have h2 : (1:ℝ) + 2*κ ≠ 0 := by positivity
  have h3 : r ≠ 0 := ne_of_gt hr
  have h4 : κ + 1 ≠ 0 := by positivity
  have h5 : 2*κ + 1 ≠ 0 := by positivity
  unfold ratioAligned volume volume0
  field_simp
  ring

/-- Improvement at a given coupling, in cleared polynomial form. -/
theorem ratioAligned_gt_one_iff {κ r q : ℝ} (hκ : 0 < κ) (_hr : 0 < r) :
    1 < ratioAligned κ r q ↔ 8*(1+κ)^2 < (r - 1/r)^2 * q * κ := by
  have h1 : (0:ℝ) < 1 + 2*κ := by linarith
  have h2 : (0:ℝ) < (1+κ)^2 := by positivity
  unfold ratioAligned
  rw [lt_div_iff₀ h1]
  constructor
  · intro h
    have : (r - 1/r)^2 * q * κ^2 / (4*(1+κ)^2) > 2*κ := by linarith
    rw [gt_iff_lt, lt_div_iff₀ (by positivity : (0:ℝ) < 4*(1+κ)^2)] at this
    nlinarith [sq_nonneg κ, hκ.le]
  · intro h
    have hq : (r - 1/r)^2 * q * κ^2 / (4*(1+κ)^2) > 2*κ := by
      rw [gt_iff_lt, lt_div_iff₀ (by positivity : (0:ℝ) < 4*(1+κ)^2)]
      nlinarith [hκ, sq_nonneg κ]
    linarith

/-- The single polynomial whose positivity both forms of the criterion express. -/
def alignKey (κ r q : ℝ) : ℝ := κ*(r-1)^2*(1+r)^2*q - 8*r^2*(1+κ)^2

theorem poly_iff_key {κ r q : ℝ} (hκ : 0 < κ) (hr : 0 < r) :
    8*(1+κ)^2 < (r - 1/r)^2 * q * κ ↔ 0 < alignKey κ r q := by
  have hr' : r ≠ 0 := ne_of_gt hr
  have hsq : (0:ℝ) < r^2 := by positivity
  have expand : (r - 1/r)^2 * q * κ * r^2 = κ*(r-1)^2*(1+r)^2*q := by field_simp; ring
  unfold alignKey
  constructor
  · intro h
    have h2 := mul_lt_mul_of_pos_right h hsq
    rw [expand] at h2
    linarith
  · intro h
    have h2 : 8*(1+κ)^2 * r^2 < (r - 1/r)^2 * q * κ * r^2 := by rw [expand]; linarith
    exact lt_of_mul_lt_mul_right h2 hsq.le

/-- The balance form of the improvement condition agrees with the polynomial form. -/
theorem bal_iff_key {κ r q : ℝ} (hκ : 0 < κ) (hr : 0 < r) :
    2 * (noiseBalance r)^2 < couplingBalance κ * (1 - noiseBalance r) * q ↔
      0 < alignKey κ r q := by
  have h1 : (0:ℝ) < (1+κ)^2 := by positivity
  have h2 : (0:ℝ) < (1+r)^2 := by positivity
  have hfac : couplingBalance κ * (1 - noiseBalance r) * q - 2*(noiseBalance r)^2
      = (4/((1+κ)^2*(1+r)^4)) * alignKey κ r q := by
    unfold couplingBalance noiseBalance alignKey
    field_simp
    ring
  have hc : (0:ℝ) < 4/((1+κ)^2*(1+r)^4) := by positivity
  rw [← sub_pos, hfac]
  constructor
  · intro h
    by_contra hcon
    have hcon' : alignKey κ r q ≤ 0 := not_lt.mp hcon
    nlinarith [h, hcon', hc]
  · intro h
    exact mul_pos hc h

/-- The balance form, as stated. -/
theorem alignment_condition_iff {κ r q : ℝ} (hκ : 0 < κ) (hr : 0 < r) :
    couplingBalance κ * (1 - noiseBalance r) * q > 2 * (noiseBalance r)^2 ↔
      8*(1+κ)^2 < (r - 1/r)^2 * q * κ := by
  rw [gt_iff_lt, bal_iff_key hκ hr, ← poly_iff_key hκ hr]

theorem couplingBalance_le_one {κ : ℝ} (hκ : 0 < κ) : couplingBalance κ ≤ 1 := by
  unfold couplingBalance
  rw [div_le_one (by positivity)]
  nlinarith [sq_nonneg (κ - 1)]

theorem couplingBalance_one : couplingBalance 1 = 1 := by unfold couplingBalance; norm_num

theorem couplingBalance_eq_one_iff {κ : ℝ} (hκ : 0 < κ) : couplingBalance κ = 1 ↔ κ = 1 := by
  unfold couplingBalance
  rw [div_eq_one_iff_eq (by positivity)]
  constructor
  · intro h; nlinarith [sq_nonneg (κ - 1)]
  · intro h; subst h; norm_num

theorem couplingBalance_nonneg {κ : ℝ} (hκ : 0 < κ) : 0 ≤ couplingBalance κ := by
  unfold couplingBalance; positivity

theorem noiseBalance_le_one {r : ℝ} (hr : 0 < r) : noiseBalance r ≤ 1 := by
  unfold noiseBalance
  rw [div_le_one (by positivity)]
  nlinarith [sq_nonneg (r - 1)]

/-- Improvement is available at **some** coupling exactly when the alignment-weighted
anisotropy clears the floor set by the best possible coupling `κ = 1`. -/
theorem exists_improving_coupling_iff {r q : ℝ} (hr : 0 < r) (hq : 0 ≤ q) :
    (∃ κ : ℝ, 0 < κ ∧ 1 < ratioAligned κ r q) ↔
      2 * (noiseBalance r)^2 < (1 - noiseBalance r) * q := by
  constructor
  · rintro ⟨κ, hκ, h⟩
    have hbal : 2 * (noiseBalance r)^2 < couplingBalance κ * (1 - noiseBalance r) * q :=
      (bal_iff_key hκ hr).mpr ((poly_iff_key hκ hr).mp ((ratioAligned_gt_one_iff hκ hr).mp h))
    rw [mul_assoc] at hbal
    have hnn : 0 ≤ (1 - noiseBalance r) * q :=
      mul_nonneg (by linarith [noiseBalance_le_one hr]) hq
    have hle : couplingBalance κ * ((1 - noiseBalance r) * q) ≤ (1 - noiseBalance r) * q :=
      mul_le_of_le_one_left hnn (couplingBalance_le_one hκ)
    linarith
  · intro h
    refine ⟨1, one_pos, ?_⟩
    rw [ratioAligned_gt_one_iff one_pos hr]
    refine (poly_iff_key one_pos hr).mpr ((bal_iff_key one_pos hr).mp ?_)
    rw [couplingBalance_one, one_mul]
    exact h

/-- At full misalignment the criterion is the repository's coupling cost. -/
theorem alignment_one_eq_couplingCost {κ r : ℝ} (hκ : 0 < κ) :
    (8*(1+κ)^2 < (r - 1/r)^2 * 1 * κ) ↔ couplingCost κ < anisotropy r := by
  unfold couplingCost anisotropy
  rw [div_lt_iff₀ hκ]
  constructor <;> intro h <;> nlinarith [hκ]

/-- The two evaluations that refute any law depending only on `spec H` and `spec Q`:
same damping spectrum `{1,3}`, same noise spectrum `{1,81}`, different orientation. -/
theorem ratioAligned_aligned_nine : ratioAligned 1 9 0 = 1/3 := by
  unfold ratioAligned; norm_num

theorem ratioAligned_misaligned_nine : ratioAligned 1 9 1 = 481/243 := by
  unfold ratioAligned; norm_num

theorem orientation_changes_sign :
    ratioAligned 1 9 0 < 1 ∧ 1 < ratioAligned 1 9 1 := by
  rw [ratioAligned_aligned_nine, ratioAligned_misaligned_nine]; norm_num

end

end OUCorridor
