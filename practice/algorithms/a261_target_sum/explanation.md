## Understand the problem

Every number gets a sign, and we count the sign patterns whose total is `target`. Positions
matter, not values: two equal numbers with swapped signs are two different ways.

| `nums` | `target` | Answer | Why |
|---|---|---|---|
| `[1, 2, 3, 4]` | 2 | 2 | `-1 + 2 - 3 + 4` and `+1 + 2 + 3 - 4` |
| `[5]` | -5 | 1 | `-5` |
| `[0, 0, 1]` | 1 | 4 | each 0 can take either sign |
| `[3, 5]` | 1 | 0 | the totals are 8, -2, 2 and -8 |
| `[1, 2, 3]` | 7 | 0 | the largest possible total is 6 |
| `[2, 4, 6, 8]` | 3 | 0 | even numbers can't make an odd total |

Two quick facts help. The total always lies between `-sum(nums)` and `sum(nums)`. And flipping
one sign changes the total by twice that number, so every total has the same parity as
`sum(nums)`.

## Brute force: try every sign

Each number is added or subtracted, so a recursion with two branches per number visits all
`2^n` patterns and counts the ones that land on `target`
([backtracking](#/algo/learn/patterns/backtracking)):

```python
def count(i: int, total: int) -> int:  # ways to sign nums[i:], given the total so far
    if i == len(nums):
        return 1 if total == target else 0
    return count(i + 1, total + nums[i]) + count(i + 1, total - nums[i])


answer = count(0, 0)
```

That's O(2^n). For 20 numbers it's about a million leaves, fast enough. For the 30 numbers this
version allows, it's over a billion, which takes minutes. (LeetCode's version allows only 20, so
there the plain recursion passes; the interviewer still expects the improvement below.)

## Step 1: memoize on (index, running total)

What does the rest of the recursion need to know? Only which number is next and the total so far.
Different sign patterns reach the same pair. For `[1, 1, 2, ...]`, both `+1 - 1` and `-1 + 1`
reach the 2 with a total of 0, and everything after that is the same work:

```mermaid
flowchart TD
  A["count(0, 0)"] -->|"+1"| B["count(1, 1)"]
  A -->|"-1"| C["count(1, -1)"]
  B -->|"+1"| D["count(2, 2)"]
  B -->|"-1"| E["count(2, 0)"]
  C -->|"+1"| F["count(2, 0)"]
  C -->|"-1"| G["count(2, -2)"]
  class F warn
```

The running total lies in `[-S, S]` with `S = sum(nums)`, so there are at most
`n × (2S + 1)` pairs: 30 × 2,001 ≈ 60,000. Memoize on the pair
([choosing the memo key](#/algo/learn/dynamic-programming/choosing-the-memo-key)):

```python
class Solution:
    def findTargetSumWays(self, nums: list[int], target: int) -> int:
        return self.count(nums, target, 0, 0, {})

    def count(self, nums: list[int], target: int, i: int, total: int, memo: dict) -> int:
        if i == len(nums):
            return 1 if total == target else 0
        if (i, total) not in memo:
            plus = self.count(nums, target, i + 1, total + nums[i], memo)
            minus = self.count(nums, target, i + 1, total - nums[i], memo)
            memo[(i, total)] = plus + minus
        return memo[(i, total)]
```

That's **O(n × S)** time. With thirty zeros, every pattern has total 0, and the memo holds just 30
entries while the answer is 2^30.

## Step 2: it's really a subset sum

Look at the numbers that get a `+`. Call their sum `P` and the sum of the rest `N`. Then:

```
P - N = target
P + N = S
so  P = (S + target) / 2
```

A sign pattern hits the target exactly when its `+` numbers add up to `P`. So the question becomes
"how many subsets of `nums` add up to `P`?", and if `P` isn't a whole number between 0 and `S`,
the answer is 0 straight away. For Example 1, `S = 10`, so `P = 6`: the subsets `{2, 4}` and
`{1, 2, 3}`, which are the two patterns in the table.

Counting subsets with a given sum is a
[0/1 knapsack](#/algo/learn/dynamic-programming/01-knapsack): each number is used at most once.
`ways[a]` counts the subsets of the numbers seen so far that add up to `a`, and each new number
`x` adds the subsets that include it: `ways[a] += ways[a - x]`. For Example 1, with `P = 6`:

```grid
collabels: 0 1 2 3 4 5 6
rowlabels: none "1" "1, 2" "1, 2, 3" "1, 2, 3, 4"
1 0 0 0 0 0 0
1 1 0 0 0 0 0
1 1 1 1 0 0 0
1 1 1 2 1 1 1
_ _ _ _ _ _ _
highlight: 3,3
caption: after 3: two subsets make 3, {3} and {1, 2}
---
collabels: 0 1 2 3 4 5 6
rowlabels: none "1" "1, 2" "1, 2, 3" "1, 2, 3, 4"
1 0 0 0 0 0 0
1 1 0 0 0 0 0
1 1 1 1 0 0 0
1 1 1 2 1 1 1
1 1 1 2 2 2 2
highlight: 3,6 3,2 4,6
caption: add 4: ways(6) = 1 without the 4 + 1 that make 6 - 4 = 2, so 2
```

One array is enough if the inner loop goes **down** from `P` to `x`: then `ways[a - x]` still
holds the count from before `x`, so no subset uses `x` twice. (Going up would let `x` repeat,
which is [Coin Change II](#/algo/problem/a260_coin_change_ii).)

## The solution

```solution
```

Zeros need no special case. For `x = 0` the update is `ways[a] += ways[a]`, which doubles every
count: each zero may be in the subset or not, just as it may be `+0` or `-0`.

## Complexity

- **Time: O(n × P)**, at most 30 × 1,000 = 30,000 additions. The memoized recursion is
  O(n × S) and a few times slower in practice.
- **Space: O(P)** for one row. The memo takes O(n × S), plus O(n) of call stack.

## Pitfalls and variations

- **Skipping the checks.** If `|target| > S`, `P` is negative or larger than `S`; if `S + target`
  is odd, `P` isn't whole. Both mean 0, and a negative `P` would also crash (or, in Python, quietly
  index from the end of the list).
- **Looping upwards** in the 0/1 knapsack counts a number more than once.
- **Memo keys with negative totals.** A dict handles them. An array needs an offset:
  `memo[i][total + S]`.
- **Zeros.** Counting values instead of positions gets `[0, 0, 1]` wrong: the answer is 4, not 1.
- **Partition Equal Subset Sum** (split `nums` into two groups with equal sums) is the same
  knapsack with booleans and `P = S / 2`, which is this problem with `target = 0`.
- **Last Stone Weight II** (smash stones until at most one is left; what is the smallest
  possible weight?) is the same sign assignment: find the reachable `P <= S / 2` closest to
  `S / 2`, and the answer is `S - 2P`.
- **List the sign patterns**: backtracking, and the output can have 2^n entries, so it's
  exponential however you do it.
