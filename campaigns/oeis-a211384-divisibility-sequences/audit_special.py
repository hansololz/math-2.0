"""Replay the blocks used in the three sparse term archives.

Requires the paired-pass scratch files, libraries and a UTC deadline.
"""
from datetime import datetime, timezone
from json import loads
from sys import argv

from check_prime_periods import HERE, LIMIT, B, rebuild


def selected():
    terms = {}
    for name in ('special', 'binary', 'smooth-upper'):
        doc = loads((HERE/(name+'.json')).read_text())
        if name == 'special':
            assert doc['end'] == LIMIT*B
            doc = doc['values']
        for key, x in doc.items():
            n = int(key)
            assert 1 <= n <= LIMIT*B and int(x, 16) > 0
            assert terms.setdefault(n, int(x, 16)) == int(x, 16)
    assert len(terms) == 25
    # No period condition is being tested. Only n and the value are used.
    return [(None, None, n, hex(x)) for n, x in sorted(terms.items())]


if __name__ == '__main__':
    if not __debug__ or len(argv) != 2:
        raise ValueError('enable assertions and specify a UTC cutoff')
    until = datetime.fromisoformat(argv[1])
    if until.tzinfo is None or until <= datetime.now(timezone.utc):
        raise ValueError('supply a future UTC timestamp')
    rebuild(selected(), until)
