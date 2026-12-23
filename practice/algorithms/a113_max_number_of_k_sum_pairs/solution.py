class Solution:
    def maxOperations(self, nums: list[int], k: int) -> int:
        # x can only pair with k - x, and any copy of k - x is as good as any other, so pairing
        # greedily, as soon as a partner is available, never loses an operation.
        waiting: dict[int, int] = {}  # value -> copies seen so far that are still unpaired
        ops = 0
        for x in nums:
            need = k - x
            if waiting.get(need, 0) > 0:
                waiting[need] -= 1  # use up one waiting copy of the partner
                ops += 1
            else:
                # No partner yet: x waits. It is added only after the lookup, so it can never pair
                # with itself (a value equal to k / 2 needs a second copy).
                waiting[x] = waiting.get(x, 0) + 1
        return ops
