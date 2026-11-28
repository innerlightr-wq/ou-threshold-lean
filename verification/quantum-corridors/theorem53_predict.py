#!/usr/bin/env python3
"""Step 1: freeze the Theorem 5.3 predictions, BEFORE any word comparison or spin run.

See docs/quantum-corridors/CONJUGACY-SPIN.md.  The frozen output of this script is kept at
docs/quantum-corridors/records/theorem53-PREDICTIONS-frozen.md and is diffed by the runner.

This script touches only the continued fraction of beta = log_3 2.  It never builds a
Sturmian word and never compares two words -- that is step 2 (verify_words.py).

Theorem 5.3 (author's irrationality paper, Rev 3), for n >= 3:
    L_n := v2( Phi(1c_beta) - Phi(w_n^oo) ) = lcp(1c_beta, w_n^oo)
         = q_n - 1                 (n even, p_n/q_n < beta, approach from below)
         = q_n + q_{n+1} - 1       (n odd,  p_n/q_n > beta, approach from above)
Letters are indexed from 0, so letters 0..L-1 agree and letter L differs; counting
pulses from 1, the first differing pulse is L + 1.

Conventions (paper Convention 5.1 / 8.1):
    beta = [0; 1,1,1,2,2,3,1,5,2,23,...], convergents indexed from p_0/q_0 = 0/1,
    so p_1/q_1 = 1/1 and p_2/q_2 = 1/2.  p_n/q_n > beta iff n is odd.
"""
import json
from decimal import Decimal, getcontext
from fractions import Fraction
import theorem53_ntroot  # noqa: F401  (puts the dependency on sys.path)
from ntlib import pin_decimal, cf_pinned, convergents

# ---- stated length budget ---------------------------------------------------
# One pulse per letter.  The cost of a level is its first differing pulse, L+1.
# Budget: FIRST_DIFF_BUDGET pulses per run; words are generated to WORD_LEN letters
# and Phi residues to PHI_BITS bits, both comfortably above the budget.
FIRST_DIFF_BUDGET = 800
WORD_LEN = 1200
PHI_BITS = 1600
PREC = 2000                      # decimal digits used to pin beta

getcontext().prec = PREC + 60
Nlo, Nhi, D = pin_decimal(lambda: Decimal(2).ln()/Decimal(3).ln(), PREC)
a = cf_pinned(Nlo, D)
assert a[0] == 0, a[0]
assert a[1:11] == [1, 1, 1, 2, 2, 3, 1, 5, 2, 23], a[1:11]   # Convention 5.1
conv = convergents(a[1:])        # conv[i] = (p_{i+1}, q_{i+1}) in the paper's indexing
P = {0: 0}; Q = {0: 1}
for i, (p, q) in enumerate(conv):
    P[i+1] = p; Q[i+1] = q

beta_lo, beta_hi = Fraction(Nlo, D), Fraction(Nhi, D)

rows = []
for n in range(3, 13):
    p, q, qn1 = P[n], Q[n], Q[n+1]
    r = Fraction(p, q)
    above = r > beta_hi
    below = r < beta_lo
    assert above != below, ("rational endpoint not resolved by the pin", n)
    assert above == (n % 2 == 1), ("Convention 8.1 violated", n)   # odd <=> from above
    L = (q + qn1 - 1) if n % 2 else (q - 1)
    rows.append(dict(n=n, p=p, q=q, q_next=qn1, slope=f"{p}/{q}",
                     side=("above" if above else "below"),
                     parity=("odd" if n % 2 else "even"),
                     L=L, first_diff_pulse=L + 1,
                     L_over_qn=round(L / q, 4),
                     feasible=bool(L + 1 <= FIRST_DIFF_BUDGET)))

feas = [r for r in rows if r["feasible"]]
evens = [r["n"] for r in feas if r["parity"] == "even"]
odds = [r["n"] for r in feas if r["parity"] == "odd"]
assert len(evens) >= 2 and len(odds) >= 2, (evens, odds)
held_out = {"even": max(evens), "odd": max(odds)}        # largest of each parity
primary = {"even": [n for n in evens if n != held_out["even"]],
           "odd":  [n for n in odds if n != held_out["odd"]]}
for r in rows:
    r["role"] = ("held out" if r["n"] in held_out.values()
                 else "primary" if r["feasible"] else "over budget")

out = dict(
    frozen="2026-11-27",
    theorem="Theorem 5.3, two-parity depth law (author's irrationality paper Rev 3)",
    beta="log_3 2", alpha="log_2 3",
    upper_word="1c_beta(j) = ceil((j+1)beta) - ceil(j beta), j >= 0",
    approximant="w_n = w_{p_n,q_n}: length q_n, ones at floor(j q_n / p_n), 0 <= j < p_n",
    indexing="Convention 5.1: p_0/q_0 = 0/1, p_1/q_1 = 1/1, p_2/q_2 = 1/2",
    side_rule="Convention 8.1: p_n/q_n > beta iff n odd",
    law={"even n": "L = q_n - 1, first differing pulse = q_n",
         "odd n": "L = q_n + q_{n+1} - 1, first differing pulse = q_n + q_{n+1}"},
    budget=dict(first_diff_pulse_max=FIRST_DIFF_BUDGET, word_len=WORD_LEN,
                phi_bits=PHI_BITS, beta_digits=PREC),
    cf=a[:14], convergents={str(n): [P[n], Q[n]] for n in sorted(P)},
    primary=primary, held_out=held_out, rows=rows)
with open("predictions.json", "w") as f:
    json.dump(out, f, indent=1)

hdr = ["n", "p_n/q_n", "side of beta", "q_n", "q_{n+1}", "L", "first diff pulse",
       "L/q_n", "role"]
lines = ["| " + " | ".join(hdr) + " |", "|" + "---|"*len(hdr)]
for r in rows:
    lines.append("| {n} | {slope} | {side} | {q} | {q_next} | {L} | {first_diff_pulse} | "
                 "{L_over_qn} | {role} |".format(**r))
table = "\n".join(lines)
with open("predictions.md", "w") as f:
    f.write("# Frozen prediction table (Theorem 5.3), frozen 2026-11-27\n\n"
            "beta = log_3 2.  Upper mechanical word 1c_beta vs the periodic mechanical\n"
            "approximant w_n^oo of rational slope p_n/q_n.  Paper indexing from p_0/q_0 = 0/1.\n"
            "Letters indexed from 0; pulses counted from 1, so first differing pulse = L + 1.\n\n"
            "Length budget: first differing pulse <= %d pulses.  Levels over budget are listed\n"
            "for completeness but not run.  Held out: n = %d (even), n = %d (odd).\n\n%s\n"
            % (FIRST_DIFF_BUDGET, held_out["even"], held_out["odd"], table))
print(table)
print("\nprimary:", primary, " held out:", held_out)
