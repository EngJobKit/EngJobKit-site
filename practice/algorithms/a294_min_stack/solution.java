import java.util.*;

class MinStack {
    // Each entry is {value, smallest value at or below it}. Only the top of a stack changes, so
    // an entry's stored minimum stays right for as long as the entry is in the stack.
    private final Deque<int[]> stack = new ArrayDeque<>();

    public MinStack() {}

    public void push(int val) {
        // The new minimum: val, or the minimum below it, which the current top already holds.
        int low = stack.isEmpty() ? val : Math.min(val, stack.peek()[1]);
        stack.push(new int[] {val, low});
    }

    public void pop() {
        // The entries below never included this one in their minimums: nothing to recompute.
        stack.pop();
    }

    public int top() {
        return stack.peek()[0];
    }

    public int getMin() {
        return stack.peek()[1];
    }
}
