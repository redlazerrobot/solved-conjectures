"""Check shared-marker counts by direct unions of independently relabelled pieces."""

from check_gluing import SHARED, count_at, families_on_three_points, join


def marked_copy(rows, point, copy_index):
    width = max(rows).bit_length()
    shift = 1 + width * copy_index
    marked = {row << shift for row in rows}
    marked.update((row << shift) | SHARED for row in rows if row & point)
    return marked


def check(rows, y, copies):
    m = len(rows)
    f = count_at(rows, y)
    width = max(rows).bit_length()
    family = {0}
    for index in range(copies):
        family = join(family, marked_copy(rows, y, index))
    assert len(family) == 2 * m**copies - (m - f)**copies
    assert count_at(family, SHARED) == m**copies - (m - f)**copies
    y_count = 2 * f * m**(copies - 1)
    assert all(count_at(family, y << (1 + i * width)) == y_count for i in range(copies))
    private = [1 << bit for bit in range(1, copies * width + 1)]
    if f == max(count_at(rows, 1 << j) for j in range(width)):
        assert max(count_at(family, point) for point in private) == y_count
    return family


def main():
    cases = 0
    for rows in families_on_three_points():
        for y in (1, 2, 4):
            for copies in (1, 2, 3):
                check(rows, y, copies)
                cases += 1
    print(f"{cases} direct joins checked")

    chain = {(1 << i) - 1 for i in range(7)}
    y = 1 << 3
    left = check(chain, y, 2)
    all_four = check(chain, y, 4)
    right = {0}
    for i in (2, 3):
        right = join(right, marked_copy(chain, y, i))
    assert join(left, right) == all_four
    assert len(left) == 82 and count_at(left, y << 1) == 42
    assert len(all_four) == 4546 and count_at(all_four, y << 1) == 2058
    assert 2 * count_at(all_four, 2) > len(all_four)
    print("designated point: 42/82 in a piece, 2058/4546 in the paired join")


if __name__ == "__main__":
    main()
