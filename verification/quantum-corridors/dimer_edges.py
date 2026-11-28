"""Edges from the derived scalar equations (no density matrices involved).

Entanglement edge :  exp(Delta beta/2) sinh(beta/2) = 1
CHSH edge, Delta<1:  exp(Delta beta/2) (sqrt2 sinh(beta/2) - cosh(beta/2)) = 1
CHSH edge, Delta>1:  exp(Delta beta/2) sinh^2(beta/2) = 4 cosh(beta/2)

Usage: python3 edges_analytic.py [Delta ...]
"""
import sys
from mpmath import mp, mpf, sinh, cosh, exp, sqrt, findroot, log
mp.dps = 30


def ent_eq(b, D):
    return exp(D*b/2)*sinh(b/2) - 1


def chsh_eq(b, D):
    if D < 1:
        return exp(D*b/2)*(sqrt(2)*sinh(b/2) - cosh(b/2)) - 1
    return exp(D*b/2)*sinh(b/2)**2 - 4*cosh(b/2)


def edge(eq, D, guess=2.0):
    b = findroot(lambda t: eq(t, mpf(D)), mpf(guess))
    return float(b), float(1/b)


if __name__ == '__main__':
    Ds = [float(a) for a in sys.argv[1:]] or [0.8, 0.9, 1.0, 1.1, 1.2, 1.5]
    print("%-7s %12s %12s %12s %12s %10s" % ("Delta", "beta_ent", "T_ent/J", "beta_CHSH",
                                             "T_CHSH/J", "width"))
    for D in Ds:
        be, Te = edge(ent_eq, D, 1.1)
        bc, Tc = edge(chsh_eq, D, 2.4)
        print("%-7.3f %12.8f %12.8f %12.8f %12.8f %10.6f" % (D, be, Te, bc, Tc, Te - Tc))
    print()
    print("exact at Delta = 1:  T_ent/J = 1/ln3 = %.9f ,  T_CHSH/J = 1/ln(5+4sqrt2) = %.9f"
          % (float(1/log(3)), float(1/log(5 + 4*sqrt(2)))))
