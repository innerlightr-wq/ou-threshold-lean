"""Independent numerical solver for the XXZ spin-1/2 dimer in thermal equilibrium.

Nothing here uses the X-shape algebra or the closed-form edge equations of
`derive.py`.  The state is built by matrix exponential, the PPT eigenvalue by
direct diagonalisation, and the CHSH parameter by numerical maximisation over
measurement directions.  The Horodecki closed form is computed only as a
cross-check and is never used to locate an edge.

Usage:  python3 dimer.py            # table + edges at several Delta
        python3 dimer.py 1.2        # one Delta
"""
import sys
import numpy as np
from scipy.linalg import expm

I2 = np.eye(2, dtype=complex)
SX = np.array([[0, 1], [1, 0]], dtype=complex)
SY = np.array([[0, -1j], [1j, 0]], dtype=complex)
SZ = np.array([[1, 0], [0, -1]], dtype=complex)
PAULI = [SX, SY, SZ]


def hamiltonian(Delta=1.0, J=1.0):
    """H = J (Sx Sx + Sy Sy) + Delta J Sz Sz,  S = sigma/2"""
    return (J/4)*(np.kron(SX, SX) + np.kron(SY, SY)) + (Delta*J/4)*np.kron(SZ, SZ)


def gibbs(T, Delta=1.0, J=1.0):
    H = hamiltonian(Delta, J)
    R = expm(-H/T)
    return R/np.trace(R).real


def ppt_min_eig(rho):
    """smallest eigenvalue of the partial transpose on qubit B"""
    r = rho.reshape(2, 2, 2, 2).transpose(0, 3, 2, 1).reshape(4, 4)
    return float(np.min(np.linalg.eigvalsh(r)))


def correlation_matrix(rho):
    return np.array([[np.trace(rho @ np.kron(PAULI[i], PAULI[j])).real
                      for j in range(3)] for i in range(3)])


def chsh_numeric(rho, restarts=40, seed=0):
    """max CHSH over local directions, by numerical optimisation.

    For fixed b, b' the optimal a, a' are along T(b+b') and T(b-b'), so
    B = |T(b+b')| + |T(b-b')|; maximise that over the two Bloch angles of b, b'."""
    from scipy.optimize import minimize
    T = correlation_matrix(rho)

    def unit(th, ph):
        return np.array([np.sin(th)*np.cos(ph), np.sin(th)*np.sin(ph), np.cos(th)])

    def neg(p):
        b = unit(p[0], p[1]); bp = unit(p[2], p[3])
        return -(np.linalg.norm(T @ (b + bp)) + np.linalg.norm(T @ (b - bp)))

    rng = np.random.default_rng(seed)
    best, arg = 0.0, None
    for _ in range(restarts):
        p0 = rng.uniform(0, np.pi, 4)*np.array([1, 2, 1, 2])
        r = minimize(neg, p0, method='Nelder-Mead',
                     options={'xatol': 1e-12, 'fatol': 1e-14, 'maxiter': 20000})
        if -r.fun > best:
            best, arg = float(-r.fun), r.x
    b = unit(arg[0], arg[1]); bp = unit(arg[2], arg[3])
    a = T @ (b + bp); a /= np.linalg.norm(a)
    ap = T @ (b - bp); ap /= np.linalg.norm(ap)
    return best, {"a": a.tolist(), "ap": ap.tolist(), "b": b.tolist(), "bp": bp.tolist()}


def chsh_horodecki(rho):
    """cross-check only: B_max = 2 sqrt(M), M = two largest eigenvalues of T^T T"""
    T = correlation_matrix(rho)
    ev = np.sort(np.linalg.eigvalsh(T.T @ T))[::-1]
    return float(2*np.sqrt(ev[0] + ev[1]))


def bisect(f, lo, hi, tol=1e-12, itmax=200):
    flo, fhi = f(lo), f(hi)
    assert flo*fhi < 0, "no sign change in [%g, %g]: f = %g, %g" % (lo, hi, flo, fhi)
    for _ in range(itmax):
        mid = 0.5*(lo + hi)
        fm = f(mid)
        if flo*fm <= 0:
            hi, fhi = mid, fm
        else:
            lo, flo = mid, fm
        if hi - lo < tol:
            break
    return 0.5*(lo + hi), hi - lo


def edges(Delta, use_numeric_chsh=True, restarts=12):
    f_ent = lambda T: ppt_min_eig(gibbs(T, Delta))
    T_ent, err_ent = bisect(f_ent, 0.05, 5.0)
    if use_numeric_chsh:
        f_ch = lambda T: chsh_numeric(gibbs(T, Delta), restarts=restarts)[0] - 2.0
    else:
        f_ch = lambda T: chsh_horodecki(gibbs(T, Delta)) - 2.0
    T_ch, err_ch = bisect(f_ch, 0.05, 5.0)
    return {"Delta": Delta, "T_ent": T_ent, "T_ent_bracket": err_ent,
            "T_chsh": T_ch, "T_chsh_bracket": err_ch, "width": T_ent - T_ch}


if __name__ == '__main__':
    Ds = [float(a) for a in sys.argv[1:]] or [0.8, 0.9, 1.0, 1.1, 1.2, 1.5]
    print("%-7s %14s %14s %12s %12s" % ("Delta", "T_ent/J", "T_CHSH/J", "width", "ratio"))
    for D in Ds:
        e = edges(D)
        print("%-7.3f %14.10f %14.10f %12.8f %12.6f"
              % (D, e["T_ent"], e["T_chsh"], e["width"], e["T_ent"]/e["T_chsh"]))
