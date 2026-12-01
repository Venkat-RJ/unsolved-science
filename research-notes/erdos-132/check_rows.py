"""Exact regression check for the clipped count in SupportingLine.md."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
from random import Random


def check_configuration(points):
    rows = defaultdict(list)
    for x, y in points:
        rows[y].append(x)
    m = max(map(len, rows.values()))
    if m < 2:
        return 0

    tests = 0
    for h, anchors in rows.items():
        if len(anchors) != m:
            continue
        retained = {}
        for y, row in sorted(rows.items()):
            height = abs(y - h)
            if len(row) > len(retained.get(height, [])):
                retained[height] = row

        counts = [
            Counter((a - x) ** 2 + height**2 for a in anchors for x in row)
            for height, row in retained.items()
        ]
        total = sum(map(len, retained.values()))
        distinct = len(set().union(*counts))
        cross = 2 * sum(
            sum(value * right[d] for d, value in left.items())
            for left, right in combinations(counts, 2)
        )
        assert 2 * total >= len(points) + m
        for t in range(1, m // 2 + 1):
            cap = 2 * t
            for row, histogram in zip(retained.values(), counts):
                lower = (1 - Fraction(t, 2 * m)) * len(row)
                clipped = sum(min(w, cap) for w in histogram.values())
                assert Fraction(clipped, cap) >= lower
            lower = (1 - Fraction(t, 2 * m)) * total - Fraction(cross, 8 * t**2)
            assert distinct >= lower
            tests += 1
    return tests


def check_two_anchors(rows, t):
    # The two bounds count distances including zero on this finite input.
    maximum = max(map(len, rows.values()))
    assert 1 <= t and 6 * t <= maximum
    n = sum(map(len, rows.values()))
    heavy = {y: row for y, row in rows.items() if 3 * len(row) >= maximum}
    heavy_points = sum(map(len, heavy.values()))

    def clipped_mass(anchor, selected):
        cap = 2 * t
        total = 0
        counts = []
        for y, row in selected.items():
            histogram = Counter(
                (x - a) ** 2 + (y - anchor) ** 2
                for a in rows[anchor] for x in row
            )
            counts.append(histogram)
            total += sum(min(cap, v) for v in histogram.values())
        mass = Fraction(total, cap)
        pair_overlap = sum(
            sum(left[d] * right[d] for d in left) for left, right in combinations(counts, 2)
        )
        distinct = len(set().union(*counts))
        assert distinct >= mass - Fraction(pair_overlap, cap**2)
        return mass

    anchor = max(rows, key=lambda y: len(rows[y]))
    by_height = {}
    for y in rows:
        height = abs(y - anchor)
        if height not in by_height or len(rows[y]) > len(rows[by_height[height]]):
            by_height[height] = y
    selected = {y: rows[y] for y in by_height.values()}
    first = clipped_mass(anchor, selected)
    assert first >= n - Fraction(heavy_points, 2) - Fraction(3 * n * t, maximum)
    second = clipped_mass(max(heavy), heavy)
    assert second >= Fraction(2 * heavy_points, 3) - Fraction(len(heavy) * t, 2)


if __name__ == "__main__":
    configurations = 0
    inequalities = 0
    for xs, ys in [((0, 1, 2, 3), (-1, 0, 1)), ((-4, -1, 2, 8), (-3, 0, 5))]:
        grid = [(x, y) for y in ys for x in xs]
        for size in range(1, len(grid) + 1):
            for points in combinations(grid, size):
                inequalities += check_configuration(points)
                configurations += 1
    print(f"{configurations} point sets, {inequalities} anchor and cap choices passed.")

    rng = Random(132)
    two_anchor_tests = 0
    for _ in range(300):
        width = rng.randrange(12, 30)
        rows = {0: list(range(width))}
        for y in range(-5, 6):
            if y:
                rows[y] = rng.sample(range(-width, 2 * width), rng.randint(1, width))
        for t in range(1, width // 6 + 1):
            check_two_anchors(rows, t)
            two_anchor_tests += 1
    print(f"{two_anchor_tests} two-anchor checks passed on 300 further point sets.")
