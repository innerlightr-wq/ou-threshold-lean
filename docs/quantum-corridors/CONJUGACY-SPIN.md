# A 3x+1 conjugacy drive for two spins: what the arithmetic predicts, and whose it is

**Status: exploratory.** A companion note to the three corridor studies in this directory,
recording **two** pilots that drove two spins with a Sturmian word through the 3x+1 conjugacy:

* **Pilot 1**, the own-prefix overlap — a null beyond one exact prediction. That pilot lives
  outside this repository; what is recorded here is the result and, principally, the attribution,
  which an earlier draft of it got wrong.
* **Pilot 2**, the two-parity depth law as a timing benchmark — a clean result on both sides of
  the critical slope, with its scripts, frozen predictions and data in
  [`verification/quantum-corridors/`](../../verification/quantum-corridors/).

## Pilot 1: the own-prefix overlap, in one paragraph

Drive two spins with a binary word, one fixed pulse per letter: a Heisenberg exchange pulse for
`0`, a local `Z` rotation for `1`. Run the same initial state under a characteristic Sturmian
word `c_γ`, `γ = log₃2`, and under the periodic word obtained by repeating that word's own
length-`q_k` prefix. The two instruction lists share a prefix of exactly
`L = q_k + q_{k+1} − 2` letters, so the trajectories are bit-identical through pulse `L` and the
instructions first differ at `L+1`. Measured: maximum componentwise difference `0.0` through
`L = 82` (`q = 19`) and through the held-out `L = 147` (`q = 65`).

What the arithmetic gives at `L+1` is the **first opportunity** to separate, not a prediction of
separation. With these pulses the states did separate there, to trace distance `0.443` in both
runs — a finding of those runs, not a consequence of the depth law. Afterwards a **common**
unitary preserves trace distance, so the separation *cannot* change while the words agree; a
mismatch *permits* a change without compelling one. In these runs every mismatch did produce one,
so the change-time set coincided exactly with the mismatch set — again an observation about these
pulses, not a theorem.

Against surrogate drives with the same number of mismatches, the true pair ended up less separated
(`0.380` against `0.766 ± 0.189`), one-sided `p = 0.040`, and `p = 0.035` against surrogates that
also preserve adjacent-pair counts. **On the held-out convergent those became `p = 0.075` and
`p = 0.174`. The effect did not reproduce.** Nothing survived the controls beyond the common
prefix itself, and no corridor — in the sense used elsewhere in this directory, an interval bounded
by two independently defined changes of behaviour — appeared. A separate numerical point is
recorded in the pilot: the pure-state trace distance `sqrt(1 − |⟨ψ|φ⟩|²)` has a floor near
`sqrt(eps) = 1.5·10⁻⁸`, so the originally frozen tolerances of `10⁻¹²` and `10⁻⁹` were
unattainable and were replaced by a componentwise test and a `10⁻⁵` separation threshold.

## Attribution for pilot 1: Result / Source / Use

An earlier draft of the pilot credited the isometry and the depth identity to the author. Both are
inherited, and the author's own papers say so — the correction is to the pilot, not to the
[number-theory repository](https://github.com/innerlightr-wq/number-theory), whose ingredient
table already has these rows right.

| result | source | use |
|---|---|---|
| Parity map `x ↦ v(x)` is a bijection `Z₂ → {0,1}^N`; `Φ` is its **inverse**; `T∘Φ = Φ∘σ` | Bernstein & Lagarias, Canad. J. Math. **48** (1996) 1154–1169, [doi:10.4153/CJM-1996-060-x](https://doi.org/10.4153/CJM-1996-060-x), §1 | generating the drive; checking it two ways |
| **2-adic isometry** `v₂(Φ(v) − Φ(w)) = lcp(v,w)` | **Bernstein & Lagarias 1996** — *not* the author. López & Stoll record it as their eq. (4), attributing it to BL | turns a word-combinatorial depth into a 2-adic one; the whole of the "arithmetic prediction" |
| Periodic shadows and their approximation depths; closed 2-adic series with term exponents `q_{j+1}+q_j−1` | López & Stoll, Integers **9** (2009) #A13, 141–162, [doi:10.1515/integ.2009.014](https://doi.org/10.1515/integ.2009.014), Theorem 1 and Lemma 12 | the prior periodic-approximant construction. Their exponents **already contain** the depths at the convergents from above |
| **Initial-power law** `lcp(c_γ, W_k^∞) = q_{k+1} + q_k − 2` | Berthé, Holton & Zamboni, Acta Arith. **122** (2006) 315–347, [doi:10.4064/aa122-4-1](https://doi.org/10.4064/aa122-4-1), §4.2 | **the formula the pilot uses** |
| **Two-parity depth law** on `1c_β`: `q_n−1` (`n` even), `q_n+q_{n+1}−1` (`n` odd); every irrational slope at intercept 0 | De Jesús, [doi:10.5281/zenodo.23108370](https://doi.org/10.5281/zenodo.23108370), Theorems 5.3 and 8.3 | **not used by pilot 1** — a different word and a different approximant. It is what pilot 2 below tests |

### Why the valuation of a difference is the common-prefix length

The parity-vector recursion makes `Φ(v) mod 2^m` depend only on `v₀…v_{m−1}`, and the induced map
`{0,1}^m → Z/2^m` is a bijection. So two words agree on their first `ℓ` letters and no more exactly
when their realisers agree modulo `2^ℓ` and not modulo `2^{ℓ+1}`.

### The two formulas that are easy to conflate

| | word | periodic approximant | indexing | depth |
|---|---|---|---|---|
| the pilot | `c_γ`, intercept 0 | `W_k^∞`, `W_k` = own length-`q_k` prefix | convergent denominators of `γ`, both parities alike | `q_k + q_{k+1} − 2` |
| Thm 5.3 | `1c_β` | `w_n^∞`, mechanical word of slope `p_n/q_n` | `p_0/q_0 = 0/1`; `p_n/q_n > β` iff `n` odd | `q_n − 1` / `q_n + q_{n+1} − 1` |

Pilot 2 runs the second row, and measures the one-pulse difference the two laws predict at the
same denominator. The combinatorial identity pilot 1 uses is Berthé–Holton–Zamboni's; carrying it to the 2-adic map is what the
isometry supplies, and that is Bernstein–Lagarias's. **Priority question left open:** the sources do
not settle who first combined the two in the `c_γ`-with-own-prefix form. López & Stoll have the
adjacent statement for `1c_β` with mechanical approximants. No systematic search was made.

### What the author's papers add, in their stated scope

The exact depth law at **both** convergent parities (Theorems 5.3 and 8.3), the Liouville proof
built on it (Theorems 6.1 and 8.5), and the explicit height floors (Corollaries 6.2 and 8.7).
Remark 8.9 records that the law is *not* generalised to other intercepts and that the quantitative
statement there remains open; §10 reaches every intercept by initial squares instead, with a weaker
height floor.

The **all-Sturmian irrationality conclusion is not the author's**, and the paper says so. Where
that theorem is discussed the history is: Dubickas (2009, Theorem 5) supplies the counting bound;
Pham (22 July 2026, unrefereed) first transported it to rational 2-adic integers and drew the
Sturmian corollary; Cassidy (22 September 2026, unrefereed) proved it independently by a 2-adic
repetition criterion, for every slope and intercept and a wider class of maps, and posted first;
the author's independent proof is dated 23 September 2026.

## Pilot 2: the two-parity depth law as a timing benchmark

**Status: a timing benchmark. It supplies no new quantum corridor and no Collatz divergence
result.** Where pilot 1 used the own-prefix overlap, this follow-up uses Theorem 5.3 — the
two-parity depth law — and asks whether a proved theorem can be used as a *pre-registered*
control: can it say, before any pulse sequence exists, exactly how long two spin runs must
agree? The scripts are in this repository, under
[`verification/quantum-corridors/`](../../verification/quantum-corridors/).

### Lead example: the side of approach outweighs the period

The approximant of **period 84** approaching `β = log₃2` **from above** (`p/q = 53/84`) matched
the drive word for **568 pulses**. The approximant of **period 485** approaching **from below**
(`p/q = 306/485`) matched for **484 pulses**. The longer period bought *less* agreement.

The reason is the shape of the law. Both words here are drives on the same alphabet, one pulse
per letter: the upper mechanical word `1c_β` against the periodic repetition `w_n^∞` of the
mechanical word of slope `p_n/q_n`. Theorem 5.3 gives the agreement length `L` as

| side | `L` | in periods |
|---|---|---|
| from above (`n` odd) | `q_n + q_{n+1} − 1` | several whole periods |
| from below (`n` even) | `q_n − 1` | always **less than one** period |

From above the approximant survives its whole first period and keeps matching into the next
`q_{n+1} − 1` letters; from below it cannot even complete one period. So a from-above level with
a short period beats a from-below level with a long one whenever `q_n + q_{n+1} > q_m`, which is
what happens at 84 against 485. The same effect is visible lower down: period 19 from above
(`L = 83`) outlasts period 65 from below (`L = 64`).

Measured, the cause is a **single letter**. For odd `n` the approximant `w_n` *is* the length-`q_n`
prefix of `1c_β`. For even `n` it differs from that prefix in exactly one position — the **last**
one, index `q_n − 1` — where the approximant carries `0` and `1c_β` carries `1`. Verified at
`n = 4, 6, 8`.

### The six levels

Pulses are numbered **from 1**, so a common prefix of `L` letters means the first mismatching
pulse is `L + 1`. Predictions were frozen from the continued fraction of `β` alone, before any
word was built, in
[`records/theorem53-PREDICTIONS-frozen.md`](records/theorem53-PREDICTIONS-frozen.md)
(sha256 `83b887ce7aad88f3bf7842eebdb7bcb2bb5354077c69bfb72357431b43f84568`, verified against the
regenerated table on every run). The two levels marked **held out** in that file are `n = 7`
(odd) and `n = 8` (even); they were released only after the four primary levels, with no angle,
tolerance, level or distance definition retuned.

| convergent `p_n/q_n` | side of `β` | `L` predicted | `L` observed | `v₂(Φ(1c_β) − Φ(w_n^∞))` | first mismatching pulse | first observed state separation | jump size | role |
|---|---|---|---|---|---|---|---|---|
| 2/3 | above | 10 | 10 | 10 | 11 | 11 | 0.439175 | primary |
| 12/19 | above | 83 | 83 | 83 | 84 | 84 | 0.443097 | primary |
| 53/84 | above | 568 | 568 | 568 | 569 | 569 | 0.449023 | **held out** |
| 5/8 | below | 7 | 7 | 7 | 8 | 8 | 0.448575 | primary |
| 41/65 | below | 64 | 64 | 64 | 65 | 65 | 0.314152 | primary |
| 306/485 | below | 484 | 484 | 484 | 485 | 485 | 0.323056 | **held out** |

The valuation column is computed independently of the word comparison: `Φ(1c_β)` modulo `2^1600`
from the parity-vector recursion, `Φ(w_n^∞)` as the exact rational fixed point of the period's
affine map, and `v₂` of the difference certified well below the modulus. The mismatch index
itself is found by direct letter-by-letter comparison; the predicted index is never fed into the
search. The full table, with the control column and the post-separation statistics, is
[`data/theorem53_results.csv`](../../verification/quantum-corridors/data/theorem53_results.csv).

### Pulse 83 and pulse 84: both pilots are right

At the same denominator `q = 19` the two pilots differ by one pulse, and both are correct for
their own inputs:

| | word | approximant | depth | first difference |
|---|---|---|---|---|
| pilot 1 | `c_γ`, intercept 0 | `W_k^∞`, the word's **own** length-19 prefix | `q_k + q_{k+1} − 2 = 82` | pulse **83** |
| pilot 2 | `1c_β` | `w_n^∞`, the **mechanical** word of slope 12/19 | `q_n + q_{n+1} − 1 = 83` | pulse **84** |

Different words, different approximants, different laws. Pilot 1's own-prefix values
`82` and `147` were re-derived here as a separate control section and agree.

### What the theorem predicts, and the `|00⟩` control

The theorem predicts the **first opportunity** for physical separation. In all six runs — the four
primary levels and the two held out — the states did separate at that opportunity, and the
distance was **exactly `0.0`** at every earlier pulse, not merely small: through pulse `L` the two
pulse lists are identical, so the two trajectories are the same arithmetic.

Equally prominent, and the reason "opportunity" is the right word: prepare `|00⟩` instead. It is a
simultaneous eigenvector of both pulse generators — `S·S` with eigenvalue `1/4` and `(σ_z ⊗ I)/2`
with eigenvalue `1/2`, checked symbolically, not numerically — so each pulse acts on it as a pure
global phase, and the two phases differ (`0.175` against `0.550`). The two pulses therefore remain
genuinely distinct unitaries that act differently on the main preparation, and at every level the
words still disagree at pulse `L + 1` — yet the two density-matrix trajectories coincide at every
pulse, to `1.1·10⁻¹⁶`–`1.3·10⁻¹⁵`, floating-point leakage only. **The same differing pulses
produced identical density matrices throughout.** The theorem bounds when a difference *can*
appear; whether one appears is physics.

### Jump sizes

For this fixed preparation and these fixed pulses, the jump size is a function of the mismatch
index `L` alone: the common prefix of both words is always the length-`L` prefix of `1c_β`, so the
state at pulse `L` depends only on `L`, and the jump is one sequence `jump(L)` sampled at whichever
index the theorem selects. Confirmed to `10⁻¹²` at all six levels. **These six levels establish no
reproducible parity effect on jump magnitude** — the three from-above values cluster at
`0.439`–`0.449` and two of the three from-below values are lower (`0.314`, `0.323`), but 86% of
`jump(L)` for `L ≤ 600` exceeds `0.40` (range `0.2426`–`0.4551`), so three points a side support
nothing.

Afterwards: **common pulses preserve trace distance**, exactly, because a common unitary is an
isometry on density matrices — verified to `10⁻¹²` on every shared pulse after separation in all
six runs. Whether a *mismatching* pulse changes the distance depends on the state; the `|00⟩`
control is the case where it does not. In these six runs every mismatch did change it, so the
distance trajectory was a step function whose steps sat at the word mismatches. The counts of
mismatching letters in the 100 pulses after separation are `49, 63, 14, 6, 4, 2` for
`n = 3, 4, 5, 6, 7, 8`: the later the level, the longer the two words re-agree, and at `n = 8` the
distance never exceeded its first jump.

### Attribution for pilot 2

| result | source | use |
|---|---|---|
| Parity conjugacy `T∘Φ = Φ∘σ`, and the **2-adic isometry** `v₂(Φ(v) − Φ(w)) = lcp(v,w)` | Bernstein & Lagarias, Canad. J. Math. **48** (1996) 1154–1169, [doi:10.4153/CJM-1996-060-x](https://doi.org/10.4153/CJM-1996-060-x) | generates the drive; turns every prefix length in the table into the valuation column |
| Own-prefix overlap `lcp(c_γ, W_k^∞) = q_{k+1} + q_k − 2` | Berthé, Holton & Zamboni, Acta Arith. **122** (2006) 315–347, [doi:10.4064/aa122-4-1](https://doi.org/10.4064/aa122-4-1), §4.2 | **pilot 1's formula**; here only the separate control section |
| Mechanical approximants, and the **from-above** depths visible as the term exponents `q_{j+1} + q_j − 1` of a closed 2-adic series for `Φ(1c_β)` | López & Stoll, Integers **9** (2009) #A13, 141–162, [doi:10.1515/integ.2009.014](https://doi.org/10.1515/integ.2009.014), Theorem 1 | the three odd rows of the table — `2/3`, `12/19`, `53/84` — exercise depths that are **theirs** |
| **Two-parity law** for the specified upper mechanical word at `β = log₃2`: `q_n − 1` (`n` even, from below) and `q_n + q_{n+1} − 1` (`n` odd, from above), in one statement | De Jesús, *The 3x + 1 Conjugacy Map Sends Every Sturmian Word to an Irrational 2-Adic Integer*, v3, Theorem 5.3, [doi:10.5281/zenodo.23108370](https://doi.org/10.5281/zenodo.23108370) | **the prediction tested here.** The three even rows — the from-below case — and the fact that one law covers both sides, which is what makes a single frozen table possible |

**Dependency.** The proof of Theorem 5.3 locates the first mismatching symbol by
continued-fraction arithmetic and transfers the depth to `Z₂` by the Bernstein–Lagarias isometry.
It does **not** invoke the disputed López–Stoll 2021 density theorem; for that dispute see
[eoc-divergence issue #30](https://github.com/innerlightr-wq/eoc-divergence/issues/30).

In the paper's own stated scope, the result concerns Sturmian words: nothing in it, and nothing
here, touches divergent orbits of positive integers, the Periodicity Conjecture, or the Collatz
conjecture.

### Numerical conventions, and one correction

* **Distance.** Half the trace norm of the difference of the two density matrices,
  `d(ρ,σ) = ½‖ρ − σ‖₁ = ½ Σ |eig(ρ − σ)|`. It is exactly `0.0` on identical inputs and blind to a
  global phase. This replaces pilot 1's pure-state form `sqrt(1 − |⟨ψ|φ⟩|²)`, whose
  `sqrt(eps) ≈ 1.5·10⁻⁸` floor made its frozen `10⁻¹²` tolerance unattainable and forced an
  amendment there. Here the separation times are read off the strict test `d > 0.0`, with no
  tolerance at all.
* **Word length, recorded correction.** `phi_mod(v, M)` requires at least `M` letters of `v` to
  determine `Φ(v) mod 2^M`, and the pilot's `Φ` modulus (1600 bits) exceeds its comparison word
  length (1200 letters). The valuation section therefore rebuilds the same certified word out to
  1600 letters. This was a mechanical fault in the first execution and is recorded in
  [`records/theorem53-DESIGN.md`](records/theorem53-DESIGN.md); no prediction, level, angle or
  tolerance was changed.
* **Certification.** `β` is pinned to 2000 decimal digits and every floor and ceiling is evaluated
  at *both* endpoints of the pinned interval and required to agree, so no letter is guessed.
  `1c_β` is built three independent ways and checked equal. `β` is irrational, so no `jβ` is an
  integer and `1c_β` is unambiguous; the rational slope `p_n/q_n` *does* hit integers, where the
  floor and ceiling conventions give different words, and the scripts check that they differ and
  use the paper's floor convention.

### Reproduction

```bash
git clone https://github.com/innerlightr-wq/number-theory
git -C number-theory checkout d840820ed4722ad7599b97370facdd549edb6b97
cd verification/quantum-corridors
NTLIB_ROOT=/absolute/path/to/number-theory ./run_theorem53.sh
```

About 25 s; ends with `THEOREM 5.3 BENCHMARK: 140 / 140 checks passed`, preceded by the
dependency's own 23 checks. The number-theory checkout is a **read-only** dependency; `lib/ntlib`
at that commit is byte-identical to `b67d8f2538d9e3c3579ffdc5d4e77bd95e710d04`.

## Relation to the rest of this directory

Pilot 1's static control reproduces the Werner boundary `w = 1/3` from an equal mixture of six
anti-aligned product preparations; that is `⟨n_i n_j⟩ = δ_ij/3` over three orthogonal axes and uses
**no part of the conjugacy**. It is exactly the thermal dimer of [DIMER.md](DIMER.md) at its
entanglement edge `T/J = 1/ln 3`, and `w = 1/2` is that dimer at `T/J = 1/ln 5`, inside its
corridor. The conjugacy and the six-direction construction are independent ingredients, used in
disjoint parts of the pilot.
