# Claim ledger — spectral corridor and OU alignment

Status key: **known** (in the literature or already in this repository) · **rederived**
(independently re-proved here, not new) · **corollary** (immediate from cited machinery,
assembled here) · **possibly new** (no prior formulation located; novelty NOT established) ·
**refuted**.

Verification key: `A` analytic proof in `NOTE.md` · `C` exact computational check in
`verification/spectral-corridor/` · `L` machine-checked in Lean.

| # | Statement | Assumptions | Proof / counterexample | Depends on | Status | Verified |
|---|---|---|---|---|---|---|
| G1 | `h ≥ L max{√a−a, √b−b}` | spectral-price configuration with the five prescribed distances | reverse triangle inequality | `d` is a pseudometric [T §2.2] | **known** (immediate) | A, C |
| G2 | `max{√a−a,√b−b} = √m−m`, `m=min(a,b)` | `a+b=1`, `a,b>0` | `(t−s)(t+s−1) ≥ 0` | — | **known** (elementary) | A, C |
| G3 | `h ≤ L√(ab)` | as G1 | CAT(0) squared inequality at `s=a`; RHS collapses to `L²ab` | [T] Cor. 3.4, Thm. 4.3, eq. (4.4) | **corollary** | A, C |
| G4 | for `a≠b`, the Thales allocation is the unique one with `α+β=1` making the CAT(0) bound `L²ab`; at `a=b=1/2`, every such allocation gives `L²/4` | `α+β=1`, `s=a` | `α(b−a)=a(b−a)` with the balanced case treated separately | — | **corollary** (elementary) | A |
| G5 | `0 ≤ D̂ ≤ U(B)`, `U(B)=2√m/(1+√m)`, `m=(1−√(1−B))/2` | as G1 | G1–G3 plus `ab=m(1−m)` | G1, G2, G3 | **corollary** | A, C |
| G6 | `h_λ² = ab[3−2s+2λ(s−1)]`, linear in `λ`, endpoints `u²` and `ab` | Euclidean, `M` at fraction `a` | Stewart; the `λ²` terms cancel | — | **rederived** | A, C |
| G7 | `λ₀=(u−v)/(2b)` is exactly the degeneracy threshold of `AB+BP ≥ AP` | `a ≤ b` | `2bλ ≥ u−v` | — | **rederived** | A, C |
| G8 | `d^λ = d_E^λ + (1−λ)q` restores all five prescribed distances, `d^λ_MP = h_λ` | `θ=(a,b,0,0)` | direct substitution | — | **rederived** | A, C |
| G9 | `W=(1+s)/2` is `λ`-free and the two weights are a convex pair | `W := W_E+(1−λ)` | arithmetic | — | **rederived** | A, C |
| G10 | `conv{χ_w}` on `K₄` = star pseudometrics with `θ≥0`, `Σθ=1` | — | `χ_w(e)=[w∈e]` | [VZ] Def. 4.11 | **known** (restatement) | A, C |
| **G11** | **every point of `0 ≤ D̂ ≤ U(B)` is attained by a spectral point, over every field** | `a∈(0,1)`, `λ∈[λ₀,1]` | G6–G10 + log-star-convexity | [VZ] Thm. 4.12; [T] Thm. 1.1, Cor. 3.4; **[T] Thm. 1.2 (unaudited)** | **corollary** of existing machinery, assembled | A, C |
| G12 | `D̂ = 2(s−1)(1−λ)` and `(1−λ)/W = D̂/√B` | as G11 | reduces to `s²−1 = 2√(ab)` | — | **rederived** | A, C |
| G13 | `λ=1` Euclidean; `λ=λ₀` a tree metric (star iff `a=1/2`); interior neither | the prescribed family | Hilbert inner-product identity, explicit endpoint tree, and four-point condition in NOTE §4 | — | **corollary** (elementary classification) | A |
| G14 | there are spectral points on 4 parties whose wire metric is neither Hilbert-embeddable nor a tree | an interior parameter of the prescribed family | G11 + G13 | G11, G13 | **corollary** | A |
| | | | | | | |
| O1 | `R(κ,r,θ) = [1 + (r−1/r)²sin²(2θ)κ²/(4(1+κ)²)]/(1+2κ)` | 2 modes, `H Σ+Σ H=Q`, baseline `H₀=I` at fixed `Q` | entrywise Lyapunov solve | — | **rederived** | A, C (two independent solves) |
| **O2** | **`(spec H, spec Q)` does not determine `R`: `1/3` vs `481/243` at `r=9`, `κ=1`; the same obstruction applies to coordinates computed solely from these spectra and the normalized rate profiles** | general SPD noise with free orientation | explicit counterexample; the Lean witnesses concern the scalar ratio | O1 | **rederived** (orientation dependence already noted in the repository) | A, C, L |
| O3 | the rate-profile Gram matrix is `c_ij`, so that geometry is Hilbert, hence `D̂ ≡ 0` | `f_i=√(2α_i)e^{−α_i t}` | `⟨f_i,f_j⟩ = 2√(α_iα_j)/(α_i+α_j)` | — | **known** | A, C |
| O4 | `R>1 ⟺ 8(1+κ)² < (r−1/r)²qκ ⟺ B_κ(1−B_n)q > 2B_n²` | `κ,r>0`, `0≤q≤1` | algebra | O1 | **possibly new** (strict generalization of the repo's `q=1` theorem) | A, C, L |
| O5 | an improving `κ` exists iff `(1−B_n)q > 2B_n²` | as O4 | `B_κ ≤ 1`, equality iff `κ=1` | O4 | **possibly new** | A, C, L |
| O6 | at `q=1`, O4/O5 are `couplingCost κ < anisotropy r` and `r > 3+2√2` | `κ>0`, `r≥1` for the one-sided noise threshold | — | existing `NormalizedLyapunov.lean` | **known** (this repository) | A, C, L |
| O7 | `det Φ_H(Q) − det Q = ½ tr G_H(Q)`; `R = [1+tr G_H(Q)/(2 det Q)]/det H` | `n=2`, `Q` Hermitian | `(1−B₁₂)|Q₁₂|²`; diagonal terms vanish | — | **corollary** (two lines) | A, C |
| O8 | `det Φ_H(Q) ≥ det Q` | `C` unit-diagonal correlation | — | **Oppenheim 1930** | **known — do not re-claim** | — |
| O9 | no predictive orientation-sensitive map to spectral configurations is constructed here; spectrum/rate-profile-only predictors are insufficient | the freely oriented SPD-noise class of O2 | O2 rules out only predictors factoring through the invariant inputs used there | O2 | **scope limitation**, not a nonexistence theorem for all maps | A |
| | | | | | | |
| T1 | `27κ³+36κ²−8 = (3κ+2)(9κ²+6κ−4)` | — | ring identity | — | **possibly new** (elementary; the repo records only the numeric root) | A, C, L |
| T2 | `κ_* = (√5−1)/3` | — | positive root of the quadratic factor | T1 | **possibly new** | A, C, L |
| T3 | `F_* = 45κ_*+48 = 33+15√5` | — | reduce `F` mod the quadratic | T2 | **possibly new** | A, C, L |
| T4 | `F(κ)−F_* = (κ−κ_*)²(27/2+9(3+√5)/κ)`, bracket `>0` on `(0,∞)` ⟹ strict **global** min | identity for `κ≠0`; minimum on `κ>0` | polynomial identity mod the quadratic | T2, T3 | **possibly new** | A, C, L |
| T5 | `r_* = (√(37+15√5)+√(33+15√5))/2`, inside `[8.278000767, 8.278100768]` | onset `(r−1/r)²=F_*`, `r≥1` | analytic radical expression and computational bracket check | T3 | **possibly new** | A, C; not L |
| T6 | `F(κ) = (9/2)·thresholdFn(16/9){0,1,2}(20/3,8,3)(κ)` | `κ≠0` | field_simp; ring | existing `centre_thresholdFn_eq` | **known** (this repository) | A, C, L |
| T7 | `κ_* ≠ 1`: the two-mode optimum does not extend | — | `κ_* = 0.412…` | — | **known — already a recorded refutation** | C, L |

## Explicitly NOT claimed

* No physical coupling law, EFE connection, smooth-curvature statement or time asymmetry.
* The corridor is **not** an OU law. O2 rules out prediction from the stated
  spectrum/rate-profile features; it does not exclude every orientation-sensitive
  geometric map. No such predictive map is constructed here.
* No golden-ratio mechanism. The `√5` in T2–T5 is an artefact of one Laplacian.
* No parameter was fitted to recover the earlier corridor, any preferred constant, or the
  intrinsic cubic; the cubic plays no role anywhere in this work.
* Priority is not claimed for G11: it is an assembly of [VZ] Thm. 4.12, [T] Thm. 1.1 and
  [T] Thm. 4.3/Cor. 3.4. The literature search (see `SOURCES.md`) was limited.

## Dependency flagged but not audited

[T] **Theorem 1.2** (existence of spectral flats in every finite dimension) occupies
Parts II–III of that manuscript, pp. 29–86. The Euclidean-existence input to G11, and
conclusions requiring that realization, inherit it. G3 uses Cor. 3.4 and Thm. 4.3 in
Part I, not Thm. 1.2. The proof of Thm. 1.2 has not been audited here.

## Formalization boundary

Lean proves the **algebraic consequences**: `OUCorridor/Alignment.lean` (15 theorems) and
`OUCorridor/ThreeNodeCentre.lean` (19 theorems). Lean does **not** prove the matrix-level
derivation of O1, the stochastic derivation, or any statement of [T] or [VZ]; those are
analytic/external and are cited, not formalized. This matches the existing boundary
documented in `docs/normalized-lyapunov/SCOPE.md`.
