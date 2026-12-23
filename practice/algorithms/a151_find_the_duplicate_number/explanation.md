## Understand the problem

There are n + 1 values but only n possible values, so by the pigeonhole principle at least one
must repeat, and the problem promises it's exactly one value (possibly many copies of it). The
difficulty is entirely in the rules: don't modify `nums`, O(1) extra space, better than O(n²).
Here is how the usual ideas fare against them:

| Approach | Time | Extra space | Changes `nums`? | Verdict |
|---|---|---|---|---|
| Compare every pair | O(n²) | O(1) | no | too slow |
| A set of values seen | O(n) | O(n) | no | too much memory |
| Sort, then compare neighbors | O(n log n) | O(1) | yes | modifies the input (or O(n) to copy it) |
| Mark `nums[abs(x)]` negative when you see `x` | O(n) | O(1) | yes | modifies the input |
| `sum(nums) - n(n + 1)/2` | O(n) | O(1) | no | wrong when the value appears 3+ times: `[2, 2, 2, 2]` |
| Binary search on the value | O(n log n) | O(1) | no | valid |
| Floyd's cycle detection | O(n) | O(1) | no | valid, and the best |

The tests check only the returned value, so a set or a sort passes them. In an interview it
doesn't: the follow-ups exist to push you past those.

## Brute force

Check each value against the ones after it:

```python
def findDuplicate(self, nums: list[int]) -> int:
    for i, x in enumerate(nums):
        if x in nums[i + 1 :]:  # hides a loop over the rest of the array
            return x
```

**O(n²) time.** It keeps the space and no-modification rules, but on 16,000 values with the
copies at the end it makes over 100 million comparisons, and the large hidden tests reject it.
A set (`seen`) makes it O(n) at the cost of O(n) memory.

## The key insight: the array is a linked list with a cycle

Every value is between 1 and n, and the array has indices 0 to n, so every value is also a valid
index. Read index `i` as a node whose `next` is index `nums[i]`. Example 1,
`nums = [4, 6, 5, 1, 3, 2, 3]`, becomes:

```mermaid
flowchart LR
  I0(("#nbsp;0#nbsp;")):::accent --> I4(("#nbsp;4#nbsp;")) --> I3(("#nbsp;3#nbsp;")):::warn --> I1(("#nbsp;1#nbsp;")) --> I6(("#nbsp;6#nbsp;")) --> I3
  I2(("#nbsp;2#nbsp;")):::muted --> I5(("#nbsp;5#nbsp;")):::muted --> I2
```

Three facts make this useful:

- **No arrow points at index 0**, because no value is 0. So 0 is the head of a list.
- **The walk from 0 must close a loop.** There are only n + 1 nodes and every node has an arrow
  out, so the walk eventually revisits a node and goes round a cycle forever.
- **The node where the walk enters the cycle has two arrows in**: one from the node before it on
  the way in (4 → 3) and one from the end of the cycle (6 → 3). Two arrows into node 3 means two
  different indices hold the value 3. The cycle's entrance is the duplicate.

The separate loop 2 → 5 → 2 has no entrance: every node in it has one arrow in. That's why the
walk must start at index 0, which is guaranteed to be outside every cycle.

Finding where a cycle starts, in O(1) space, is Floyd's algorithm from
[fast and slow pointers](#/algo/learn/patterns/fast-and-slow-pointers).
Following an arrow is `i = nums[i]`.

**Phase 1: find a meeting point.** `slow` follows one arrow per step and `fast` two. Once both
are in the cycle, `fast` gains one node per step, so it catches `slow`. The list below is the
walk from 0, with the last node's arrow going back to 3:

```linkedlist
values: 0 4 3 1 6
cycle: 2
pointers: slow=0 fast=0
caption: both start at index 0
---
values: 0 4 3 1 6
cycle: 2
pointers: slow=1 fast=2
caption: slow = nums[0] = 4, fast = nums[nums[0]] = nums[4] = 3
---
values: 0 4 3 1 6
cycle: 2
pointers: slow=2 fast=4
caption: slow = 3, fast = nums[nums[3]] = nums[1] = 6
---
values: 0 4 3 1 6
cycle: 2
pointers: slow=3 fast=3
highlight: 3
caption: slow = 1, fast = nums[nums[6]] = nums[3] = 1: they meet at 1
```

**Phase 2: find the entrance.** Put `slow` back at 0 and move both pointers one arrow per step.
They meet at the entrance:

```linkedlist
values: 0 4 3 1 6
cycle: 2
pointers: slow=0 fast=3
caption: slow restarts at 0; fast stays at the meeting point
---
values: 0 4 3 1 6
cycle: 2
pointers: slow=1 fast=4
caption: one step each: slow = 4, fast = 6
---
values: 0 4 3 1 6
cycle: 2
pointers: slow=2 fast=2
highlight: 2
caption: slow = 3, fast = 3: the entrance, so the answer is 3
```

**Why phase 2 lands on the entrance.** Say the entrance is μ steps from 0 and the cycle has λ
nodes. When the pointers meet, `slow` has taken k steps and `fast` 2k, so `fast` has gone round
the cycle some whole number of extra times: k is a multiple of λ. Walking μ more steps from the
meeting point puts `slow` at step k + μ of the walk, which is μ plus whole laps: the entrance.
The pointer restarted at 0 also reaches the entrance after exactly μ steps, and it can't meet the
other one earlier, because before step μ it is still outside the cycle. In the example μ = 2,
λ = 3 and k = 3.

## The solution

```solution
```

What to watch for:

- **Move, then compare** in phase 1. Both pointers start equal, so `while slow != fast` with
  the check first never runs. Python has no do-while, hence `while True` with a `break`.
- **Start phase 2 where phase 1 started.** Both phases must use the same head (index 0). Some
  versions start phase 1 at `nums[0]`; that works only if phase 2 restarts at `nums[0]` too.
- **Return the index, not `nums` of it.** When the pointers meet at the entrance, the pointer's
  value (an index) is the duplicate value.

## Another O(1)-space answer: binary search on the value

If the duplicate is at most `mid`, then more than `mid` entries are `<= mid` (all of 1..mid can
appear, plus the extra copies). Otherwise at most `mid` are. So binary search the range 1..n,
counting with one pass per guess:

```python
def findDuplicate(self, nums: list[int]) -> int:
    lo, hi = 1, len(nums) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if sum(x <= mid for x in nums) > mid:
            hi = mid  # the duplicate is in lo..mid
        else:
            lo = mid + 1  # it's in mid + 1..hi
    return lo
```

**O(n log n) time, O(1) space**, and it doesn't touch `nums`. It's easier to justify under
pressure than Floyd's, and a fine answer if the cycle idea doesn't come. This is
[binary search on the answer](#/algo/learn/patterns/binary-search-on-the-answer):
searching over possible values rather than positions.

## Complexity

- **Time: O(n).** In phase 1, `slow` meets `fast` before finishing its first lap of the cycle,
  so it takes at most μ + λ ≤ n + 1 steps (and `fast` twice as many). Phase 2 takes μ steps.
- **Space: O(1).** Two integers. `nums` is only read.

## Pitfalls and variations

- **The sum trick** (`sum(nums) - n(n + 1)/2`) works only if every value 1..n appears and one
  appears exactly twice. Example 2 breaks it.
- **Negating entries to mark them** is O(1) extra space but modifies `nums`. Restoring the signs
  afterwards is a fair counter, but say so; the interviewer may still not accept it.
- **Linked List Cycle II** (return the node where a real linked list's cycle begins) is the same
  algorithm on `node.next` instead of `nums[i]`.
- **Find All Duplicates in an Array** (values 1..n, each at most twice, return all the repeats):
  there, marking by negation is the intended answer, because changing the array is allowed.
- **Missing Number** (n distinct values from 0..n): the sum or XOR trick is right there,
  because exactly one value is missing.
