"""Reconcile the proposed A352923 extension with both saved enumerations."""
import csv
from pathlib import Path

from audit import profiles


def check():
    if not __debug__:
        raise RuntimeError("Run without -O so the enumeration checks are enabled.")
    trie, _, _, _, bracket, _, _ = profiles("b")
    path = Path(__file__).with_name("A352923-extension-check.tsv")
    with path.open(encoding="utf-8-sig", newline="") as source:
        reader = csv.reader(source, delimiter="\t")
        assert next(reader) == ["n", "s", "m", "p", "r"]
        rows = [tuple(map(int, row)) for row in reader]
    assert [row[0] for row in rows] == list(range(19, 31))
    for n, s, m, p, r in rows:
        for records in (trie, bracket):
            data = records[n]
            assert (data["s"], data["m"], data["p"]) == (s, m, p), n
        assert r == max(m, p), n
    print("Both scans agree with all 12 rows for n = 19 through 30.")
    print(", ".join(str(row[-1]) for row in rows))


if __name__ == "__main__":
    check()
