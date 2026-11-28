# Verifier: quantum corridor explorations

Companion to [`docs/quantum-corridors/`](../../docs/quantum-corridors/). Exploratory material —
it is **not** part of the Lean development and nothing here is machine-checked by Lean.

```bash
./run_quick.sh              # about 20 s;  ends with "QUICK CHECK: 85 / 85 checks passed"
./run_full.sh               # the quick check + the anisotropy sweeps, about 2 min
./run_full.sh --with-ising  # also regenerates the Ising curves from scratch, about 10 min
```

**Dependencies.** `numpy`, `scipy`, `sympy`, `mpmath`. This differs from
[`verification/normalized-lyapunov/`](../normalized-lyapunov/), which is standard library only:
the quantum work needs linear algebra over complex matrices and complete elliptic integrals.

| file | checks | content |
|---|---|---|
| `ou_control.py` | 40 | the OU control, symbolically: the Lyapunov solution, `det Σ = volume`, `D = det Σ/Σ_yy`, the normalized-Lyapunov split `bracket = r²κ(anisotropy − couplingCost)`, both thresholds `3+2√2` and `2+√3`, and the amplitude and power Thales coordinates |
| `ising_analyse.py` | 19 | the Ising gap from the archived curves: the interior zero, the maximum, the top-10% span, a degree-5 fit, the Peschel–Eisler benchmark, and the pre-registered windows — including the **recorded miss** of the frozen `N = 12` interval |
| `edge_procedure.py` | 5 | the edge-declaration procedure: the Ising hump is rejected (its level-set "edges" move with the level), the dimer edges are accepted (invariant under four monotone rescalings of the witness) |
| `thales_map.py` | 4 | the Thales coordinate for the dimer folds the temperature axis exactly at the entanglement edge |
| `dimer_checks.py` | 17 | the isotropic interval in closed form, the same two edges from the independent solver, the Werner parametrisation `F = (1+3w)/4`, a state inside the interval, the **held-out `Δ = 1.2`** comparison against the frozen plan, width versus ratio, and the one-sided slopes at `Δ = 1` |

Supporting modules, exercised by the scripts above and by `run_full.sh`:

| file | content |
|---|---|
| `dimer_derive.py` | the symbolic derivation: X-shape algebra, PPT eigenvalues, the correlation matrix, the two CHSH branches, the edge slopes |
| `dimer_edges.py` | the derived scalar edge equations, solved at 30 decimal digits (`mpmath`) |
| `dimer_solver.py` | the **independent** route: `expm` for the Gibbs state, `eigvalsh` for the partial transpose, Nelder–Mead over Bloch directions for CHSH, bisection for the edges |
| `dimer_directions.py` | the optimal measurement directions either side of `Δ = 1` |
| `ising_generate.py` | the expensive generator: sparse ground states and the exact `4^N` Pauli spectrum. Not run by the quick check |

## Data

| file | content |
|---|---|
| `data/ising_curves_N{6,8,10,12}.csv` | `x`, `J/h`, `S`, `M₂`, the measured entanglement gap, `π K′/K`, `E₀`, the spectral gap, on `x = 0.01 … 0.99` |
| `data/dimer_edges.csv` | both edges and the width at ten values of `Δ ∈ [0, 5]` |
| `data/magic_scheduling_summary.csv` | the earlier magic-scheduling pilot, one row per size and batch (summary only; see [`docs/quantum-corridors/MAGIC-SCHEDULING.md`](../../docs/quantum-corridors/MAGIC-SCHEDULING.md)) |

## What was rerun, and what was reused

For the pull request that introduced this directory:

* **rerun from scratch**: every check in `run_quick.sh` (85 of them), including the full CHSH
  optimisation at `Δ = 1` and at the held-out `Δ = 1.2`, and the complete anisotropy sweeps of
  `run_full.sh` stage 2;
* **reused from archived output**: the Ising curves in `data/`, which come from the original run
  (exact diagonalisation plus the `4^N` Pauli spectrum, about 8 minutes). `ising_analyse.py`
  recomputes every number quoted in the write-up *from* those tables; `run_full.sh --with-ising`
  regenerates the tables themselves;
* **not reproduced here**: the magic-scheduling pilot. Only its summary table is included, and the
  write-up says so.
