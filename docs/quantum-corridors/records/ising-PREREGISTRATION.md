# Pre-registration — written before any quantum response curve was computed

Timestamp: this file was created before `quantum_run.py` was executed for the first time.

## Primary question

In the field-dominated transverse-field Ising chain
`H = -J Σ X_i X_{i+1} - h Σ Z_i`, open boundaries, with `x = (J/h)² ∈ (0,1)` fixed by the
Hamiltonian: is there a value of `x` at which two operational responses of the ground state
separate, and if so does it lie within a pre-specified tolerance of `x = 0.56`?

`x = 0.56` here means `(J/h)² = 0.56`, i.e. `J/h = 0.748331…`. It is not a spin population and it
is not the circuit pilot's `4/7` (a mean of `Z₂` over Haar gates) and not the Schwarzschild
`56.54%` (a classical wave-energy share).

## Two operational observables

Both are measured on the *same* exact ground state `|ψ_N(x)⟩` of the *same* Hamiltonian.

* **R₁ = S(x)** — half-chain von Neumann entanglement entropy, `S = -Tr ρ_L ln ρ_L` with `ρ_L` the
  reduced state of the left `⌊N/2⌋` sites. The additive, light-cone-limited channel.
* **R₂ = M₂(x)** — stabilizer 2-Rényi entropy, `M₂ = -ln[2^{-N} Σ_P ⟨P⟩⁴]` over all `4^N` Pauli
  strings, computed exactly. The multiplicative, global channel. `M₂` is not a function of the
  entanglement spectrum, so this is a genuinely independent second response.

## Preparation, perturbation, baseline

The perturbation is the coupling itself. At `x = 0` the ground state is the product state
`|↑…↑⟩_z`, for which `S = 0` and `M₂ = 0` exactly: that is the baseline. The far reference is the
critical point `x = 1` (`J = h`).

## What "separate" means, so that units and vertical scaling cannot create it

Normalise each response by its own value at the far reference:

      Ŝ(x) = S(x)/S(1),        M̂(x) = M₂(x)/M₂(1),        D(x) = M̂(x) - Ŝ(x).

Both normalised curves run from `0` at `x = 0` to `1` at `x = 1` **by construction**, so they are
pinned at the same two endpoints. No change of units, and no multiplication of either response by
a positive constant, can create or remove an interior zero or an interior extremum of `D`.
"Separation" is a locatable interior extremum of `D(x)` — the point of maximal relative
disagreement between the two channels — together with, if present, an interior zero.

## The physical reason they might separate

`S` is controlled by the correlation length and by the light cone: it stays small while `ξ(x)` is
below the block size and rises only as `x → 1`. `M₂` is an algebraic property of the whole Pauli
spectrum with no light-cone bound; under the two-channel reading it is a multiplicative resource
that equilibrates globally. Different mechanisms, same knob, so the two normalised curves need not
coincide.

## The competing explanation, stated in advance

**Any** two distinct smooth increasing curves pinned at `0` and `1` have a gap with an interior
extremum. Finding an extremum of `D` is therefore *not* evidence of a threshold. The feature has to
be distinguished from this null by (i) its location being stable and reproducible, and (ii) its
sharpness: a genuine threshold is narrow, the pinning artifact is broad. The null is modelled here
by fitting `D` with a smooth two-parameter form and comparing residuals and curvature.

## Tolerance around 0.56, and flanking windows — fixed now

* Grid: `x ∈ {0.01, 0.02, …, 0.99}`, step `Δx = 0.01`.
* **Target window** `W₀ = [0.54, 0.58]`, half-width `0.02 = 2Δx`.
* **Flanking windows of equal width** `W₋ = [0.50, 0.54]` and `W₊ = [0.58, 0.62]`.
* A feature counts as landing on `0.56` only if (a) the located `x*` lies in `W₀`, (b) `x*` moves
  by less than `0.02` between the largest two system sizes, and (c) no equally good candidate lies
  in `W₋` or `W₊`.
* "Meaningful change": the extremum of `|D|` must exceed `5×` the size of the `N`-to-`N` change of
  `D` at that `x`. Anything smaller is finite-size noise, not a feature.

## Sizes, convergence, and the held-out check

Exact diagonalisation at `N = 6, 8, 10` is the fitting set. **`N = 12` is held out**: the location
predicted from `N = 6, 8, 10` is written down before `N = 12` is run. `M₂` is exact at every size
(full `4^N` Pauli spectrum), so there is no sampling uncertainty; the only uncertainty is
finite-size, and it is quantified by the `N`-to-`N` drift.

## Static benchmark

The half-chain entanglement gap `ε(x)` of the infinite chain satisfies
`ε = π K(√(1-x))/K(√x) = π exp(δ)` (Peschel and Eisler, arXiv:0906.1663), with `δ` the Thales-Beat
detuning. This identity predicts a **smooth** static curve. It is used as a correctness check on
the numerics and as the statement of what the static sector can and cannot show: it supplies no
real-time frequencies, so no beat can be read from it.

## What would count as each of the three verdicts

* **Independently located threshold** — a sharp feature whose location is found without reference
  to `0.56`, is stable in `N`, and falls in `W₀` while `W₋` and `W₊` are empty.
* **Broad interval containing 56%** — a feature with edges, locatable, but wide enough that `0.56`
  is one of many interior points; `0.56` then earns no predictive value.
* **Numerical resemblance** — a smooth curve with no distinguished point, where `0.56` is close to
  something only because it was looked for.
