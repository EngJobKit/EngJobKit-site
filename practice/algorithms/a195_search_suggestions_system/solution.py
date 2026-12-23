from bisect import bisect_left


class Solution:
    def suggestedProducts(self, products: list[str], searchWord: str) -> list[list[str]]:
        # In sorted order, the products that start with a given prefix sit next to each other,
        # and the first of them is where the prefix itself would be inserted: anything smaller
        # than the prefix can't start with it, and the products that do start with it come
        # before anything that doesn't but is larger. So the suggestions for a prefix are the
        # (up to) three products starting at that insertion point.
        products = sorted(products)
        suggestions = []
        start = 0
        for i in range(1, len(searchWord) + 1):
            prefix = searchWord[:i]
            # A longer prefix sorts at or after a shorter one, so the block can only move right:
            # each search starts where the last one ended.
            start = bisect_left(products, prefix, start)
            # The next three products are the three smallest with this prefix, if they have it:
            # the block may hold fewer than three, or none at all.
            suggestions.append([p for p in products[start : start + 3] if p.startswith(prefix)])
        return suggestions
