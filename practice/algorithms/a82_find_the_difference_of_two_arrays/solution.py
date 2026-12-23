class Solution:
    def findDifference(self, nums1: list[int], nums2: list[int]) -> list[list[int]]:
        # A set answers "is x in this array?" in O(1) on average (a list would scan), and it
        # keeps each value once, which the answer needs.
        set1 = set(nums1)
        set2 = set(nums2)
        # set1 - set2 keeps the values of set1 that set2 lacks: one O(1) check per value of set1.
        # Sets have no order, so the values come out in any order, which the problem allows.
        return [list(set1 - set2), list(set2 - set1)]
