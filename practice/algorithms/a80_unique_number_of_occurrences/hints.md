**Hint 1.** There are two steps: find each distinct value's count, then check whether any two of
those counts are equal.

**Hint 2.** `arr.count(x)` for each value rescans the array every time. One pass with a dict from
value to count gives every count at once.

**Hint 3.** The second step is [Contains Duplicate](#/algo/problem/a07_contains_duplicate) on the
dict's counts. Which data structure answers "have I seen this count already?" in O(1)?

**Hint 4.** Put the counts in a set. They're all different exactly when the set ends up as large
as the dict: `len(set(counts.values())) == len(counts)`. Be careful to take one count per distinct
value, not one per element of `arr`.
