## Understand the problem

A right rotation by one moves the last element to the front. Rotating by `k` does that `k` times,
which is the same as moving the last `k` elements, as a block, to the front:

| `nums` | `k` | Result |
|---|---|---|
| `[10, 20, 30, 40, 50]` | 2 | `[40, 50, 10, 20, 30]` |
| `[1, 2, 3]` | 4 | `[3, 1, 2]`: same as `k = 1` |
| `[5, -1, 0, 9]` | 4 | unchanged |
| `[1, 2, 3, 4]` | 3 | `[2, 3, 4, 1]`: a left rotation by one |
| `[5]` | 7 | `[5]` |

Two things to settle before coding:

- **`k` may exceed the length.** Rotating by `n` returns every element to its place, so the real
  rotation is `k % n`. Here `k` goes up to 10^9, so that reduction isn't optional.
- **In place, O(1) extra space.** That's the point of the problem: the easy solutions all copy.

## Brute force

**One step at a time.** Save the last element, shift everything right by one, put it at the front;
repeat `k` times. That's **O(n · k)**: even after reducing `k` to `k % n`, it can be O(n²), and
without the reduction, `k = 10^9` never finishes.

**With a copy.** The element at index `i` belongs at `(i + k) % n`:

```python
n = len(nums)
rotated = [0] * n
for i in range(n):
    rotated[(i + k) % n] = nums[i]
nums[:] = rotated  # copy back into the same list object
```

That's **O(n) time but O(n) extra space**. The one-liner `nums[:] = nums[-k:] + nums[:-k]` is the
same thing; it needs `k %= n` first, because with `k > n`, `nums[-k:]` is the whole list and the
"rotation" silently does nothing. Both are fine first answers; the interviewer will ask for O(1)
space next.

## The key insight: three reversals

Split the array into `A`, the first `n - k` elements, and `B`, the last `k`. The rotation turns
`A B` into `B A`: each block keeps its internal order, and the blocks swap places.

Reversing the whole array swaps the blocks too, but also turns each one backwards:
`reverse(A B) = reverse(B) reverse(A)`. Each block is now exactly where it belongs, just in the
wrong direction, and reversing each block on its own fixes that. Reversing a range in place is a
[two-pointer](#/algo/learn/patterns/two-pointers) walk: swap the ends and move both inwards.

`nums = [10, 20, 30, 40, 50]`, `k = 2`, so `A = [10, 20, 30]` and `B = [40, 50]`:

```array
label: nums
values: 10 20 30 40 50
highlight: 3 4
caption: A = the first n - k = 3 elements, B = the last k = 2 (highlighted)
---
label: nums
values: 50 40 30 20 10
highlight: 0 1
caption: reverse everything: B is at the front and A at the back, both backwards
---
label: nums
values: 40 50 30 20 10
highlight: 0 1
caption: reverse the first k = 2 elements: B is in order
---
label: nums
values: 40 50 10 20 30
highlight: 0 1
caption: reverse the last n - k = 3 elements: A is in order. Done
```

A single reversal is the two-pointer swap:

```array
label: nums
values: 10 20 30 40 50
pointers: lo=0 hi=4
caption: swap nums[lo] and nums[hi], then lo += 1, hi -= 1
---
label: nums
values: 50 20 30 40 10
pointers: lo=1 hi=3
highlight: 0 4
caption: swap again
---
label: nums
values: 50 40 30 20 10
pointers: lo=2 hi=2
highlight: 0 1 3 4
caption: lo meets hi: the middle element stays, and the range is reversed
```

## The solution

```solution
```

`k %= n` comes first: it keeps the block boundaries inside the array and makes `k = 10^9` cost
nothing. When `k` is 0 after the reduction, the first-block reversal is the empty range `[0, -1]`
and the second reverses the whole array back, so the result is unchanged with no special case.

## Complexity

- **Time: O(n).** The three reversals swap about n/2 + k/2 + (n - k)/2 = n pairs in total.
- **Space: O(1).** Two pointers; no copy.

Slicing and the second-array version are also O(n) time and pass these tests, since memory isn't
measured. The tests do reject rotating one step at a time without `k % n`. In an interview the
reversal trick (or cyclic replacements, below) is the expected answer to "O(1) extra space".

## Pitfalls and variations

- **Forgetting `k % n`:** with `k > n`, the block boundary `k` falls outside the array, and a
  step-by-step loop runs `k` times.
- **`nums = nums[-k:] + nums[:-k]` in Python** rebinds the local name and leaves the caller's list
  unchanged. Assign to `nums[:]` to change the list itself.
- **Rotating left instead of right.** A left rotation by `k` is a right rotation by `n - k`, or
  the same three reversals with the first block being the first `k` elements.
- **Off-by-one block boundaries:** after reversing everything, the first block is indices
  `0..k-1` and the second `k..n-1`.
- **Cyclic replacements**, the other O(1)-space answer: pick up `nums[0]`, put it at index
  `k % n`, pick up what was there, put it `k` further on, and so on until you return to the
  start. If `n` and `k` share a factor, one cycle doesn't visit every index (n = 6, k = 4 visits
  0, 4, 2 only), so start a new cycle at 1, 2, ... until n elements have moved. There are
  gcd(n, k) cycles. It's correct but much easier to get wrong under pressure than three reversals.
- **Rotate a linked list by k:** find the length and the tail, link the tail to the head, and cut
  the list `n - k % n` nodes from the old head. **Reverse the words of a string in place** uses
  the same trick: reverse the whole string, then each word.
