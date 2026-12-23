**Hint 1.** You don't need to delete anything. Only the first `k` slots are read afterwards, so
the job is to gather the elements you keep at the front of the array.

**Hint 2.** Deleting each `val` with `remove()` or by shifting the rest left costs O(n) per
deletion, so O(n²) overall. Can each kept element move just once, straight to its final slot?

**Hint 3.** Use two indices that both move left to right: `read` looks at every element, and
`write` marks where the next kept element goes. `write` never gets ahead of `read`.

**Hint 4.** For each element, if it isn't `val`, copy it to `nums[write]` and advance `write`.
When the loop ends, `write` is `k`.
