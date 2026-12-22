class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        # The best rectangle is as tall as the shortest bar in it. So for each bar, find the widest
        # rectangle of exactly that height: it reaches to the nearest shorter bar on each side.
        best = 0
        # Positions of bars whose rectangle can still grow to the right. Their heights never
        # decrease from bottom to top, because a shorter bar pops every taller one.
        growing: list[int] = []
        # The extra bar of height 0 is shorter than any real bar, so it pops all that are left.
        for i, h in enumerate([*heights, 0]):
            while growing and heights[growing[-1]] > h:
                height = heights[growing.pop()]
                # Bar i is the first shorter bar on the right. On the left it's the new top of the
                # stack: any bars between the two were taller, and were popped earlier.
                left = growing[-1] if growing else -1  # -1: nothing shorter, reaches the start
                best = max(best, height * (i - left - 1))  # the bars strictly between left and i
            growing.append(i)
        return best
