# Verifier: quantum corridor explorations

Companion to [`docs/quantum-corridors/`](../../docs/quantum-corridors/). Exploratory material —
it is **not** part of the Lean development and nothing here is machine-checked by Lean.

```bash
./run_quick.sh              # about 15 s;  ends with "QUICK CHECK: 85 / 85 checks passed"
./run_full.sh               # the quick check + the anisotropy sweeps, about 1 min
./run_full.sh --with-ising  # also regenerates the Ising curves from scratch, about 9 min

# the Theorem 5.3 timing benchmark; needs the pinned arithmetic dependency, see below
NTLIB_ROOT=/absolute/path/to/number-theory ./run_theorem53.sh   # ~25 s; "140 / 140 checks passed"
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

### The Theorem 5.3 timing benchmark

`run_theorem53.sh` is separate from `run_quick.sh` because it needs a second repository. Clone it
read-only and pin it:

```bash
git clone https://github.com/innerlightr-wq/number-theory
git -C number-theory checkout d840820ed4722ad7599b97370facdd549edb6b97
NTLIB_ROOT=$PWD/number-theory ./run_theorem53.sh
```

`lib/ntlib` at that commit is byte-identical to `b67d8f2538d9e3c3579ffdc5d4e77bd95e710d04`, so
either works; only `lib/README.md` and two test labels differ. Nothing here writes to that
checkout. The runner first executes the dependency's own 23 checks, then the three stages below,
and it diffs the regenerated prediction table against the frozen record in
[`docs/quantum-corridors/records/theorem53-PREDICTIONS-frozen.md`](../../docs/quantum-corridors/records/theorem53-PREDICTIONS-frozen.md).

| file | checks | content |
|---|---|---|
| `theorem53_predict.py` | 0 | step 1: the continued fraction of `β = log₃2` → the frozen prediction table. It builds no word and compares nothing, so it has no `PASS` lines; the runner diffs its output against the frozen record instead |
| `theorem53_verify_words.py` | 90 | step 2: `1c_β` built three independent ways, the mechanical approximants from the paper's definition, the first mismatch found by **direct comparison** with the predicted index withheld, the 2-adic valuations, the Berthé–Holton–Zamboni own-prefix control kept in its own section, and the one-letter cause of the parity asymmetry |
| `theorem53_spins.py` | 50 | step 3: the two drives, the exact-zero agreement through pulse `L`, the first separation at `L+1`, the `|00⟩` control (with its eigenvector property checked symbolically), and the `jump(L)` analysis |
| `theorem53_ntroot.py` | — | puts the pinned dependency on `sys.path`; refuses to guess a location |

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
| `data/theorem53_results.csv` | the six levels of the Theorem 5.3 benchmark: convergent, side of `β`, predicted and observed `L`, the 2-adic valuation, first mismatching pulse, first state separation, jump size, the post-separation statistics, and the `|00⟩` control column. Regenerated by `run_theorem53.sh` |

## What was rerun, and what was reused

For the pull request that introduced this directory:

* **rerun from scratch**: every check in `run_quick.sh` (85 of them), including the full CHSH
  optimisation at `Δ = 1` and at the held-out `Δ = 1.2`, and the complete anisotropy sweeps of
  `run_full.sh` stage 2;
* **reused from archived output**: the Ising curves in `data/`, which come from the original run
  (exact diagonalisation plus the `4^N` Pauli spectrum, about 8 minutes). `ising_analyse.py`
  recomputes every number quoted in the write-up *from* those tables; `run_full.sh --with-ising`
  regenerates the tables themselves;
* **rerun from scratch for the commit that added the Theorem 5.3 benchmark**: all 140 of its
  checks, from the documented entry point, plus the dependency's own 23. Its `measured_words.json`,
  `spin_results.json` and the `jump(L)` sequence came out identical to the original run's, and the
  prediction table reproduced byte for byte. The original run's log counted **141** `PASS` lines
  because its private runner piped the dependency's test suite through `tail -3`, leaving one of
  the dependency's own lines in the log; 140 is the benchmark's own count;
* **not reproduced here**: the magic-scheduling pilot. Only its summary table is included, and the
  write-up says so.
