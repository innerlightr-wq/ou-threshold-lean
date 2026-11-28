#!/usr/bin/env python3
"""Ising-chain test: the normalised magic-minus-entanglement gap, from archived curves.

Reads data/ising_curves_N{6,8,10,12}.csv, which were produced by ising_generate.py
(exact ground states, exact 4^N Pauli spectrum).  Nothing expensive is recomputed
here: this script only analyses the archived tables.

Reports, for each N: the interior zero of D = Mhat - Shat (where the two channels
change order), the maximum of D, the span of the top 10%, the residual of a
degree-5 polynomial fit, and the benchmark of the entanglement gap against
pi K(sqrt(1-x))/K(sqrt(x)).  The pre-registered window around x = 0.56 and its two
flanking windows are applied as fixed in docs/quantum-corridors/records/.
"""
import csv, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
W0, WM, WP = (0.54, 0.58), (0.50, 0.54), (0.58, 0.62)
checks = []


def ok(cond, label):
    print(("PASS  " if cond else "FAIL  ") + label)
    checks.append(bool(cond))
    assert cond, label


def load(N):
    p = os.path.join(HERE, "data", "ising_curves_N%d.csv" % N)
    rows = list(csv.DictReader(open(p)))
    return {k: np.array([float(r[k]) for r in rows]) for k in rows[0]}


def peak_subgrid(x, y, i):
    if i in (0, len(x) - 1):
        return float(x[i])
    den = y[i-1] - 2*y[i] + y[i+1]
    return float(x[i] + 0.5*(y[i-1] - y[i+1])/den*(x[i+1] - x[i])) if den else float(x[i])


def main():
    Ns = [6, 8, 10, 12]
    print("%-4s %10s %10s %10s %12s %14s %12s" %
          ("N", "zero of D", "peak x*", "peak D*", "top-10% span", "deg-5 residual", "bench 0.2"))
    peaks, zeros = {}, {}
    for N in Ns:
        d = load(N)
        x, S, M2 = d["x"], d["S"], d["M2"]
        D = M2/M2[-1] - S/S[-1]
        i = int(np.argmax(D))
        xs = peak_subgrid(x, D, i)
        zc = [float(x[j] - D[j]*(x[j+1]-x[j])/(D[j+1]-D[j]))
              for j in range(len(x)-1) if D[j] < 0 <= D[j+1]]
        m = (x >= 0.05) & (x <= 0.95)
        res = float(np.max(np.abs(np.polyval(np.polyfit(x[m], D[m], 5), x[m]) - D[m])))
        span = x[D >= 0.9*D[i]]
        bench = float(abs(d["ent_gap"][19]/d["peschel_gap"][19] - 1))
        peaks[N], zeros[N] = xs, (zc[0] if zc else float('nan'))
        print("%-4d %10.4f %10.4f %10.4f %12s %14.2e %12.1e" %
              (N, zeros[N], xs, D[i], "[%.2f, %.2f]" % (span.min(), span.max()), res, bench))
        ok(D[i] > 0, "N=%d: the gap has a positive interior maximum" % N)
        ok(res < 0.03*D[i], "N=%d: a degree-5 polynomial fits D to %.2f%% of the peak" % (N, 100*res/D[i]))
        ok(not (W0[0] <= xs <= W0[1]), "N=%d: the peak is OUTSIDE the pre-registered [0.54,0.58]" % N)
        ok(not (WM[0] <= xs <= WM[1] or WP[0] <= xs <= WP[1]),
           "N=%d: the peak is outside both flanking windows" % N)
    ok(peaks[12] > 0.651 or peaks[12] < 0.643,
       "the held-out N=12 peak %.4f MISSED the frozen interval [0.643, 0.651]" % peaks[12])
    ok(abs(peaks[12] - 0.6552) < 5e-4, "the held-out N=12 peak reproduces 0.6552")
    zs = [zeros[N] for N in Ns]
    ok(all(zs[k] > zs[k+1] for k in range(len(zs)-1)),
       "the crossing moves monotonically towards x = 0 as N grows: " +
       ", ".join("%.4f" % z for z in zs))
    print("\n%d checks, all passed" % len(checks))


if __name__ == "__main__":
    main()
