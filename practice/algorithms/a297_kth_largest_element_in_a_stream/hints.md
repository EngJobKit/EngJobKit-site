**Hint 1.** Sorting everything on each `add` works, but costs O(n log n) per call, and n keeps
growing. Which numbers can never be the answer again?

**Hint 2.** A number smaller than the current k-th largest is out for good: later numbers can only
push the k-th largest up, never down. So only the k largest numbers matter.

**Hint 3.** Keep exactly the k largest in a structure that hands you the smallest of them
quickly, because that one is the answer, and it is the one to throw out when a bigger number
arrives. That's a min-heap of size k: see
[top k with a size-k heap](#/algo/learn/patterns/top-k-with-a-size-k-heap).

**Hint 4.** In `add(val)`: while the heap holds fewer than k numbers, push `val`. Otherwise, if
`val` beats the top, replace the top with it (`heapq.heapreplace`). Return the top. Feed `nums`
through the same steps in the constructor. Each `add` is O(log k).
