import java.util.*;

class Solution {
    public int longestValidParentheses(String s) {
        // A stack of indices, as in Valid Parentheses. At the bottom is a "wall": the index of the
        // last ')' that had no partner (-1 at the start), which no valid substring can cross.
        // Above it, the indices of the '(' still waiting for their ')'.
        Deque<Integer> stack = new ArrayDeque<>();
        stack.push(-1);
        int best = 0;
        for (int i = 0; i < s.length(); i++) {
            if (s.charAt(i) == '(') {
                stack.push(i);
            } else {
                stack.pop(); // match this ')' with the '(' on top, or remove the wall
                if (stack.isEmpty()) {
                    stack.push(i); // nothing was open: this ')' is the new wall
                } else {
                    // Everything after the new top, up to i, is matched.
                    best = Math.max(best, i - stack.peek());
                }
            }
        }
        return best;
    }
}
