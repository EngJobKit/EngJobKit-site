class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        # Every kid is compared with the same number: the most anyone holds now. The extras go
        # to one kid at a time, so the others keep their counts and this maximum never changes.
        # Compute it once. Calling max(candies) inside the loop would rescan the whole list for
        # every kid, which is O(n²).
        most = max(candies)

        # A tie for the most counts as the most, hence >= rather than >.
        return [count + extraCandies >= most for count in candies]
