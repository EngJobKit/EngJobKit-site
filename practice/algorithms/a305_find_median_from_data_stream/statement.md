The **median** of some numbers is the middle one once they are sorted. For an odd count it is the
middle number, and for an even count it is the average of the two middle numbers: the median of
`[4, 1, 9]` is `4`, and the median of `[4, 1, 9, 6]` is `(4 + 6) / 2 = 5.0`.

Implement the class `MedianFinder`, which receives numbers one at a time and can report the median
of everything received so far at any moment:

- `MedianFinder()` starts with no numbers.
- `addNum(num)` adds the integer `num`. Numbers can repeat, and every copy counts.
- `findMedian()` returns the median of all the numbers added so far, as a float.

The two kinds of call can come in any order and in any mix, so sorting everything on every
`findMedian` is too slow. Aim for O(log n) per `addNum` and O(1) per `findMedian`, with `n` the
count of numbers added so far.

Each test makes a sequence of calls on one new `MedianFinder` and checks what every call returns.
In the examples, `->` shows a call's result; `addNum` returns nothing.

**Example 1**

```
MedianFinder()
addNum(7)
findMedian()   -> 7.0
addNum(3)
findMedian()   -> 5.0
addNum(10)
findMedian()   -> 7.0
addNum(12)
findMedian()   -> 8.5
```

The numbers so far, sorted, are `[7]`, then `[3, 7]` (median `(3 + 7) / 2`), then `[3, 7, 10]`,
then `[3, 7, 10, 12]` (median `(7 + 10) / 2`).

**Example 2**

```
MedianFinder()
addNum(-2)
findMedian()   -> -2.0
addNum(-5)
findMedian()   -> -3.5
addNum(-5)
findMedian()   -> -5.0
addNum(0)
findMedian()   -> -3.5
```

The average of `-5` and `-2` is `-3.5`. Both copies of `-5` count, so the median of
`[-5, -5, -2]` is `-5`, and of `[-5, -5, -2, 0]` it is `(-5 + -2) / 2`.

**Constraints**

- `-10^5 <= num <= 10^5`
- `findMedian` is only called after at least one `addNum`.
- At most `5 * 10^4` calls in total.
