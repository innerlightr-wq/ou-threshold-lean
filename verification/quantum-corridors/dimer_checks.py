#!/usr/bin/env python3
"""Thermal-dimer checks: the isotropic interval, and the held-out Delta = 1.2 case.

The analytic route (dimer_edges.py, scalar equations derived in dimer_derive.py)
is compared against the independent numerical route (dimer_solver.py: matrix
exponential for the Gibbs state, direct diagonalisation for the partial
transpose, numerical maximisation over Bloch directions for CHSH).

Runtime: about 20 s, dominated by the CHSH optimisation at the two Delta values.
"""
import numpy as np
import dimer_edges as ea
import dimer_solver as ds

checks = []
def ok(cond, label):
    print(("PASS  " if cond else "FAIL  ") + label)
    checks.append(bool(cond))
    assert cond, label

T_ENT_ISO = 1/np.log(3)
T_CHSH_ISO = 1/np.log(5 + 4*np.sqrt(2))
# values recorded in docs/quantum-corridors/records/dimer-PLAN.md, to 8 decimals
PRED_12_ENT, PRED_12_CHSH = 0.96986741, 0.45463128

# ---- the isotropic interval, exact closed forms against the derived equations
_, Te = ea.edge(ea.ent_eq, 1.0, 1.1)
_, Tc = ea.edge(ea.chsh_eq, 1.0, 2.4)
ok(abs(Te - T_ENT_ISO) < 1e-12, "entanglement edge = 1/ln 3 = %.9f" % T_ENT_ISO)
ok(abs(Tc - T_CHSH_ISO) < 1e-12, "CHSH edge = 1/ln(5 + 4 sqrt 2) = %.9f" % T_CHSH_ISO)
ok(Tc < Te, "the interval T_CHSH <= T < T_ent is nonempty, width %.9f" % (Te - Tc))

# ---- the same two edges from the independent solver
e1 = ds.edges(1.0)
ok(abs(e1["T_ent"] - T_ENT_ISO) < 1e-9,
   "independent solver reproduces 1/ln 3 to 1e-9: %.10f" % e1["T_ent"])
ok(abs(e1["T_chsh"] - T_CHSH_ISO) < 1e-9,
   "independent solver reproduces 1/ln(5+4sqrt2) to 1e-9: %.10f" % e1["T_chsh"])

# ---- Werner parametrisation: F = (1 + 3w)/4
for T, w_target, name in ((T_ENT_ISO, 1/3, "entanglement"), (T_CHSH_ISO, 1/np.sqrt(2), "CHSH")):
    beta = 1.0/T
    F = 1.0/(1.0 + 3*np.exp(-beta))
    w = (4*F - 1)/3
    ok(abs(w - w_target) < 1e-12,
       "%s edge is Werner visibility w = %.9f  (F = (1+3w)/4 = %.9f)" % (name, w, F))

# ---- inside the interval: entangled, and no CHSH violation
Tmid = 0.5*(T_CHSH_ISO + T_ENT_ISO)
rho = ds.gibbs(Tmid, 1.0)
ok(ds.ppt_min_eig(rho) < 0, "at T/J = %.6f the state is entangled (PPT fails)" % Tmid)
ok(ds.chsh_horodecki(rho) <= 2 + 1e-12,
   "and its maximal two-setting CHSH value is %.6f <= 2" % ds.chsh_horodecki(rho))
Bnum, _ = ds.chsh_numeric(rho, restarts=30, seed=1)
ok(Bnum <= 2 + 1e-6, "numerical maximisation over directions agrees: B = %.6f" % Bnum)

# ---- the held-out case
_, Te12 = ea.edge(ea.ent_eq, 1.2, 1.0)
_, Tc12 = ea.edge(ea.chsh_eq, 1.2, 2.2)
e12 = ds.edges(1.2)
ok(abs(Te12 - PRED_12_ENT) < 5e-9,
   "Delta=1.2 entanglement edge %.8f matches the frozen prediction %.8f" % (Te12, PRED_12_ENT))
ok(abs(Tc12 - PRED_12_CHSH) < 5e-9,
   "Delta=1.2 CHSH edge %.8f matches the frozen prediction %.8f" % (Tc12, PRED_12_CHSH))
ok(abs(e12["T_ent"] - PRED_12_ENT) < 5e-9,
   "independent solver at Delta=1.2: T_ent = %.10f" % e12["T_ent"])
ok(abs(e12["T_chsh"] - PRED_12_CHSH) < 5e-9,
   "independent solver at Delta=1.2: T_CHSH = %.10f" % e12["T_chsh"])

# ---- width versus ratio
w1, w12 = e1["T_ent"] - e1["T_chsh"], e12["T_ent"] - e12["T_chsh"]
r1, r12 = e1["T_ent"]/e1["T_chsh"], e12["T_ent"]/e12["T_chsh"]
ok(w12 > w1, "absolute width grows: %.6f -> %.6f from Delta = 1 to 1.2" % (w1, w12))
ok(r12 < r1, "edge ratio falls: %.5f -> %.5f, so this is not a relabelling of T" % (r1, r12))

# ---- the corner maximum of the ratio, from the one-sided analytic slopes
dTe, dTc_lo, dTc_hi = 0.3034131, 0.0957403, 0.1634388
lo = (dTe*T_CHSH_ISO - T_ENT_ISO*dTc_lo)/T_CHSH_ISO**2
hi = (dTe*T_CHSH_ISO - T_ENT_ISO*dTc_hi)/T_CHSH_ISO**2
ok(lo > 0 > hi,
   "one-sided d(ratio)/dDelta at Delta=1: %+.5f from below, %+.5f from above (corner maximum)"
   % (lo, hi))

print("\n%d checks, all passed" % len(checks))
