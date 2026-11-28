"""Transverse-field Ising chain: two responses of the exact ground state.

H = -J sum X_i X_{i+1} - h Z_i, open chain, h = 1, x = (J/h)^2 in (0,1).

    S(x)   half-chain von Neumann entanglement entropy        (additive channel)
    M2(x)  stabilizer 2-Renyi entropy, exact over all 4^N P   (multiplicative channel)
    eps(x) half-chain entanglement gap, benchmarked against pi K(sqrt(1-x))/K(sqrt(x))

Usage:  python3 quantum_run.py 6 8 10        (writes curves_N<n>.csv)
        python3 quantum_run.py 12            (the held-out size)
"""
import csv, sys, time
import numpy as np
from scipy.sparse import kron, identity, csr_matrix
from scipy.sparse.linalg import eigsh

SX = csr_matrix(np.array([[0, 1], [1, 0]], dtype=float))
SZ = csr_matrix(np.array([[1, 0], [0, -1]], dtype=float))

PAULI = [np.array([[1, 0], [0, 1]], dtype=complex),
         np.array([[0, 1], [1, 0]], dtype=complex),
         np.array([[0, -1j], [1j, 0]], dtype=complex),
         np.array([[1, 0], [0, -1]], dtype=complex)]
_T = np.zeros((4, 4), dtype=complex)
for _p, _P in enumerate(PAULI):
    for _i in range(2):
        for _j in range(2):
            _T[_p, 2*_i + _j] = _P[_j, _i]


def op_at(op, i, N):
    out = identity(1, format='csr')
    for s in range(N):
        out = kron(out, op if s == i else identity(2, format='csr'), format='csr')
    return out


def hamiltonian(N, J, h=1.0):
    H = csr_matrix((2**N, 2**N))
    for i in range(N - 1):
        H = H - J*(op_at(SX, i, N) @ op_at(SX, i+1, N))
    for i in range(N):
        H = H - h*op_at(SZ, i, N)
    return H.tocsr()


def ground_state(N, J, h=1.0):
    H = hamiltonian(N, J, h)
    w, v = eigsh(H, k=2, which='SA', maxiter=100000, tol=0)
    order = np.argsort(w)
    psi = np.real(v[:, order[0]])
    return psi/np.linalg.norm(psi), float(w[order[0]]), float(w[order[1]] - w[order[0]])


def schmidt(psi, N):
    h = N//2
    s = np.linalg.svd(psi.reshape(2**h, 2**(N-h)), compute_uv=False)
    p = s**2
    return p[p > 1e-18]


def entropy_and_gap(psi, N):
    p = np.sort(schmidt(psi, N))[::-1]
    S = float(-np.sum(p*np.log(p)))
    gap = float(np.log(p[0]/p[1])) if len(p) > 1 else float('inf')
    return S, gap


def magic(psi, N):
    """exact M2 = -ln(2^-N sum_P <P>^4) by the 4^N Pauli transform"""
    v = psi.astype(complex).reshape(-1)
    rho = np.outer(v, v.conj()).reshape((2,)*N + (2,)*N)
    perm = []
    for k in range(N):
        perm += [k, N + k]
    a = np.ascontiguousarray(np.transpose(rho, perm)).reshape((4,)*N)
    del rho
    for ax in range(N):
        a = np.moveaxis(np.tensordot(_T, a, axes=([1], [ax])), 0, ax)
    s = a.real
    assert np.max(np.abs(a.imag)) < 1e-8
    return float(-np.log(np.sum(s**4)*2.0**(-N)))


def agm(a, b, it=60):
    for _ in range(it):
        a, b = 0.5*(a + b), np.sqrt(a*b)
    return a


def ellipK(k):
    """complete elliptic integral of the first kind, modulus k, by the AGM"""
    return np.pi/(2*agm(1.0, np.sqrt(max(0.0, 1.0 - k*k))))


def peschel_gap(x):
    """pi K(sqrt(1-x))/K(sqrt(x)) = pi exp(delta), the infinite-chain gap"""
    return np.pi*ellipK(np.sqrt(1.0 - x))/ellipK(np.sqrt(x))


def run(N, xs):
    rows = []
    t0 = time.time()
    for x in xs:
        J = np.sqrt(x)
        psi, e0, egap = ground_state(N, J)
        S, gap = entropy_and_gap(psi, N)
        M2 = magic(psi, N)
        rows.append({"x": x, "J_over_h": J, "S": S, "M2": M2,
                     "ent_gap": gap, "peschel_gap": peschel_gap(x),
                     "E0": e0, "spectral_gap": egap})
    print("  N=%d  %d points  %.0f s" % (N, len(xs), time.time()-t0), flush=True)
    return rows


if __name__ == '__main__':
    Ns = [int(a) for a in sys.argv[1:]] or [6, 8, 10]
    xs = [round(0.01*i, 2) for i in range(1, 100)]
    for N in Ns:
        rows = run(N, xs)
        with open("curves_N%d.csv" % N, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            w.writeheader()
            for r in rows:
                w.writerow(r)
        print("  wrote curves_N%d.csv" % N, flush=True)
