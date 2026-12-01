"""Enumerate small point sets and test the direction bound using unordered pairs."""

from collections import Counter, defaultdict
from itertools import combinations, product


def check(points):
    counts = Counter()
    directions = defaultdict(set)
    for (x, y), (u, v) in combinations(points, 2):
        dx, dy = u - x, v - y
        if dx < 0 or (dx == 0 and dy < 0):
            dx, dy = -dx, -dy
        squared = dx * dx + dy * dy
        counts[squared] += 1
        # At fixed length, the sign-normalized vector identifies the direction.
        directions[squared].add((dx, dy))

    n = len(points)
    h = max(map(len, directions.values()))
    rare = sum(m <= n for m in counts.values())
    heavy = [d for d, m in counts.items() if m > n]
    if heavy:
        largest = max(heavy)
        # Test the stronger statement counting only lengths above this distance.
        longer = sum(d > largest for d in counts)
        required_starts = (counts[largest] + h - 1) // h
        assert h * longer >= required_starts - 1, (points, largest, longer)
    else:
        assert h * rare >= n - 1, (points, rare)
    return bool(heavy)


if __name__ == "__main__":
    checks = Counter()
    for rows, columns in [(1, 12), (2, 6), (3, 4)]:
        grid = list(product(range(rows), range(columns)))
        for size in range(2, len(grid) + 1):
            for points in combinations(grid, size):
                checks[check(points)] += 1
    print(f"{sum(checks.values())} subsets: {checks[True]} with a heavy length, "
          f"{checks[False]} with every length rare")
