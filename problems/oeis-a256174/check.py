"""Check the algebra behind the short-return goal. No exhaustive search."""
from fractions import Fraction

from sympy import Matrix, cancel, symbols


def check_runs(N, runs, expected):
    # The reduction lists runs in reverse chronological order.
    folded = 1
    pair = Matrix([1, 1])
    for r in reversed(runs):
        folded = 1 / folded + r / N
        pair = Matrix([[r, N], [N, 0]]) * pair
    if cancel(folded - pair[0] / pair[1]) != 0:
        raise ValueError(f"Fold mismatch for {runs}")
    if (pair[0] - pair[1] - expected).expand() != 0:
        raise ValueError(f"Numerator mismatch for {runs}")


def main():
    N, a, c, s, x, y = symbols("N a c s x y", positive=True)
    check_runs(N, [a], a)
    check_runs(N, [s, s], s**2)
    check_runs(N, [a, a + c, c], (a + c) * (N * (a - c) + a * c))
    check_runs(N, [s-y, x, y, s-x],
               (s**2 - 2*x*y)*N**2 + x*y*(x-y)*N + x*y*(s-x)*(s-y))
    print("Symbolic folds and numerator differences agree for 1 to 4 runs.")
    for b in range(1, 21):
        step = Fraction(1, b * (b + 1))
        z = Fraction(1)
        for _ in range(b + 1):
            z += step
        z = 1 / z
        for _ in range(b):
            z += step
        if z != 1:
            raise ValueError(f"Upper-bound construction failed at b={b}")
    print("Return construction checked for b=1..20. Minimality remains open.")


if __name__ == "__main__":
    main()
