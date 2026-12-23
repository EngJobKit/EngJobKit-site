## Understand the problem

Each operation removes two elements whose values add up to `k`, and we want as many operations as
possible. Put differently: pair up as many elements as we can, each pair summing to `k`, each
element in at most one pair.

The fact that settles it: a number `x` can only pair with a number equal to `k - x`. So values
fall into separate groups that never interact: the 1s and 4s when `k = 5`, the 2s and 3s, and so
on. Within the group of `x` and `k - x`, the number of pairs is simply the smaller of the two
counts. A value exactly half of `k` pairs with itself, so its copies make `count // 2` pairs.

| `nums` | `k` | Answer | Why |
|---|---|---|---|
| `[2, 5, 4, 3, 1, 6]` | 7 | 3 | three groups, one pair each |
| `[1, 4, 4, 1, 4]` | 5 | 2 | two 1s and three 4s: min(2, 3) |
| `[5, 5, 5]` | 10 | 1 | 5 is half of 10: 3 // 2 |
| `[1, 2, 3]` | 10 | 0 | no two numbers reach 10 |
| `[8, 3, 4]` | 7 | 1 | 8 is bigger than `k` and pairs with nothing |

Things to check: duplicates, the half-of-`k` value, numbers larger than `k` (their partner would
be negative, and every number is positive), and an array with one element.

## Brute force

Trying every way to pair the elements is exponential. The natural slow answer is greedy already:
take an element, search the rest for a partner, and remove both if one is found.

```python
rest = list(nums)
ops = 0
while rest:
    x = rest.pop()
    if k - x in rest:  # a scan of the whole list
        rest.remove(k - x)  # and another one
        ops += 1
return ops
```

Each search is O(n), so this is **O(n²)**: with 10^5 numbers and few pairs, about 5 × 10^9 steps.
It's correct because of the grouping above: when a partner exists, using it now can't spoil a
better pairing later, since any copy of `k - x` is as good as any other. That same fact allows the
faster methods.

## The key insight: only the counts matter

Since any copy of `k - x` serves equally well, we don't need to search for partners, only to know
how many of each value are available. Two ways to get there.

**Sort, then walk two pointers inwards.** After sorting, this is the walk from
[Two Sum II](#/algo/problem/a108_two_sum_ii_input_array_is_sorted), except that a match doesn't
end it: count the pair, move both pointers, and keep going. If the sum is too small, `nums[lo]` is
too small even for the largest number left, so it is in no pair; if too big, `nums[hi]` is in no
pair ([two pointers](#/algo/learn/patterns/two-pointers)).

Take `nums = [3, 1, 6, 2, 5, 3, 4, 9]` with `k = 6`, sorted:

```array
label: sorted
values: 1 2 3 3 4 5 6 9
pointers: lo=0 hi=7
caption: 1 + 9 = 10 > 6: 9 is too big for any partner, hi moves
---
label: sorted
values: 1 2 3 3 4 5 6 9
pointers: lo=0 hi=6
dim: 7
caption: 1 + 6 = 7 > 6: hi moves again
---
label: sorted
values: 1 2 3 3 4 5 6 9
pointers: lo=0 hi=5
highlight: 0 5
dim: 6 7
caption: 1 + 5 = 6: one operation. Both pointers move in
---
label: sorted
values: 1 2 3 3 4 5 6 9
pointers: lo=1 hi=4
highlight: 1 4
dim: 0 5 6 7
caption: 2 + 4 = 6: two operations
---
label: sorted
values: 1 2 3 3 4 5 6 9
pointers: lo=2 hi=3
highlight: 2 3
dim: 0 1 4 5 6 7
caption: 3 + 3 = 6: two different elements, three operations. Done
```

```python
nums = sorted(nums)
lo, hi, ops = 0, len(nums) - 1, 0
while lo < hi:
    total = nums[lo] + nums[hi]
    if total == k:
        ops += 1
        lo, hi = lo + 1, hi - 1
    elif total < k:
        lo += 1
    else:
        hi -= 1
return ops
```

**O(n log n)** for the sort, O(n) for the walk. If you may sort `nums` in place, the extra space is
O(1) (apart from the sort's own).

**Count with a hash map, in one pass.** Keep the values that are still waiting for a partner, with
how many copies of each. For each new `x`, if a copy of `k - x` is waiting, pair them and use it up;
otherwise `x` starts waiting. This is the [hashing](#/algo/learn/patterns/hashing) move from
[Two Sum](#/algo/problem/a01_two_sum), with counts instead of indices because each copy can be used
only once. The same array, in its original order:

| `x` | `k - x` | waiting before | Result | operations |
|---|---|---|---|---|
| 3 | 3 | none | 3 waits | 0 |
| 1 | 5 | 3 | 1 waits | 0 |
| 6 | 0 | 3, 1 | 6 waits | 0 |
| 2 | 4 | 3, 1, 6 | 2 waits | 0 |
| 5 | 1 | 3, 1, 6, 2 | pairs with the 1 | 1 |
| 3 | 3 | 3, 6, 2 | pairs with the first 3 | 2 |
| 4 | 2 | 6, 2 | pairs with the 2 | 3 |
| 9 | -3 | 6 | 9 waits | 3 |

## The solution

```solution
```

The second 3 finds the first one waiting, which is exactly how a value equal to half of `k` pairs
with itself. An element never pairs with itself, because it is only added to `waiting` after the
lookup. And a value never ends up waiting while its partner is also waiting: whichever came second
would have paired with it.

## Complexity

- **Time: O(n).** One pass, with O(1) average work per element for the hash map.
- **Space: O(n).** In the worst case (no pairs at all) every value waits.

The sorted version trades that: O(n log n) time and O(1) extra space. Both are good answers; say
which you'd pick and why. If `nums` arrives as a stream, only the hash map works.

## Pitfalls and variations

- **A set instead of counts.** With a set, `[4, 4, 4, 4]` and `k = 8` pairs the first two 4s,
  removes 4 from the set, and then can't pair the other two. Each copy is a separate element.
- **Pairing an element with itself.** Looking `k - x` up after adding `x` would let a lone 5 pair
  with itself when `k = 10`. Look up first, then add.
- **Counting pairs of indices instead of operations.** `[5, 5, 5]` has three index pairs that sum
  to 10, but only one operation, because each element goes once.
- **Forgetting to move both pointers after a match** in the sorted version, which then counts the
  same element again.
- **Two passes with `collections.Counter`** also work: for each value `x < k - x`, add
  `min(count[x], count[k - x])`, and add `count[k // 2] // 2` when `k` is even.
- **Count every pair of indices instead**, with no "each element once" rule: add
  `count[x] * count[k - x]` for each value `x < k - x`, and `c * (c - 1) // 2` for the `c` copies
  of `k / 2`.
- **Pairs whose sum is divisible by `k`.** Group the values by remainder mod `k`: remainder `r`
  pairs with `k - r`, and 0 pairs with 0. The same counting, one level of keys up (see
  [designing the key](#/algo/learn/patterns/designing-the-key)).
- **Can the whole array be split into such pairs?** Check that the operations come to `n / 2`.
