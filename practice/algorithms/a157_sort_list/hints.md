**Hint 1.** Insertion sort is easy on a list but O(n²): about 25 million steps for 10,000 nodes.
Which O(n log n) sort needs no random access, only walking forwards?

**Hint 2.** Merge sort. Merging two sorted lists is the easy part on a linked list: take the
smaller front node each time, with a dummy head, in O(1) extra space. See
[dummy heads and merging](#/algo/learn/patterns/dummy-heads-and-merging).

**Hint 3.** To split, find the middle with slow and fast pointers, then cut the list there
(`middle.next = None`). Sort each half recursively and merge the two results. Lists of zero or one
node are already sorted.

**Hint 4.** The recursion is only log n deep, so it uses O(log n) stack. For the O(1) follow-up,
work bottom-up instead: merge runs of length 1 into runs of 2, then 4, then 8, walking the whole
list each round, until one run covers it.
