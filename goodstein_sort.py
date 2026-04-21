"""
Goodstein Sort.

An array's permutation is encoded as its Lehmer rank N ∈ [0, n!).
N = 0 iff the array is sorted.
Each round applies one Goodstein step to N (bump hereditary base, then -1).
Goodstein's theorem guarantees N reaches 0, so the sort always terminates.
Kirby-Paris (1982) proved this termination is not provable in Peano arithmetic.

In practice only ranks N ∈ {0, 1, 2, 3} finish within any feasible step budget;
from N = 4 onward the step count is already astronomical.
"""

from __future__ import annotations

from typing import List, Tuple

Hered = List[Tuple["Hered", int]]


def to_hered(n: int, b: int) -> Hered:
    if n == 0:
        return []
    pairs: Hered = []
    while n > 0:
        e = 0
        while b ** (e + 1) <= n:
            e += 1
        coeff = n // (b ** e)
        pairs.append((to_hered(e, b), coeff))
        n -= coeff * (b ** e)
    return pairs


def hered_eval(h: Hered, b: int) -> int:
    return sum((b ** hered_eval(exp, b)) * c for exp, c in h)


def goodstein_step(n: int, b: int) -> int:
    return hered_eval(to_hered(n, b), b + 1) - 1


def factorial(n: int) -> int:
    r = 1
    for i in range(2, n + 1):
        r *= i
    return r


def array_to_lehmer(arr: List) -> int:
    remaining = sorted(arr)
    n = len(arr)
    rank = 0
    for i, x in enumerate(arr):
        idx = remaining.index(x)
        rank += idx * factorial(n - 1 - i)
        remaining.pop(idx)
    return rank


def lehmer_to_array(rank: int, sorted_arr: List) -> List:
    n = len(sorted_arr)
    remaining = list(sorted_arr)
    result = []
    for i in range(n):
        f = factorial(n - 1 - i)
        d, rank = divmod(rank, f)
        result.append(remaining.pop(d))
    return result


def goodstein_sort(arr: List, max_steps: int = 100_000, verbose: bool = False) -> List:
    sorted_arr = sorted(arr)
    N = array_to_lehmer(arr)
    base = 2
    steps = 0
    if verbose:
        print(f"  start: N={N}, base={base}")
    while N > 0:
        if steps >= max_steps:
            raise RuntimeError(
                f"aborted at step {steps}: N={N}, base={base}. "
                f"Goodstein descent from rank >= 4 exceeds any finite step budget."
            )
        N = goodstein_step(N, base)
        base += 1
        steps += 1
        if verbose:
            print(f"  step {steps}: N={N}, base={base}")
    if verbose:
        print(f"  terminated after {steps} steps")
    return lehmer_to_array(N, sorted_arr)


if __name__ == "__main__":
    cases = [
        [1, 2, 3],
        [1, 3, 2],
        [2, 1, 3],
        [2, 3, 1],
        [3, 1, 2],
        [3, 2, 1],
    ]
    for arr in cases:
        rank = array_to_lehmer(arr)
        print(f"input={arr}  lehmer_rank={rank}")
        try:
            result = goodstein_sort(arr, max_steps=20, verbose=True)
            print(f"  sorted -> {result}\n")
        except RuntimeError as e:
            print(f"  {e}\n")
