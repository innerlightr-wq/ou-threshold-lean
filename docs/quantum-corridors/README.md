# Quantum corridor explorations

**Status: exploratory companion material.** Nothing in this directory is formalized in Lean, and
nothing here extends the repository's Lean-verified OU threshold theorem. It is kept here because
it asks the *same* question the OU theorem answers — *when do two responses of one system begin to
differ?* — of two quantum systems, and because the OU theorem is the control against which the
quantum answers were calibrated.

Three systems, one question, three different kinds of answer:

| | control variable | two observables | what defines an edge | what was found | how verified |
|---|---|---|---|---|---|
| **OU** (the repository's own model) | noise ratio `r ≥ 1`, with coupling `κ > 0` swept at each `r` | `det Σ` (covariance volume) and `Var(X\|Y) = det Σ/Σ_yy` (residual variance) | the exact `r` at which *some* `κ > 0` first raises the response above its uncoupled value | **two exact algebraic thresholds**, `r = 3+2√2` and `r = 2+√3` | Lean (`OUCorridor/`) and, for the coordinates, `verification/quantum-corridors/ou_control.py` |
| **Ising chain** | `x = (J/h)²`, field-dominated | half-chain entanglement entropy `S` and stabilizer entropy `M₂`, each normalised by its own value at the critical end | — nothing qualifies; only a level set of a smooth curve was available | **no edges at all**: one interior crossing that runs to `x = 0` like `1/N`, and one broad smooth maximum at `x ≈ 0.65` | exact ground states, exact `4^N` Pauli spectrum, Peschel–Eisler benchmark |
| **Thermal dimer** | temperature `T/J` | entangled? (smallest eigenvalue of `ρ^{T_B}`) and CHSH-violating? (`B_max > 2`) | the sign change of a witness whose threshold is fixed by a theorem | **a genuine interval**, `1/ln(5+4√2) ≤ T/J < 1/ln 3`, entangled with no two-setting CHSH violation | closed form, plus an independent numerical solver agreeing to 10 digits |

The three write-ups:

* [OU-CONTROL.md](OU-CONTROL.md) — the control, its two coordinates, and why `0.56` is an interior
  point rather than a boundary.
* [ISING.md](ISING.md) — the pre-registered test that found no edge, including a frozen prediction
  that **missed**.
* [DIMER.md](DIMER.md) — the thermal dimer, its two edges, and what happens when the exchange is
  made anisotropic.
* [MAGIC-SCHEDULING.md](MAGIC-SCHEDULING.md) — a short provenance note on an earlier pilot, which
  is where the number `4/7` came from.
* [CONJUGACY-SPIN.md](CONJUGACY-SPIN.md) — two later pilots that drove two spins with a Sturmian
  word through the 3x+1 conjugacy. Pilot 1, the own-prefix overlap: one exact prediction confirmed,
  nothing beyond it surviving the held-out controls, and the attribution audit that corrected it.
  Pilot 2, the two-parity depth law as a **timing benchmark**: six agreement lengths predicted from
  a continued fraction before any pulse sequence existed, all six confirmed — including two held-out
  levels — and a control preparation on which the same differing pulses change nothing at all.
* [SOURCES.md](SOURCES.md) — what the literature already establishes, with the conventions
  converted.

Original, unedited records of what was fixed before each test:

* [records/ising-PREREGISTRATION.md](records/ising-PREREGISTRATION.md)
* [records/ising-PREDICTION-before-N12.md](records/ising-PREDICTION-before-N12.md)
* [records/dimer-PLAN.md](records/dimer-PLAN.md)
* [records/theorem53-PREDICTIONS-frozen.md](records/theorem53-PREDICTIONS-frozen.md) — the frozen
  prediction table of pilot 2, sha256 `83b887ce7aad88f3bf7842eebdb7bcb2bb5354077c69bfb72357431b43f84568`,
  diffed by its runner on every execution
* [records/theorem53-DESIGN.md](records/theorem53-DESIGN.md) — pilot 2's design and tolerances,
  frozen before execution, with the one mechanical correction it needed

Runnable checks and compact data: [`verification/quantum-corridors/`](../../verification/quantum-corridors/).

## Scope, stated plainly

* The OU results here are a **restatement of the repository's own theorem** in two coordinates.
  The Lean statements are untouched.
* The thermal-dimer interval is a **reproduction of established physics** (Werner 1989; Horodecki,
  Horodecki and Horodecki 1995; Wang 2001; Wang and Zanardi 2002). See [SOURCES.md](SOURCES.md).
* The anisotropic CHSH edge, the switch of optimal measurement axes at `Δ = 1`, and the resulting
  corner maximum of the edge ratio are **observations derived from those known formulas**. They
  were not found in the sources cited here, but no systematic priority search was done, so
  **priority remains open**.
* The conjugacy pilots are **arithmetic timing benchmarks**. They supply no quantum corridor and
  no Collatz divergence result, and the arithmetic they test is a proved theorem, not a new one.
* These studies establish **no universal 56% threshold** and **no quantum extension of the OU
  theorem**. The number `0.56` was tested and failed; the fitted Thales-Beat endpoint `√e` is
  historical context, not a result.

## The OU commit these studies used

All three studies were calibrated against this repository at commit
`e5a8bbd02713e325b1a242f624a3a615d2985cc7`. That is the tip of `main` at the time this branch was
opened, so the definitions used — `drift`, `noiseCov`, `cov`, `volume`, `residualVariance`,
`bracket`, `residualBracket`, `anisotropy`, `couplingCost` — are the current ones, unchanged.
