# Plan and frozen prediction — 27 November 2026

Written before any plot was made and before the independent numerical solver was run. Everything
below the line "Frozen prediction" was derived from the Hamiltonian alone, by the scalar equations
in `derive.py` and `edges_analytic.py`, with no density matrix diagonalised and no CHSH
optimisation performed.

## Fixed in advance

**Hamiltonian.** `H = J(Sx⊗Sx + Sy⊗Sy) + Δ J Sz⊗Sz`, `S = σ/2`, `J > 0` (antiferromagnetic),
`k_B = 1`. The primary case is the isotropic Heisenberg dimer `Δ = 1`.

**Native control.** The dimensionless temperature `T/J`; equivalently `β = J/T`. Sweep
`T/J ∈ [0.05, 3]`. The state is the Gibbs state `ρ = e^{−H/T}/Z`.

**Two observables on the same state, each with an independently justified threshold.**

| | criterion | threshold | source of the threshold |
|---|---|---|---|
| (i) entanglement | smallest eigenvalue of `ρ^{T_B}` | `< 0` | Peres–Horodecki; necessary *and* sufficient in 2×2 |
| (ii) CHSH | `B_max = max over local directions` | `> 2` | the CHSH inequality itself; `B_max = 2√M`, `M` = sum of the two largest eigenvalues of `TᵀT` |

Neither threshold is fitted. Both are zeros of a witness, not level sets of a smooth curve.

**Numerical tolerances.** Edges located by bisection to `|ΔT/J| < 10⁻¹⁰`; the witness is evaluated
in double precision, and the analytic edge equations are solved at 30 decimal digits. An edge is
reported only if the witness changes sign across it and the two brackets agree to `10⁻⁸`.

**Scenario restriction.** "No CHSH violation" means no violation *in the standard two-setting
bipartite CHSH scenario with projective local measurements on a single copy*. It does not mean
local: more settings, collective measurements or local filtering can detect nonlocality in states
that pass this test. All statements below are confined to that scenario.

**Held-out check.** `Δ = 1.2`, tested only with the independent solver (density matrix built by
matrix exponential, PPT by direct diagonalisation, CHSH by numerical maximisation over four
measurement directions on the Bloch sphere) after this file is written.

## Literature (reproduction, not discovery)

* R. F. Werner, *Phys. Rev. A* **40**, 4277 (1989) — Werner states; entangled states admitting a
  local hidden-variable model.
* A. Peres, *Phys. Rev. Lett.* **77**, 1413 (1996); M., P. and R. Horodecki, *Phys. Lett. A* **223**,
  1 (1996) — positive partial transpose, necessary and sufficient in 2×2.
* R., P. and M. Horodecki, *Phys. Lett. A* **200**, 340 (1995) — `B_max = 2√M` for two qubits.
* M. A. Nielsen, PhD thesis (1998); M. C. Arnesen, S. Bose, V. Vedral, *Phys. Rev. Lett.* **87**,
  017901 (2001) — thermal entanglement of the two-qubit Heisenberg dimer.

The isotropic dimer is a **calibration**: its Gibbs state is exactly a Werner state with singlet
fraction `p = 1/(1 + 3e^{−β})`, so both thresholds are textbook. Anything this study adds is in the
anisotropic part (§3 of the brief) and in the procedure that distinguishes a witness edge from a
level set.

## Derivation (done before the prediction)

The Gibbs state is X-shaped in the computational basis with `a = ρ₀₀,₀₀ = ρ₁₁,₁₁`,
`b = ρ₀₁,₀₁ = ρ₁₀,₁₀`, `c = ρ₀₁,₁₀ < 0`, `2a + 2b = 1`, so

      ρ^{T_B} has eigenvalues  b, b, a ± c      ⟹  entangled ⟺ a + c < 0 ⟺ e^{Δβ/2} sinh(β/2) > 1,
      T = diag(2c, 2c, 2a − 2b)                 ⟹  M = max(8c², 4c² + (2a−2b)²).

`T_zz² − T_xx²` has the sign of `Δ − 1`, so **the optimal CHSH directions switch exactly at the
isotropic point**: for `Δ < 1` the optimum uses two transverse axes (`M = 8c²`), for `Δ > 1` it
uses the `z` axis and one transverse axis (`M = 4c² + T_zz²`). The CHSH edge is therefore

      Δ < 1:  e^{Δβ/2}(√2 sinh(β/2) − cosh(β/2)) = 1,
      Δ > 1:  e^{Δβ/2} sinh²(β/2) = 4 cosh(β/2).

At `Δ = 1` both reduce to the same point, so the edge is continuous but has a **kink**.

Exact isotropic values: `T_ent/J = 1/ln 3 = 0.910239227`, `T_CHSH/J = 1/ln(5 + 4√2) = 0.422617959`.
Slopes at `Δ = 1`: `d(T_ent/J)/dΔ = 1/(3 ln 3) = 0.3034131`;
`d(T_CHSH/J)/dΔ = 0.0957403` from below and `0.1634388` from above.

## Frozen prediction for the held-out case Δ = 1.2

From the derived equations, solved at 30 digits:

| quantity | predicted value |
|---|---|
| `T_ent/J` | **0.96986741** |
| `T_CHSH/J` | **0.45463128** |
| corridor width in `T/J` | **0.5152361** |
| ratio `T_ent/T_CHSH` | **2.133** (down from `2.1538` at `Δ = 1`) |
| optimal CHSH directions | `z` axis **plus one transverse axis**, not two transverse |

Directional claims, which are the falsifiable content: **both edges move up**; the entanglement
edge moves roughly `1.9×` faster than the CHSH edge; the **corridor widens**; the ratio of the two
edges **falls**, so the change is not a pure relabelling of temperature. Tolerance for a pass:
each edge within `10⁻⁶` of the predicted value, since both routes are exact.

A failure of any of these — an edge that moves down, a corridor that narrows, a ratio that stays
fixed, or an optimum that still uses two transverse axes at `Δ = 1.2` — is to be reported as a
failure, not re-fitted.
