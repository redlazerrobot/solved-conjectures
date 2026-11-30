"""Direct set unions, erasures and frequency counts for the projection theorems."""

from collections import Counter
from itertools import product
from random import Random


def subsets(mask):
    part = mask
    while True:
        yield part
        if not part:
            break
        part = (part - 1) & mask


def bits(mask):
    return [1 << i for i in range(mask.bit_length()) if mask & (1 << i)]


def margin(rows, point):
    return 2 * sum(bool(t & point) for t in rows) - len(rows)


def basis(values, ground):
    """Solve f(kept)=a+2b and f(erased)=a+b along each axis."""
    if not ground:
        return {0: values[0]}
    bit = ground & -ground
    rest = ground ^ bit
    fixed, free = {}, {}
    for s in subsets(rest):
        kept, erased = values[s], values[s | bit]
        fixed[s], free[s] = 2 * erased - kept, kept - erased
    result = basis(fixed, rest)
    result.update({u | bit: c for u, c in basis(free, rest).items()})
    return result


def common_lists(d, targets):
    """Produce fixed-shape interval lists (free bits, forced ones) for all tables."""
    proper = sorted(range(d), key=int.bit_count)  # d is a full bit mask
    singles = []
    for s in proper:
        y = (d ^ s) & -(d ^ s)
        parity = 1 + sum((u & ~s) == 0 for u, _ in singles)
        if (targets[0][s, y] - parity) % 2:
            singles.append((s, 0))

    tables = []
    for target in targets:
        coefficients = {}
        for y in bits(d):
            residual = {}
            for s in subsets(d ^ y):
                initial = -1 - sum(1 << (u & ~s).bit_count()
                                   for u, _ in singles if not u & y)
                difference = target[s, y] - initial
                assert difference % 2 == 0
                residual[s] = difference // 2
            coefficients[y] = basis(residual, d ^ y)
        tables.append(coefficients)

    lists = [singles.copy() for _ in tables]
    for y in bits(d):
        for u in subsets(d ^ y):
            cap = max(abs(t[y][u]) for t in tables)
            other = d ^ (u | y)
            for intervals, t in zip(lists, tables):
                c = t[y][u]
                for i in range(cap):
                    if i >= abs(c):  # opposite fixed signs, zero response
                        intervals.extend([(u, 0), (u, other | y)])
                    else:
                        value = y if c > 0 else 0
                        intervals.extend([(u, value), (u, other | value)])
    return lists


def interval(free, ones):
    return {ones | s for s in subsets(free)}


def coatom_family(d, entries):
    entries = entries + [(d, 0), (d, 0)]
    labels = [1 << (d.bit_length() + i) for i in range(len(entries))]
    top = sum(labels)
    rows = {0} | {top | s for s in subsets(d)}
    for h, (u, v) in zip(labels, entries):
        rows.update((top ^ h) | s for s in interval(u, v))
    return rows, labels


def check_closure(rows):
    assert 0 in rows
    assert all((a | b) in rows for a in rows for b in rows)


def check_tables():
    rng = Random(731)
    d = 7
    parity = {s: rng.randrange(2) for s in range(d)}
    # Include even targets, ties, negative values and nonmonotone changes.
    targets = [{(s, y): 2 * rng.randint(-3, 3) + parity[s]
                for s in range(d) for y in bits(d ^ s)} for _ in range(4)]
    reference = {}
    for target, entries in zip(targets, common_lists(d, targets)):
        rows, labels = coatom_family(d, entries)
        check_closure(rows)
        for s in range(d + 1):
            projected = {t & ~s for t in rows}
            counts = Counter(t & ~d for t in projected)
            assert counts == reference.setdefault(s, counts)
            for y in bits(d ^ s):
                assert margin(projected, y) == target[s, y]
            if s != d:
                assert all(margin(projected, h) > 0 for h in labels)
    return len(targets), len(reference)


def replaced_product(d, contexts, bottoms, locations, entries):
    assert len(locations) == len(entries) and not (bottoms & set(locations))
    changes = dict(zip(locations, entries))
    rows = set()
    for t in contexts:
        u, v = (0, 0) if t in bottoms else changes.get(t, (d, 0))
        rows.update(t | b for b in interval(u, v))
    return rows


def test_two_witnesses():
    # Two free intervals, plus three fixed copies of the full designated set.
    d, r = 3, 5
    z1 = 1 << 2
    ordinary1 = [z1 << i for i in range(1, r + 1)]
    first = {0} | {z1 | s for s in subsets(sum(ordinary1))}
    second = {t << (r + 1) for t in first}
    z2 = z1 << (r + 1)
    contexts = {a | b for a, b in product(first, second)}
    entries = [(1, 0), (2, 0)] + [(0, d)] * 3
    rows = replaced_product(d, contexts, {0, z1}, [z1 | i for i in ordinary1], entries)
    check_closure(rows)
    for s in range(d):
        projected = {t & ~s for t in rows}
        assert all(margin(projected, y) == (-1 if s == 0 else 0) for y in bits(d ^ s))
        assert {h for h in bits(max(contexts)) if margin(projected, h) >= 0} == {z1, z2}
    return len(rows)


def test_atom_padding():
    # A real base with margins of both signs, used to test the conditional
    # construction and its error bound without assuming any counterexample.
    d, k = 3, 4
    atoms = [1 << (2 + 2 * i) for i in range(k)]
    contexts = {sum(v) for v in product(*[(0, a, 3 * a) for a in atoms])}
    entries = [(1, 0), (2, 0), (0, d), (0, d)]
    rows = replaced_product(d, contexts, {0}, atoms, entries)
    check_closure(rows)
    for s in range(d):
        projected = {t & ~s for t in rows}
        q = 1 << (d ^ s).bit_count()
        for y in bits(d ^ s):
            assert margin(projected, y) == (-1 if s == 0 else 0)
        for h in bits(max(contexts)):
            original = q * margin(contexts, h)
            observed = margin(projected, h)
            assert abs(original - observed) <= (len(entries) + 1) * q
            assert observed * original > 0
    assert {t & ~d for t in rows} == contexts
    assert all(any((t ^ y) in rows for t in rows) for y in bits(max(rows)))
    return len(rows)


if __name__ == "__main__":
    count, deletions = check_tables()
    print(f"{count} exact tables on one common profile of {deletions} projection sizes")
    print(f"{test_two_witnesses()} rows in the two-outside-witness family")
    print(f"{test_atom_padding()} rows in the unconditional test of atom padding")
