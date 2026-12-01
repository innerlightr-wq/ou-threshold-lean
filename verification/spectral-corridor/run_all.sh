#!/usr/bin/env bash
# Reproduce every check in docs/spectral-corridor/. Pure Python 3; exact checks
# and explicitly labelled approximate sanity checks; no third-party packages,
# no network, no writes.
set -u
cd "$(dirname "$0")"
total=0; exact=0; approximate=0; failed=0
for f in corridor1.py ou_alignment2.py three_node3.py; do
  echo "=============================================================="
  echo "  $f"
  echo "=============================================================="
  if out=$(timeout 1800 python3 -u "$f" 2>&1); then
    :
  else
    failed=$((failed+1))
  fi
  echo "$out"
  n=$(printf '%s\n' "$out" | grep -c '^PASS  ' || true)
  a=$(printf '%s\n' "$out" | grep -c '^PASS  APPROX: ' || true)
  total=$((total+n))
  exact=$((exact+n-a))
  approximate=$((approximate+a))
  echo "CHECK TYPES: $((n-a)) exact; $a approximate"
  echo
done
echo "=============================================================="
if [ "$failed" -eq 0 ]; then
  echo "ALL SECTIONS: $total / $total checks passed ($exact exact; $approximate approximate)"
else
  echo "FAILURES in $failed script(s); $total checks passed ($exact exact; $approximate approximate)"
  exit 1
fi
