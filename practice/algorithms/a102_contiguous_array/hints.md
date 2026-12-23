**Hint 1.** Checking every subarray with running counts is O(n²). A sliding window doesn't help:
extending a window can make it balanced, unbalanced, then balanced again, so there's no rule for
when to move the left end.

**Hint 2.** Replace each 0 with -1. Now a subarray has as many 0s as 1s exactly when its sum is 0.
That turns the problem into "the longest subarray with sum 0".

**Hint 3.** Keep a running sum (the balance). The sum of a subarray is the balance at its end minus
the balance just before its start, so it is 0 exactly when those two balances are equal. You want
two equal balances as far apart as possible.

**Hint 4.** Store, in a hash map, the **first** index where each balance appears, starting with
balance 0 at index -1 (before the array). At each index, if the balance was seen before,
`i - first_seen[balance]` is the longest balanced subarray ending at `i`. Never overwrite an entry.
