# Verification for `docs/spectral-corridor/`

Three scripts, pure Python 3, no third-party packages, no network, no file writes.
The suite contains **734 checks: 710 exact and 24 approximate sanity checks**. Approximate
checks are explicitly prefixed `APPROX:` in the output and counted separately by the runner.
Run everything with

    bash verification/spectral-corridor/run_all.sh

| script | checks (exact + approximate) | what it checks |
|---|---|---|
| `corridor1.py` | 473 (472 + 1) | the geometric corridor in exact rational arithmetic, with one labeled floating-point sanity check at balance. The partition is parametrised by a Pythagorean triple `(m,n,c)` so that `a=(m/c)²`, `b=(n/c)²` have `a+b=1` with `√a`, `√b`, `√(ab)` and `√(min(a,b))` all rational; every quantity in the construction is then exact. Covers: the Thales hypothesis; which reverse-triangle bound binds (`max(√a−a,√b−b)=√m−m`); the closed form `U(B)=2√m/(1+√m)`; linearity of `h_λ²` in `λ` and both endpoints; `λ₀` as the degeneracy threshold of the third triangle inequality; restoration of all five prescribed distances; that `θ=(a,b,0,0)` is a probability vector and the two normalization weights sum to 1 exactly; `D̂ = 2(s−1)(1−λ)`; `(1−λ)/W = D̂/√B`; and that `D̂` sweeps exactly `[0,U(B)]` |
| `ou_alignment2.py` | 223 (221 + 2) | the OU alignment theorem. Exact in the alignment variable `q = sin²(2θ)`, which is the only way `θ` enters. Two independent Lyapunov solves (entrywise eigenbasis formula and Gaussian elimination on the 3-dimensional symmetric system), including aligned, maximal, and partial noise rotations at fixed spectra, with `H Σ + Σ H = Q` verified entrywise. Two threshold sanity checks use floating-point arithmetic and are labeled accordingly. Covers: the closed form for `R`; **the identifiability counterexample `1/3` vs `481/243` exactly**; that the rate-profile Gram matrix is PSD (so that geometry is flat and `D̂ ≡ 0`); the four-way equivalence of the balance form, the polynomial form, the key polynomial and `R>1` over 125 exact triples; `B_κ ≤ 1` with equality only at `κ=1`; the existence criterion; that the repository's `r > 3+2√2` is the `q=1` slice; and the two-dimensional identity `det Φ_H(Q) − det Q = ½ tr G_H(Q)` |
| `three_node3.py` | 38 (17 + 21) | the three-node centre-noise closed forms: exact identities in `ℚ(√5)`, exact rational endpoint comparisons certifying the noise-threshold bracket, and 21 labeled floating-point sanity checks. Covers: the factorization `27κ³+36κ²−8 = (3κ+2)(9κ²+6κ−4)`; `κ_* = (√5−1)/3`; `F(κ_*) = 45κ_*+48 = 33+15√5`; the global certificate `2κ(F−F_*) = (κ−κ_*)²(27κ+54+18√5)` as a polynomial identity; positivity of the bracket; `r_*` in closed form and inside the repository's certified bracket `[8.278000767, 8.278100768]`; agreement with `centre_thresholdFn_eq`; and the control that `κ_* ≠ 1` |

Conventions, following `verification/normalized-lyapunov/README.md`:

* `det Σ₀ = det Q / 2ⁿ` — the normalizing power is the **dimension**.
* `PASS  APPROX:` marks a floating-point sanity check. Other PASS results use exact
  arithmetic for the displayed identities or instances; a finite collection of such checks
  does not replace the analytic proofs. The one place a sweep appears (`C2.5`, existence of an
  improving `κ`) is cross-checked against the closed-form criterion, which is what is
  actually asserted.
* A Gram-matrix check classifies **Hilbert** realizability. It cannot certify tensor
  spectral realizability; that is supplied by the cited theorems, not by these scripts.

## Figure

`docs/spectral-corridor/figures/corridor.tex` is a standalone `pgfplots` source for the
admissible region; compile with `pdflatex corridor.tex`. The committed `corridor.pdf` and
`corridor.png` were produced that way. The figure *illustrates* Corollary 2.4 and
Theorem 3.4; it proves nothing.
