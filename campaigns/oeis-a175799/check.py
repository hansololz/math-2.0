"""Smoke test for the -1 screen. The short digit fixture is not a pi certificate."""


def at_minus_one(digits):
    """Yield n, P_n(-1), P'_n(-1) in increasing coefficient order."""
    value = derivative = 0
    for n, digit in enumerate(digits):
        signed = int(digit) * (-1 if n % 2 else 1)
        value += signed
        derivative -= n * signed
        yield n, value, derivative


def main():
    # Compare 1+x with (1+x)^2 to distinguish simple and repeated roots.
    assert list(at_minus_one("11"))[-1] == (1, 0, 1)
    assert list(at_minus_one("121"))[-1] == (2, 0, 0)
    fixture = "314159265358979323846264338327950"
    rows = list(at_minus_one(fixture))
    for n, value, derivative in rows:
        # Independent Horner evaluation with the derivative update first.
        p = dp = 0
        for digit in reversed(fixture[: n + 1]):
            dp, p = p - dp, int(digit) - p
        assert (value, derivative) == (p, dp)
    assert rows[32][1:] == rows[31][1:]
    print("Controls passed. Horner agrees for fixture indices 0 through 32.")
    print("This checks the implementation only. No certified pi search ran.")


if __name__ == "__main__":
    main()
