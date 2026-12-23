**Hint 1.** Simulate it. The only question is how to find the two heaviest stones each turn, when
the pile keeps changing: a stone can come back lighter and land anywhere in the order.

**Hint 2.** Scanning the pile for the two heaviest costs O(n) per turn, and there can be up to n
turns: O(n²). Re-sorting the pile every turn is no better, and the large tests reject both.

**Hint 3.** You need "remove the largest" and "insert a value" over and over: that is exactly what
a [max-heap](#/algo/learn/data-structures/heaps) does, each in O(log n).

**Hint 4.** Python's `heapq` is a min-heap, so store negated weights. Pop twice, push back the
difference if it isn't 0, and stop when at most one stone is left.
