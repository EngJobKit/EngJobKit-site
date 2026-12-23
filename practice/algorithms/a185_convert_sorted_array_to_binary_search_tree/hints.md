**Hint 1.** Which value should be the root? Think about how many values end up in each of its two
subtrees, and what that means for their heights.

**Hint 2.** Pick the middle value as the root. Everything to its left in `nums` is smaller, so it
belongs in the left subtree; everything to its right is larger. Each side is again a sorted array.

**Hint 3.** That is a recursive definition: `build(lo, hi)` makes `nums[mid]` the root, with
`build(lo, mid - 1)` on the left and `build(mid + 1, hi)` on the right. An empty range (`lo > hi`)
is an empty subtree, `None`.

**Hint 4.** Pass index bounds rather than slices: `nums[:mid]` copies the list at every level,
which makes the whole thing O(n log n) instead of O(n). The recursion is only about log₂ n levels
deep, because the range halves each time.
