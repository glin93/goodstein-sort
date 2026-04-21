# Goodstein Sort

> A sorting algorithm that is **provably correct**, **provably terminating**,
> and whose termination is **provably unprovable** in elementary arithmetic.
> Also: it cannot sort `[3, 1, 2]`. Not "slowly" — it cannot, full stop, on
> any computer that will ever exist.

## What it does

```
array ──Lehmer──▶ N ∈ [0, n!)
                  │
                  │   each round:
                  │   N ← goodstein_step(N, base)
                  │   base ← base + 1
                  ▼
                 N = 0  ──▶  sorted array
```

Every permutation has a unique rank `N` (its position in lex order).
Sorted ⇔ `N = 0`. So if we can drive `N` to zero, we've sorted.

We drive it with the **Goodstein sequence**: the most disrespectful descent
in all of mathematics.

## The Goodstein sequence (a one-paragraph tour)

Write `n` in **hereditary base `b`**: standard base-`b`, but every exponent
is also written in hereditary base `b`, and so on recursively. For example,
in hereditary base 2:

```
266  =  2^(2^(2^1 + 1) + 1) + 2^(2^1 + 1) + 2
```

Now do something stupid: **replace every `2` with a `3`**, then subtract 1.

```
266  ↝  3^(3^(3^1 + 1) + 1) + 3^(3^1 + 1) + 2
     =  a number with 38 digits
```

Next round: rewrite in hereditary base 3, replace every 3 with a 4, subtract 1.
Then base 4 ↦ 5, subtract 1. And so on.

**Goodstein's theorem (1944):** This sequence reaches 0.
Always. For every starting `n`. Even when it first rockets off to numbers
with 10^10^10 digits, it comes back down.

**Why?** Assign each term an ordinal `< ε₀` by replacing the base with `ω`:

```
266 (base 2)  ↦  ω^(ω^(ω^1 + 1) + 1) + ω^(ω^1 + 1) + 2   (an ordinal < ε₀)
```

The base-bumps do nothing to this ordinal (ω is already bigger than any base),
but the `− 1` strictly decreases it. And **every strictly decreasing sequence
of ordinals is finite** — that's what "well-ordered" means. Termination is
forced from above the integers.

## The punchline (Kirby–Paris, 1982)

You cannot prove Goodstein's theorem in Peano Arithmetic.

PA is perfectly capable of *stating* the theorem (the Goodstein step is
primitive recursive; termination is a Π₀₂ statement). It just can't prove it.
To prove it you need induction up to `ε₀`, which PA doesn't have — by
Gentzen's theorem, transfinite induction up to `ε₀` is *equivalent* to
Con(PA), the consistency of PA itself, which PA cannot prove (Gödel II).

**So this sort terminates on every input, and no amount of first-order
reasoning about `ℕ` can convince you of that.** You have to climb into the
countable ordinals and look down.

## Growth rate

The Goodstein function `G(n) = `(number of steps to reach 0 from `n`) grows
at rate `f_{ε₀}` in the **fast-growing hierarchy**:

```
f_0(n) = n + 1
f_{k+1}(n) = f_k^n(n)                 (f_k applied n times)
f_ω(n) = f_n(n)                       (Ackermann-ish)
f_{ω+1}(n) = f_ω^n(n)                 (tower of Ackermanns)
...
f_{ε_0}(n) = f_{ω^{ω^{...^ω}}}(n)     (with n ω's in the tower)
```

`f_{ε₀}` dominates every primitive recursive function, every multiply
recursive function, every function PA can prove total. Graham's number is
about `f_ω(64)` — kids' stuff by comparison.

Concretely:

| `n` | `G(n)` |
|---:|:---|
| 1 | 1 |
| 2 | 3 |
| 3 | 5 |
| 4 | `3 · 2^402653211 − 3`  (~121 million digits) |
| 5 | so large that the exponent of the exponent doesn't fit in the universe |
| 19 | larger than Graham's number |

For our sort: a 3-element array has ranks 0–5. Ranks 0, 1, 2, 3 finish in
0, 1, 3, 5 steps. Rank 4 is `[3, 1, 2]`. Rank 5 is `[3, 2, 1]`. Neither
will ever finish.

## Correctness proof

**Theorem.** `goodstein_sort(arr)` returns `sorted(arr)`.

**Proof.**
1. `N₀ := array_to_lehmer(arr)` is a well-defined integer in `[0, n!)` and
   equals 0 iff `arr == sorted(arr)` — this is exactly the Lehmer-code
   bijection between `S_n` and factorial-base numerals.
2. The loop maintains the invariant: at iteration `k`, `N_k` is the `k`-th
   term of the Goodstein sequence starting from `N₀` at base 2.
3. By Goodstein's theorem, there exists `K < ∞` with `N_K = 0`. The loop
   exits at that `K`.
4. `lehmer_to_array(0, sorted_arr) = sorted_arr` by construction. ∎

**Remark.** Step (3) is *unprovable in PA*. So while the above proof is a
valid proof in ZFC (or any theory with `ε₀`-induction), **no one who
believes only the Peano axioms is allowed to believe this program
terminates**. Ship it anyway.

## Complexity

- **Time:** `Θ(G(array_to_lehmer(arr)))`, where `G` is the Goodstein function.
- **Space:** `Θ(log_b N)` for the hereditary-base tree during each step,
  which is itself unbounded in any primitive-recursive sense.

Comparisons to other joke sorts:

| Sort | Worst-case time |
|---|---|
| Bogosort | `O((n+1)!)` |
| Stooge Sort | `O(n^{2.71})` |
| Slowsort | `O(n^{log n})` superpolynomial |
| **Goodstein Sort** | **`f_{ε₀}(n)`**, not primitive recursive, not multiply recursive, not provably total in PA |

Bogosort is *slow*. Goodstein Sort is *philosophical*.

## Usage

```bash
python3 goodstein_sort.py
```

Runs the demo. Ranks 0–3 terminate and print their trace. Ranks 4 and 5
abort after `max_steps=20` because they would otherwise run past the heat
death of the universe without so much as a polite slowdown.

```python
from goodstein_sort import goodstein_sort

goodstein_sort([1, 3, 2])       # → [1, 2, 3]    (1 step)
goodstein_sort([2, 3, 1])       # → [1, 2, 3]    (5 steps)
goodstein_sort([3, 1, 2])       # RuntimeError — correct behavior
```

The `RuntimeError` is not a bug. It is the algorithm **respecting your
mortality**.

## FAQ

**Q: Is this a real sort?**
A: Yes. It is total, deterministic, and correct on every input. It just
happens to be uncomputable in the colloquial sense.

**Q: Why Lehmer rank and not, say, inversion count?**
A: Lehmer rank is a *bijection* `S_n ↔ [0, n!)`. Inversion count is not —
many permutations share the same count. We need `N = 0 ⇔ sorted`, which
forces a bijective encoding.

**Q: What if I want to sort `[3, 1, 2]`?**
A: Use a different sort.

**Q: What is this good for?**
A: Nothing. That is the point. It is sorting reduced to its metaphysical
minimum: a correctness proof, a termination proof, and the observation
that the latter lives in a stronger theory than the former.
