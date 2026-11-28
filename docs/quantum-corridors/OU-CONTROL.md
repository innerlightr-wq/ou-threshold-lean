# The OU control: two exact thresholds, and what a coordinate does to them

This is the repository's own model, restated as a two-response question so that the two quantum
studies can be calibrated against it. The algebra is the repository's; the only thing added here
is the coordinate discussion. Verified symbolically by
[`verification/quantum-corridors/ou_control.py`](../../verification/quantum-corridors/ou_control.py)
(40 checks), transcribed from `OUCorridor/Covariance.lean`, `Threshold.lean`,
`ResidualThreshold.lean` and `NormalizedLyapunov.lean` at commit `e5a8bbd0`.

## The model and the two responses

    drift   M(κ) = [[-(1+κ), κ], [κ, -(1+κ)]]        equal relaxation 1, coupling κ ≥ 0
    noise   Q(r) = diag(1, r²)                       amplitudes 1 and r, r ≥ 1
    Σ solves   M Σ + Σ Mᵀ = -Q

    response 1 (volume)    V(κ,r) = det Σ                        uncoupled  V(0,r) = r²/4
    response 2 (residual)  D(κ,r) = Σ_xx - Σ_xy²/Σ_yy
                                  = det Σ / Σ_yy = Var(X|Y)      uncoupled  D(0,r) = 1/2

## The quantifier matters

Both thresholds are statements of the form

> **there exists** a coupling `κ > 0` such that the response exceeds its uncoupled value,

not statements about a particular `κ`. Written out:

    (∃ κ > 0 :  det Σ(κ,r) > r²/4)      ⟺   r > 3 + 2√2 = 5.828427…
    (∃ κ > 0 :  Var(X|Y)(κ,r) > 1/2)    ⟺   r > 2 + √3  = 3.732051…

The first is the repository's `exists_volume_improvement_iff_threshold`. The normalized-Lyapunov
form makes the mechanism visible: `bracket = r²κ(anisotropy(r) − couplingCost(κ))` with
`anisotropy(r) = (r − 1/r)²` and `couplingCost(κ) = 8(1+κ)²/κ ≥ 32`, so the volume threshold is
exactly `(r − 1/r)² > 32`.

**The quantifier is not decoration.** For the volume the optimal coupling is `κ = 1` at every `r`,
so "some `κ` works" and "`κ = 1` works" happen to coincide. For the residual variance they do not:
the optimal coupling at, say, `r = 4.9404` is `κ* = 3.93`, and improvement *at the unit coupling*
requires `r⁴ − 14r² − 3 > 0`, i.e. `r > 3.769762` — a strictly smaller region than `r > 2 + √3`.
Any statement that drops the quantifier is about a different set.

## The two coordinates, and the same physics in both

Writing the noise as two normalised shares `a + b = 1` and taking the Thales coordinate
`x = 4ab`:

| normalisation | shares | coordinate | `r = 3+2√2` maps to | `r = 2+√3` maps to |
|---|---|---|---|---|
| **amplitudes** | `a = 1/(1+r)`, `b = r/(1+r)` | `x = 4r/(1+r)²` | **`1/2`** | **`2/3`** |
| **powers** | `a = 1/(1+r²)`, `b = r²/(1+r²)` | `x = 4r²/(1+r²)²` | **`1/9`** | **`1/4`** |

Both maps are strictly decreasing in `r` for `r > 1`, so in either coordinate the volume
improvement is available to the *left* of its edge and the residual improvement to the left of
its (larger) edge. The corridor — residual improvable, volume not — is

    amplitude coordinate:   1/2  <  x  <  2/3
    power coordinate:       1/9  <  x  <  1/4

## Why `0.56` is an interior point, not a boundary

`x = 0.56` in the amplitude coordinate corresponds to `r = 4.940446`. That value satisfies
`r > 2+√3` and `r < 3+2√2`, so at `x = 0.56` *some* coupling raises the residual variance and *no*
coupling raises the volume. That is a true statement — and it is true of **every** `x` strictly
between `1/2` and `2/3`. The edges are `1/2` and `2/3`; `0.56` is simply one of the continuum of
interior points, distinguished by nothing in the model.

The coordinate dependence makes the point sharper. The *same physical system*, `r = 4.940446`,
sits at

    x = 0.56     in the amplitude coordinate,
    x = 0.15125  in the power coordinate,

and the corridor it lies in is `(1/2, 2/3)` in the first and `(1/9, 1/4)` in the second. The
numeral attached to a state is a property of the chosen normalisation; the physics is the interval
in `r`. A numeral that is interior to a band in one coordinate is interior to a different band in
another, and neither fact makes it special.

This is the control both quantum studies were measured against: it shows what a real boundary
looks like (an exact threshold, located by the model and not by the analyst), and it shows the
trap (membership of a band is not a distinguished point).
