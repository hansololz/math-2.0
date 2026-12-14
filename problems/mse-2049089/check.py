"""Check an integer packing. No argument selects a known partial control only."""
import argparse
import csv
from itertools import combinations
from pathlib import Path

BOARD = 138
SIDES = set(range(1, 39))


def read_layout(path):
    layout = {}
    with path.open(encoding="utf-8-sig", newline="") as f:
        rows = csv.reader(f)
        if next(rows, None) != ["side", "x", "y"]:
            raise ValueError("Expected CSV header side,x,y")
        for row in rows:
            side, x, y = map(int, row)
            if side in layout:
                raise ValueError(f"Duplicate side {side}")
            layout[side] = (x, y)
    return layout


def check(layout, required):
    if set(layout) != required:
        raise ValueError(f"Missing {sorted(required-set(layout))}, extra {sorted(set(layout)-required)}")
    for s, (x, y) in layout.items():
        if not (0 <= x <= BOARD-s and 0 <= y <= BOARD-s):
            raise ValueError(f"Side {s} outside the board")
    for (s, (x, y)), (t, (u, v)) in combinations(layout.items(), 2):
        if not (x+s <= u or u+t <= x or y+s <= v or v+t <= y):
            raise ValueError(f"Overlap between sides {s} and {t}")
    return BOARD**2 - sum(s*s for s in layout)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("candidate", nargs="?", type=Path, help="CSV containing all 38 squares")
    candidate = parser.parse_args().candidate
    try:
        if candidate is None:
            control = read_layout(Path(__file__).with_name("volcase-37.csv"))
            area = check(control, SIDES - {11})
            print(f"Partial control only: 37 squares, missing side 11, {area} unused units.")
        else:
            area = check(read_layout(candidate), SIDES)
            print(f"Valid 38-square integer witness, {area} unused units. Lean proof pending.")
    except (ValueError, OSError, csv.Error) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
