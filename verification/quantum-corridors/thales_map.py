"""Section 4: does a Thales coordinate add predictive content here?

The only two-component split available in this system is the singlet weight
p = 1/(1+3 e^{-beta}) against the triplet weight 1-p.  Map x = 4 p (1-p) and see
whether it is even well defined on the physical range.
"""
import json
import numpy as np

beta_ent = np.log(3)
beta_ch = np.log(5 + 4*np.sqrt(2))
p = lambda b: 1.0/(1.0 + 3*np.exp(-b))
x = lambda b: 4*p(b)*(1 - p(b))

betas = np.linspace(1e-6, 12, 20001)
ps, xs = p(betas), x(betas)
out = {
    "p_range_over_the_whole_sweep": [float(ps.min()), float(ps.max())],
    "p_at_T_infinity": 0.25,
    "p_at_entanglement_edge": float(p(beta_ent)),
    "p_at_CHSH_edge": float(p(beta_ch)),
    "x_at_entanglement_edge": float(x(beta_ent)),
    "x_at_CHSH_edge": float(x(beta_ch)),
    "x_at_T_infinity": float(4*0.25*0.75),
    "x_is_monotone_in_T": bool(np.all(np.diff(xs) > 0) or np.all(np.diff(xs) < 0)),
    "x_turning_point_at_p": 0.5,
    "note": ("x = 4p(1-p) is stationary at p = 1/2, which is exactly the entanglement edge, "
             "so the map folds the temperature axis at one of the two physical boundaries and "
             "is 2-to-1 on the physical range p in [1/4, 1]"),
}
print(json.dumps(out, indent=1))

checks = []
def ok(cond, label):
    print(("PASS  " if cond else "FAIL  ") + label)
    checks.append(bool(cond)); assert cond, label

ok(abs(out["p_at_entanglement_edge"] - 0.5) < 1e-12,
   "the singlet population at the entanglement edge is F = 1/2")
ok(abs(out["x_at_entanglement_edge"] - 1.0) < 1e-12,
   "x = 4F(1-F) is stationary there, taking its maximum value 1")
ok(not out["x_is_monotone_in_T"],
   "so the map is not monotone in T and folds the axis at one of the two physical edges")
ok(abs(out["x_at_CHSH_edge"] - 0.75*(2**0.5 - 0.5)) < 1e-12,
   "the CHSH edge maps to x = (3/8)(2 sqrt2 - 1) = %.6f" % out["x_at_CHSH_edge"])
print("\n%d checks, all passed" % len(checks))
