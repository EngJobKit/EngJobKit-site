import heapq


class Solution:
    def kSmallestPairs(self, nums1: list[int], nums2: list[int], k: int) -> list[list[int]]:
        # Think of a grid: row i, column j holds nums1[i] + nums2[j]. Both arrays are sorted, so
        # every row is a sorted list, and the k smallest cells come from merging the rows.
        #
        # The heap holds (sum, i, j): the next unused cell of each row in play. Only the first
        # min(k, len(nums1)) rows can matter: their first cells are already k sums no larger than
        # anything in a lower row. The positions break ties, so tuples never compare anything else.
        heap = [(nums1[i] + nums2[0], i, 0) for i in range(min(k, len(nums1)))]
        heapq.heapify(heap)  # already in order, since nums1 is sorted, but heapify is O(k) anyway

        pairs: list[list[int]] = []
        while heap:
            _, i, j = heapq.heappop(heap)  # the smallest cell not taken yet
            pairs.append([nums1[i], nums2[j]])  # the answer holds values, not positions
            if len(pairs) == k:
                break
            if j + 1 < len(nums2):
                # The next cell of the same row becomes that row's candidate.
                heapq.heappush(heap, (nums1[i] + nums2[j + 1], i, j + 1))
        return pairs
