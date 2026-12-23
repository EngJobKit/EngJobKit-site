## Understand the problem

After every `add`, sort the stream from largest to smallest and read position k. In Example 1,
with k = 3:

| Call | Stream, largest first | 3rd largest |
|---|---|---|
| start | 9 7 4 2 | |
| `add(5)` | 9 7 **5** 4 2 | 5 |
| `add(1)` | 9 7 **5** 4 2 1 | 5 |
| `add(10)` | 10 9 **7** 5 4 2 1 | 7 |
| `add(8)` | 10 9 **8** 7 5 4 2 1 | 8 |
| `add(7)` | 10 9 **8** 7 7 5 4 2 1 | 8 |

Notice that everything after the bold number never matters again: the k-th largest can only move
up as numbers arrive.

Cases worth saying out loud:

- **Duplicates count separately** (Example 2: in 6, 3, 3 the second largest is 3).
- **`nums` shorter than k.** It may hold only k - 1 numbers, so the first `add` completes the
  set (Example 2).
- **k = 1** is the running maximum (Example 3).
- **A small number** changes nothing.

## Brute force: sort on every add

```python
def add(self, val: int) -> int:
    self.nums.append(val)
    return sorted(self.nums, reverse=True)[self.k - 1]
```

O(n log n) per call, with n growing to 30,000. Keeping the list sorted (insert each number in
place with `bisect.insort`, or append and sort again) brings it down to O(n) per call, but n is
still the whole stream, while only k numbers matter.

## The key insight: keep only the k largest

The numbers below the k-th largest are dead weight: no later `add` can bring them back into the
top k. So keep just the k largest. Of those, `add` needs only the smallest: it is the answer, and
it is the one to throw out when a bigger number arrives.

A structure that keeps the smallest on top, and lets you swap it out in O(log k), is a
**min-heap** of size k. See [heaps](#/algo/learn/data-structures/heaps) and the
[size-k heap pattern](#/algo/learn/patterns/top-k-with-a-size-k-heap), which this problem is a
streaming version of.

Example 1's heap, drawn as the tree it represents (the smallest at the root):

```tree
values: 4 7 9
highlight: 4
caption: after KthLargest(3, [7, 2, 9, 4]): 2 was pushed out by 4
---
values: 5 7 9
highlight: 5
caption: add(5): 5 > 4, so 5 replaces the root. Return 5
---
values: 7 10 9
highlight: 7
caption: add(10): 10 replaces 5 and sinks below 7. Return 7
---
values: 8 10 9
highlight: 8
caption: add(8): 8 > 7 replaces the root. Return 8
```

`add(1)` and the final `add(7)` compare with the root, lose, and leave the heap alone.

## The solution

```solution
```

**Why it works.** After every call the heap holds the k largest numbers so far (or all of them,
while there are fewer than k). A new number either beats the smallest of them, and takes its
place, or doesn't, and could never be in the top k. So the root is always the k-th largest.

**What to watch for.** The "fewer than k" branch matters when `nums` has k - 1 numbers. And
`heapq.heapreplace` pops first and then pushes, which is right here because we only call it when
`val` beats the root.

## Complexity

| Method | Time | Why |
|---|---|---|
| `KthLargest(k, nums)` | O(n log k) | each of the n starting numbers goes through `add` |
| `add` | O(log k) | at most one push or one replace on a heap of k numbers |

**Space: O(k)**, however long the stream gets. The constructor can also be done with
`heapq.heapify(nums)` and popping down to k: O(n + (n - k) log n), which is faster when k is
close to n.

## Pitfalls and variations

- **A heap of everything.** Pushing every number into a max-heap and popping k times per `add` is
  O(k log n) per call, and the memory grows forever.
- **The wrong kind of heap.** The answer is the smallest of the top k, so it's a min-heap: Python's
  `heapq` as it is, Java's default `PriorityQueue`, but C++'s `priority_queue` needs
  `greater<int>`, because its default keeps the largest on top.
- **What the tests can catch.** The hidden tests reject sorting again after each append. Inserting
  with `bisect.insort` is also O(n) per call, but the shifting runs in C and is fast enough at
  these sizes that no time limit catches it. An interviewer will still ask for O(log k).

**Follow-up: the k-th smallest.** Keep the k smallest in a max-heap. In Python, push `-val` and
negate on the way out.

**Follow-up: numbers can also be removed.** A heap can't delete from the middle cheaply. Use a
sorted container (a balanced tree, such as Java's `TreeMap` of counts), or two heaps with lazy
deletion: mark removed numbers and discard them when they reach a root.

**Related.** [Top K Frequent Elements](#/algo/problem/a14_top_k_frequent_elements) uses the same
size-k heap on counts instead of values.
