# Sources for `docs/spectral-corridor/`

Every entry below was read at the stated location. Where only part of a document was read,
that is said. **"No match found" is not evidence of novelty**: the searches recorded at the
end were a handful of English-language web queries, not a systematic survey.

## Primary sources, verified

**[T]** OpenAI, *Euclidean geometry in the asymptotic spectrum of tensors*, 24 November 2026.
Supplied as a PDF; 86 pages. **No arXiv identifier or DOI was located, and none is invented
here.** Cited as a supplied manuscript with its date and checksum:

```
sha256  7800f8d812fefb03a080baf10662fa905cb932aaa3da94c8897eb8477fc385e5   (of the PDF as supplied, 861799 bytes, 86 pages)
```

Used: §2.1 (spectral point axioms: preserves `0,1`, monotone under restriction,
multiplicative under `⊗`, **additive** under `⊕`); §2.2 (`δ(S)=H(Δ_S(2))`, `d(a,b)=H(E_ab(2))`,
"For every spectral point, `d` is a pseudometric", eq. (2.1), and the normalization-on-subsets
argument); p. 8 ("Multiplying all nonzero tensor prices and all distances by the same positive
constant gives another spectral space"; "Sites at distance zero may therefore be identified");
§1.1 (the crossing-cut counterexample); **Theorem 1.1** (Euclidean prices; "Let `k` be any
field"; `H(Δ_S(q)) = W(S) log₂ q`; for a triangle `W` is half the perimeter);
**Theorem 1.2** (existence of spectral flats — **cited, not audited**); **Corollary 3.4**
("Every spectral space embeds with prices unchanged into a complete uniquely geodesic
spectral space"); **Theorem 4.3** ("Every complete geodesic spectral space `X` is CAT(0)");
eq. (4.4) (the CAT(0) squared-distance inequality) and eq. (4.5) (the four-point inequality);
§5 (mean width; Theorem 5.3 — noted as requiring a Hilbert embedding, and **not** used for the
interpolated point).

**[VZ]** P. Vrana and J. Zuiddam, *The asymptotic spectrum of tensors is connected*,
arXiv:2611.34664**v1** [cs.CC], 25 November 2026 (internal dateline 2 November 2026).
Used: §2.6 Proposition 2.15 (extension of spectral points, = Strassen [Str88, Prop. 3.3]);
§4 (standing convention that `Δ_F` is the **full** asymptotic spectrum and
`Δ_F(b_1,…,b_r) = {(g(b_1),…,g(b_r)) : g ∈ Δ_F}`); Theorem 2.10(iv) in §2.4, applied in
§4.5 with the family from §4.2 (the interpolant agrees with the weighted geometric mean
on `A = {⟨m⟩ ⊗ b^u}`; no such formula on all tensors is asserted); Definition 4.11
(graph tensors; `b_e` is the binary wire on edge `e`; `χ_w` the indicator of edges containing
`w`; `log R_w(b_e) = χ_w(e)`); **Theorem 4.12**, verbatim: *"Let `F` be a field, let `k ≥ 2`,
and let `H` be a graph with vertex set `[k]` and edge set `E`. Then `log Δ_F((b_e)_{e∈E})` is
star-convex with respect to every point of `conv{χ_w : w ∈ [k]}`."* — **arbitrary field, with
a complete proof**; §6.2 ("Bipartition flattening ranks; geometric averages need not be
B-good") and Proposition 6.1, which locate exactly why [T] §1.1's crossing-cut example is not
in the licensed cone.

**[WZ]** A. Wigderson and J. Zuiddam, *Asymptotic spectra: theory, applications and
extensions*, Bulletin of the AMS **63** (2026), 199–331, DOI `10.1090/bull/1880`.
Used: Definition 8.7 and **Lemma 8.8** (the set of centres of a star-convex set is convex —
left as an exercise there; true and standard); **Theorem 12.23** (log-star-convexity for
tensor networks). **Field caveat recorded:** §12.7 assumes the base field is infinite, lifted
only in a footnote via [Str88, Thm. 3.10]. For an arbitrary field the correct citation is
[VZ] Theorem 4.12, which is what `NOTE.md` cites.

**[CVZ]** M. Christandl, P. Vrana, J. Zuiddam, *Universal points in the asymptotic spectrum
of tensors*, STOC 2018, 289–296; full version arXiv:1709.07851v3. Used for context only:
the quantum functionals `F_θ` are spectral points **over ℂ** for `θ` in the **closed**
simplex, and their wire values are the star pseudometric `θ_i + θ_j`. Not load-bearing in
`NOTE.md`, because [VZ] Thm. 4.12 supplies `conv{χ_w}` over **any** field.

**Prior art for the wire value.** M. Christandl, V. Lysikov, V. Steffan, A. H. Werner,
F. Witteveen, *The resource theory of tensor networks*, **Quantum 8, 1560 (2024)**, §5.4:
*"for an arbitrary distribution `θ` we find `F_θ(|ϕ⟩_G) = Π_{e=(vw)∈E} D_e^{θ_v+θ_w}`"*.
At one edge of dimension 2 this is `2^{θ_i+θ_j}`. Recorded so that the star-metric
computation is not presented as new.

## Classical results used (do not re-claim)

| result | source | where used |
|---|---|---|
| Solution of `HΣ+ΣH=Q` as a Schur multiplier by the Löwner/Cauchy kernel `1/(α_i+α_j)` | Bhatia, *Matrix Analysis* (GTM 169) Ch. VII | §5, Theorem 5.1 |
| `det(A∘B) ≥ det B ∏A_ii` (**Oppenheim 1930**) | already recorded in `docs/normalized-lyapunov/SOURCES.md` | §6, as the classical fact behind `det Φ_H(Q) ≥ det Q` |
| Hilbert inner-product identity for a point on a segment | direct expansion of the squared norm | §4, analytic classification; no numerical Gram test is needed |
| The four-point condition for tree metrics | P. Buneman, *A note on the metric properties of trees*, Journal of Combinatorial Theory, Series B **17**(1) (1974), 48–50, DOI [10.1016/0095-8956(74)90047-1](https://doi.org/10.1016/0095-8956(74)90047-1); [author-hosted paper](https://homepages.inf.ed.ac.uk/opb/homepagefiles/phylogeny-scans/metricproperties.pdf) | §4, classification |
| Stewart's theorem (cevian length) | classical | Lemma 3.1 |
| Flat triangle lemma / CAT(0) comparison | M. R. Bridson and A. Haefliger, *Metric Spaces of Non-Positive Curvature*, Grundlehren **319**, Springer (1999), II.1 and II.2.9, DOI [10.1007/978-3-662-12494-9](https://doi.org/10.1007/978-3-662-12494-9) | §2 |

## Already in this repository (reused, not re-derived)

`volume`, `volume0`, `anisotropy`, `couplingCost`, `threshold = 3+2√2`,
`exists_improvement_iff_gt_threshold`, `unit_coupling_suffices`, `thresholdFn`,
`centre_thresholdFn_eq`, the certified three-node brackets `[8.278000767, 8.278100768]`
(centre) and `[10.720241993, 10.720242994]` (end), the onset cost
`F(κ) = 8/κ+30+36κ+27κ²/2` itself (`DERIVATION.md` §5, `REPORT.md`, `README.md`,
`review8.py`), and the recorded refutation that `κ_* = 1` does not extend past two modes.

## Inspiration vs. logical dependence

The earlier fitted corridor and the Reverse-Thales manuscript are **motivation only**. No
statement in `NOTE.md` depends on them, no constant is taken from them, and the intrinsic
cubic appears nowhere in the mathematics.

## Novelty searches performed

Web searches: `realizable wire values spectral point asymptotic spectrum tensors
pseudometric four parties`; `"spectral point" tensors "pseudometric" characterization
realizable distances Strassen spectrum graph tensors star-convex`; `"asymptotic spectrum"
tensors exact set of realizable values four parties "wire" binary distance classification`;
`Christandl Vrana Zuiddam quantum functionals wire metric star metric spectral point
distances parties`; `Ornstein-Uhlenbeck covariance determinant noise orientation alignment
threshold Lyapunov Schur multiplier`. Full-text greps of [T] for
`open problem|open question|remains open|characteriz|which pseudometric`.

**Found:** necessary conditions scattered in [T] (pseudometric; CAT(0); the four-point
inequality; rectangle rigidity) and sufficient constructions scattered across [T] (Euclidean
placements; Theorem 3.1 wire splitting), [CVZ]/[VZ] (star metrics) and [VZ] Thm. 4.12 (their
star-convex hull). **Not found:** any statement of the exact set of realizable simultaneous
binary-wire values on a fixed finite party set, or a characterization of spectral
pseudometrics on four points; and no prior formulation of the alignment criterion of §6.
Adjacent recent work located but not doing this: Alman–Li–Pratt arXiv:2604.01386;
Botero et al. arXiv:2604.18283; arXiv:2601.21553; arXiv:2404.16763.

Per the standing instruction, **no novelty is claimed from these absences.**
