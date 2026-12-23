A set starts out holding every positive integer: 1, 2, 3, 4, and so on forever. Write the class
`SmallestInfiniteSet`:

- `SmallestInfiniteSet()` creates the set, holding all positive integers.
- `popSmallest()` removes the smallest number in the set and returns it.
- `addBack(num)` puts `num` back into the set. If `num` is already in the set, nothing changes:
  the set never holds a number twice.

Aim for O(log n) per call, where n is the number of calls made so far.

**Example 1**

```
SmallestInfiniteSet()
popSmallest()   → 1
popSmallest()   → 2
popSmallest()   → 3
popSmallest()   → 4
addBack(3)
addBack(1)
popSmallest()   → 1
popSmallest()   → 3
popSmallest()   → 5
```

After four pops the set is 5, 6, 7, .... Adding back 3 and 1 makes it 1, 3, 5, 6, 7, ..., so the
next pops return 1, 3 and then 5. The order in which numbers were added back doesn't matter.

**Example 2**

```
SmallestInfiniteSet()
addBack(7)
popSmallest()   → 1
addBack(1)
addBack(1)
popSmallest()   → 1
popSmallest()   → 2
```

7 was never removed, so adding it back changes nothing. Adding 1 back twice puts it in the set
once, so after it is popped again, the next number is 2.

**Constraints**

- `1 <= num <= 10^5`
- At most 30,000 calls in total.
