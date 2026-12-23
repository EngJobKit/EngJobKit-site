class Solution:
    def sortColors(self, nums: list[int]) -> None:
        # Three pointers split the list into four regions, and the loop keeps them true:
        #   nums[:low]          all 0s
        #   nums[low:mid]       all 1s
        #   nums[mid:high + 1]  not examined yet
        #   nums[high + 1:]     all 2s
        # Each step examines nums[mid] and shrinks the unexamined region by one.
        low, mid, high = 0, 0, len(nums) - 1
        while mid <= high:  # stop once nothing is left unexamined
            if nums[mid] == 0:
                # Swap it onto the end of the 0s. What comes back from low is a 1 (or the same
                # cell, when there are no 1s yet), so it is already in place: mid moves on too.
                nums[low], nums[mid] = nums[mid], nums[low]
                low += 1
                mid += 1
            elif nums[mid] == 1:
                mid += 1  # extends the 1s region as it is
            else:
                # Swap it onto the front of the 2s. What comes back from high hasn't been
                # examined, so mid stays where it is and looks at it next.
                nums[mid], nums[high] = nums[high], nums[mid]
                high -= 1
