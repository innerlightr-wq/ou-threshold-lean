#!/usr/bin/env bash
# The Theorem 5.3 two-parity timing benchmark for docs/quantum-corridors/CONJUGACY-SPIN.md.
#
# Runtime: about 25 s.  Requires numpy, scipy, sympy, and the read-only arithmetic
# dependency, pinned:
#
#   git clone https://github.com/innerlightr-wq/number-theory
#   git -C number-theory checkout d840820ed4722ad7599b97370facdd549edb6b97
#   NTLIB_ROOT=$PWD/number-theory ./run_theorem53.sh
#
# lib/ntlib at that commit is byte-identical to b67d8f2538d9e3c3579ffdc5d4e77bd95e710d04.
# Nothing here writes to that checkout.
set -u
cd "$(dirname "$0")"
if [ -z "${NTLIB_ROOT:-}" ]; then
  echo "set NTLIB_ROOT to a checkout of https://github.com/innerlightr-wq/number-theory" >&2
  exit 2
fi
PY="${PY:-python3}"
FROZEN=../../docs/quantum-corridors/records/theorem53-PREDICTIONS-frozen.md

echo "################ dependency: the arithmetic library's own tests"
"$PY" -u "$NTLIB_ROOT/lib/tests/test_ntlib.py" > ntlib_tests.out 2>&1 || {
  cat ntlib_tests.out; echo "RUNNER: the dependency's tests failed"; exit 1; }
echo "$(grep -c '  PASS  ' ntlib_tests.out) checks passed in the dependency (not counted below)"
rm -f ntlib_tests.out

total=0; pass=0
for f in theorem53_predict.py theorem53_verify_words.py theorem53_spins.py; do
  echo; echo "################ $f"
  out=$(timeout 900 "$PY" -u "$f" 2>&1) || { echo "$out"; echo "RUNNER: $f exited nonzero"; exit 1; }
  echo "$out"
  p=$(printf '%s\n' "$out" | grep -c '^PASS  ')
  fl=$(printf '%s\n' "$out" | grep -c '^FAIL  ')
  total=$((total+p+fl)); pass=$((pass+p))
  if [ "$fl" -ne 0 ]; then echo "RUNNER: $f has $fl failing checks"; exit 1; fi
  if [ "$f" = "theorem53_predict.py" ]; then
    diff -u "$FROZEN" predictions.md || { echo "RUNNER: the frozen prediction table changed"; exit 1; }
    echo "frozen prediction table reproduced byte for byte"
  fi
done
echo
echo "========================================================================"
echo "THEOREM 5.3 BENCHMARK: $pass / $total checks passed"
echo "========================================================================"
