# A 3x+1 conjugacy drive for two spins: what the arithmetic predicts, and whose it is

**Status: exploratory, and a null beyond one exact prediction.** A short companion note to the
three studies in this directory. The full pilot lives outside this repository; what is recorded
here is the result and, principally, the attribution, which an earlier draft of that pilot got
wrong.

## The experiment in one paragraph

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

## Attribution: Result / Source / Use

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
| **Two-parity depth law** on `1c_β`: `q_n−1` (`n` even), `q_n+q_{n+1}−1` (`n` odd); every irrational slope at intercept 0 | De Jesús, [doi:10.5281/zenodo.23108370](https://doi.org/10.5281/zenodo.23108370), Theorems 5.3 and 8.3 | **not used by the pilot** — a different word and a different approximant |

### Why the valuation of a difference is the common-prefix length

The parity-vector recursion makes `Φ(v) mod 2^m` depend only on `v₀…v_{m−1}`, and the induced map
`{0,1}^m → Z/2^m` is a bijection. So two words agree on their first `ℓ` letters and no more exactly
when their realisers agree modulo `2^ℓ` and not modulo `2^{ℓ+1}`.

### The two formulas that are easy to conflate

| | word | periodic approximant | indexing | depth |
|---|---|---|---|---|
| the pilot | `c_γ`, intercept 0 | `W_k^∞`, `W_k` = own length-`q_k` prefix | convergent denominators of `γ`, both parities alike | `q_k + q_{k+1} − 2` |
| Thm 5.3 | `1c_β` | `w_n^∞`, mechanical word of slope `p_n/q_n` | `p_0/q_0 = 0/1`; `p_n/q_n > β` iff `n` odd | `q_n − 1` / `q_n + q_{n+1} − 1` |

The combinatorial identity is Berthé–Holton–Zamboni's; carrying it to the 2-adic map is what the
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

## Relation to the rest of this directory

The pilot's static control reproduces the Werner boundary `w = 1/3` from an equal mixture of six
anti-aligned product preparations; that is `⟨n_i n_j⟩ = δ_ij/3` over three orthogonal axes and uses
**no part of the conjugacy**. It is exactly the thermal dimer of [DIMER.md](DIMER.md) at its
entanglement edge `T/J = 1/ln 3`, and `w = 1/2` is that dimer at `T/J = 1/ln 5`, inside its
corridor. The conjugacy and the six-direction construction are independent ingredients, used in
disjoint parts of the pilot.
