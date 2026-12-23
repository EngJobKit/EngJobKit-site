class Solution:
    def nextPermutation(self, nums: list[int]) -> None:
        n = len(nums)
        # Step 1: find the pivot, the rightmost i with nums[i] < nums[i + 1]. Everything after
        # it never increases, so that suffix is already in its largest possible order: the
        # next permutation has to change nums[i]. Using >= lets equal values extend the suffix.
        i = n - 2
        while i >= 0 and nums[i] >= nums[i + 1]:
            i -= 1
        if i >= 0:
            # Step 2: swap the pivot with the smallest suffix value that is larger than it: the
            # smallest possible increase at position i. The suffix never increases, so scanning
            # from the right finds it first, and taking the rightmost of equal candidates keeps
            # the suffix non-increasing after the swap.
            j = n - 1
            while nums[j] <= nums[i]:
                j -= 1
            nums[i], nums[j] = nums[j], nums[i]
        # Step 3: the suffix is still in decreasing order. Reverse it into increasing order, its
        # smallest arrangement. With no pivot (i == -1) this reverses the whole list: the
        # largest permutation wraps round to the smallest.
        lo, hi = i + 1, n - 1
        while lo < hi:
            nums[lo], nums[hi] = nums[hi], nums[lo]
            lo += 1
            hi -= 1
