"""Replay the additional examples on the original, locally reviewed implementations."""
from copy import deepcopy
from itertools import product
from pathlib import Path
from random import Random
from runpy import run_path

ROOT = Path(__file__).resolve().parent
if not __debug__:
    raise SystemExit("Assertions must be enabled")
spec = run_path(str(ROOT / "tests/cases.py"))
versions = [run_path(str(ROOT / label / "engine.py"))["solve"]
            for label in ("trial/output", "solution")]


def verify(x, expected):
    for solve in versions:
        arg = deepcopy(x)
        actual = solve(arg)
        assert arg == x and repr(actual) == repr(expected), (x, actual, expected)


def placements():
    # If the first row has 0 height it persists into the second row.
    count = 0
    for width in range(1, 10):
        for heights in product([0, 1], repeat=width):
            first = [[h, 1] for h in heights]
            for need in range(1, width + 1):
                x = [width, [[first, [[1, need], [1, 1]]]]]
                free = ''.join(str(v) for v in heights)
                col = free.find('1' * need)
                next_start = col + need if col >= 0 else 0
                last = free.find('1', next_start)
                expected = [[j, 1 if h else 2] for j, h in enumerate(heights)]
                expected += [[c, int(c >= 0)] for c in (col, last)]
                assert spec["oracle"](x) == expected
                verify(x, expected)
                count += 1
    assert count == 8194
    print("two-row inputs:", count, "both versions and oracle agree")


def transformed():
    rng = Random(3222561)
    for _ in range(500):
        raw = spec["sample"](rng)
        other = spec["relation"](deepcopy(raw))
        expected = spec["oracle"](raw)
        assert expected == spec["oracle"](other)
        verify(raw, expected)
        verify(other, expected)
    print("seed 3222561: 500 pairs, 2000 comparisons, no input changes")


def limits():
    # Empty rows advance expiry. A new group starts without prior reservations.
    table = [4096, [[[[99998,4096]]] + [[] for _ in range(99997)] +
                    [[[0,4096]]], [[[1,4096]]]]]
    verify(table, [[0,99998],[0,1],[0,1]])
    # Largest column count, 100000 cells, persistent full-width occupancy.
    rows = [[[0,4096]]] + [[[1,1]] for _ in range(99999)]
    verify([4096,[rows]], [[0,100000]] + [[-1,0]] * 99999)
    print("limits: 4096 columns, 100000 rows, expiry, group reset and full occupancy OK")


if __name__ == "__main__":
    placements()
    transformed()
    limits()

