# Provenance note: where `4/7` came from

A short note, included because the number `4/7 = 0.5714…` has circulated between these projects
and is easy to mistake for a fraction of something. **It is not.** A full copy of that pilot is
not reproduced here; only its summary table is kept, in
[`verification/quantum-corridors/data/magic_scheduling_summary.csv`](../../verification/quantum-corridors/data/magic_scheduling_summary.csv).

## What `4/7` is

In an earlier pilot on magic spreading in random circuits, the quantity measured was the
**stabilizer purity**

    Z₂ = 2^{-N} Σ_P |⟨P⟩|⁴        over all 4^N Pauli strings,      M₂ = -ln Z₂.

For a Haar-random pure state on `n` qubits the ensemble mean is `E[Z₂] = 4/(2ⁿ + 3)`, which at
`n = 2` is `4/7`. So `4/7` is:

* an **ensemble mean**, over the Haar measure, not a value of any single state;
* a mean of a **purity**, not of a magic, and `−ln E[Z₂] ≠ E[−ln Z₂]` — the two differ by Jensen's
  inequality, and the pilot measured both to make the gap explicit;
* defined on **two qubits**, with no relation to a system size, a temperature, or a coupling.

It is therefore a different object from the `x = 4/7` endpoint of the fitted Thales-Beat band and
from the Schwarzschild `56.54%` wave-energy share. Three numerically adjacent quantities, three
unrelated definitions. They are kept labelled by what was measured.

## What that pilot found, in one paragraph

The question was whether *clustering* the same non-Clifford gates in time changes the final magic
per qubit at fixed gate count. Matched pairs of circuits were built with identical gates on
identical bonds, differing only in the cycles the injections occupied, with the same first and last
injection and the same mean injection time. The pre-registered threshold of practical importance,
fixed before any effect was inspected, was **`|Δ| ≥ 0.010` nats per qubit**; a tight null was
defined as a 95% interval inside `±0.005`.

| `N` | pairs | `Δ = (M₂,burst − M₂,spaced)/N` | 95% paired CI |
|---|---|---|---|
| 4 | 1024 | `−0.000383` | `[−0.00247, +0.00174]` |
| 6 | 1024 | `−0.002611` | `[−0.00341, −0.00186]` |
| 8 | 1024 | `−0.002149` | `[−0.00257, −0.00175]` |
| 10 | 1536 (two batches) | `−0.000919` | `[−0.00120, −0.00064]` |

The effect is real at `N ≥ 6` — bursting costs a little magic — but every interval lies inside
`±0.005`, a factor of three below the pre-registered importance threshold, and the effect is
`O(1)` nats in total rather than extensive. The circuits were also already at **98.9–99.5% of the
Haar value** `E_Haar[M₂]`, so there was very little room for the schedule to act. The pilot's own
conclusion was a short null-result note rather than a larger study.

That pilot is **not** one of the three corridor studies. It is recorded here only because it is
where `4/7` entered, and because its near-saturation caveat is the reason its small effect should
not be read as a bound on what scheduling could do far from saturation.
