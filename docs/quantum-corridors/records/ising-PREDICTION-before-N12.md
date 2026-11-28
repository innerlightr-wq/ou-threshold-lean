# Frozen prediction, written before N = 12 was run

Fitted on N = 6, 8, 10 only. Peak locations of D(x) = M̂(x) − Ŝ(x):

    N = 6  : x* = 0.6734
    N = 8  : x* = 0.6455
    N = 10 : x* = 0.6466        (drift from N = 8: 0.0011)

Predictions for the held-out size N = 12, fixed now:

1. x*(12) lies in [0.643, 0.651], i.e. 0.647 ± 0.004.
2. x*(12) does **not** lie in the pre-registered target window W₀ = [0.54, 0.58],
   nor in either flanking window.
3. The peak height D*(12) ≈ 0.068 ± 0.005 (increments 0.0174, 0.0148 → next ≈ 0.013).
4. The 90%-of-peak interval remains wider than 0.20 in x.
5. A degree-5 polynomial still fits D(x) over [0.05, 0.95] to better than 2% of the peak,
   i.e. no sharp feature appears.
6. The entanglement-gap benchmark continues to converge: relative error against
   π K(√(1−x))/K(√x) at x = 0.2 below 1e-5.
