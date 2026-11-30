"""Check the explicit counterexample to Pfaltz's Proposition 3.4(a)."""

from collections import Counter
from itertools import product

EMPTY = frozenset()
MARKED = frozenset("xyz")


def family():
    factors = []
    for mark in sorted(MARKED):
        block = frozenset(f"{mark}{i}" for i in range(3))
        factors.append((EMPTY, block, block | {mark}))
    factors.append((EMPTY, frozenset({"d0", "d1", "d2"})))
    base = {EMPTY.union(*parts) for parts in product(*factors)}
    universe = EMPTY.union(*base, {"m0", "m1"})
    cap = {universe} | {universe - {i} for i in universe - MARKED}
    assert len(base) == 54 and len(cap) == 15 and base.isdisjoint(cap)
    return base | cap, universe


def main():
    members, universe = family()
    assert len(universe) == 17 and len(members) == 69
    assert min(len(row) for row in members if row) == 3
    assert all(a | b in members for a, b in product(members, repeat=2))

    proper = members - {universe}
    coatoms = {row for row in proper if not any(row < other for other in proper)}
    core = frozenset.intersection(*coatoms)
    assert coatoms == {universe - {i} for i in universe - MARKED}
    assert core == MARKED
    traces = Counter(row & core for row in members)
    assert traces[EMPTY] == 16 and traces[core] == 17
    assert all(traces[frozenset({i})] == 8 for i in core)
    assert all(traces[core - {i}] == 4 for i in core)

    freq = {i: sum(i in row for row in members) for i in universe}
    assert all(freq[i] == 33 for i in core)
    assert 2 * traces[EMPTY] <= len(members)
    assert all(2 * freq[i] < len(members) for i in core)
    assert traces[EMPTY] < traces[core] and 2 * traces[core] < len(members)
    assert max(freq.values()) == freq["x0"] == 50
    print(f"{len(members)} members; {len(members)**2} ordered unions checked")
    print(f"{len(coatoms)} coatoms; intersection = {','.join(sorted(core))}")
    print(f"avoid all = {traces[EMPTY]}, contain all = {traces[core]}")
    print(f"x, y, z frequencies = {freq['x']}, {freq['y']}, {freq['z']}")
    print(f"outside witness x0 occurs {freq['x0']} times")


if __name__ == "__main__":
    main()
