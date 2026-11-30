"""Exact certificates or explicit partner profiles for a chosen witness pool.

Points are single-bit masks and bit 0 is the shared point. Run from this
directory with python3 check_witnesses.py.
"""

from itertools import combinations, product
from math import gcd

from check_gluing import SHARED, count_at, families_on_three_points, join, private_traces


def dot(left, right):
    return sum(x * y for x, y in zip(left, right))


def cross(v, w):
    return (v[1] * w[2] - v[2] * w[1],
            v[2] * w[0] - v[0] * w[2],
            v[0] * w[1] - v[1] * w[0])


def margins(left, candidates):
    classes = private_traces(left)
    a, b, c = map(len, classes)
    result = {}
    for point in candidates:
        if point == SHARED:
            result[point] = (b - a, a + b + c, b)
        else:
            s, t, u = (2 * count_at(traces, point) - len(traces) for traces in classes)
            result[point] = (s + t + 2 * u, s + t + u, 2 * s + t + 2 * u)
    return result


def certifies(weights, rows):
    return all(sum(weight * rows[point][j] for point, weight in weights.items()) >= 0
               for j in range(3))


def find_weights(rows):
    for point, row in rows.items():
        if min(row) >= 0:
            return {point: 1}

    # A feasible interval of two-point mixtures has an endpoint where a
    # column margin vanishes, since neither point works alone.
    for first, second in combinations(rows, 2):
        for v, w in zip(rows[first], rows[second]):
            if v * w >= 0:
                continue
            scale = gcd(abs(v), abs(w))
            weights = {first: abs(w) // scale, second: abs(v) // scale}
            if certifies(weights, rows):
                return weights

    # If no pair suffices, a feasible triangle of weights has a vertex at
    # the intersection of two column equalities in its interior.
    for points in combinations(rows, 3):
        columns = list(zip(*(rows[p] for p in points)))
        for a, b in combinations(columns, 2):
            w = cross(a, b)
            if max(w) < 0:
                w = tuple(-x for x in w)
            if min(w) <= 0:
                continue
            scale = gcd(gcd(w[0], w[1]), w[2])
            weights = dict(zip(points, (x // scale for x in w)))
            if certifies(weights, rows):
                return weights
    return None


def defeating_profile(rows):
    # At a vertex of z >= 1 and -M z >= 1, three row normals are tight.
    normals = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    normals += [tuple(-x for x in row) for row in rows.values()]
    for a, b, c in combinations(normals, 3):
        det = dot(a, cross(b, c))
        if not det:
            continue
        numerator = tuple(sum(xs) for xs in zip(cross(b, c), cross(c, a), cross(a, b)))
        z = numerator if det > 0 else tuple(-x for x in numerator)
        if all(dot(normal, z) >= abs(det) for normal in normals):
            scale = gcd(gcd(z[0], z[1]), z[2])
            return tuple(x // scale for x in z)
    raise AssertionError("neither a certificate nor a strict separator")


def nested_partner(profile, first_private_bit):
    absent, present, flexible = profile
    assert absent >= 1 and present + flexible >= 1
    trace = 0
    rows = set()
    for i in range(absent + present + flexible):
        if i < absent or i >= absent + present:
            rows.add(trace)
        if i >= absent:
            rows.add(trace | SHARED)
        trace |= 1 << (first_private_bit + i)
    return rows


def check_pool(left, candidates, partners):
    rows = margins(left, candidates)
    weights = find_weights(rows)
    if weights is None:
        profile = defeating_profile(rows)
        n = sum(map(len, private_traces(left)))
        assert sum(profile) <= 72 * n * n
        partner = nested_partner(profile, max(left).bit_length())
        assert all(a | b in partner for a, b in product(partner, repeat=2))
        assert tuple(map(len, private_traces(partner))) == profile
        joined = join(left, partner)
        assert all(2 * count_at(joined, p) < len(joined) for p in candidates)
        return False

    assert 1 <= len(weights) <= 3 and all(w > 0 for w in weights.values())
    assert certifies(weights, rows)
    for partner in partners:
        joined = join(left, partner)
        assert any(2 * count_at(joined, p) >= len(joined) for p in candidates)
    return True


def main():
    families = list(families_on_three_points())
    partners = [{(r & SHARED) | ((r & ~SHARED) << 2) for r in f} for f in families]
    success = failure = 0
    for left in families:
        for mask in range(1, 8):
            points = [p for p in (1, 2, 4) if p & mask]
            if check_pool(left, points, partners):
                success += 1
            else:
                failure += 1
    print(f"{success} certified pools; {failure} pools defeated by a constructed partner")

    left = {0, 2, 6, 7, 15}
    rows = margins(left, (1, 4))
    assert rows == {1: (-1, 4, 1), 4: (1, 0, -1)}
    assert find_weights(rows) == {1: 1, 4: 1}
    for profile, expected in [((2, 0, 1), (-1, 1)), ((1, 0, 2), (1, -1))]:
        joined = join(left, nested_partner(profile, 4))
        assert tuple(2 * count_at(joined, p) - len(joined) for p in (1, 4)) == expected

    # Unit check of the three-positive-weight branch on an abstract game.
    # These rows are not asserted to be the margins of a union-closed family.
    game = {1: (2, -1, -1), 2: (-1, 2, -1), 4: (-1, -1, 2)}
    assert find_weights(game) == {1: 1, 2: 1, 4: 1}
    print("mixed-witness fixture and three-weight linear algebra checked")


if __name__ == "__main__":
    main()
