"""Which measurement directions are optimal, and does the optimum switch at Delta = 1?

Reports, at each Delta and at that Delta's own CHSH edge temperature, the optimal
Bloch vectors found numerically and the two competing Horodecki branches.
"""
import numpy as np
import dimer_solver as d
import dimer_edges as ea

print("%-6s %10s %10s %10s %9s %9s %-28s" %
      ("Delta", "T_edge", "8c^2", "4c^2+Tzz^2", "B_num", "B_horod", "optimal b, b' (|z| share)"))
for D in (0.8, 0.9, 0.99, 1.0, 1.01, 1.1, 1.2, 1.5):
    _, T = ea.edge(ea.chsh_eq, D, 2.4)
    rho = d.gibbs(T, D)
    T3 = d.correlation_matrix(rho)
    txx, tzz = T3[0, 0], T3[2, 2]
    br_perp = 2*txx**2
    br_mixed = txx**2 + tzz**2
    B, dirs = d.chsh_numeric(rho, restarts=60, seed=3)
    bz = abs(dirs["b"][2]); bpz = abs(dirs["bp"][2])
    print("%-6.2f %10.6f %10.6f %10.6f %9.6f %9.6f   |b_z|=%.3f |b'_z|=%.3f  -> %s" %
          (D, T, br_perp, br_mixed, B, d.chsh_horodecki(rho), bz, bpz,
           "z + transverse" if br_mixed > br_perp + 1e-12 else
           ("two transverse" if br_perp > br_mixed + 1e-12 else "degenerate")))
