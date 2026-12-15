# Did both buildings meet their maintenance target?

A property manager asks an AI assistant to summarise last month's maintenance.
The teams completed **95 of 100 work orders on time**. Each building has a
target of **at least 90%**. Can the assistant report that both passed?

**The total confirms that Building A passed. Building B could be anywhere
from 50% to 100%.**

In this fictional portfolio, 90 work orders were due at Building A and 10 at
Building B. Each order counts once, belongs to one building and carries
equal weight. All deadlines have passed.

## Where were the five missed deadlines?

Each row shows a possible split of the same 95 on-time completions.

| Missed at B | A on time | B on time | Both meet target? |
| ---: | ---: | ---: | :--- |
| 0 | 85/90 | 10/10 (100%) | Yes |
| 1 | 86/90 | 9/10 (90%) | Yes |
| 2 | 87/90 | 8/10 (80%) | No |
| 3 | 88/90 | 7/10 (70%) | No |
| 4 | 89/90 | 6/10 (60%) | No |
| 5 | 90/90 | 5/10 (50%) | No |

Building A needs 81 on-time completions. Even if all five misses were at A,
it would have 85. Building B needs nine, so **a second missed deadline at B
changes the answer**. The six rows show possible outcomes. We have no
evidence that they are equally likely.

### What the assistant can say

> We completed 95 of 100 work orders on time. Building A met its 90% target.
> To confirm Building B's result, check whether at least 9 of its 10 work
> orders were completed on time.

## When would the total alone be enough?

**99 out of 100** is the lowest total that guarantees both buildings passed
when we know the 90/10 split.

If a building has `n` orders due and the portfolio has `m` missed deadlines,
at most `min(n, m)` misses can belong to that building. Its lowest possible
on-time count is therefore `max(0, n − m)`. We can reach that bound by
assigning as many misses as possible to that building first.

- At **98/100**, both misses could be at B, leaving it at 8/10.
- At **99/100**, A has at least 89/90 and B has at least 9/10.

This threshold depends on the 90/10 split. The first two rows show why
checking the site records can confirm a pass even at a lower portfolio total.

## Reproduce the check

From the repository root, run [verify.py](verify.py) with Python 3.8 or later.
It uses only the standard library.

```sh
python3 examples/maintenance/verify.py
```

The script examines all 91 × 11 = **1,001** possible pairs of on-time
counts. It checks the lower bound for each building at every portfolio total,
prints the six rows for 95/100 and finds the first total that guarantees both pass.

## What this verifies

I use the same principle in [CMIS Formal Verification](https://github.com/Ceronio/cmis-formal-verification).
State the exact claim, make the check reproducible and explain its limits.
Here, Python checks every possible pair of counts for these two buildings.
The example is separate from the formal Lean proofs in CMIS.

The arithmetic assumes accurate records. It cannot tell us whether the work
was done well or which missed order needs attention first.
