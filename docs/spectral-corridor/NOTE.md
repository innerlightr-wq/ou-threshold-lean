# An exact corridor for Thales configurations in tensor spectral geometry, and what it does not say about Ornstein–Uhlenbeck response

Elias De Jesús — 1 December 2026

---

## 0. Summary

Two independent results, deliberately kept apart.

**Geometry (§2–§4).** For the five-distance Thales configuration, the set of heights
attainable by simultaneous binary-wire prices of a tensor spectral point is **exactly**

```
    L · max{√a − a, √b − b}  ≤  h  ≤  L √(ab),
```

over every field. In the normalized coordinates `B = 4ab` and `D̂ = 1 − h²/(L²ab)` the
admissible region is exactly `0 ≤ D̂ ≤ U(B)` with `U(B) = 2√m/(1+√m)`,
`m = min(a,b) = (1−√(1−B))/2`. Necessity is the reverse triangle inequality plus the CAT(0)
comparison; attainment is a one-parameter interpolation whose realizability is supplied by
log-star-convexity for graph tensors. **This is a corollary of existing machinery, assembled;
no priority is claimed.** It says spectral feasibility imposes no restriction beyond CAT(0)
on this family. It is not a physical law, and a larger feasible deficit near balance does not
mean coupling is stronger there.

**Ornstein–Uhlenbeck (§5–§7).** The geometric coordinates **cannot** predict the OU
covariance response, and the obstruction is exact: at `r = 9`, `κ = 1`, holding the damping
spectrum `{1,3}` and the noise spectrum `{1,81}` fixed and rotating only the noise
orientation, the determinant ratio moves from `1/3` to `481/243`. The normalized
rate-profile geometry is unchanged, and is in any case flat (`D̂ ≡ 0`). What *does* control
the response is the **alignment** `q = sin²(2θ)`, through

```
    B_κ (1 − B_n) q > 2 B_n²        (improvement at coupling κ)
    (1 − B_n) q > 2 B_n²            (improvement at some coupling)
```

with `B_n = 4r/(1+r)²`, `B_κ = 4κ/(1+κ)²`. The repository's existing threshold
`r > 3 + 2√2` is exactly the slice `q = 1`, so this is a strict generalization. Separately,
the three-node centre-noise onset acquires closed forms: the onset cubic factors, giving
`κ_* = (√5−1)/3`, `F_* = 33 + 15√5` and `r_* = (√(37+15√5) + √(33+15√5))/2`.

---

## 1. Definitions and conventions

Let `a, b > 0`, `a + b = 1`, `L > 0`. Prescribe four labelled points with

```
    d(A,B) = L,     d(A,M) = aL,     d(M,B) = bL,
    d(A,P) = L√a,   d(B,P) = L√b.
```

Because `d(A,M) + d(M,B) = d(A,B)`, the point `M` lies on a geodesic from `A` to `B`; in a
uniquely geodesic extension it is *the* point at fraction `a`. Set

```
    h = d(P,M),    B = 4ab,    D = L²ab − h²,    D̂ = D/(L²ab) = 1 − h²/(L²ab).
```

`(B, D̂)` are the primary coordinates, with `D/L² = (B/4) D̂`. If an additive coordinate is
wanted, `δ := 4D/L² = B D̂`, always labelled separately. `B` determines `{a,b}` only as an
unordered pair; where orientation matters the labelled parameter is retained. Note that
`h` is the distance to the **prescribed point `M`**, not in general the perpendicular
altitude to `AB`; the two agree in the Euclidean model precisely because
`d(A,P)² = L²a` and `d(B,P)² = L²b`.

Throughout, *spectral-price configuration* means: the six pairwise values are the
simultaneous binary-wire prices `d(x,y) = c · log₂ F(E_xy(2))` of a single spectral point `F`
on the four parties, for one common positive scale `c`. A spectral point assigns a
nonnegative number to every tensor, preserves `0` and `1`, is monotone under restriction,
and is multiplicative under `⊗` and **additive** under `⊕` [T, §2.1]. Scaling all prices
and distances by one positive constant again gives a spectral space [T, p. 8].

`a/b`, the OU noise ratio `r`, and any historical inverse-height response coordinate are
distinct parameters and are never identified.

---

## 2. Necessity

**Proposition 2.1 (lower bound).** In any spectral-price configuration with the prescribed
distances, `h ≥ L max{√a − a, √b − b}`.

*Proof.* `d` is a pseudometric on the parties [T, §2.2: "For every spectral point, `d` is a
pseudometric"], so the reverse triangle inequality gives
`h = d(P,M) ≥ |d(A,P) − d(A,M)| = |L√a − aL| = L(√a − a)`, using `√a > a` for `a ∈ (0,1)`,
and symmetrically `h ≥ L(√b − b)`. ∎

No spectral input beyond the pseudometric property is used.

**Lemma 2.2.** `max{√a − a, √b − b} = √m − m` where `m = min(a,b)`.

*Proof.* Put `s = √a`, `t = √b`, so `s² + t² = 1`. For `a ≤ b`, i.e. `s ≤ t`,
`(√a − a) − (√b − b) = (s − t) + (t² − s²) = (t − s)(t + s − 1) ≥ 0`, since `t ≥ s` and
`t + s ≥ 1` (because `(s+t)² = 1 + 2st > 1`). ∎

**Proposition 2.3 (upper bound).** `h ≤ L√(ab)`.

*Proof.* By [T, Cor. 3.4] every spectral space embeds with prices unchanged into a complete
**uniquely geodesic** spectral space `X`, and by [T, Thm. 4.3] every complete geodesic
spectral space is CAT(0). In `X`, `d(A,M) + d(M,B) = d(A,B)` and unique geodesics force
`M = [A,B]_a`. The CAT(0) inequality in squared form [T, eq. (4.4)] at `s = a` reads

```
    d(P, [A,B]_a)² ≤ (1−a) d(P,A)² + a d(P,B)² − a(1−a) d(A,B)²,
```

and substituting `d(A,P)² = L²a`, `d(B,P)² = L²b`, `d(A,B) = L` collapses the right-hand
side to `L²(ba + ab − ab) = L²ab`. ∎

The collapse is special to the Thales allocation: with `d(A,P)² = L²α`, `d(B,P)² = L²β` the
bound is `L²ab` iff `bα + aβ = 2ab`, and imposing `α + β = 1` forces `α = a`, `β = b`
uniquely, since `α(b−a) = 2ab − a = a(2b−1) = a(b−a)`.

**Corollary 2.4 (the region).** `0 ≤ D̂ ≤ U(B)` with
`U(B) = 2√m/(1+√m)`, `m = min(a,b) = (1−√(1−B))/2`.

*Proof.* `D̂ ≥ 0` is Prop. 2.3. For the upper end, by Prop. 2.1 and Lemma 2.2,
`D̂ ≤ 1 − (√m − m)²/(ab)`, and `ab = m(1−m)`, so

```
 1 − m(1−√m)²/(m(1−m)) = 1 − (1−√m)²/((1−√m)(1+√m)) = 1 − (1−√m)/(1+√m) = 2√m/(1+√m).
```

`m` solves `4m(1−m) = B` with `m ≤ 1/2`, i.e. `m = (1−√(1−B))/2`. At `B = 1`,
`U = 2√2 − 2 = 0.828427…`; as `B → 0`, `U → 0`. ∎

---

## 3. Attainment

Take `L = 1` and `a ≤ b` (relabel otherwise). Put `u = √a − a`, `v = √b − b`,
`s = √a + √b`, and

```
    λ₀ = (u − v)/(2b).
```

**Lemma 3.1 (the Euclidean family).** For `λ ∈ [λ₀, 1]` the numbers
`AB = λ`, `AP = λa + u`, `BP = λb + v` satisfy the triangle inequalities, and with `M` at
fraction `a` of `AB` the Euclidean cevian length is

```
    h_λ² = b(λa+u)² + a(λb+v)² − ab λ² = ab[3 − 2s + 2λ(s−1)],
```

which increases **linearly** in `λ` from `u²` at `λ = λ₀` to `ab` at `λ = 1`.

*Proof.* The displayed formula is Stewart's theorem at fraction `a`. Expanding, the `λ²`
terms cancel (`λ²ab(a+b) − abλ² = 0`), leaving `2λab(u+v) + bu² + av²`; then `u + v = s − 1`
because `a + b = 1`, and `bu² + av² = ab[(1−√a)² + (1−√b)²] = ab[3 − 2s]` because
`u² = a(1−√a)²`. At `λ = 1` this is `ab`. The three triangle inequalities are:
`AP + BP − AB = s − 1 > 0`; `AB + AP − BP = 2aλ + (u−v) ≥ 0`; and
`AB + BP − AP = 2bλ − (u−v) ≥ 0`, which is exactly `λ ≥ λ₀`. So `λ₀` is the degeneracy
threshold of the third inequality, and at `λ = λ₀` the triangle is degenerate with
`h_{λ₀} = u = √m − m`. Since `s > 1`, `h_λ²` is increasing. Finally `λ₀ ∈ [0, 1/4]`, because
`u − v ≤ u ≤ 1/4` and `2b ≥ 1`. ∎

**Lemma 3.2 (restoring the prescribed distances).** Let `q` be the star pseudometric with
singleton weights `(θ_A, θ_B, θ_M, θ_P) = (a, b, 0, 0)`, i.e. `q_ij = θ_i + θ_j` for `i ≠ j`,
so `q_AB = 1`, `q_AM = q_AP = a`, `q_BM = q_BP = b`, `q_MP = 0`. Then
`d^λ := d_E^λ + (1−λ) q` has exactly the five prescribed distances, and `d^λ_MP = h_λ`.

*Proof.* Direct: `λ + (1−λ) = 1`; `aλ + (1−λ)a = a`; `bλ + (1−λ)b = b`;
`(λa + u) + (1−λ)a = a + u = √a`; `(λb + v) + (1−λ)b = b + v = √b`; and `h_λ + 0 = h_λ`. ∎

**Lemma 3.3 (the normalization is convex).** With
`W_E := (AB + AP + BP)/2 = λ + (s−1)/2` and `W := W_E + (1−λ) = (1+s)/2`,

```
    d^λ/W = (W_E/W)(d_E^λ/W_E) + ((1−λ)/W) q,
```

a convex combination: the weights are nonnegative and sum to `1` by construction, and
`W` does not depend on `λ`.

**Theorem 3.4 (attainment).** For every `a ∈ (0,1)` and every `λ ∈ [λ₀, 1]`, the
configuration `d^λ` is realized by the simultaneous binary-wire prices of a genuine spectral
point, over **every** field. Consequently every point of the region of Cor. 2.4 is attained.

*Proof.* Work with `H = K₄` on the four parties and the six edge generators `b_e` of
[VZ, Def. 4.11], which for `e = {x,y}` is exactly the binary wire `E_xy(2)` of [T, §2.2].

*The Euclidean endpoint.* Place `A, B, M, P` in the plane as in Lemma 3.1. Since `M` lies on
the segment `AB`, `conv{A,B,M,P} = conv{A,B,P}`, and the mean width of a triangle is half its
perimeter [T, abstract and §5], so the price scale of [T, Thm. 1.1(2)] is `W(S) = W_E`. (In
the degenerate case `λ = λ₀` the hull is a segment, whose mean width is its length, and
collinearity makes the half-perimeter equal that length; when `a = 1/2`, `λ₀ = 0` and
`A, B, M` coincide, which [T, p. 8] permits — "sites at distance zero may therefore be
identified" — the diameter remaining positive.) By [T, Thm. 1.1(1)–(2)] there is a spectral
point `F_S` with `log₂ F_S(E_xy(2)) = ‖x − y‖ / W_E`, so `d_E^λ/W_E ∈ log Δ_F((b_e))`.

*The star centre.* By [VZ, Def. 4.11], `χ_w(e) = [w ∈ e]` and `log R_w(b_e) = χ_w(e)` for the
`w`-th singleton flattening rank `R_w`. Hence `Σ_w θ_w χ_w` has `e = {i,j}` coordinate
`θ_i + θ_j`: **the convex hull of the four singleton-flattening vectors on `K₄` is exactly
the set of star pseudometrics with `θ ≥ 0` and `Σ θ_w = 1`.** Our `θ = (a,b,0,0)` has
`Σ θ = a + b = 1` and `θ ≥ 0`, so `q ∈ conv{χ_w}`.

*Interpolation.* [VZ, Thm. 4.12] (= [WZ, Thm. 12.23 and Lem. 8.8]): *let `F` be a field, let
`k ≥ 2`, and let `H` be a graph with vertex set `[k]` and edge set `E`; then
`log Δ_F((b_e)_{e∈E})` is star-convex with respect to every point of `conv{χ_w : w ∈ [k]}`.*
Applying this with `p = d_E^λ/W_E ∈ log Δ_F((b_e))`, centre `q`, and parameter
`t = (1−λ)/W ∈ [0,1]` gives `(1−t)p + tq = d^λ/W ∈ log Δ_F((b_e))` by Lemma 3.3, i.e. there
is a spectral point whose six wire values are exactly `d^λ/W`. Multiplying all prices and
distances by `W > 0` [T, p. 8] gives `d^λ`.

*The height.* Embedding the result by [T, Cor. 3.4] into a complete uniquely geodesic
spectral space, `d(A,M) + d(M,B) = d(A,B)` forces `M = [A,B]_a`, so the realized height at the
prescribed point is `h_λ`.

By Lemma 3.1, `h_λ` sweeps `[√m − m, √(ab)]`, equivalently `D̂ = 2(s−1)(1−λ)` sweeps
`[0, U(B)]`. ∎

**Two consistency identities.** `D̂ = 2(s−1)(1−λ)` follows from
`D̂ = 1 − [3 − 2s + 2λ(s−1)]`, and the star weight satisfies `(1−λ)/W = D̂/√B`, which reduces
to the identity `s² − 1 = 2√(ab)`. These describe the realization; they are not a coupling
law.

**What Theorem 3.4 does not give.** [VZ, Thm. 4.12] controls the realizing point on the six
wire tensors and nothing else. It gives no three-party shared-label price, no mean width, no
perimeter and no Euclidean structure for the realized point, and it is purely existential —
no uniqueness, and no continuously selected family of spectral points is claimed from the
continuity of the wire data.

**Why the `§1.1` obstruction does not bite.** [T, §1.1] shows that averaging log-ranks over
the two midline cuts of a square is *not* a spectral point: the geometric mean of the ranks is
`√2` on each wire but `3` on their direct sum, where additivity demands `2√2`, and the
resulting metric violates the four-point inequality [T, eq. (4.5)]. That averaging uses two
**crossing** `2|2` bipartitions. Theorem 4.12's centres are only the **singleton** `1`-vs-`3`
flattenings; and the interpolant of [VZ, Thm. 2.10] agrees with a geometric mean only on
`A = {⟨m⟩ ⊗ b^u}`, so off `A` it is free to be additive. The two are disjoint. (My own first
reading of this construction rejected it on exactly the super-additivity ground just
described; that objection is wrong, for this reason.)

---

## 4. Endpoint and interior classification

| locus | `D̂` | the 4-point metric is |
|---|---|---|
| `λ = 1` | `0` | **Euclidean** (Hilbert-embeddable) |
| `λ = λ₀` | `U(B)` | a **tree** metric for every `a`; a **star** metric only at `a = 1/2` |
| `λ ∈ (λ₀, 1)` | interior | **neither** Euclidean nor a tree |

(Checked by Schoenberg's criterion and the four-point condition; the three pairing sums are
all equal for a star, the two largest equal for a tree.)

![The admissible region](figures/corridor.png)

*The admissible region `0 ≤ D̂ ≤ U(B)` of Corollary 2.4, every point of which is attained
(Theorem 3.4). Source: `figures/corridor.tex`, compiled with `pdflatex`.*

**Corollary 4.1.** There are spectral points on four parties whose wire pseudometric is
neither Hilbert-embeddable nor a tree metric.

That is worth isolating because the two previously known families of realizable wire metrics
— Euclidean placements [T, Thm. 1.1] and star metrics (the singleton quantum functionals of
[CVZ], over `ℂ`; over any field, `conv{χ_w}` by [VZ, Thm. 4.12]) — are respectively flat and
maximally tree-like, so all previously exhibited non-flatness was *branching*. The interior
of the corridor exhibits non-flatness that is neither.

---

## 5. The OU connection fails, and the obstruction is exact

Let `H Σ + Σ H = Q` with `H ≻ 0`, `Q ≻ 0`. In an eigenbasis of `H` with rates `α_i > 0` the
solution is entrywise, `Σ_ij = Q_ij/(α_i + α_j)`, i.e. `Φ_H(X)_ij = c_ij X_ij` with
`c_ij = 2√(α_iα_j)/(α_i+α_j) = √(B_ij)`, `B_ij = 4α_iα_j/(α_i+α_j)²` — the repository's
normalized Lyapunov map. The unit vectors `f_i(t) = √(2α_i) e^{−α_i t}` in `L²(0,∞)` have
Gram matrix `c_ij`, so `d_ij² = 2(1 − √(B_ij))`: **the rate profile lives in a Hilbert
space**, where the CAT(0) comparison of Prop. 2.3 is an equality, so any correctly
constructed Thales configuration there has `D̂ = 0`.

**Theorem 5.1 (identifiability).** For two modes with damping eigenvalues `1` and `1 + 2κ`,
noise eigenvalues `1` and `r²`, and noise angle `θ` to the damping eigenbasis, the covariance
determinant ratio against `H₀ = I` at fixed `Q` is

```
    R(κ, r, θ) = [1 + (r − 1/r)² sin²(2θ) κ²/(4(1+κ)²)] / (1 + 2κ).
```

*Proof.* `Σ_ij = Q_ij/(α_i+α_j)` gives
`det Σ = Q₁₁Q₂₂/(4α₁α₂) − Q₁₂²/(α₁+α₂)²` and `det Σ₀ = det Q/4`. With `α = (1, 1+2κ)`,
`α₁α₂ = 1+2κ` and `(α₁+α₂)² = 4(1+κ)²`. For `Q = R(θ) diag(1,r²) R(θ)ᵀ` one has
`Q₁₂ = (r²−1)sin(2θ)/2` and `Q₁₁Q₂₂ − Q₁₂² = r²`, hence `Q₁₁Q₂₂ = r² + Q₁₂²`. Then

```
R = [ (r²+Q₁₂²)/(1+2κ) − Q₁₂²/(1+κ)² ] / r²
  = 1/(1+2κ) + (Q₁₂²/r²)·κ²/[(1+2κ)(1+κ)²],
```

using `1/(1+2κ) − 1/(1+κ)² = κ²/[(1+2κ)(1+κ)²]`, and
`Q₁₂²/r² = (r − 1/r)² sin²(2θ)/4. ∎

**Corollary 5.2 (the refutation).** At `r = 9`, `κ = 1`: `R = 1/3` at `θ = 0` and
`R = 481/243 > 1` at `θ = π/4`. The damping spectrum `{1,3}`, the noise spectrum `{1,81}`
and the normalized rate-profile geometry are identical in the two cases.

**Precisely what this refutes.** Any claimed law of the form `R = f(spec H, spec Q)`, and a
fortiori any law `R = f(B, D̂)` or `R = f(B)`, since `(B, D̂)` is a function of the rate
profile alone and `D̂ ≡ 0` there. It does **not** refute a law that includes orientation.

**Model class.** The noise orientation is free in the general SPD-noise setting. In the
original graph-basis family `Q = diag(1, r²)` it is *fixed*: the two-node path Laplacian's
eigenbasis sits at `45°` to the node basis, so `θ = π/4` and `q = 1`. The restricted model
is not silently enlarged anywhere below.

---

## 6. The alignment criterion

Write `q = sin²(2θ)` (alignment), `B_n = 4r/(1+r)²` (balance of the noise amplitudes `1, r`)
and `B_κ = 4κ/(1+κ)²` (balance of the pair `1, κ`). `q` is named alignment throughout and is
never relabelled as a geometric deficit.

**Theorem 6.1.** For `κ > 0`, `r > 0`, `0 ≤ q ≤ 1`:

```
    R > 1   ⟺   8(1+κ)² < (r − 1/r)² q κ   ⟺   B_κ (1 − B_n) q > 2 B_n².
```

*Proof.* The first equivalence is Theorem 5.1 rearranged. For the second, `1 − B_n =
(r−1)²/(1+r)²` and `B_n² = 16r²/(1+r)⁴`, so the right-hand condition is
`4κ(r−1)²q/[(1+κ)²(1+r)²] > 32r²/(1+r)⁴`, i.e.
`κ q (r−1)²(1+r)² > 8r²(1+κ)²`, i.e. `κ q ((r²−1)/r)² > 8(1+κ)²`. ∎

**Theorem 6.2 (existence over the coupling).** `B_κ ≤ 1` with equality exactly at `κ = 1`.
Hence an improving coupling exists iff `(1 − B_n) q > 2 B_n²`.

*Proof.* `4κ/(1+κ)² ≤ 1` is `(κ−1)² ≥ 0`. For the criterion: if some `κ` improves then
`2B_n² < B_κ(1−B_n)q ≤ (1−B_n)q`, using `(1−B_n)q ≥ 0`; conversely `κ = 1` has `B_κ = 1`. ∎

**Boundary, equality, symmetry, scope.** The boundary is `(1−B_n)q = 2B_n²`, equivalently
`q (r − 1/r)² = 32`; at equality `κ = 1` pays the minimal cost exactly and improvement fails,
so the criterion is strict. Both `B_n` and `(r−1/r)²` are invariant under `r ↦ 1/r`, which is
the reciprocal coupling symmetry; `r ≥ 1` is a WLOG normalization. Anisotropy and alignment
enter only through the product `(r−1/r)² q`, so they trade off exactly.

**Relation to the existing development.** At `q = 1` Theorem 6.1 is
`couplingCost κ < anisotropy r` and Theorem 6.2 is `r > 3 + 2√2` — i.e. the repository's
`exists_improvement_iff_gt_threshold`. The generalization is strict: for `q < 32/(r−1/r)²`
no coupling improves, however large `r` is. Formalized in `OUCorridor/Alignment.lean`, with
`ratioAligned_one_eq : ratioAligned κ r 1 = volume κ r / volume0 r` tying the two together.

**An immediate operator corollary.** In dimension two, with
`G_H(X) = Φ_H(X*X) − Φ_H(X)*Φ_H(X)`, so that `tr G_H(X) = Σ_ij (1 − B_ij)|X_ij|²`:

```
    det Φ_H(Q) − det Q = ½ tr G_H(Q),      R = [1 + tr G_H(Q)/(2 det Q)] / det H.
```

Both are two-line specializations (`det Φ_H(Q) − det Q = (1 − B₁₂)|Q₁₂|²` and the diagonal
terms of `tr G_H` vanish), recorded for completeness. `det Φ_H(Q) ≥ det Q` itself is
**Oppenheim's inequality** (1930), as `SOURCES.md` of the normalized-Lyapunov work already
records. Note that `tr G_H(Q) > 0` while the rate-profile geometry is flat: `tr G_H` is an
operator defect and is **not** the geometric `D̂`.

**No bridge is claimed.** A map from admissible OU states to four-point spectral
configurations would have to retain the orientation, which `(B, D̂)` discards by
Corollary 5.2. No such map is given here, and none is asserted.

---

## 7. The three-node centre-noise onset, in closed form

For the three-node path with noise on the centre node, `DERIVATION.md` §5 derives
`(r − 1/r)² > F(κ)` with `F(κ) = 8/κ + 30 + 36κ + 27κ²/2`, and records its minimizer only
numerically as "the unique positive root of `27κ³ + 36κ² − 8 = 0`".

**Theorem 7.1.** `27κ³ + 36κ² − 8 = (3κ + 2)(9κ² + 6κ − 4)`. Since `3κ + 2` has only the
negative root `−2/3`, the minimizer is the positive root of the quadratic:

```
    κ_* = (√5 − 1)/3,    F_* = F(κ_*) = 45κ_* + 48 = 33 + 15√5 = 66.541019662…,
    r_* = (√(37 + 15√5) + √(33 + 15√5))/2 = 8.278069023…
```

and `F` satisfies the exact global certificate, for all `κ ≠ 0`,

```
    F(κ) − F_* = (κ − κ_*)² · (27/2 + 9(3 + √5)/κ),
```

whose bracket is strictly positive on `(0, ∞)`; hence `κ_*` is a strict **global** minimizer
there, not merely a critical point.

*Proof.* The factorization is a ring identity. From `9κ_*² + 6κ_* − 4 = 0` one gets
`κ_*² = (4 − 6κ_*)/9` and `1/κ_* = (9κ_* + 6)/4`, so `8/κ_* = 18κ_* + 12` and
`27κ_*²/2 = 6 − 9κ_*`, giving `F(κ_*) = 45κ_* + 48 = 33 + 15√5`. For the certificate, clear
`2κ`: the claim is `27κ³ + 72κ² − (6 + 30√5)κ + 16 = (κ − κ_*)²(27κ + 54 + 18√5)`, and
reducing the right side modulo `9κ_*² + 6κ_* − 4` matches both the `κ` coefficient
(`−81κ_*² − 144κ_* = −36 − 90κ_*`) and the constant (`54κ_*³ + 72κ_*² = 16`). Since
`√5 = 3κ_* + 1`, the bracket equals `27/2 + (27κ_* + 36)/κ`, which is surd-free and positive
for `κ > 0`. Finally `r − 1/r = √F_*` gives `r_* = (√(F_* + 4) + √F_*)/2`. ∎

`r_*` lies inside the repository's certified bracket `[8.278000767, 8.278100768]`, so this
replaces a numerical root by an exact value without disturbing the existing certificate.
Formalized in `OUCorridor/ThreeNodeCentre.lean`, including
`centreCost_eq_thresholdFn`, which ties it to the existing `centre_thresholdFn_eq`.

**Scope.** This sharpens one model-specific result. `κ_* ≠ 1`, so the two-mode optimum does
not carry over — already a recorded refutation in `SCOPE.md`. The `√5` is an artefact of this
one Laplacian; **no golden-ratio mechanism is claimed**. `F_* = 33 + 15√5` is the anisotropy
`(r − 1/r)²` at onset, and is a different quantity from `r_*² + 1/r_*² = 35 + 15√5`.
Minimizing onset cost is not the same as maximizing the determinant at fixed noise.

---

## 8. What is not established

* No physical coupling law, no Einstein-field-equation connection, no smooth curvature and
  no time asymmetry follows from any formula here. A larger feasible `D̂` near `B = 1` is a
  statement about which configurations are *admissible*, not about coupling strength, and
  not about what a system selects.
* The corridor is a geometry-only result. It is **not** a new OU law.
* The earlier fitted corridor is historical motivation only. No parameter here was chosen to
  recover it, any preferred constant, or the intrinsic cubic; the cubic plays no role.
* Theorem 3.4 rests on [T, Thm. 1.2] (existence of spectral flats, Parts II–III of that
  manuscript), which I have not audited.
* Lean formalizes the algebraic consequences only. The matrix-level derivation of
  Theorem 5.1 and the whole stochastic derivation are **not** formalized, matching the
  existing division of labour in `SinglePair.lean`.
