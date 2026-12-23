**Hint 1.** `k` can be much larger than the array. Rotating by `n = len(nums)` steps puts every
element back where it started, so only `k % n` steps matter.

**Hint 2.** Rotating one step at a time is O(n · k). With a second array it's one pass: the
element at index `i` goes to index `(i + k) % n`. That's O(n) time but O(n) extra space. Can you
avoid the copy?

**Hint 3.** Write the array as two blocks, `A` (the first `n - k` elements) and `B` (the last
`k`). Rotating turns `A B` into `B A`. What does reversing the whole array do to the two blocks?

**Hint 4.** Reversing `A B` gives `reverse(B) reverse(A)`: each block is in its final place, just
backwards. Reverse the first `k` elements and then the last `n - k`, each with two pointers
swapping inwards.
