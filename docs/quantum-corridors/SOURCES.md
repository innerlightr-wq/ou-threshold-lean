# What the literature already establishes

Each entry was retrieved and read for this write-up; conventions are converted explicitly, because
the factor between `S·S` and `σ·σ` conventions is 4 and a ring of two sites double-counts the bond.

## The CHSH criterion

**R. Horodecki, P. Horodecki, M. Horodecki**, *Violating Bell inequality by mixed spin-½ states:
necessary and sufficient condition*, Phys. Lett. A **200**, 340 (1995).

The maximal CHSH value of a two-qubit state is `B_max = 2√M`, where `M` is the sum of the two
largest eigenvalues of `TᵀT` and `T_nm = tr(ρ σ_n ⊗ σ_m)`. This is the criterion used throughout
[DIMER.md](DIMER.md), and it is the criterion Wang and Zanardi cite (their reference [25]) and use
in the same form. The numerical solver in `dimer_solver.py` does **not** use it: it maximises over
Bloch directions directly, and agrees with the closed form to six decimals at every edge, which is
an independent check of the criterion itself on this family.

## Thermal entanglement of the two-qubit XXZ chain

**X. Wang**, *Effects of anisotropy on thermal entanglement*, Phys. Lett. A **281**, 101 (2001);
arXiv:quant-ph/0102072.

Gives the concurrence of the two-qubit anisotropic XXZ thermal state in closed form. For the
antiferromagnetic case with `Δ > −1`, his Eq. (7) is

    C_AFM(Δ) = max[ (sinh(J/T) − e^{−JΔ/T}) / (cosh(J/T) + e^{−JΔ/T}), 0 ],

so the entanglement edge is `sinh(J/T) = e^{−JΔ/T}`. Converting conventions — his `J` is half of
the `J` used here — this is exactly the condition `e^{Δβ/2} sinh(β/2) = 1` derived in
[DIMER.md](DIMER.md). **The anisotropic entanglement edge is therefore his, not new here.** His
isotropic case, Eq. (8), gives the threshold at `e^{2J/T} = 3`, i.e. `T_c = 2J/ln 3` in his units
and `J/ln 3` in ours.

## Thermal entanglement and Bell violation together

**X. Wang and P. Zanardi**, *Quantum entanglement and Bell inequalities in Heisenberg spin
chains*, Phys. Lett. A **301**, 1 (2002); arXiv:quant-ph/0202108.

Relates both the concurrence and the maximal Bell violation of the isotropic Heisenberg chain to
the internal energy. For the isotropic model they obtain `T_ρ = diag[G_xx, G_xx, G_xx]` and
`B = 2√2 |G_xx|` — the same structure as the Werner correlation matrix `T = −w I₃` and
`B_max = 2√2 w` used here. For two qubits their partition function is `Z = 3e^{−2βJ} + e^{6βJ}`
(a two-site ring, so the bond is counted twice), and they state the threshold temperature
explicitly:

> "The threshold temperature is then determined by `exp(8βJ) = 3` and it is given by
> `T_c = 8J/ln 3`."

Their gap is `8J_theirs`; ours is `J_ours`; so `J_ours = 8 J_theirs` and their `T_c` is exactly our
`T_ent/J = 1/ln 3`. **The isotropic entanglement edge reproduced in [DIMER.md](DIMER.md) is
theirs.** They give `B` in closed form, from which `B = 2` yields our `T_CHSH`, but I did not find
that temperature written out as such in their text.

## Werner states

**R. F. Werner**, *Quantum states with Einstein–Podolsky–Rosen correlations admitting a
hidden-variable model*, Phys. Rev. A **40**, 4277 (1989).

The family itself, and the original demonstration that entanglement and Bell violation are not the
same condition — which is why the interval in [DIMER.md](DIMER.md) exists at all.

## Positive partial transpose

**A. Peres**, Phys. Rev. Lett. **77**, 1413 (1996); **M., P. and R. Horodecki**, Phys. Lett. A
**223**, 1 (1996). Necessary and sufficient for separability in 2×2.

## The entanglement spectrum of the Ising chain

**I. Peschel and V. Eisler**, *Reduced density matrices and entanglement entropy in free lattice
models*, J. Phys. A **42**, 504003 (2009); arXiv:0906.1663. Used in [ISING.md](ISING.md) as the
benchmark `ε = π K(√(1−x))/K(√x)`.

## What is, and is not, claimed as new

* The **isotropic dimer interval** is a reproduction (Werner; Horodecki³; Wang; Wang–Zanardi).
* The **anisotropic entanglement edge** is a reproduction (Wang 2001).
* The **anisotropic CHSH edge** in closed form, the **switch of optimal measurement axes at
  `Δ = 1`**, and the resulting **corner maximum of the edge ratio** are observations derived from
  those known formulas. I did not find them in the sources above, and a short further search did
  not surface them, but **no systematic priority search was performed** — this territory (X-states,
  XXZ, Horodecki criterion) is well travelled and the result may well be known.
  **Priority remains open and should be checked before any claim is made.**
* The fitted Thales-Beat endpoint `x = e^{−1/2}` is **historical context**, not a result of any of
  these studies.
* None of this establishes a universal `56%` threshold, and none of it extends the repository's
  Lean-verified OU theorem to quantum systems.
