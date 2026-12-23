**Hint 1.** A number `x` can only ever be removed together with a number equal to `k - x`. Does it
matter which copy of `k - x` you pair it with, or in what order you do the operations?

**Hint 2.** It doesn't: grabbing any valid pair as soon as you see one never costs you an operation.
So the problem is really about counting how many of each value there are.

**Hint 3.** Sort the array and walk two pointers inwards, as in
[Two Sum II](#/algo/problem/a108_two_sum_ii_input_array_is_sorted). On a match, count it and move
both pointers. That's O(n log n).

**Hint 4.** For O(n), walk the array once with a hash map of values still waiting for a partner.
For each `x`, if a copy of `k - x` is waiting, use it up and count an operation; otherwise add `x`
to the waiting values.
