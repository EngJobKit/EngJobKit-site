**Hint 1.** Think about one bar at a time. How high can the water above bar `i` rise before it
spills? It's held by the tallest bar on its left and the tallest bar on its right, and it spills
over the lower of those two.

**Hint 2.** So the water above bar `i` is `min(tallest on the left, tallest on the right) -
height[i]`, counting bar `i` itself on both sides so it is never negative. Scanning both ways for
every bar is O(n²). Can you compute every "tallest so far" in one pass from each end?

**Hint 3.** Two arrays, `left_max` and `right_max`, make it O(n) time and O(n) space. To drop the
arrays, notice that you only need the **smaller** of the two maxima, and you don't always need to
know the larger one exactly.

**Hint 4.** Walk two pointers inwards, keeping `left_max` over `height[0..lo]` and `right_max` over
`height[hi..n-1]`. If `left_max < right_max`, bar `lo`'s true right maximum is at least
`right_max`, so its water is exactly `left_max - height[lo]`: add it and move `lo`. Otherwise do the
same for `hi`.
