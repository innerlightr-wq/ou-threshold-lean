# The thermal dimer: an interval with two independently defined edges

**Outcome: positive, and a reproduction.** Two antiferromagnetically coupled spin-½ particles in
thermal equilibrium have a connected range of temperature in which the state is entangled while
its maximal two-setting CHSH value is at most `2`. Both edges are zeros of witnesses whose
thresholds come from theorems, and both are closed forms in the Hamiltonian.

Checks: [`verification/quantum-corridors/dimer_checks.py`](../../verification/quantum-corridors/dimer_checks.py)
(17 checks). Plan and frozen prediction, unedited: [records/dimer-PLAN.md](records/dimer-PLAN.md).

## Setup and the two criteria

    H = J (Sx⊗Sx + Sy⊗Sy + Sz⊗Sz),    S = σ/2,    J > 0,    k_B = 1,    β = J/T
    ρ(T) = e^{-H/T}/Z

| | criterion | threshold | source |
|---|---|---|---|
| (i) entanglement | smallest eigenvalue of `ρ^{T_B}` | `< 0` | Peres–Horodecki; necessary *and* sufficient in 2×2 |
| (ii) CHSH | `B_max`, maximised over local measurement directions | `> 2` | the CHSH inequality; `B_max = 2√M`, `M` = sum of the two largest eigenvalues of `TᵀT` |

Neither threshold is fitted. "No CHSH violation" means no violation **in the standard bipartite
two-setting scenario with projective measurements on a single copy**; more settings, local
filtering or many copies are a different question and are not tested.

## The isotropic interval

The Gibbs state is a Werner state. Writing `F` for the singlet population and `w` for the Werner
visibility, with `F = (1 + 3w)/4`,

    F(β) = 1/(1 + 3e^{-β}),        w(β) = (4F - 1)/3 = (1 - e^{-β})/(1 + 3e^{-β}).

Entanglement fails when `w = 1/3`, i.e. `F = 1/2`, i.e. `e^{-β} = 1/3`. CHSH violation fails when
`w = 1/√2`, i.e. `F = (1 + 3/√2)/4 = 0.780330`. Hence

    T_CHSH/J = 1/ln(5 + 4√2) = 0.422617959…        T_ent/J = 1/ln 3 = 0.910239227…

and the interval is

    T_CHSH ≤ T/J < T_ent,      width 0.487621267,

half-open because at `T = T_CHSH` the maximal CHSH value is exactly `2` — not a violation, so that
endpoint belongs to the interval — while at `T = T_ent` the smallest partial-transpose eigenvalue
is exactly `0`, so the state is already separable and that endpoint does not.

| regime | entangled? | CHSH violation? |
|---|---|---|
| `T/J < T_CHSH` | yes | yes |
| `T_CHSH ≤ T/J < T_ent` | **yes** | **no** |
| `T/J ≥ T_ent` | no | no |
| — | no | yes — impossible: a violation implies entanglement |

Entanglement survives to the higher temperature because a two-setting Bell violation is strictly
the stronger demand; the thermal mixture lowers `w` monotonically, so it crosses `1/√2` first.

**This is established physics** — see [SOURCES.md](SOURCES.md), where the conventions are
converted and `T_ent/J = 1/ln 3` is matched against Wang and Zanardi's `T_c = 8J/ln 3`.

**This is a static equilibrium calculation.** As `T/J` rises, `F` falls monotonically from `1` to
`1/4` and the state moves along the Werner line from the pure singlet to the maximally mixed
state. Nothing is attracted to the interval and nothing stays in it: the interval is a range of
the control, not a basin. Any claim that a system is *held* in it would need time-dependent
evidence, and none is offered.

## Anisotropy: `J_z = ΔJ`, `J_x = J_y = J`

The Gibbs state is X-shaped with `a = ρ₀₀,₀₀ = ρ₁₁,₁₁`, `b = ρ₀₁,₀₁ = ρ₁₀,₁₀`, `c = ρ₀₁,₁₀ < 0`:

    ρ^{T_B} eigenvalues  b, b, a ± c   ⟹  entangled ⟺ e^{Δβ/2} sinh(β/2) > 1
    T = diag(2c, 2c, 2a-2b)            ⟹  M = max(8c², 4c² + (2a-2b)²)

and `sign(T_zz² - T_xx²) = sign(Δ - 1)`, so **the optimal CHSH measurement directions switch
exactly at the isotropic point**: two transverse axes for `Δ < 1`, the `z` axis plus one
transverse axis for `Δ > 1`. The CHSH edge therefore has two branches,

    Δ < 1:   e^{Δβ/2} (√2 sinh(β/2) - cosh(β/2)) = 1
    Δ > 1:   e^{Δβ/2} sinh²(β/2) = 4 cosh(β/2)

which agree at `Δ = 1`, so the edge is continuous but **kinked** there. The entanglement edge has
no such branch structure and is smooth.

### The held-out case

`Δ = 1.2` was predicted from the derivation and recorded in [records/dimer-PLAN.md](records/dimer-PLAN.md)
to eight decimals **before** the independent solver existed:

| | predicted (frozen) | independent solver | agreement |
|---|---|---|---|
| `T_ent/J` | `0.96986741` | `0.9698674144` | all 8 recorded digits |
| `T_CHSH/J` | `0.45463128` | `0.4546312838` | all 8 recorded digits |
| optimal axes | `z` + transverse | `z` + transverse (`\|b_z\| = 0.51, \|b'_z\| = 0.88`) | confirmed |

The solver is an independent route: matrix exponential for the state, direct diagonalisation for
the partial transpose, Nelder–Mead maximisation over Bloch directions for CHSH, bisection for the
edges. The agreement is to the precision the saved prediction records — eight decimals — not more.

### Width versus ratio: two different statements

| `Δ` | `T_CHSH/J` | `T_ent/J` | width `T_ent − T_CHSH` | ratio `T_ent/T_CHSH` |
|---|---|---|---|---|
| 0.00 | 0.28364816 | 0.56729633 | 0.283648 | 2.00000 |
| 0.50 | 0.36578270 | 0.75044435 | 0.384662 | 2.05163 |
| 0.90 | 0.41272575 | 0.87961231 | 0.466887 | 2.13123 |
| **1.00** | **0.42261796** | **0.91023923** | **0.487621** | **2.15381** |
| 1.10 | 0.43878888 | 0.94031007 | 0.501521 | 2.14297 |
| **1.20** | **0.45463128** | **0.96986741** | **0.515236** | **2.13331** |
| 1.50 | 0.50041689 | 1.05581133 | 0.555394 | 2.10986 |
| 3.00 | 0.70259557 | 1.44269504 | 0.740099 | 2.05337 |
| 5.00 | 0.93366147 | 1.89376397 | 0.960103 | 2.02832 |

The **absolute width** increases at every sampled `Δ`. The **ratio** does not: it rises to `Δ = 1`
and falls after. The distinction matters because the ratio is what a pure rescaling of `H` would
leave fixed — so the falling ratio is the evidence that what changes at fixed `T/J` is the
*state*, not the label on the temperature axis. (The triplet degeneracy is lifted for `Δ ≠ 1`,
which is the structural reason.)

### What is proved, what is scanned, and what is not

* **Analytic, local.** The corner maximum of the ratio at `Δ = 1`. The one-sided derivatives of
  `T_ent/T_CHSH` are `+0.23001` as `Δ → 1⁻` and `−0.11501` as `Δ → 1⁺`, computed from the
  one-sided edge slopes `d(T_ent/J)/dΔ = 1/(3 ln 3) = 0.303413` and
  `d(T_CHSH/J)/dΔ = 0.095740` (below) and `0.163439` (above). This is a statement about a
  neighbourhood of `Δ = 1`, nothing more.
* **Numerical scan.** The monotone growth of the width is a statement about **ten sampled values**
  of `Δ` in `[0, 5]` (`data/dimer_edges.csv`), not a theorem. Nothing here rules out non-monotone
  behaviour between the sampled points or outside the range.
* **Global theorem.** None is claimed. In particular there is no proof that the interval is
  nonempty for all `Δ > -1`, nor that the ratio has a unique maximum.

One exact relation worth recording: at `Δ = 0` the two edges satisfy `β_CHSH = 2 β_ent`, with
`β_ent = 2 ln(1+√2)`, so the ratio is exactly `2` there.

## Figure

![Dimer criteria and edges](figures/dimer-corridor.png)

Left: both criteria against `T/J` at `Δ = 1`, each with its own threshold, and the interval shaded.
Centre: both edges against `Δ`, with the independent solver's points overlaid and the
measurement-axis switch marked. Right: the Ising hump from [ISING.md](ISING.md), with level-set
"edges" at six cutoffs, shown as the control that the edge-declaration procedure must reject.
