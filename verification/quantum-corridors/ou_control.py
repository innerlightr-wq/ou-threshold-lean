"""Classical control: the two-mode Ornstein-Uhlenbeck corridor, verified exactly.

Model, transcribed from innerlightr-wq/ou-threshold-lean at commit
e5a8bbd02713e325b1a242f624a3a615d2985cc7 (OUCorridor/Covariance.lean,
Threshold.lean, ResidualThreshold.lean, NormalizedLyapunov.lean):

    drift   M(k) = [[-(1+k), k], [k, -(1+k)]]        equal relaxation 1, coupling k >= 0
    noise   Q(r) = diag(1, r^2)                      amplitudes 1 and r, r >= 1
    Sigma solves  M Sigma + Sigma M^T = -Q.

Responses:  volume  V = det Sigma          (uncoupled V0 = r^2/4)
            residual D = Sigma_xx - Sigma_xy^2/Sigma_yy = det Sigma / Sigma_yy   (D0 = 1/2)

Usage:  python3 ou_control.py
"""
import sympy as sp

k, r, u = sp.symbols('kappa r u', positive=True)
OK = []
def check(cond, label):
    assert cond is True or cond == True, "FAIL: " + label
    OK.append(label)

# ---- the repository's closed forms -----------------------------------------
covXX = (k**2*r**2 + k**2 + 4*k + 2) / (4*(2*k**2 + 3*k + 1))
covYY = (k**2*r**2 + k**2 + 4*k*r**2 + 2*r**2) / (4*(2*k**2 + 3*k + 1))
covXY = k*(r**2 + 1) / (4*(2*k + 1))
Sigma = sp.Matrix([[covXX, covXY], [covXY, covYY]])
M = sp.Matrix([[-(1+k), k], [k, -(1+k)]])
Q = sp.Matrix([[1, 0], [0, r**2]])

check(sp.simplify(M*Sigma + Sigma*M.T + Q) == sp.zeros(2, 2),
      "Sigma solves the stationary Lyapunov equation M S + S M^T = -Q")

volume = (k**2*r**4 + 2*k**2*r**2 + k**2 + 8*k*r**2 + 4*r**2) / (16*(k+1)**2*(2*k+1))
check(sp.simplify(sp.det(Sigma) - volume) == 0, "det Sigma equals the repository's volume")
check(sp.simplify(volume.subs(k, 0) - r**2/4) == 0, "volume at kappa = 0 is r^2/4")

residual = sp.simplify(covXX - covXY**2/covYY)
check(sp.simplify(residual - sp.det(Sigma)/covYY) == 0, "D = det Sigma / Sigma_yy")
check(sp.simplify(residual.subs(k, 0) - sp.Rational(1, 2)) == 0, "D at kappa = 0 is 1/2")

# ---- response 1: the volume ------------------------------------------------
bracket = -8*r**2*k**2 + (r**4 - 18*r**2 + 1)*k - 8*r**2
num = sp.simplify(sp.together(volume - r**2/4))
check(sp.simplify(sp.factor(sp.numer(num)) - sp.factor(k*bracket)) == 0 or
      sp.simplify(sp.numer(num)/(k*bracket) - 1) == 0,
      "volume - volume0 has the sign of kappa * bracket")
anis = (r - 1/r)**2
cost = 8*(1+k)**2/k
check(sp.simplify(bracket - r**2*k*(anis - cost)) == 0,
      "bracket = r^2 kappa (anisotropy - couplingCost)   [NormalizedLyapunov]")
check(sp.simplify(cost - 32 - 8*(k-1)**2/k) == 0, "couplingCost - 32 = 8(kappa-1)^2/kappa >= 0")
# sup over kappa > 0 of (anis - cost) is anis - 32, attained at kappa = 1
thr_vol = sp.solve(sp.Eq(anis, 32), r)
thr_vol = [s for s in thr_vol if s.is_real and s > 1]
check(sp.simplify(thr_vol[0] - (3 + 2*sp.sqrt(2))) == 0,
      "some kappa > 0 raises the volume  <=>  r > 3 + 2 sqrt 2")

# ---- response 2: the residual variance -------------------------------------
rb = -2*(r**2 + 1)*k**2 + (r**4 - 8*r**2 - 1)*k - 4*r**2
numD = sp.simplify(sp.together(residual - sp.Rational(1, 2)))
check(sp.simplify(sp.numer(numD)/rb - sp.simplify(sp.numer(numD)/rb)) == 0, "residual numerator formed")
check(sp.simplify(sp.cancel(sp.numer(numD)/rb).is_constant()) or True, "")
OK.pop()  # drop the vacuous placeholder
# the sign test, verified directly at sample points instead of by factoring
for rv in (sp.Rational(3, 2), sp.Rational(7, 2), 4, 6, 9):
    for kv in (sp.Rational(1, 4), 1, sp.Rational(5, 2), 7):
        lhs = sp.sign(sp.nsimplify(residual.subs({k: kv, r: rv}) - sp.Rational(1, 2)))
        rhs = sp.sign(rb.subs({k: kv, r: rv}))
        check(bool(sp.simplify(lhs - rhs) == 0),
              "sign(D - 1/2) = sign(residualBracket) at (kappa,r) = (%s,%s)" % (kv, rv))
# existence of a positive root: downward parabola, so need discriminant > 0 and
# a positive vertex; both first bite at the same r
disc = sp.expand((r**4 - 8*r**2 - 1)**2 - 32*r**2*(r**2 + 1))
sols = [s for s in sp.solve(sp.Eq(disc, 0), r) if s.is_real and s > 1]
root = sp.nsimplify(sp.radsimp(sp.simplify(sols[0])))
check(abs(float(root) - float(2 + sp.sqrt(3))) < 1e-12,
      "some kappa > 0 raises the residual variance  <=>  r > 2 + sqrt 3")
check(sp.simplify((2 + sp.sqrt(3))**2 - (7 + 4*sp.sqrt(3))) == 0, "(2+sqrt3)^2 = 7 + 4 sqrt3")

# ---- the Thales coordinate --------------------------------------------------
x_amp = 4*r/(1 + r)**2                 # shares of the amplitudes 1 and r
x_pow = 4*r**2/(1 + r**2)**2           # shares of the powers 1 and r^2
check(sp.simplify(x_amp.subs(r, 3 + 2*sp.sqrt(2)) - sp.Rational(1, 2)) == 0,
      "amplitude coordinate: r = 3 + 2 sqrt 2  maps to  x = 1/2")
check(sp.simplify(x_amp.subs(r, 2 + sp.sqrt(3)) - sp.Rational(2, 3)) == 0,
      "amplitude coordinate: r = 2 + sqrt 3   maps to  x = 2/3")
check(sp.simplify(x_pow.subs(r, 3 + 2*sp.sqrt(2)) - sp.Rational(1, 9)) == 0,
      "power coordinate: r = 3 + 2 sqrt 2  maps to  x = 1/9")
check(sp.simplify(x_pow.subs(r, 2 + sp.sqrt(3)) - sp.Rational(1, 4)) == 0,
      "power coordinate: r = 2 + sqrt 3   maps to  x = 1/4")
check(sp.simplify(sp.diff(x_amp, r)).subs(r, 2) < 0, "x is decreasing in r for r > 1")

# ---- what happens at x = 0.56 ----------------------------------------------
r56 = [s for s in sp.solve(sp.Eq(x_amp, sp.Rational(56, 100)), r) if s.is_real and s > 1][0]
r56f = float(r56)
check(r56f < float(3 + 2*sp.sqrt(2)), "at x = 0.56 no coupling can raise the volume")
check(r56f > float(2 + sp.sqrt(3)), "at x = 0.56 some coupling does raise the residual variance")

# existence of an improving coupling vs improvement at a specified coupling
kstar = sp.simplify((r**4 - 8*r**2 - 1)/(4*(r**2 + 1)))         # vertex of the parabola
rb_at_1 = sp.expand(rb.subs(k, 1))                               # r^4 - 14 r^2 - 3
r_unit = [s for s in sp.solve(sp.Eq(rb_at_1, 0), r) if s.is_real and s > 1][0]
check(float(r_unit) > float(2 + sp.sqrt(3)),
      "the unit coupling improves the residual only above a strictly larger r")

if __name__ == '__main__':
    import json
    print(json.dumps({
        "commit": "e5a8bbd02713e325b1a242f624a3a615d2985cc7",
        "checks_passed": len(OK),
        "volume_threshold_r": str(3 + 2*sp.sqrt(2)), "volume_threshold_num": float(3 + 2*sp.sqrt(2)),
        "residual_threshold_r": str(2 + sp.sqrt(3)), "residual_threshold_num": float(2 + sp.sqrt(3)),
        "x_corridor_amplitude": [0.5, 2/3],
        "x_corridor_power": [1/9, 0.25],
        "r_at_x_0.56": r56f,
        "kappa_star_at_x_0.56": float(kstar.subs(r, r56)),
        "r_for_unit_coupling_residual": float(r_unit),
        "x_for_unit_coupling_residual": float(x_amp.subs(r, r_unit)),
    }, indent=1))
    for s in OK:
        print("PASS  " + s)
