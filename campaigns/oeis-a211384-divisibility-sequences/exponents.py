"""Recheck the arithmetic in the exponent comparison from verification.csv.

Uses only the finite hypotheses, never extrapolates the recurrence.
"""
from csv import DictReader
from pathlib import Path


def main():
    if not __debug__:
        raise ValueError("assertions required")
    with Path(__file__).with_name("verification.csv").open() as data:
        rows = list(DictReader(data))
    B = 100_000_000
    assert [int(row["end"]) for row in rows] == list(range(100_000, B+1, 100_000))
    bits = {int(row["end"]): int(row["bits"]) for row in rows}
    assert bits[B] == 9217
    assert all(row["prime_powers"] == "[]" for row in rows[1:])
    assert rows[0]["prime_powers"] == "[[3,2,2],[13,5,2],[19,11,2]]"
    assert all(row["square_hits"] == "[]" for row in rows)
    assert rows[0]["jumps"] == "[10,25]" and all(row["jumps"] == "[]" for row in rows[1:])
    print("C bits h C^2 min_t_composite C*B min_t_mixed")
    for C, h in [(100_000,32), (1_000_000,10), (4_100_000,5),
                 (6_000_000,4), (11_000_000,3), (25_500_000,2)]:
        assert h == (bits[B]-1)//bits[C]
        assert ((1 << bits[C])-1)**h < 1 << (bits[B]-1)
        print(C, bits[C], h, C*C, h+1, C*B, h+2)


if __name__ == "__main__":
    main()
