**Hint 1.** For each value of `nums1`, you need to know whether it appears in `nums2`. Searching
`nums2` each time works, but costs O(m) per value. What answers "is x in here?" in O(1)?

**Hint 2.** Put each array's values in a set. That also removes the repeats, which the answer
must not contain.

**Hint 3.** `answer[0]` is every value of the first set that isn't in the second set, and
`answer[1]` the other way round.

**Hint 4.** In Python, that's the set difference: `set1 - set2` and `set2 - set1`, each turned
into a list.
