#!/usr/bin/env python3
"""The edge-declaration procedure, and its two calibrations.

Procedure, fixed before use: an edge may be declared only where a witness with a
pre-justified zero changes sign.  It must be (1) a zero, not a level set;
(2) invariant under the arbitrary analysis parameter used to define it;
(3) invariant under any strictly monotone rescaling of the witness.

Calibration A (must REJECT): the smooth maximum of the Ising gap.  Defining
"edges" as the points where D(x) = alpha * D_max makes them move with alpha.

Calibration B (must ACCEPT): the thermal-dimer edges.  They are zeros of a
witness, there is no alpha to vary, and monotone rescalings leave them fixed.
"""
import csv, os
import numpy as np
import dimer_solver as ds

HERE = os.path.dirname(os.path.abspath(__file__))
checks = []
def ok(cond, label):
    print(("PASS  " if cond else "FAIL  ") + label)
    checks.append(bool(cond))
    assert cond, label

# ---------------- Calibration A: the Ising hump must be rejected
rows = list(csv.DictReader(open(os.path.join(HERE, "data", "ising_curves_N12.csv"))))
x = np.array([float(r["x"]) for r in rows])
D = (np.array([float(r["M2"]) for r in rows])/float(rows[-1]["M2"])
     - np.array([float(r["S"]) for r in rows])/float(rows[-1]["S"]))
i = int(np.argmax(D))
alphas = [0.95, 0.9, 0.8, 0.7, 0.5, 0.3]
los, his = [], []
print("alpha   lower 'edge'   upper 'edge'")
for a in alphas:
    thr = a*D[i]
    lo = float(x[:i+1][D[:i+1] >= thr].min())
    hi = float(x[i:][D[i:] >= thr].max())
    los.append(lo); his.append(hi)
    print("%5.2f %13.2f %14.2f" % (a, lo, hi))
spread_lo, spread_hi = max(los) - min(los), max(his) - min(his)
ok(spread_lo > 0.2 and spread_hi > 0.2,
   "REJECTED: the level-set 'edges' move by %.2f and %.2f as alpha varies" % (spread_lo, spread_hi))
W_DIMER = 0.487621267          # the isotropic dimer interval, for scale
ok(spread_lo + spread_hi > W_DIMER,
   "the two points together move by %.2f, more than the whole dimer interval %.6f"
   % (spread_lo + spread_hi, W_DIMER))
ok(spread_lo > 0.6*W_DIMER,
   "the lower point alone moves by %.2f, more than 60%% of that interval" % spread_lo)

# ---------------- Calibration B: the dimer edges must be accepted
maps = [(lambda w: w, "identity"),
        (lambda w: w**3, "w^3"),
        (lambda w: np.tanh(5*w), "tanh(5w)"),
        (lambda w: np.sign(w)*np.sqrt(abs(w)), "sign(w) sqrt|w|")]
ents, chshs = [], []
for f, name in maps:
    te, _ = ds.bisect(lambda T: f(ds.ppt_min_eig(ds.gibbs(T, 1.0))), 0.05, 5.0)
    tc, _ = ds.bisect(lambda T: f(ds.chsh_horodecki(ds.gibbs(T, 1.0)) - 2.0), 0.05, 5.0)
    ents.append(te); chshs.append(tc)
    print("%-18s T_ent = %.12f   T_CHSH = %.12f" % (name, te, tc))
ok(max(ents) - min(ents) == 0.0, "ACCEPTED: T_ent is identical under all four rescalings")
ok(max(chshs) - min(chshs) == 0.0, "ACCEPTED: T_CHSH is identical under all four rescalings")

print("\n%d checks, all passed" % len(checks))
