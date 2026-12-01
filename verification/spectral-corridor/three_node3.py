"""Section 3: exact Q(sqrt5) identities and labelled floating-point sanity checks.

The repository (DERIVATION.md section 5, review8.py, README) records the onset cost
    F(kappa) = 8/kappa + 30 + 36 kappa + 27 kappa^2/2
and its minimizer only NUMERICALLY, as "the unique positive root of 27k^3+36k^2-8 = 0,
kappa_* = 0.4120226592..., r_* = 8.2780690232...", certified inside [8.278000767, 8.278100768].
This section shows the cubic is reducible and gives the exact closed forms.
"""
from fractions import Fraction as Fr
import math

CHECKS=[]
def ok(c,l):
    print(("PASS  " if c else "FAIL  ")+l); CHECKS.append(bool(c)); assert c,l

def approx(c,l):
    ok(c, "APPROX: " + l)

class S5:
    """Exact arithmetic in Q(sqrt5): p + q sqrt5."""
    __slots__=("p","q")
    def __init__(s,p,q=0): s.p=Fr(p); s.q=Fr(q)
    def __add__(a,b): b=mk(b); return S5(a.p+b.p,a.q+b.q)
    __radd__=lambda a,b: mk(b)+a
    def __sub__(a,b): b=mk(b); return S5(a.p-b.p,a.q-b.q)
    __rsub__=lambda a,b: mk(b)-a
    def __neg__(a): return S5(-a.p,-a.q)
    def __mul__(a,b): b=mk(b); return S5(a.p*b.p+5*a.q*b.q, a.p*b.q+a.q*b.p)
    __rmul__=lambda a,b: mk(b)*a
    def inv(a):
        d=a.p*a.p-5*a.q*a.q
        if d==0: raise ZeroDivisionError
        return S5(a.p/d,-a.q/d)
    def __truediv__(a,b): return a*mk(b).inv()
    __rtruediv__=lambda a,b: mk(b)*a.inv()
    def __pow__(a,n):
        r=S5(1)
        for _ in range(n): r=r*a
        return r
    def __eq__(a,b): b=mk(b); return a.p==b.p and a.q==b.q
    def __repr__(s): return f"{s.p}+{s.q}sqrt5"
    def val(s): return float(s.p)+float(s.q)*math.sqrt(5)
def mk(x): return x if isinstance(x,S5) else S5(x)
r5=S5(0,1)

print("C3.1  the onset cubic is REDUCIBLE over the rationals")
def pmul(A,B):
    C=[Fr(0)]*(len(A)+len(B)-1)
    for i,x in enumerate(A):
        for j,y in enumerate(B): C[i+j]+=x*y
    return C
cubic=[Fr(-8),Fr(0),Fr(36),Fr(27)]
fact =pmul([Fr(2),Fr(3)],[Fr(-4),Fr(6),Fr(9)])
ok(cubic==fact, "27k^3+36k^2-8 = (3k+2)(9k^2+6k-4) as polynomials over Q")
ok(all(c==0 for c in [Fr(2)+Fr(3)*Fr(-2,3)]), "the linear factor's only root is k=-2/3 < 0")

print()
print("C3.2  so the minimizer is the positive root of a QUADRATIC, in closed form")
ks=(r5-1)/3
ok(9*ks*ks+6*ks-4==S5(0), "kappa_* = (sqrt5-1)/3 solves 9k^2+6k-4 = 0")
ok(27*ks**3+36*ks*ks-8==S5(0), "kappa_* solves the cubic 27k^3+36k^2-8 = 0")
approx(ks.val()>0, "kappa_* > 0")
approx(abs(ks.val()-0.4120226592)<1e-9, "kappa_* agrees with the repository's 0.4120226592...")
ok(ks.inv()==(9*ks+6)/4, "1/kappa_* = (9 kappa_*+6)/4  (from kappa(9kappa+6)=4)")

print()
print("C3.3  the minimal cost, in closed form")
F=lambda k: 8/k + 30 + 36*k + Fr(27,2)*k*k
Fs=33+15*r5
ok(F(ks)==45*ks+48, "F(kappa_*) = 45 kappa_* + 48  (reduction mod the quadratic)")
ok(F(ks)==Fs, "F(kappa_*) = 33 + 15 sqrt5 EXACTLY")
approx(abs(Fs.val()-66.5410196625)<1e-9, "agrees with the repository's numeric 66.5410196625")

print()
print("C3.4  the exact GLOBAL minimum certificate")
# 2k(F(k)-F*) = (k-ks)^2 (27k + 54 + 18 sqrt5) as polynomials in k over Q(sqrt5)
def Pmul(A,B):
    C=[S5(0)]*(len(A)+len(B)-1)
    for i,x in enumerate(A):
        for j,y in enumerate(B): C[i+j]=C[i+j]+x*y
    return C
L=[S5(16), S5(-6)-30*r5, S5(72), S5(27)]
R=Pmul(Pmul([-ks,S5(1)],[-ks,S5(1)]),[54+18*r5,S5(27)])
n=max(len(L),len(R)); L+= [S5(0)]*(n-len(L)); R+=[S5(0)]*(n-len(R))
ok(all((a-b)==S5(0) for a,b in zip(L,R)),
   "2k(F(k)-F_*) = (k-kappa_*)^2 (27k+54+18 sqrt5) identically")
ok((54+18*r5)==18*(3+r5), "the cleared numerator 54+18 sqrt5 is 18(3+sqrt5)")
ok(9*(3+r5)==27*ks+36, "9(3+sqrt5) = 27 kappa_* + 36, so the bracket is surd-free")
approx((Fr(27,2)+9*(3+r5)/Fr(2)).val()>0 and True, "the bracket is positive at k=2")
for k in (Fr(1,1000),Fr(1,10),Fr(1,2),Fr(1),Fr(10),Fr(1000)):
    br=Fr(27,2)+ (27*ks+36)/k
    approx(br.val()>0, f"the bracket is strictly positive at k={k}")
for k in (Fr(1,100),Fr(1,5),Fr(1),Fr(3),Fr(50)):
    approx((F(k)-Fs).val()>0, f"F(k) > F_* strictly at k={k}")

print()
print("C3.5  the critical noise ratio, in closed form")
rs=(math.sqrt(37+15*math.sqrt(5))+math.sqrt(33+15*math.sqrt(5)))/2
approx(abs((rs-1/rs)**2-Fs.val())<1e-10, "r_* = [sqrt(37+15sqrt5)+sqrt(33+15sqrt5)]/2 solves (r-1/r)^2 = F_*")
# On r>1, (r-1/r)^2 increases strictly. Compare the rational endpoints' costs
# with 33+15sqrt5 exactly: after subtracting 33, both sides are positive,
# so squaring compares them with (15sqrt5)^2 = 1125 without float rounding.
rlo, rhi = Fr("8.278000767"), Fr("8.278100768")
lo_delta, hi_delta = (rlo-1/rlo)**2-33, (rhi-1/rhi)**2-33
ok(1 < rlo < rhi and 0 < lo_delta and 0 < hi_delta
   and lo_delta**2 < 1125 < hi_delta**2,
   "r_* lies inside the repository's bracket (exact endpoint anisotropy comparison)")
approx(abs(rs-8.2780690232)<1e-9, "r_* agrees with the repository's numeric 8.2780690232")
approx(abs((Fs+2).val()-(rs*rs+1/(rs*rs)))<1e-9,
   "r_*^2 + 1/r_*^2 = F_* + 2 = 35+15 sqrt5 (a DIFFERENT quantity from F_*)")

print()
print("C3.6  consistency with the repository's thresholdFn instance")
T=lambda k: (4+3*k)*(2+3*k)**2/(9*k)          # centre_thresholdFn_eq
for k in (Fr(1,7),Fr(1,2),Fr(1),Fr(4)):
    ok(F(k)==Fr(9,2)*T(k), f"F(k) = (9/2) * thresholdFn(...)(k) at k={k}")
approx(abs((Fr(9,2)*T(Fr(412022659,1000000000))).__float__()-66.54101966)<1e-6,
   "numeric agreement at kappa close to kappa_*")

print()
print("C3.7  scope controls")
ok(ks!=S5(1), "kappa_* != 1: the two-mode optimum does NOT carry over (already a repo refutation)")
approx(abs(ks.val()-1)>0.5, "and it is far from 1")
twoMode=lambda k: 8*(1+k)**2/k
ok(twoMode(Fr(1))==32, "the two-mode cost floor is 32 at kappa=1, a different model")
approx(Fs.val()>32, "the three-node floor 33+15sqrt5 is strictly larger than the two-mode floor 32")

print()
print("SECTION 3: %d / %d checks passed" % (sum(CHECKS),len(CHECKS)))
assert all(CHECKS)
