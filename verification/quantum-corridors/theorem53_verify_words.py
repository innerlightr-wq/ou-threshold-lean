#!/usr/bin/env python3
"""Step 2: verify the frozen Theorem 5.3 predictions by independent arithmetic.

Nothing here reads the predicted mismatch index before measuring it: the first mismatch
is found by direct letter-by-letter comparison, and only afterwards compared with
predictions.json.

Sections
  A  build 1c_beta three independent ways and check they agree
  B  build w_n and w_n^oo from the paper's mechanical definition
  C  first mismatch by direct comparison; prefix equality; both symbols at the mismatch
  D  2-adic check: v2(Phi(1c_beta) - Phi(w_n^oo)) mod 2^M equals the measured lcp
  E  CONTROL, kept separate: the Berthe-Holton-Zamboni own-prefix law, lcp = q_k+q_{k+1}-2
"""
import json
from decimal import Decimal, getcontext
from fractions import Fraction
import theorem53_ntroot  # noqa: F401  (puts the dependency on sys.path)
from ntlib import (pin_decimal, c_gamma, one_c_gamma, lcp_pow, max_periodic_prefix,
                   cf_pinned, convergents, phi_mod, phi_periodic, v2int)

PRED = json.load(open("predictions.json"))
WORD_LEN = PRED["budget"]["word_len"]
PHI_BITS = PRED["budget"]["phi_bits"]
PREC = PRED["budget"]["beta_digits"]
Q = {int(k): v[1] for k, v in PRED["convergents"].items()}
P = {int(k): v[0] for k, v in PRED["convergents"].items()}

checks = []
def ok(cond, label):
    print(("PASS  " if cond else "FAIL  ") + label)
    checks.append(bool(cond)); assert cond, label

getcontext().prec = PREC + 60
BETA = pin_decimal(lambda: Decimal(2).ln()/Decimal(3).ln(), PREC)       # beta = log_3 2
ALPHA = pin_decimal(lambda: Decimal(3).ln()/Decimal(2).ln(), PREC)      # alpha = log_2 3


def certified(f, lo, hi):
    """Evaluate f at both pinned endpoints; the two must agree or we raise."""
    a, b = f(lo), f(hi)
    if a != b:
        raise ValueError("slope precision exhausted")
    return a


print("== A. the upper mechanical word 1c_beta, three ways ==")
Nlo, Nhi, D = BETA
# A1: the paper's definition  1c_beta(j) = ceil((j+1)beta) - ceil(j beta),  j >= 0.
ceil_lo = [-((-j * Nlo) // D) for j in range(WORD_LEN + 2)]
ceil_hi = [-((-j * Nhi) // D) for j in range(WORD_LEN + 2)]
ok(ceil_lo == ceil_hi, "A1 ceilings of j*beta certified at both pinned endpoints")
W_DEF = [ceil_lo[j + 1] - ceil_lo[j] for j in range(WORD_LEN)]
ok(set(W_DEF) <= {0, 1}, "A1 1c_beta is a binary word")

# A2: the repository primitive, 1c_beta = 1 . c_beta with c_beta(j)=floor((j+1)b)-floor(jb).
W_LIB = one_c_gamma(Nlo, Nhi, D, WORD_LEN)
ok(W_LIB == W_DEF, "A2 repo one_c_gamma agrees with the ceiling definition")

# A3: Lemma 3.1 -- the (j+1)-st one of 1c_beta sits at position floor(j*alpha).
Mlo, Mhi, Da = ALPHA
pos_lo = [(j * Mlo) // Da for j in range(WORD_LEN)]
pos_hi = [(j * Mhi) // Da for j in range(WORD_LEN)]
ok(pos_lo == pos_hi, "A3 floors of j*alpha certified at both pinned endpoints")
W_ONES = [0] * WORD_LEN
for t in pos_lo:
    if t < WORD_LEN:
        W_ONES[t] = 1
ok(W_ONES == W_DEF, "A3 ones at floor(j*alpha) reproduce 1c_beta (Lemma 3.1)")
# beta is irrational, so no j has j*beta integral: no ceiling/floor endpoint ambiguity.
ok(all(j * Nlo % D != 0 for j in range(1, 200)),
   "A3 no rational endpoint for beta on the tested range (word unambiguous)")
print("     1c_beta[:24] =", "".join(map(str, W_DEF[:24])))

print("\n== B. the periodic mechanical approximants w_n^oo ==")
def w_pq(p, q):
    """Paper's w_{p,q}: length q, ones exactly at the positions floor(j q / p), j<p."""
    w = [0] * q
    for j in range(p):
        w[(j * q) // p] = 1
    return w

def w_inf(p, q, length):
    """w_{p,q}^oo, built independently as ones at floor(j q / p) for all j >= 0."""
    s = [0] * length
    j = 0
    while (j * q) // p < length:
        s[(j * q) // p] = 1
        j += 1
    return s

for n in sorted(set(PRED["primary"]["even"] + PRED["primary"]["odd"]
                    + list(PRED["held_out"].values()))):
    p, q = P[n], Q[n]
    w = w_pq(p, q)
    ok(len(w) == q and sum(w) == p, f"B n={n}: w_{{{p},{q}}} has length {q} and {p} ones")
    per = (w * (WORD_LEN // q + 2))[:WORD_LEN]
    ok(per == w_inf(p, q, WORD_LEN), f"B n={n}: periodic repetition == ones at floor(j q/p)")
    # the rational slope p/q DOES have integral endpoints: j q/p is an integer whenever
    # p | j q.  The paper's convention is the floor one; the ceiling variant is a
    # different word, recorded here so the convention is explicit rather than implicit.
    w_ceil = [0] * q
    for j in range(p):
        w_ceil[-((-j * q) // p)] = 1
    ok(w_ceil != w or p == 1,
       f"B n={n}: floor and ceiling endpoint conventions differ (floor is the paper's)")

print("\n== C. first mismatch, measured by direct comparison ==")
rows = {}
for n in sorted(set(PRED["primary"]["even"] + PRED["primary"]["odd"]
                    + list(PRED["held_out"].values()))):
    p, q = P[n], Q[n]
    w = w_pq(p, q)
    per = (w * (WORD_LEN // q + 2))[:WORD_LEN]
    i = 0                                        # no predicted index is used here
    while i < WORD_LEN and W_DEF[i] == per[i]:
        i += 1
    ok(i < WORD_LEN, f"C n={n}: a mismatch occurs inside the generated length")
    ok(W_DEF[:i] == per[:i], f"C n={n}: letters 0..{i-1} agree (prefix check)")
    ok(W_DEF[i] != per[i], f"C n={n}: letters differ at index {i}")
    ok(i == lcp_pow(W_DEF, w), f"C n={n}: agrees with repo lcp_pow")
    rows[n] = dict(n=n, slope=f"{p}/{q}", q=q, q_next=Q[n + 1],
                   parity=("odd" if n % 2 else "even"),
                   side=("above" if n % 2 else "below"),
                   L_measured=i, first_diff_pulse=i + 1,
                   letter_upper=W_DEF[i], letter_approx=per[i],
                   L_over_qn=round(i / q, 4))

print("\n== D. 2-adic depth: v2(Phi(1c_beta) - Phi(w_n^oo)) ==")
# Phi(v) mod 2^M needs at least M letters of v, and PHI_BITS > WORD_LEN, so rebuild the
# same certified word out to PHI_BITS letters for this section only.
cl = [-((-j * Nlo) // D) for j in range(PHI_BITS + 2)]
ch = [-((-j * Nhi) // D) for j in range(PHI_BITS + 2)]
ok(cl == ch, "D ceilings certified out to the Phi modulus")
W_PHI = [cl[j + 1] - cl[j] for j in range(PHI_BITS)]
ok(W_PHI[:WORD_LEN] == W_DEF, "D the longer word extends 1c_beta")
for n, r in rows.items():
    p, q = P[n], Q[n]
    w = w_pq(p, q)
    L = r["L_measured"]
    M = PHI_BITS
    assert M >= L + 64
    mod = 1 << M
    r1 = phi_mod(W_PHI, M)
    x = phi_periodic(w)                                    # exact rational fixed point
    ok(x.denominator % 2 == 1, f"D n={n}: Phi(w^oo) is a 2-adic integer (odd denominator)")
    r2 = (x.numerator * pow(x.denominator, -1, mod)) % mod
    per = (w * (M // q + 2))[:M]
    ok(r2 == phi_mod(per, M), f"D n={n}: exact fixed point == phi_mod of the repeated word")
    d = (r1 - r2) % mod
    v = v2int(d)
    ok(v is not None and v < M - 8, f"D n={n}: valuation certified below the modulus")
    ok(v == L, f"D n={n}: v2 of the difference = {v} = measured lcp {L}")
    r["v2"] = v

print("\n== E. CONTROL (separate result, not Theorem 5.3) ==")
print("   Berthe-Holton-Zamboni initial-power law: lcp(c_beta, W_k^oo) = q_k + q_{k+1} - 2,")
print("   where W_k is the OWN prefix of c_beta of length q_k.  No parity split.")
C_BETA = c_gamma(Nlo, Nhi, D, WORD_LEN)
for k in range(3, 9):
    qk = Q[k]
    if qk + Q[k + 1] + 4 > WORD_LEN:
        continue
    Wk = C_BETA[:qk]
    meas = lcp_pow(C_BETA, Wk)
    ok(meas == max_periodic_prefix(C_BETA, qk),
       f"E k={k}: own-prefix power == longest {qk}-periodic prefix")
    ok(meas == qk + Q[k + 1] - 2,
       f"E k={k}: lcp = {meas} = q_k+q_{{k+1}}-2 = {qk + Q[k+1] - 2} (both parities)")

print("\n== I. where the parity asymmetry comes from (measured) ==")
for n, r in rows.items():
    p, q = P[n], Q[n]
    w = w_pq(p, q)
    diff = [i for i in range(q) if w[i] != W_DEF[i]]
    if n % 2:
        ok(diff == [], f"I n={n} (odd, above): w_n IS the length-{q} prefix of 1c_beta")
        print(f"      n={n:2d} odd : whole first period shared, agreement runs "
              f"{Q[n+1]-1} letters further -> L = q_n + q_{{n+1}} - 1 = {r['L_measured']}")
    else:
        ok(diff == [q - 1] and w[q-1] == 0 and W_DEF[q-1] == 1,
           f"I n={n} (even, below): w_n differs from that prefix in exactly one letter, "
           f"the last (index {q-1}), where w_n has 0 and 1c_beta has 1")
        print(f"      n={n:2d} even: separation forced inside the first period "
              f"-> L = q_n - 1 = {r['L_measured']}")
    r["prefix_diff_positions"] = diff

json.dump(dict(measured=rows, checks=len(checks)), open("measured_words.json", "w"), indent=1)

print("\n== comparison with the frozen table ==")
print("| n | parity | side | predicted L | measured L | predicted pulse | measured pulse | "
      "v2 | upper letter | approx letter | match |")
print("|---|---|---|---|---|---|---|---|---|---|---|")
agree = True
for pr in PRED["rows"]:
    n = pr["n"]
    if n not in rows:
        continue
    r = rows[n]
    m = (pr["L"] == r["L_measured"] and pr["first_diff_pulse"] == r["first_diff_pulse"]
         and r["v2"] == r["L_measured"])
    agree &= m
    print(f"| {n} | {r['parity']} | {r['side']} | {pr['L']} | {r['L_measured']} | "
          f"{pr['first_diff_pulse']} | {r['first_diff_pulse']} | {r['v2']} | "
          f"{r['letter_upper']} | {r['letter_approx']} | {'yes' if m else 'NO'} |")
print(f"\n{len(checks)} checks, all passed." if all(checks) else "FAILURES PRESENT")
print("Theorem 5.3 reproduced on every tested level, both parities." if agree
      else "MISMATCH with the frozen table -- diagnose conventions before proceeding.")
