class Solution:
    def mergeTriplets(self, triplets: list[list[int]], target: list[int]) -> bool:
        x, y, z = target
        # The merge of every "safe" triplet seen so far. Values are at least 1, so 0 means
        # "nothing merged yet".
        best_a = best_b = best_c = 0
        for a, b, c in triplets:
            if a > x or b > y or c > z:
                # Merges only ever raise values, so this triplet would push a position past
                # the target for good. It can never be part of the answer.
                continue
            # A safe triplet can't overshoot, so merging it in never hurts: use them all.
            best_a, best_b, best_c = max(best_a, a), max(best_b, b), max(best_c, c)
        # The merge of every safe triplet is the best we can build without overshooting.
        return [best_a, best_b, best_c] == target
