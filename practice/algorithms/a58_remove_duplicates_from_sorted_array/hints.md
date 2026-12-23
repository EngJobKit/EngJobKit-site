**Hint 1.** The array is sorted, so all copies of a value sit next to each other. How can you
tell, looking at one element, whether it's the first copy of its value?

**Hint 2.** Deleting each duplicate shifts everything after it, which is O(n) per deletion.
Instead, build the answer at the front of the array, moving each kept value once.

**Hint 3.** Use a `read` index that visits every element and a `write` index for the next slot of
the answer. An element is new exactly when it differs from the last value written,
`nums[write - 1]`.

**Hint 4.** Start with `write = 1`, since the first element is always kept. For each `read` from
1 on, if `nums[read] != nums[write - 1]`, copy it to `nums[write]` and advance `write`. Return
`write`.
