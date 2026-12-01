#!/usr/bin/env bash
# Reproduce every check in docs/spectral-corridor/.  Pure Python 3, exact arithmetic,
# no third-party packages, no network, no writes.
set -u
cd "$(dirname "$0")"
total=0; failed=0
for f in corridor1.py ou_alignment2.py three_node3.py; do
  echo "=============================================================="
  echo "  $f"
  echo "=============================================================="
  if out=$(timeout 1800 python3 -u "$f" 2>&1); then
    echo "$out"
    n=$(printf '%s\n' "$out" | grep -c '^PASS  ' || true)
    total=$((total+n))
  else
    echo "$out"; failed=$((failed+1))
  fi
  echo
done
echo "=============================================================="
if [ "$failed" -eq 0 ]; then
  echo "ALL SECTIONS: $total / $total checks passed"
else
  echo "FAILURES in $failed script(s); $total checks passed before the failure"
  exit 1
fi
