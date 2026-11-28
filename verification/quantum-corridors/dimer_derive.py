"""Analytic derivation of the two thermal boundaries for the XXZ spin-1/2 dimer.

H = J (Sx Sx + Sy Sy) + Delta J Sz Sz,  S = sigma/2,  J > 0,  k_B = 1, beta = J/T.

Basis {|00>,|11>, psi+ = (|01>+|10>)/sqrt2, psi- = (|01>-|10>)/sqrt2}:
    E(00) = E(11) = Delta J/4,   E(psi+) = J/2 - Delta J/4,   E(psi-) = -J/2 - Delta J/4.

Gibbs state is X-shaped with  a = rho_0000 = rho_1111,  b = rho_0101 = rho_1010,
c = rho_0110 = rho_1001;  2a + 2b = 1.

Run:  python3 derive.py
"""
import sympy as sp

beta, D = sp.symbols('beta Delta', positive=True)
s = sp.sinh(beta/2)
ch = sp.cosh(beta/2)
E = sp.exp(D*beta/4)
Em = 1/E
Z = 2*Em + 2*E*ch
a = Em/Z
b = E*ch/Z
c = -E*s/Z

OUT = {}
def show(k, v):
    OUT[k] = v
    print("%-34s %s" % (k, v))

check = sp.simplify(2*a + 2*b - 1)
assert check == 0, check
print("normalisation 2a+2b = 1 ok")

# ---- entanglement: smallest eigenvalue of the partial transpose -------------
# rho^{T_B} has eigenvalues  b, b, a+c, a-c ; the smallest is a+c (c<0)
ppt = sp.simplify((a + c)*Z)          # sign of a+c
show("sign(min eig of rho^TB) ~", sp.simplify(ppt))
ent_cond = sp.simplify(sp.expand(sp.simplify(E*s*Em**0) - Em))   # E s > Em
show("entangled  <=>  0 <", sp.simplify(E*s - Em))
# equivalently exp(Delta beta/2) sinh(beta/2) = 1 at the edge
ent_edge = sp.Eq(sp.exp(D*beta/2)*s, 1)
show("entanglement edge equation", ent_edge)

# ---- CHSH: Horodecki criterion M = sum of two largest eigenvalues of T^T T ---
# T = diag(2c, 2c, 2a-2b);  M = max(8c^2, 4c^2 + (2a-2b)^2);  violation iff M > 1
t_perp = sp.simplify(2*c)
t_z = sp.simplify(2*a - 2*b)
show("T_xx = T_yy", sp.simplify(t_perp))
show("T_zz", sp.simplify(t_z))
switch = sp.simplify(sp.expand(t_z**2 - t_perp**2))
show("T_zz^2 - T_xx^2 (sign fixes the optimum)", sp.simplify(switch))
# the two branch equations
brA = sp.simplify(sp.exp(D*beta/2)*(sp.sqrt(2)*s - ch) - 1)      # Delta < 1: M = 8c^2 = 1
brB = sp.simplify(sp.exp(D*beta/2)*s**2 - 4*ch)                  # Delta > 1: M = 4c^2+(2a-2b)^2 = 1
show("CHSH edge, Delta < 1", sp.Eq(sp.exp(D*beta/2)*(sp.sqrt(2)*s - ch), 1))
show("CHSH edge, Delta > 1", sp.Eq(sp.exp(D*beta/2)*s**2, 4*ch))

# ---- isotropic point --------------------------------------------------------
iso = {D: 1}
b_ent = sp.solve(sp.Eq(sp.exp(beta/2)*s, 1), beta)
show("beta at the entanglement edge (Delta=1)", [sp.simplify(x) for x in b_ent])
beta_ent = sp.log(3)
assert sp.simplify((sp.exp(beta_ent/2)*sp.sinh(beta_ent/2) - 1)) == 0
show("T_ent/J at Delta=1", sp.nsimplify(1/sp.log(3)))
beta_chsh = sp.log(5 + 4*sp.sqrt(2))
resid = sp.simplify(sp.exp(beta_chsh/2)*(sp.sqrt(2)*sp.sinh(beta_chsh/2) - sp.cosh(beta_chsh/2)) - 1)
show("CHSH edge residual at beta = ln(5+4 sqrt2)", sp.simplify(sp.radsimp(resid)))
show("T_chsh/J at Delta=1", 1/sp.log(5 + 4*sp.sqrt(2)))

# ---- slopes of the edges at Delta = 1 ---------------------------------------
def slope(expr, beta0):
    dbdD = -sp.diff(expr, D)/sp.diff(expr, beta)
    v = sp.simplify(dbdD.subs({D: 1, beta: beta0}))
    return sp.simplify(v), sp.simplify(-v/beta0**2)      # d beta/d Delta, d(T/J)/d Delta

ent_expr = sp.exp(D*beta/2)*s - 1
sb, sT = slope(ent_expr, sp.log(3))
show("d beta/d Delta (entanglement)", sp.simplify(sb))
show("d(T/J)/d Delta (entanglement)", sp.simplify(sT))

for name, expr in (("CHSH, Delta<1 branch", brA), ("CHSH, Delta>1 branch", brB)):
    sb, sT = slope(expr, beta_chsh)
    show("d(T/J)/d Delta  [%s]" % name, sp.nsimplify(sp.N(sT, 12)))

print()
print("numerical summary")
print("  T_ent/J   (Delta=1) = %.9f" % float(1/sp.log(3)))
print("  T_CHSH/J  (Delta=1) = %.9f" % float(1/sp.log(5 + 4*sp.sqrt(2))))
print("  corridor width      = %.9f" % float(1/sp.log(3) - 1/sp.log(5 + 4*sp.sqrt(2))))
print("  d(T_ent/J)/dDelta   = %.9f" % float(1/(3*sp.log(3))))
sbA, sTA = slope(brA, beta_chsh); sbB, sTB = slope(brB, beta_chsh)
print("  d(T_CHSH/J)/dDelta  = %.9f   (Delta -> 1 from below)" % float(sTA))
print("  d(T_CHSH/J)/dDelta  = %.9f   (Delta -> 1 from above)" % float(sTB))
