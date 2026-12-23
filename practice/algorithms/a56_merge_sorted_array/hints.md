**Hint 1.** The easy version merges into a new array: walk both arrays from the front and always
take the smaller value. Why doesn't that work directly in `nums1`?

**Hint 2.** Writing at the front of `nums1` overwrites values of `nums1` you haven't read yet.
Where in `nums1` is there space that holds nothing you still need?

**Hint 3.** The free slots are at the end. Merge backwards: the largest value overall is the
larger of `nums1[m - 1]` and `nums2[n - 1]`, and it belongs at index `m + n - 1`.

**Hint 4.** Keep three indices: `i` on the last unread value of `nums1`, `j` on the last unread
value of `nums2`, and `write` on the slot to fill. Loop while `j >= 0`: once `nums2` is used up,
the values left in `nums1` are already where they belong.
