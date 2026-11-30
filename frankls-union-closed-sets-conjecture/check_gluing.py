"""Direct counts for joins of union-closed families. Run with plain python3."""

from itertools import product

# Bit 0 denotes the common point. Bit positions for private points are disjoint.
SHARED = 1


def families_on_three_points():
    for selection in range(1 << 8):
        rows = frozenset(i for i in range(8) if selection & (1 << i))
        if 0 not in rows or 7 not in rows:
            continue
        if all(a | b in rows for a, b in product(rows, repeat=2)):
            yield rows


def join(left, right):
    return {a | b for a, b in product(left, right)}


def count_at(rows, point):
    return sum(bool(row & point) for row in rows)


def private_traces(rows):
    traces = {row & ~SHARED for row in rows}
    only_absent = {t for t in traces if t | SHARED not in rows}
    only_present = {t for t in traces if t not in rows}
    flexible = traces - only_absent - only_present
    return only_absent, only_present, flexible


def check_weights(left, right, joined):
    classes = private_traces(left)
    other = private_traces(right)
    a, b, c = map(len, other)
    n = a + b + c
    ground = max(left) & ~SHARED  # All fixtures contain their universe.
    weights = (n + c, n, n + a + c)
    for traces, weight in zip(classes, weights):
        for trace in traces:
            count = sum((row & ground) == trace for row in joined)
            assert count == weight


def check_general_pair(first, second):
    right = {(row & SHARED) | ((row & ~SHARED) << 2) for row in second}
    joined = join(first, right)
    a1, b1, c1 = map(len, private_traces(first))
    a2, b2, c2 = map(len, private_traces(right))
    with_x = (a1 + b1 + c1) * (a2 + b2 + c2) - a1 * a2
    without_x = (a1 + c1) * (a2 + c2)
    assert count_at(joined, SHARED) == with_x
    assert len(joined) == with_x + without_x
    check_weights(first, right, joined)
    check_weights(right, first, joined)


def check_marked_pair(first, second):
    left = {row << 1 for row in first}
    right = {row << 4 for row in second}
    left_marked = left | {max(left) | SHARED}
    right_marked = right | {max(right) | SHARED}
    joined = join(left_marked, right_marked)
    m, n = len(left), len(right)
    assert len(joined) == m * n + m + n - 1
    assert count_at(joined, SHARED) == m + n - 1
    assert 2 * count_at(joined, SHARED) < len(joined)
    for side, points, partner_size in ((left, (2, 4, 8), n),
                                       (right, (16, 32, 64), m)):
        for point in points:
            local = count_at(side, point)
            observed = count_at(joined, point)
            assert observed == (partner_size + 1) * local + partner_size - 1
            assert (2 * local >= len(side)) == (2 * observed >= len(joined))


def main():
    families = list(families_on_three_points())
    for first, second in product(families, repeat=2):
        check_general_pair(first, second)
        check_marked_pair(first, second)
    print(f"{len(families)} families; {len(families)**2} ordered pairs per construction")

    # Two copies of the chain with private ground sets {a,b} and {c,d}.
    left = {0, 2, 6, 7}
    right = {0, 8, 24, 25}
    joined = join(left, right)
    assert len(joined) == 14 and count_at(left, 4) == 2
    assert [count_at(joined, point) for point in (2, 4, SHARED)] == [10, 6, 5]
    print("chain fixture: a = 10, b = 6, shared = 5, total = 14")


if __name__ == "__main__":
    main()
