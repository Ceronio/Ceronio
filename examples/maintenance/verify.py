"""Check the fictional two-building maintenance example using exact counts."""

from itertools import product

DUE_A, DUE_B = 90, 10
TOTAL = DUE_A + DUE_B
OBSERVED = 95
TARGET_PERCENT = 90


def meets_target(on_time, due):
    """Compare exact counts without rounding a displayed percentage."""
    return 100 * on_time >= TARGET_PERCENT * due


def both_pass(a, b):
    return meets_target(a, DUE_A) and meets_target(b, DUE_B)


def main():
    # Build every possible pair, independently of the bound we want to check.
    by_total = [[] for _ in range(TOTAL + 1)]
    for a, b in product(range(DUE_A + 1), range(DUE_B + 1)):
        by_total[a + b].append((a, b))

    guaranteed = []
    for total, pairs in enumerate(by_total):
        missed = TOTAL - total
        for site, due in enumerate((DUE_A, DUE_B)):
            observed_min = min(pair[site] for pair in pairs)
            if observed_min != max(0, due - missed):
                raise AssertionError(f"Incorrect lower bound at total {total}, site {site}")
        if all(both_pass(a, b) for a, b in pairs):
            guaranteed.append(total)

    print(f"Checked {sum(map(len, by_total)):,} pairs across {TOTAL + 1} totals.")
    print(f"At {OBSERVED}/{TOTAL} on time")
    print("Missed at B   A on time   B on time   Both meet target?")
    for a, b in by_total[OBSERVED]:
        result = "Yes" if both_pass(a, b) else "No"
        print(f"{DUE_B - b:>11}   {a:>4}/{DUE_A}     {b:>4}/{DUE_B}     {result}")

    print(f"Lowest total guaranteeing both meet target = {guaranteed[0]}/{TOTAL}")


if __name__ == "__main__":
    main()
