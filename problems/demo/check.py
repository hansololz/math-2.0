
from z3 import Int, Solver, unsat

# Check the first 1000 cases and a separate exhaustive parity split.
assert all(n * (n + 1) % 2 == 0 for n in range(1000))
r = Int("r")
solver = Solver()
solver.add(r >= 0, r <= 1, (r * (r + 1)) % 2 != 0)
assert solver.check() == unsat
print("Passed 1000 cases and both residues modulo 2.")
