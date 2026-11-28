#!/usr/bin/env python3
"""Step 3: drive two spins with the two words and separate arithmetic from physics.

See docs/quantum-corridors/CONJUGACY-SPIN.md.

Initial state, bit-to-pulse assignment and pulse angles are reused unchanged from the
earlier own-prefix pilot described in docs/quantum-corridors/CONJUGACY-SPIN.md:
    PSI0 = |+> (x) |0>,  bit 0 -> exp(-i*0.7*S.S),  bit 1 -> exp(-i*1.1*(sz (x) I)/2).

Distance: half the trace norm of the difference of the two 4x4 density matrices,
    d(rho,sigma) = 0.5 * sum |eig(rho - sigma)|,
which is exactly 0.0 on identical inputs and is blind to a global phase.  The previous
pilot used sqrt(1-|<psi|phi>|^2), which has a sqrt(eps) ~ 1.5e-8 floor; see
records/theorem53-DESIGN.md in the docs directory.
"""
import json
import numpy as np
from scipy.linalg import expm
import theorem53_ntroot  # noqa: F401  (puts the dependency on sys.path)
from ntlib import phi_mod

THETA0, THETA1 = 0.7, 1.1
N_EXTRA = 100

I2 = np.eye(2, dtype=complex)
SX = np.array([[0, 1], [1, 0]], dtype=complex)
SY = np.array([[0, -1j], [1j, 0]], dtype=complex)
SZ = np.array([[1, 0], [0, -1]], dtype=complex)
SdotS = 0.25*(np.kron(SX, SX) + np.kron(SY, SY) + np.kron(SZ, SZ))

U0 = expm(-1j*THETA0*SdotS)                      # bit 0: Heisenberg exchange pulse
U1 = expm(-1j*THETA1*np.kron(SZ, I2)/2)          # bit 1: local Z rotation on spin 1
PSI0 = np.array([1, 0, 1, 0], dtype=complex)/np.sqrt(2)      # |+> (x) |0>
PSI_C = np.array([1, 0, 0, 0], dtype=complex)                # |00>, the control state

checks = []
def ok(cond, label):
    print(("PASS  " if cond else "FAIL  ") + label)
    checks.append(bool(cond)); assert cond, label


def dm(psi):
    return np.outer(psi, psi.conj())


def tdist(psi, phi):
    """Half the trace norm of rho - sigma.  Exactly 0.0 on identical inputs."""
    return float(0.5*np.abs(np.linalg.eigvalsh(dm(psi) - dm(phi))).sum())


def drive(word, psi, u0=U0, u1=U1):
    out = [psi.copy()]
    for bit in word:
        psi = (u1 if bit else u0) @ psi
        out.append(psi.copy())
    return out


# ---- the two words, rebuilt here so this script is runnable on its own ---------------
PRED = json.load(open("predictions.json"))
MEAS = json.load(open("measured_words.json"))["measured"]
from decimal import Decimal, getcontext
from ntlib import pin_decimal
PREC = PRED["budget"]["beta_digits"]
getcontext().prec = PREC + 60
Nlo, Nhi, D = pin_decimal(lambda: Decimal(2).ln()/Decimal(3).ln(), PREC)
NEED = max(int(r["first_diff_pulse"]) for r in MEAS.values()) + N_EXTRA + 4
cl = [-((-j*Nlo)//D) for j in range(NEED + 2)]
ch = [-((-j*Nhi)//D) for j in range(NEED + 2)]
assert cl == ch, "slope precision exhausted"
UPPER = [cl[j+1] - cl[j] for j in range(NEED)]                # 1c_beta

def approx_word(p, q, length):
    w = [0]*q
    for j in range(p):
        w[(j*q)//p] = 1
    return (w*(length//q + 2))[:length]


print("== F. physical runs ==")
rows = {}
for key in sorted(MEAS, key=int):
    r = MEAS[key]
    n = int(key)
    p, q = [int(t) for t in r["slope"].split("/")]
    L = r["L_measured"]
    A = UPPER[:L + 1 + N_EXTRA]
    B = approx_word(p, q, L + 1 + N_EXTRA)
    ok(A[:L] == B[:L] and A[L] != B[L], f"F n={n}: pulse lists agree through L={L}, differ at L+1")
    TA, TB = drive(A, PSI0), drive(B, PSI0)
    pre = max(tdist(TA[t], TB[t]) for t in range(L + 1))
    ok(pre == 0.0, f"F n={n}: distance identically 0.0 through pulse L={L}")
    first = next((t for t in range(len(TA)) if tdist(TA[t], TB[t]) > 0.0), None)
    ok(first == L + 1, f"F n={n}: first physical separation at pulse {first} = L+1")
    jump = tdist(TA[L + 1], TB[L + 1])
    tail = [tdist(TA[t], TB[t]) for t in range(L + 1, len(TA))]
    rows[n] = dict(n=n, parity=r["parity"], side=r["side"], slope=r["slope"], q=q,
                   q_next=r["q_next"], L_pred=None, L=L, pulse=L + 1,
                   role=next(x["role"] for x in PRED["rows"] if x["n"] == n),
                   pre_max=pre, first_sep=first, jump=jump,
                   tail_max=max(tail), tail_min=min(tail), recoincide=any(t == 0.0 for t in tail[1:]),
                   L_over_qn=r["L_over_qn"])
    print(f"      n={n:2d} {r['parity']:4s} {r['side']:5s}  L={L:3d}  jump={jump:.6f}  "
          f"max over next {N_EXTRA} = {max(tail):.6f}")

print("\n== G. decisive control: distinct pulses, identical action on |00> ==")
ok(np.linalg.norm(U0 - U1) > 0.1, "G the two pulses are distinct as unitaries")
ok(tdist(U0 @ PSI0, U1 @ PSI0) > 0.1, "G they act differently on the main initial state")
for U, nm in ((U0, "U0"), (U1, "U1")):
    v = U @ PSI_C
    lam = v[np.argmax(np.abs(PSI_C))] / PSI_C[np.argmax(np.abs(PSI_C))]
    ok(np.allclose(v, lam*PSI_C, atol=1e-14) and abs(abs(lam) - 1) < 1e-14,
       f"G {nm} acts on |00> as the global phase exp(-i*{-np.angle(lam):.6f})")
ok(abs(np.angle((U0 @ PSI_C)[0]) - np.angle((U1 @ PSI_C)[0])) > 0.1,
   "G the two global phases differ, so the states differ by phase only")

# Exact verification, independent of floating point: |00> is a simultaneous eigenvector
# of both pulse generators, so each pulse acts on it as a pure global phase exactly.
import sympy as sp
e00 = sp.Matrix([1, 0, 0, 0])
sx = sp.Matrix([[0, 1], [1, 0]]); sy = sp.Matrix([[0, -sp.I], [sp.I, 0]])
sz = sp.Matrix([[1, 0], [0, -1]]); i2 = sp.eye(2)
H0 = sp.Rational(1, 4)*(sp.Matrix(sp.kronecker_product(sx, sx))
                        + sp.Matrix(sp.kronecker_product(sy, sy))
                        + sp.Matrix(sp.kronecker_product(sz, sz)))
H1 = sp.Matrix(sp.kronecker_product(sz, i2))/2
ok(sp.simplify(H0*e00 - sp.Rational(1, 4)*e00) == sp.zeros(4, 1),
   "G exact: S.S |00> = (1/4)|00>, so pulse 0 is a global phase on |00>")
ok(sp.simplify(H1*e00 - sp.Rational(1, 2)*e00) == sp.zeros(4, 1),
   "G exact: (sz (x) I)/2 |00> = (1/2)|00>, so pulse 1 is a global phase on |00>")
ok(sp.simplify(H0 - H1) != sp.zeros(4, 4), "G exact: the two generators are different")
CTL_TOL = 1e-12          # floating-point leakage only; the exact statement is above
ctl = {}
for key in sorted(MEAS, key=int):
    n = int(key); r = MEAS[key]
    p, q = [int(t) for t in r["slope"].split("/")]
    L = r["L_measured"]
    A = UPPER[:L + 1 + N_EXTRA]
    B = approx_word(p, q, L + 1 + N_EXTRA)
    CA, CB = drive(A, PSI_C), drive(B, PSI_C)
    d = [tdist(CA[t], CB[t]) for t in range(len(CA))]
    ok(A[L] != B[L], f"G n={n}: the words still disagree at pulse L+1 = {L+1}")
    ok(max(d) < CTL_TOL,
       f"G n={n}: density matrices identical at every pulse (max d = {max(d):.2e} < 1e-12)")
    ctl[n] = dict(words_differ_at=L + 1, max_distance=max(d))

print("\n== H. what the jump size is, and what it is not ==")
# The common prefix of BOTH words is always the prefix of 1c_beta of length L, so the
# state at pulse L is a function of L alone: psi_L = (first L pulses of 1c_beta) PSI0.
# The jump at L+1 is therefore the value of ONE fixed sequence jump(L) at the predicted L;
# the parity of n enters only through which L gets selected.
TR = drive(UPPER, PSI0)
JUMP = [tdist(U0 @ TR[t], U1 @ TR[t]) for t in range(NEED - 1)]
for n, r in rows.items():
    ok(abs(JUMP[r["L"]] - r["jump"]) < 1e-12,
       f"H n={n}: jump equals the level-independent sequence jump(L) at L={r['L']}")
hi = sum(1 for t in range(601) if JUMP[t] > 0.40)
print(f"      jump(L) over L=0..600: min {min(JUMP[:601]):.4f}, max {max(JUMP[:601]):.4f}, "
      f"{hi} of 601 values ({100*hi/601:.0f}%) exceed 0.40")
# Between two mismatches the two words issue the SAME pulse, and a common unitary is an
# isometry on density matrices: the distance is then exactly constant.
for n, r in rows.items():
    p, q = [int(t) for t in r["slope"].split("/")]
    L = r["L"]
    A = UPPER[:L + 1 + N_EXTRA]; B = approx_word(p, q, L + 1 + N_EXTRA)
    TA, TB = drive(A, PSI0), drive(B, PSI0)
    d = [tdist(TA[t], TB[t]) for t in range(len(TA))]
    flat = all(abs(d[t + 1] - d[t]) < 1e-12 for t in range(L + 1, len(A)) if A[t] == B[t])
    nm = sum(1 for t in range(L, len(A)) if A[t] != B[t])
    ok(flat, f"H n={n}: distance exactly constant across every shared pulse after L+1")
    r["mismatches_in_next_%d" % N_EXTRA] = nm
    r["jump_is_tail_max"] = bool(abs(r["tail_max"] - r["jump"]) < 1e-12)
    print(f"      n={n:2d} {r['parity']:4s}: {nm:3d} of the next {N_EXTRA} letters differ; "
          f"distance moves only there")

json.dump(dict(runs=rows, control=ctl, checks=len(checks),
               jump_sequence_L0_600=[round(x, 6) for x in JUMP[:601]],
               angles=dict(theta0=THETA0, theta1=THETA1), n_extra=N_EXTRA),
          open("spin_results.json", "w"), indent=1)
print(f"\n{len(checks)} checks, all passed." if all(checks) else "FAILURES PRESENT")
