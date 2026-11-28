#!/usr/bin/env bash
# Quick check for docs/quantum-corridors/.  Regenerates every headline number from
# archived data and from closed forms; nothing expensive is recomputed.
# Runtime: about 20 s.  Requires numpy, scipy, sympy, mpmath.
set -u
cd "$(dirname "$0")"
total=0; pass=0
for f in ou_control.py ising_analyse.py edge_procedure.py thales_map.py dimer_checks.py; do
  echo "################ $f"
  out=$(timeout 900 python3 -u "$f" 2>&1) || { echo "$out"; echo "RUNNER: $f exited nonzero"; exit 1; }
  echo "$out"
  p=$(printf '%s\n' "$out" | grep -c '^PASS  ')
  fl=$(printf '%s\n' "$out" | grep -c '^FAIL  ')
  total=$((total+p+fl)); pass=$((pass+p))
  if [ "$fl" -ne 0 ]; then echo "RUNNER: $f has $fl failing checks"; exit 1; fi
done
echo
echo "========================================================================"
echo "QUICK CHECK: $pass / $total checks passed"
echo "========================================================================"
