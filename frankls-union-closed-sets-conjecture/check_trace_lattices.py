"""Compare the marked-lattice arguments with actual families and direct joins."""

from itertools import combinations, product

from check_gluing import SHARED, count_at, families_on_three_points, join, private_traces


def sub(a, b):
    return a | b == b


def closed_families(width):
    # Enumerate all subfamilies containing the bottom and full ground set.
    top = (1 << width) - 1
    for selection in range(1 << (top - 1)):
        rows = {0, top}
        rows.update(i for i in range(1, top) if selection & (1 << (i - 1)))
        if all(a | b in rows for a, b in product(rows, repeat=2)):
            yield rows


def inspect(left):
    absent, required, flexible = private_traces(left)
    traces = absent | required | flexible
    marked = required | flexible
    unmarked = absent | flexible
    assert all(v in marked for t in marked for v in traces if sub(t, v))
    assert all(t | u in unmarked for t, u in product(unmarked, repeat=2))
    ideals = {q: {t for t in traces if sub(t, q)} for q in traces}
    mandatory = []
    for q in sorted(traces):
        above = {s for s in traces if s != q and sub(q, s)}
        covers = {s for s in above if not (above & (ideals[s] - {s}))}
        if len(covers) == 1:
            mandatory.append(q)

    # Recover the largest trace omitting each concrete private point.
    coordinates = {}
    for j in range(1, max(left).bit_length()):
        point = 1 << j
        missing = {t for t in traces if not t & point}
        q = max(missing)
        assert missing == ideals[q]
        coordinates.setdefault(q, point)
    assert set(mandatory) <= coordinates.keys()

    def encode(t):
        return sum(1 << (i + 1) for i, q in enumerate(mandatory) if t not in ideals[q])

    canonical = {t: encode(t) for t in traces}
    assert len(set(canonical.values())) == len(traces)
    assert all(encode(s | t) == encode(s) | encode(t) for s, t in product(traces, repeat=2))
    reduced = {encode(t) for t in unmarked} | {encode(t) | SHARED for t in marked}
    assert len(left) == len(reduced)
    assert all(a | b in reduced for a, b in product(reduced, repeat=2))

    singletons = [q for i, q in enumerate(mandatory) if 1 << (i + 1) in canonical.values()]
    # Use the distributive identity independently of the representation theorem.
    def meet(s, t):
        return max(ideals[s] & ideals[t])

    distributive = all(meet(s, t | u) == meet(s, t) | meet(s, u)
                       for s, t, u in product(traces, repeat=3))
    assert not distributive or len(traces) == 1 or singletons
    pairs = list(combinations(mandatory, 2))
    certified = [(q, r) for q, r in pairs
                 if len(traces - ideals[q] - ideals[r]) >= 2 * len(ideals[q] & ideals[r])]
    disjoint_above_bottom = any(meet(q, r) == 0 for q, r in pairs)
    small = {t for t in traces if 1 <= canonical[t].bit_count() <= 2}
    uncovered = {t for t in traces if not any(sub(s, t) for s in small)}
    marker_test = len(small) >= len(uncovered)
    if marker_test and not (small & unmarked):
        assert len(required) >= len(absent)
    return coordinates, ideals, mandatory, singletons, certified, disjoint_above_bottom, marker_test


def main():
    partners = []
    for rows in families_on_three_points():
        right = {(row & SHARED) | ((row & ~SHARED) << 3) for row in rows}
        partners.append((right, tuple(map(len, private_traces(right)))))
    total = nondistributive_example = side_count = 0
    for left in closed_families(4):
        side_count += 1
        coordinates, ideals, mandatory, singles, pairs, corollary, marker_test = inspect(left)
        classes = private_traces(left)
        for right, profile in partners:
            rows = join(left, right)
            a, b, c = profile
            n = a + b + c
            weights = dict()
            for group, value in zip(classes, (n + c, n, n + a + c)):
                weights.update(dict.fromkeys(group, value))
            assert len(rows) == sum(weights.values())
            margins = {}
            for q, point in coordinates.items():
                margin = 2 * count_at(rows, point) - len(rows)
                assert margin == len(rows) - 2 * sum(weights[t] for t in ideals[q])
                margins[q] = margin
            shared = 2 * count_at(rows, SHARED) - len(rows)
            assert all(max(shared, margins[q]) >= 0 for q in singles)
            assert all(max(margins[q], margins[r]) >= 0 for q, r in pairs)
            if corollary or marker_test:
                assert max([shared] + [margins[q] for q in mandatory]) >= 0
            if set(weights) == {0, 6, 10, 12, 14}:
                assert corollary and not singles and pairs
                nondistributive_example += 1
            total += 1
    # A six-point private trace lattice caught by the marker test alone.
    cube = {t << 1 for t in range(64) if t == 0 or t.bit_count() >= 2}
    for left in ({0} | {t | SHARED for t in cube if t},
                 cube | {t | SHARED for t in cube if (t & 6) == 6}):
        coordinates, _, mandatory, singles, pairs, corollary, marker_test = inspect(left)
        assert marker_test and not singles and not pairs and not corollary
        for right, _ in partners:
            shifted = {(r & SHARED) | ((r & ~SHARED) << 3) for r in right}
            rows = join(left, shifted)
            points = [SHARED] + [coordinates[q] for q in mandatory]
            assert any(2 * count_at(rows, p) >= len(rows) for p in points)
    assert nondistributive_example
    print(f"{side_count} marked families, {total} direct joins, "
          f"{nondistributive_example} joins with the three-atom diamond; 90 extra marker-test joins")


if __name__ == "__main__":
    main()
