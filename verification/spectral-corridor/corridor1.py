"""Section 1: rational checks of the spectral corridor and a labelled float sanity check.

Parametrise the partition by a Pythagorean triple (m,n,c), m^2+n^2=c^2, so that
a = (m/c)^2, b = (n/c)^2 satisfy a+b=1 with sqrt(a)=m/c and sqrt(b)=n/c RATIONAL.
The squared-height and normalization checks below then use exact rational arithmetic.
The balanced-partition sanity check uses floating point and is labelled APPROX.
"""
from fractions import Fraction as Fr

CHECKS = []
def ok(cond, label):
    print(("PASS  " if cond else "FAIL  ") + label)
    CHECKS.append(bool(cond)); assert cond, label

def approx(cond, label):
    ok(cond, "APPROX: " + label)

TRIPLES = [(3,4,5),(4,3,5),(5,12,13),(12,5,13),(8,15,17),(7,24,25),(20,21,29),(9,40,41)]

def setup(m,n,c):
    a=Fr(m*m,c*c); b=Fr(n*n,c*c); ra=Fr(m,c); rb=Fr(n,c)
    assert a+b==1 and ra*ra==a and rb*rb==b
    return a,b,ra,rb

print("C1.1  the five prescribed distances and the Thales (Pythagorean) hypothesis")
for (m,n,c) in TRIPLES:
    a,b,ra,rb=setup(m,n,c)
    ok(a+b==1, f"a+b=1 for ({m},{n},{c})")
    ok(ra*ra+rb*rb==1, f"d(A,P)^2+d(B,P)^2 = L^2 at L=1 for ({m},{n},{c})")

print()
print("C1.2  NECESSITY: which reverse-triangle lower bound binds, and U(B) in closed form")
for (m,n,c) in TRIPLES:
    a,b,ra,rb=setup(m,n,c)
    u=ra-a; v=rb-b; mm=min(a,b); rmm=min(ra,rb)
    ok(max(u,v)==rmm-mm, f"max(sqrt a - a, sqrt b - b) = sqrt m - m, m=min(a,b)  ({m},{n},{c})")
    U=1-(rmm-mm)**2/(a*b)
    ok(U==2*rmm/(1+rmm), f"U(B) = 1-(sqrt m-m)^2/(ab) = 2 sqrt m/(1+sqrt m)  ({m},{n},{c})")
    B=4*a*b
    ok(4*mm*(1-mm)==B, f"m solves 4m(1-m)=B, i.e. m=(1-sqrt(1-B))/2  ({m},{n},{c})")
    ok(max(u,v)<=ra*rb, f"corridor nonempty: max(u,v) <= sqrt(ab)  ({m},{n},{c})")
# B = 1 case: a=b=1/2 is not Pythagorean-rational, so check U(1) = 2 sqrt2 - 2 in floats
import math
approx(abs(2*math.sqrt(0.5)/(1+math.sqrt(0.5)) - (2*math.sqrt(2)-2))<1e-15,
   "U(1) = 2 sqrt2 - 2 at the balanced partition")

print()
print("C1.3  the interpolating family: h_lambda^2 is LINEAR in lambda and hits both ends")
def hsq(a,b,ra,rb,lam):
    u=ra-a; v=rb-b
    AB,AP,BP=lam, lam*a+u, lam*b+v
    return b*AP*AP + a*BP*BP - a*b*AB*AB           # Stewart at fraction a
for (m,n,c) in TRIPLES:
    a,b,ra,rb=setup(m,n,c); u=ra-a; v=rb-b; s=ra+rb
    for lam in (Fr(1,7),Fr(1,2),Fr(3,4),Fr(1)):
        ok(hsq(a,b,ra,rb,lam)==a*b*(3-2*s+2*lam*(s-1)),
           f"h^2 = ab[3-2s+2 lam(s-1)]  ({m},{n},{c}) lam={lam}")
    ok(hsq(a,b,ra,rb,Fr(1))==a*b, f"lam=1 gives h^2=ab (the flat endpoint)  ({m},{n},{c})")
    lam0=(u-v)/(2*b) if a<=b else (v-u)/(2*a)
    ok(hsq(a,b,ra,rb,lam0)==max(u,v)**2,
       f"lam=lam0 gives h = max(u,v) (the extreme endpoint)  ({m},{n},{c})")

print()
print("C1.4  lambda0 is exactly the degeneracy threshold of the third triangle inequality")
for (m,n,c) in TRIPLES:
    a,b,ra,rb=setup(m,n,c); u=ra-a; v=rb-b
    if a<=b:
        lam0=(u-v)/(2*b); AB,AP,BP=lam0,lam0*a+u,lam0*b+v
        ok(AB+BP==AP, f"AB+BP = AP at lam0 (degenerate)  ({m},{n},{c})")
    else:
        lam0=(v-u)/(2*a); AB,AP,BP=lam0,lam0*a+u,lam0*b+v
        ok(AB+AP==BP, f"AB+AP = BP at lam0 (degenerate)  ({m},{n},{c})")
    ok(0<=lam0<=1, f"lam0 in [0,1]  ({m},{n},{c})")

print()
print("C1.5  d^lambda = d_E^lambda + (1-lambda) q restores ALL FIVE prescribed distances")
def full(a,b,ra,rb,lam):
    u=ra-a; v=rb-b
    AB,AP,BP=lam, lam*a+u, lam*b+v
    th=[a,b,Fr(0),Fr(0)]                              # (A,B,M,P); sum = a+b = 1
    dE={(0,1):AB,(0,2):a*lam,(1,2):b*lam,(0,3):AP,(1,3):BP}
    out={}
    for (i,j),x in dE.items(): out[(i,j)]=x+(1-lam)*(th[i]+th[j])
    out[(2,3)]=None                                   # MP handled separately (h is a surd)
    return out, th
for (m,n,c) in TRIPLES:
    a,b,ra,rb=setup(m,n,c)
    for lam in (Fr(1,5),Fr(1,2),Fr(1)):
        D,th=full(a,b,ra,rb,lam)
        ok(sum(th)==1, f"theta=(a,b,0,0) is a PROBABILITY vector  ({m},{n},{c})")
        ok(all(t>=0 for t in th), f"theta >= 0  ({m},{n},{c})")
        ok(D[(0,1)]==1,  f"d(A,B)=L=1  ({m},{n},{c}) lam={lam}")
        ok(D[(0,2)]==a,  f"d(A,M)=aL  ({m},{n},{c}) lam={lam}")
        ok(D[(1,2)]==b,  f"d(M,B)=bL  ({m},{n},{c}) lam={lam}")
        ok(D[(0,3)]==ra, f"d(A,P)=L sqrt a  ({m},{n},{c}) lam={lam}")
        ok(D[(1,3)]==rb, f"d(B,P)=L sqrt b  ({m},{n},{c}) lam={lam}")

print()
print("C1.6  the normalization is a genuine CONVEX combination")
for (m,n,c) in TRIPLES:
    a,b,ra,rb=setup(m,n,c); u=ra-a; v=rb-b; s=ra+rb
    lam0=(u-v)/(2*b) if a<=b else (v-u)/(2*a)
    for lam in (lam0, (lam0+1)/2, Fr(1)):
        AB,AP,BP=lam, lam*a+u, lam*b+v
        WE=(AB+AP+BP)/2; W=WE+(1-lam)
        ok(WE==lam+(s-1)/2, f"W_E = lam+(s-1)/2  ({m},{n},{c}) lam={lam}")
        ok(W==(1+s)/2,      f"W = (1+s)/2, independent of lam  ({m},{n},{c}) lam={lam}")
        t=(1-lam)/W
        ok(0<=t<=1, f"the star weight t=(1-lam)/W lies in [0,1]  ({m},{n},{c}) lam={lam}")
        ok(WE/W + t == 1, f"the two weights sum to 1 EXACTLY  ({m},{n},{c}) lam={lam}")

print()
print("C1.7  the two consistency identities")
for (m,n,c) in TRIPLES:
    a,b,ra,rb=setup(m,n,c); u=ra-a; v=rb-b; s=ra+rb
    lam0=(u-v)/(2*b) if a<=b else (v-u)/(2*a)
    for lam in (lam0,Fr(1,2),Fr(1)):
        Dhat=1-hsq(a,b,ra,rb,lam)/(a*b)
        ok(Dhat==2*(s-1)*(1-lam), f"Dhat = 2(s-1)(1-lam)  ({m},{n},{c}) lam={lam}")
        W=(1+s)/2; B=4*a*b; rB=2*ra*rb                 # sqrt(B) = 2 sqrt(ab) is rational here
        ok(rB*rB==B, "sqrt(B) is rational for a Pythagorean partition")
        ok((1-lam)/W == Dhat/rB, f"(1-lam)/W = Dhat/sqrt(B)  ({m},{n},{c}) lam={lam}")
    ok((s*s-1)==2*ra*rb, f"the identity behind it: s^2-1 = 2 sqrt(ab)  ({m},{n},{c})")

print()
print("C1.8  Dhat sweeps exactly [0, U(B)] as lambda runs over [lam0, 1]")
for (m,n,c) in TRIPLES:
    a,b,ra,rb=setup(m,n,c); u=ra-a; v=rb-b; s=ra+rb; mm=min(a,b); rmm=min(ra,rb)
    lam0=(u-v)/(2*b) if a<=b else (v-u)/(2*a)
    U=2*rmm/(1+rmm)
    ok(2*(s-1)*(1-Fr(1))==0,     f"lam=1  -> Dhat=0  ({m},{n},{c})")
    ok(2*(s-1)*(1-lam0)==U,      f"lam=lam0 -> Dhat=U(B) EXACTLY  ({m},{n},{c})")

print()
print("SECTION 1: %d / %d checks passed" % (sum(CHECKS), len(CHECKS)))
assert all(CHECKS)
