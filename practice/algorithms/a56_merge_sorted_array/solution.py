class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        # Fill nums1 from the back. Its last n slots are free, and the largest value not yet
        # placed is the larger of the two arrays' last unread values. Writing from the back
        # never overwrites a value of nums1 we haven't read yet.
        i = m - 1  # last unread value of nums1
        j = n - 1  # last unread value of nums2
        write = m + n - 1  # the slot to fill next
        # Stop when nums2 is used up: whatever is left of nums1 is already in its place.
        while j >= 0:
            if i >= 0 and nums1[i] > nums2[j]:
                nums1[write] = nums1[i]
                i -= 1
            else:
                # nums1 is used up, or nums2's value is at least as large: place it.
                nums1[write] = nums2[j]
                j -= 1
            write -= 1
