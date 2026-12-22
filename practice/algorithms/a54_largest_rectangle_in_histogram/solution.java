import java.util.*;

class Solution {
    public int largestRectangleArea(int[] heights) {
        // The best rectangle is as tall as the shortest bar in it. So for each bar, find the widest
        // rectangle of exactly that height: it reaches to the nearest shorter bar on each side.
        int n = heights.length;
        int best = 0;
        // Positions of bars whose rectangle can still grow to the right. Their heights never
        // decrease from bottom to top, because a shorter bar pops every taller one.
        Deque<Integer> growing = new ArrayDeque<>(); // push, pop and peek all work on the top
        for (int i = 0; i <= n; i++) {
            // The extra bar of height 0 at position n pops all the bars that are left.
            int h = i < n ? heights[i] : 0;
            while (!growing.isEmpty() && heights[growing.peek()] > h) {
                int height = heights[growing.pop()];
                // Bar i is the first shorter bar on the right. On the left it's the new top of the
                // stack: any bars between the two were taller, and were popped earlier.
                int left = growing.isEmpty() ? -1 : growing.peek(); // -1: reaches the start
                best = Math.max(best, height * (i - left - 1)); // bars strictly between left and i
            }
            growing.push(i);
        }
        return best;
    }
}
