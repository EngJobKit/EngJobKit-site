import java.util.*;

class StockSpanner {
    // {price, span} for the days that could still stop a later span. Their prices strictly fall
    // from bottom to top: a day at or below a later day's price is folded into that day's span.
    private final Deque<int[]> stack = new ArrayDeque<>();

    public StockSpanner() {}

    public int next(int price) {
        int span = 1; // today itself
        // Each day at or below today's price is in today's span, with all the days it absorbed.
        while (!stack.isEmpty() && stack.peek()[0] <= price) span += stack.pop()[1];
        stack.push(new int[] {price, span});
        return span;
    }
}
