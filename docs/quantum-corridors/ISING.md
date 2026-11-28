# The Ising-chain test: a smooth hump, no edges, and a prediction that missed

**Outcome: negative.** The pre-registered window around `x = 0.56` contained neither of the two
landmarks the model does have. One landmark is a finite-size artefact; the other is the maximum of
a smooth curve, and a maximum is not an edge.

Checks: [`verification/quantum-corridors/ising_analyse.py`](../../verification/quantum-corridors/ising_analyse.py)
(19 checks, from the archived curves). Original record:
[records/ising-PREREGISTRATION.md](records/ising-PREREGISTRATION.md) and
[records/ising-PREDICTION-before-N12.md](records/ising-PREDICTION-before-N12.md), unedited.

## Setup

    H = -J Σ X_i X_{i+1} - h Σ Z_i,     open chain,   x = (J/h)² ∈ (0,1)

Two observables on the same exact ground state, each normalised by its own value at the critical
end so that both run from `0` to `1` between the same two points:

    Ŝ(x)  = S(x)/S(x_ref)      half-chain von Neumann entropy   (additive channel)
    M̂₂(x) = M₂(x)/M₂(x_ref)    stabilizer 2-Rényi entropy        (multiplicative channel)
    D(x)  = M̂₂(x) - Ŝ(x)

`M₂ = -ln[2^{-N} Σ_P ⟨P⟩⁴]` is computed exactly over all `4^N` Pauli strings, so it is not a
function of the entanglement spectrum and is a genuinely independent second response. Because both
curves are pinned at the same two endpoints, no rescaling of either can create or destroy an
interior zero or extremum of `D`.

**Benchmark.** The measured half-chain entanglement gap is checked against the infinite-chain
identity `ε = π K(√(1-x))/K(√x)` (Peschel and Eisler). The relative error at `x = 0.2` falls
`4.4·10⁻⁴ → 6.4·10⁻⁵ → 9.7·10⁻⁶ → 1.5·10⁻⁶` for `N = 6, 8, 10, 12`.

## What was found

| `N` | interior zero of `D` | maximum `x*` | `D(x*)` | top-10% span | degree-5 fit residual |
|---|---|---|---|---|---|
| 6 | 0.2770 | 0.6734 | 0.0229 | [0.57, 0.77] | 2.60% of the peak |
| 8 | 0.1863 | 0.6455 | 0.0403 | [0.53, 0.76] | 1.25% |
| 10 | 0.1466 | 0.6466 | 0.0551 | [0.52, 0.76] | 0.89% |
| **12** (held out) | 0.1233 | **0.6552** | 0.0676 | [0.53, 0.77] | 0.77% |

**The pre-registered window `[0.54, 0.58]` is empty**, and so are both equal-width flanking windows
`[0.50, 0.54]` and `[0.58, 0.62]`, at every size.

**Landmark 1, the crossing, is a finite-size artefact.** `D` is negative at weak coupling — the
additive channel leads — and the multiplicative channel overtakes it at the interior zero. That
zero marches towards `x = 0` roughly like `1/N` (successive log-slopes `−1.38, −1.07, −0.95`), so
on this evidence it does not survive the thermodynamic limit. It moves *away* from `0.56` as the
chain grows.

**Landmark 2, the maximum, is not an edge.** A single degree-5 polynomial reproduces the whole
curve to under 1% of its height at the larger sizes. There is no sign change anywhere, and no
witness: the "corridor" one could draw around the peak is a **level set of a smooth curve**, whose
endpoints are set by the height cutoff one chooses. Taking the cutoff from 95% down to 30% of the
peak moves the lower endpoint from `0.57` to `0.26` and the upper from `0.73` to `0.94`
(`edge_procedure.py`). The "top 10% span" quoted in the table above is itself such a choice and
carries no more authority than any other.

## The frozen prediction, and the miss

From `N = 6, 8, 10` the prediction recorded before `N = 12` was run was
`x*(12) ∈ [0.643, 0.651]`. **The measured value, `0.6552`, is outside it.** The sequence
`0.6734, 0.6455, 0.6466, 0.6552` is not monotone, so the close `N = 8`-to-`10` agreement of
`0.0011` had understated the drift. Five of the six frozen predictions were confirmed (the peak
height, the span, the fit residual, the benchmark, and the window exclusions); this one was not.
The miss is recorded here rather than absorbed, and it is the reason for the next paragraph.

**Four sizes do not establish a limiting peak or a limiting crossing.** `N = 6, 8, 10, 12` with a
non-monotone drift can bound neither limit. The honest reading of the maximum is `x* ≈ 0.65 ± 0.01`
and of the crossing is "consistent with `→ 0`, not established".

## The beat question, and its limits

The static identity above supplies no frequencies, so the two-frequency question was asked
separately: quench from the `x = 0` ground state, evolve, and watch `⟨Z⟩` on the middle site. For
this Hamiltonian the two **band-edge** pair frequencies are

    ω_min = 4|h - J|   (k = 0),      ω_max = 4(h + J)   (k = π),

so that, exactly, `modulation/carrier = (ω_max - ω_min)/(ω_max + ω_min) = J/h = √x`. A beat — a
slow modulation of a fast carrier — needs that ratio small, i.e. `x ≪ 1`; at `x = 0.56` it is
`0.748`, so the two band-edge frequencies are of the same order and there is no beat regime there.

**That conclusion is restricted to those two frequencies.** The numerical quench at `N = 10`
confirmed that the observable carries two well-separated frequencies lying inside
`[ω_min, ω_max]`, but at that size the spectral weight sits in the band interior rather than at the
edges, so the finite chain did not resolve the edges themselves. Nothing is claimed about any other
pair of frequencies, about larger chains, or about other observables.

## Figure

![Ising gap and benchmark](figures/ising-corridor.png)

Left: the two normalised responses at `N = 12`, with the pre-registered window (gold) and its
flanking windows (grey). Centre: the gap at all four sizes, with the peak marked, the OU corridor
edges `1/2` and `2/3`, and the fitted Thales-Beat band `[4/7, e^{-1/2}]` — note that `0.56` lies
*below* `4/7 = 0.5714`, so it is not inside that band either. Right: the Peschel–Eisler benchmark.
