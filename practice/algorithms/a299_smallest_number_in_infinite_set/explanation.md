## Understand the problem

The set begins with every positive integer. `popSmallest` takes numbers out from the bottom, and
`addBack` returns some of them. Example 1, step by step:

| Call | Returns | The set afterwards |
|---|---|---|
| `popSmallest()` × 4 | 1, 2, 3, 4 | 5, 6, 7, ... |
| `addBack(3)` | | 3, 5, 6, 7, ... |
| `addBack(1)` | | 1, 3, 5, 6, 7, ... |
| `popSmallest()` | 1 | 3, 5, 6, 7, ... |
| `popSmallest()` | 3 | 5, 6, 7, ... |
| `popSmallest()` | 5 | 6, 7, 8, ... |

Cases worth saying out loud:

- **Adding back a number that is still in the set** does nothing: one never popped (Example 2's
  7), or one already added back (Example 2's second 1).
- **The order of `addBack` calls doesn't matter.** Numbers come out smallest first.
- **When the added-back numbers run out**, popping carries on from where the counting stopped:
  5 in Example 1, not 4 and not 2.

## Brute force: remember what's out, count up from 1

```python
def popSmallest(self) -> int:
    x = 1
    while x in self.out:  # skip every number that has been popped
        x += 1
    self.out.add(x)
    return x


def addBack(self, num: int) -> None:
    self.out.discard(num)
```

`addBack` is O(1), but `popSmallest` walks past every popped number: O(n) per call, and O(n²) for
n pops in a row. A boolean array over 1 to 10^5 has the same problem.

## The key insight: an endless tail and a few strays

However many calls are made, only finitely many numbers have left the set, all of them below
some point. Call the first number never popped `next`. Then the set is always made of two parts:

- **The tail:** every integer from `next` upward. One number describes all of it.
- **The strays:** numbers below `next` that were popped and then added back.

Every stray is smaller than every number in the tail, so `popSmallest` takes the smallest stray
if there is one, and otherwise takes `next` and moves it up by one. The strays need a structure
that gives up its smallest quickly: a [min-heap](#/algo/learn/data-structures/heaps). And since
the same number can be added back twice, a [hash set](#/algo/learn/data-structures/hash-maps-and-sets)
beside the heap records which numbers are in it.

Example 1 on the number line. Grey numbers are out of the set, and highlighted ones are strays:

```array
label: number
values: 1 2 3 4 5 6 7 8
pointers: next=4
dim: 0..3
caption: four pops: next = 5, no strays
---
label: number
values: 1 2 3 4 5 6 7 8
pointers: next=4
dim: 1 3
highlight: 0 2
caption: addBack(3), addBack(1): strays {1, 3} go into the heap
---
label: number
values: 1 2 3 4 5 6 7 8
pointers: next=5
dim: 0..4
caption: pops take 1 and 3 from the heap, then 5 from the tail
```

Adding back a number at or above `next` changes nothing: it is in the tail, still in the set.

## The solution

```solution
```

**Why it works.** The two parts never overlap: strays are always below `next`, and a number joins
the heap only if it is below `next` and not already there. Together they hold exactly the
numbers in the set, and the smallest is the heap's top if the heap isn't empty, or `next`.

**What to watch for.** Remove a number from the hash set when it leaves the heap, or a later
`addBack` of it is ignored. Python has no sorted set in the standard library, hence the heap and
the hash set side by side. Java's `TreeSet` and C++'s `set` keep numbers sorted and unique in one
structure, so the Java and C++ solutions use one of those instead.

## Complexity

| Method | Time | Why |
|---|---|---|
| `popSmallest` | O(log n) | one heap pop and one set removal, or O(1) from the tail |
| `addBack` | O(log n) | one set lookup and at most one heap push |

Here n is the number of calls so far, which bounds the size of the heap. **Space: O(n)** in the
worst case, for the strays.

## Pitfalls and variations

- **No duplicate check.** Example 2 adds 1 back twice. Without the hash set, the heap holds two
  1s, and `popSmallest` returns 1, then 1 again, though the set held one 1.
- **Pushing numbers from the tail.** `addBack(7)` on a new set must be ignored. If it goes into
  the heap, 7 comes out early, and again later from the tail.
- **What the tests can catch.** The hidden tests reject counting up from 1. Keeping the strays in
  a plain set and taking `min()` of it on each pop is O(k) for k strays, but `min` runs in C, and
  tests of a practical size can't reject it reliably. An interviewer will still ask for the heap.

**Where this shows up.** Handing out the smallest free ID is the same problem: Unix gives a newly
opened file the lowest free descriptor number, and a seat or ticket allocator that reuses
released numbers works the same way. With a fixed range 1 to n, the tail is the numbers from
`next` to n.
