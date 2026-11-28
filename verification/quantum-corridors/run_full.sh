#!/usr/bin/env bash
# Full reproduction for docs/quantum-corridors/.
#
#   stage 1  the quick check                                      ~20 s
#   stage 2  the anisotropy sweeps and the measurement-axis switch ~2 min
#   stage 3  REGENERATE the Ising curves from scratch              ~8 min
#
# Stage 3 overwrites data/ising_curves_N{6,8,10,12}.csv by re-running exact
# diagonalisation and the exact 4^N Pauli spectrum.  Pass --with-ising to include
# it; by default it is skipped and the archived tables are used.
set -u
cd "$(dirname "$0")"
./run_quick.sh || exit 1
echo
echo "################ stage 2: anisotropy"
python3 -u dimer_edges.py 0.0 0.25 0.5 0.75 1.0 1.25 1.5 2.0 3.0 5.0
python3 -u dimer_solver.py 0.8 0.9 1.0 1.1 1.2 1.5
python3 -u dimer_directions.py
if [ "${1:-}" = "--with-ising" ]; then
  echo
  echo "################ stage 3: regenerating the Ising curves (about 8 minutes)"
  python3 -u ising_generate.py 6 8 10
  python3 -u ising_generate.py 12
  for n in 6 8 10 12; do mv -f "curves_N$n.csv" "data/ising_curves_N$n.csv"; done
  python3 -u ising_analyse.py
else
  echo
  echo "stage 3 skipped (archived Ising tables used); pass --with-ising to regenerate"
fi
