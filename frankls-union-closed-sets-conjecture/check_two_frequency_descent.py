"""Check closure of trimmed families and the simultaneous erasure identity."""

from itertools import combinations

from check_projection_margins import bits


def frequencies(rows):
    return {y: sum(bool(t & y) for t in rows) for y in bits(max(rows))}


def main():
    families = trims = pairs = 0
    # Require full support and allow either convention about the empty row.
    for selection in range(1 << 15):
        rows = {15} | {t for t in range(15) if selection & (1 << t)}
        if any((a | b) not in rows for a in rows for b in rows):
            continue
        families += 1
        relative = frequencies(rows)
        y, z = sorted(relative, key=relative.get, reverse=True)[:2]
        assert relative[y] + relative[z] >= len(rows)
        q = len(rows) - relative[y]
        if 2 <= q <= relative[y]:
            avoiding = {t for t in rows if not t & y}
            ordered = sorted(rows - avoiding, key=lambda t: (t.bit_count(), t))
            kept = avoiding | set(ordered[-(q - 1):])
            assert all((a | b) in kept for a in kept for b in kept)
            assert len(kept) == 2 * q - 1 and frequencies(kept)[y] == q - 1
            assert all(frequencies(kept).get(v, 0) <= relative[z] for v in relative if v != y)
            trims += 1
        for x in relative:
            projected = {t & ~x for t in rows}
            freq = frequencies(projected)
            collapsed = {t for t in rows if not t & x and (t | x) in rows}
            for a, b in combinations(freq, 2):
                difference = (sum(not t & (a | b) for t in collapsed)
                              - sum((t & (a | b)) == (a | b) for t in collapsed))
                assert (freq[a] + freq[b] - len(projected)
                        == relative[a] + relative[b] - len(rows) + difference)
                pairs += 1
    print(f"{families} union-closed families, {trims} trims, {pairs} pair identities")


if __name__ == "__main__":
    main()
