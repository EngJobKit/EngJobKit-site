import java.util.*;

class Solution {
    public String minRemoveToMakeValid(String s) {
        // Match parentheses as in Valid Parentheses, but keep the indices of the open '(' on a
        // stack. Only two kinds of parenthesis are removed: a ')' that arrives when nothing is
        // open, and a '(' that is still open when the string ends.
        int n = s.length();
        boolean[] drop = new boolean[n];
        Deque<Integer> openAt = new ArrayDeque<>(); // indices of the '(' not matched yet
        for (int i = 0; i < n; i++) {
            char c = s.charAt(i);
            if (c == '(') {
                openAt.push(i);
            } else if (c == ')') {
                if (openAt.isEmpty()) drop[i] = true; // nothing to close: can never be matched
                else openAt.pop();                    // closes the most recent open '('
            }
        }
        for (int i : openAt) drop[i] = true; // these '(' were never closed
        // Build the answer once. Deleting from a StringBuilder one character at a time would
        // shift everything after it: O(n) per removal.
        StringBuilder out = new StringBuilder(n);
        for (int i = 0; i < n; i++) {
            if (!drop[i]) out.append(s.charAt(i));
        }
        return out.toString();
    }
}
