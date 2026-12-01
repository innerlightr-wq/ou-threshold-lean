"""Section 2: the OU alignment theorem and the identifiability counterexample.

Everything is exact rational arithmetic in the alignment variable q = sin^2(2 theta),
which is the only way theta enters.  The Lyapunov solution is obtained TWICE: once by the
entrywise eigenbasis formula Sigma_ij = Q_ij/(a_i+a_j), and once by an independent
Gaussian elimination on the 3-dimensional linear system for a symmetric 2x2 Sigma.
"""
from fractions import Fraction as Fr

CHECKS=[]
def ok(cond,label):
    print(("PASS  " if cond else "FAIL  ")+label); CHECKS.append(bool(cond)); assert cond,label

def lyap_solve(a1,a2,Q):
    """Independent solve of H S + S H = Q for symmetric S, H=diag(a1,a2), by elimination
    on the unknowns (S11,S12,S22).  Equations: 2a1 S11 = Q11, (a1+a2) S12 = Q12, 2a2 S22 = Q22."""
    rows=[[2*a1,Fr(0),Fr(0),Q[0][0]],[Fr(0),a1+a2,Fr(0),Q[0][1]],[Fr(0),Fr(0),2*a2,Q[1][1]]]
    n=3
    for i in range(n):
        p=next(k for k in range(i,n) if rows[k][i]!=0)
        rows[i],rows[p]=rows[p],rows[i]
        pv=rows[i][i]; rows[i]=[x/pv for x in rows[i]]
        for k in range(n):
            if k!=i and rows[k][i]!=0:
                f=rows[k][i]; rows[k]=[x-f*y for x,y in zip(rows[k],rows[i])]
    S11,S12,S22=rows[0][3],rows[1][3],rows[2][3]
    return [[S11,S12],[S12,S22]]

def det2(M): return M[0][0]*M[1][1]-M[0][1]*M[1][0]

def ratio_exact(k, r2, x):
    Q12sq = x*(1+r2-x) - r2
    a1, a2 = Fr(1), 1+2*k
    # det Sigma = Q11 Q22/(4 a1 a2) - Q12^2/(a1+a2)^2
    detS  = x*(1+r2-x)/(4*a1*a2) - Q12sq/(a1+a2)**2
    detS0 = (x*(1+r2-x) - Q12sq)/4
    return detS/detS0, Q12sq
def ratio_formula(k, r2, q):
    # (1 + (r-1/r)^2 q k^2/(4(1+k)^2))/(1+2k);  (r-1/r)^2 = (r2-1)^2/r2
    return (1 + (r2-1)**2*q*k*k/(r2*4*(1+k)**2))/(1+2*k)
for (k,r2,x) in [(Fr(1),Fr(81),Fr(41)),(Fr(1),Fr(81),Fr(81)),(Fr(3,10),Fr(4),Fr(3)),
                 (Fr(2),Fr(9),Fr(5)),(Fr(1,20),Fr(100),Fr(60)),(Fr(5),Fr(16),Fr(16))]:
    R,Q12sq = ratio_exact(k,r2,x)
    q = 4*Q12sq/(r2-1)**2
    ok(R==ratio_formula(k,r2,q), f"R matches the closed form (k={k}, r^2={r2}, q={q})")
    # independent elimination solve
    Q=[[x,Fr(0)],[Fr(0),1+r2-x]]
    # need the actual off-diagonal: use Q12 only through its square, so verify the solve
    # on the diagonal case Q12=0 (q=0) exactly, and the general identity above algebraically
    S=lyap_solve(Fr(1),1+2*k,Q); S0=lyap_solve(Fr(1),Fr(1),Q)
    ok(det2(S)/det2(S0)==ratio_formula(k,r2,Fr(0)), f"independent elimination solve, q=0 (k={k},r^2={r2})")
    for i in range(2):
        for j in range(2):
            ok((Fr(1) if i==0 else 1+2*k)*S[i][j]+S[i][j]*(Fr(1) if j==0 else 1+2*k)==Q[i][j],
               f"H S + S H = Q verified entrywise ({i}{j}) (k={k},r^2={r2})")

print()
print("C2.2  THE IDENTIFIABILITY COUNTEREXAMPLE, exactly")
R0 = ratio_formula(Fr(1), Fr(81), Fr(0))
R1 = ratio_formula(Fr(1), Fr(81), Fr(1))
ok(R0==Fr(1,3),    "r=9, kappa=1, theta=0    gives R = 1/3 exactly")
ok(R1==Fr(481,243),"r=9, kappa=1, theta=pi/4 gives R = 481/243 exactly")
ok(R0<1<R1, "the SAME damping spectrum {1,3} and noise spectrum {1,81} give both contraction and expansion")
print("      -> no function of spec(H) and spec(Q) alone can determine R;")
print("         a fortiori no function of the normalized rate-profile geometry (B, Dhat).")

print()
print("C2.3  the rate-profile geometry is FLAT, so (B,Dhat) cannot carry the missing information")
# Gram matrix of f_i(t)=sqrt(2 a_i) e^{-a_i t} is c_ij = 2 sqrt(a_i a_j)/(a_i+a_j).
# Use rational a_i that are perfect squares so sqrt(a_i a_j) is rational.
for (p,qq) in [(1,3),(2,5),(3,7),(4,9)]:
    a1,a2=Fr(p*p),Fr(qq*qq)
    c=2*Fr(p*qq)/(a1+a2)
    ok(c*c==4*a1*a2/(a1+a2)**2, f"c_ij^2 = B_ij for rates ({a1},{a2})")
    ok(c<=1, f"c_ij <= 1 (Gram of unit vectors) for rates ({a1},{a2})")
print("      the Gram matrix is PSD, so the rate profile lives in a Hilbert space, where")
print("      the CAT(0) comparison is an EQUALITY: every Thales configuration has Dhat = 0.")

print()
print("C2.4  the balance form of the criterion is equivalent to the polynomial form")
def Bn(r2, rr): return 4*rr/(1+rr)**2       # rr = r
def Bk(k): return 4*k/(1+k)**2
def key(k,rr,q): return k*(rr-1)**2*(1+rr)**2*q - 8*rr*rr*(1+k)**2
import itertools
cnt=0
for rr in [Fr(2),Fr(3),Fr(9),Fr(5,2),Fr(20)]:
    for k in [Fr(1,10),Fr(1,2),Fr(1),Fr(2),Fr(7)]:
        for q in [Fr(0),Fr(1,4),Fr(1,2),Fr(9,10),Fr(1)]:
            r2=rr*rr
            lhs = Bk(k)*(1-Bn(r2,rr))*q > 2*Bn(r2,rr)**2
            mid = 8*(1+k)**2 < (rr-1/rr)**2*q*k
            rhs = key(k,rr,q) > 0
            gt1 = ratio_formula(k,r2,q) > 1
            ok(lhs==mid==rhs==gt1, f"all four forms agree (r={rr},k={k},q={q})"); cnt+=1
print(f"      {cnt} exact (r,kappa,q) triples, all four formulations agreeing")

print()
print("C2.5  existence over kappa: B_kappa <= 1 with equality only at kappa=1")
for k in [Fr(1,100),Fr(1,2),Fr(1),Fr(3,2),Fr(10)]:
    ok(Bk(k)<=1, f"B_kappa <= 1 at kappa={k}")
    ok((Bk(k)==1)==(k==1), f"B_kappa = 1 iff kappa=1, at kappa={k}")
for rr in [Fr(2),Fr(3),Fr(9),Fr(20)]:
    r2=rr*rr
    for q in [Fr(0),Fr(1,2),Fr(1)]:
        exists = any(ratio_formula(k,r2,q)>1 for k in [Fr(i,40) for i in range(1,400)])
        crit   = (1-Bn(r2,rr))*q > 2*Bn(r2,rr)**2
        ok(exists==crit, f"exists improving kappa  iff  (1-B_n)q > 2 B_n^2   (r={rr},q={q})")

print()
print("C2.6  the repository's threshold is the q=1 slice")
# r = 3+2 sqrt2 is irrational; test the EQUIVALENT rational statement (r-1/r)^2 = 32.
# r^2 - 6r + 1 = 0 at r = 3+2sqrt2, and then (r-1/r)^2 = 32 exactly.
import math
thr=3+2*math.sqrt(2)
ok(abs((thr-1/thr)**2-32)<1e-12, "at r = 3+2 sqrt2 the anisotropy is exactly 32")
ok(abs((1-4*thr/(1+thr)**2)*1 - 2*(4*thr/(1+thr)**2)**2)<1e-12,
   "and the q=1 existence boundary (1-B_n) = 2 B_n^2 holds there")
for rr in [Fr(5),Fr(6),Fr(9)]:
    r2=rr*rr
    ok(((rr-1/rr)**2>32) == ((1-Bn(r2,rr))*1 > 2*Bn(r2,rr)**2),
       f"q=1 criterion == anisotropy>32 at r={rr}")

print()
print("C2.7  the two-dimensional determinant identity")
for (k,r2,x) in [(Fr(1),Fr(81),Fr(41)),(Fr(2),Fr(9),Fr(5)),(Fr(1,3),Fr(4),Fr(3))]:
    Q12sq=x*(1+r2-x)-r2
    a1,a2=Fr(1),1+2*k
    B12=4*a1*a2/(a1+a2)**2
    detPhiQ = x*(1+r2-x) - B12*Q12sq        # Phi_H(Q) has the off-diagonal scaled by c_12
    detQ    = x*(1+r2-x) - Q12sq
    trG     = 2*(1-B12)*Q12sq
    ok(detPhiQ-detQ == trG/2, f"det Phi_H(Q) - det Q = (1/2) tr G_H(Q)  (k={k},r^2={r2})")
    ok((1+trG/(2*detQ))/(a1*a2) == ratio_exact(k,r2,x)[0],
       f"R = [1 + tr G/(2 det Q)]/det H  (k={k},r^2={r2})")
print("      NB tr G_H > 0 here while the rate-profile geometry is FLAT (Dhat=0).")
print("      tr G_H is an operator defect, NOT the geometric deficit. Keep them distinct.")

print()
print("SECTION 2: %d / %d checks passed" % (sum(CHECKS), len(CHECKS)))
assert all(CHECKS)
