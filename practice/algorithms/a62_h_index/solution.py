class Solution:
    def hIndex(self, citations: list[int]) -> int:
        n = len(citations)
        # The h-index can't exceed n (you need h papers), so a paper cited more than n times
        # counts exactly like one cited n times. That bounds the values, so we can count them
        # into n + 1 buckets instead of sorting: buckets[c] = papers with exactly c citations,
        # where c = n means "n or more".
        buckets = [0] * (n + 1)
        for c in citations:
            buckets[min(c, n)] += 1

        # Try h from the largest possible value down. `papers` is the number of papers with at
        # least h citations: a running sum of the buckets from the top.
        papers = 0
        for h in range(n, -1, -1):
            papers += buckets[h]
            if papers >= h:
                return h  # the first h that works, going down, is the largest
        return 0  # not reached: h = 0 always works
