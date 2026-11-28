# Design, frozen 2026-11-27

*Original record of the Theorem 5.3 pilot's design, as frozen before execution. Only
local filesystem paths have been replaced; nothing else is edited. In this repository the
three scripts named below are `verification/quantum-corridors/theorem53_predict.py`,
`theorem53_verify_words.py` and `theorem53_spins.py`.*

Private follow-up to the own-prefix conjugacy-spin pilot (see CONJUGACY-SPIN.md).
Both public repositories (`innerlightr-wq/ou-threshold-lean`, `innerlightr-wq/number-theory`)
and all source manuscripts were untouched by the run itself; this file is the record of it.

## Question

Does the two-parity depth law (Theorem 5.3 of the author's irrationality paper, Rev 3)
predict, *before any pulse sequence is generated*, exactly how long two spin runs must
agree on each side of the critical slope beta = log_3 2?

## Order of operations

1. `predict.py` — frozen at 21:56:41 local time. Reads only the continued fraction of
   beta. Writes `predictions.json` and `predictions.md`. It never builds a Sturmian word
   and never compares two words.
2. `verify_words.py` — 21:58:05. Builds the words from the paper's definitions and finds
   the first mismatch by direct letter-by-letter comparison. The predicted index is not
   fed into the search; it is only compared afterwards.
3. `spins.py` — 22:00:18. Physics. Reuses the previous pilot's state, assignment and angles.

`predictions.json` is the frozen artifact and has not been edited since it was written.

## Levels and length budget

Budget: first differing pulse <= 800 per run (one pulse per letter). Words are generated
to 1200 letters and Phi residues to 1600 bits. beta is pinned to 2000 decimal digits and
every floor and ceiling is evaluated at both endpoints of the pinned interval.

Feasible levels under the budget: n = 3..8. Primary: n = 3, 5 (odd, from above) and
n = 4, 6 (even, from below). **Held out: n = 7 (odd) and n = 8 (even)** — the largest of
each parity, released in step 3 with no retuning of anything.

## Pulses, state, distance

Reused verbatim from the previous pilot: `PSI0 = |+> (x) |0>`; letter 0 -> the Heisenberg
exchange pulse `exp(-i*0.7*S.S)`; letter 1 -> the local rotation `exp(-i*1.1*(sz (x) I)/2)`.

Distance is half the trace norm of the difference of the two 4x4 density matrices,
`0.5 * sum |eig(rho - sigma)|`. This is exactly `0.0` on identical inputs and blind to a
global phase. It replaces the previous pilot's `sqrt(1 - |<psi|phi>|^2)`, which has a
`sqrt(eps) ~ 1.5e-8` floor and forced an amendment there. No tolerance is needed for the
main runs: separation times are read off the strict test `d > 0.0`.

## Pre-registered expectations

- Even n: agreement through pulse `q_n - 1`, first difference at pulse `q_n`.
- Odd n: agreement through pulse `q_n + q_{n+1} - 1`, first difference at pulse `q_n + q_{n+1}`.
- `v2(Phi(1c_beta) - Phi(w_n^oo))` equals the measured common-prefix length exactly.
- Pulse `L+1` is the *first opportunity* for the states to separate, not a guarantee that
  they do. Identical pulse lists force identical states; a differing pulse only permits a
  change.

## Controls

- **Own-prefix control (Berthe-Holton-Zamboni).** `lcp(c_beta, W_k^oo) = q_k + q_{k+1} - 2`
  for the *own* prefix `W_k` of length `q_k`. No parity split. Kept in its own section and
  never mixed with the Theorem 5.3 rows.
- **Decisive physical control.** `|00>` is a simultaneous eigenvector of both pulse
  generators (`S.S` with eigenvalue 1/4, `(sz (x) I)/2` with eigenvalue 1/2), verified
  exactly in sympy. Each pulse therefore acts on it as a pure global phase, the two phases
  differ, and the two density-matrix trajectories coincide at every pulse although the
  words still disagree at `L+1`. Floating-point leakage only, tolerance 1e-12.
- **Endpoint conventions.** For irrational beta no `j*beta` is an integer, so `1c_beta` is
  unambiguous. For the rational slope `p_n/q_n` the floor and ceiling conventions give
  *different* words; the paper's `w_{p,q}` uses the floor positions `floor(j q / p)`, and
  the script checks explicitly that the other convention is a different word.

## Amendments

None. The only correction during execution was mechanical: `phi_mod(v, M)` requires at
least `M` letters of `v`, so section D rebuilds the same certified word out to 1600 letters.
No prediction, tolerance or level was changed.
