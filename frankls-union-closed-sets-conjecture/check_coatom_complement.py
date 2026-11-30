"""Check the example for Pfaltz 3.4(b), using the Bruhn-Schaudt base."""

from functools import reduce
from itertools import product
from operator import and_


def poonen_base():
    # Bits 0..2 form E, bits 3..8 form D. Assign two D points to each E point.
    e = 7
    d = 511 ^ e
    rows = {0, e} | {d | subset for subset in range(8)}
    for mark in range(3):
        for missing in (3 + 2 * mark, 4 + 2 * mark):
            trace = d ^ (1 << missing)
            rows.update((trace, trace | (1 << mark), trace | e))
    assert len(rows) == 28 and all(a | b in rows for a, b in product(rows, repeat=2))
    assert [row for row in rows if row & d] and {r for r in rows if not r & d} == {0, e}
    assert all(sum(bool(r & (1 << i)) for r in rows) == 13 for i in range(3))
    return rows


def main():
    rows = poonen_base()
    ground = (1 << 38) - 1
    s, t = 1 << 36, 1 << 37
    outside = [1 << (9 * block + i) for block in range(4) for i in range(3)] + [s]
    coatoms = {ground ^ point for point in outside}
    core = reduce(and_, coatoms)
    assert core & t and not core & s
    assert len(coatoms) == 13 and all((ground ^ p) in coatoms for p in outside)
    cap = coatoms | {ground}
    base = {a | (b << 9) | (c << 18) | (d << 27) for a, b, c, d in product(rows, repeat=4)}
    assert len(base) == 28**4 and base.isdisjoint(cap)
    # Every base row lies strictly below the coatom missing s.
    assert all(r | (ground ^ s) == (ground ^ s) and r != (ground ^ s) for r in base)
    members = base | cap
    avoid = sum((row & core) == 0 for row in members)
    contain = sum((row & core) == core for row in members)
    counts = [sum(bool(row & point) for row in members) for point in outside]
    assert (len(members), avoid, contain) == (614670, 16, 14)
    assert counts == [285389] * 12 + [13]
    assert any(0 < (row & core) < core for row in members)
    assert 2 * max(counts) < len(members)
    witness = sum(bool(row & (1 << 3)) for row in members)
    assert witness == 504910 and 2 * witness > len(members)
    print(f"{len(members)} members; avoid core = {avoid}; contain core = {contain}")
    print(f"outside counts: {counts[:-1][0]} (12 points), {counts[-1]} (one point)")
    print(f"inside witness: {witness}")


if __name__ == "__main__":
    main()
