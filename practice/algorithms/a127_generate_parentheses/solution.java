import java.util.*;

class Solution {
    public List<String> generateParenthesis(int n) {
        List<String> out = new ArrayList<>();
        backtrack(n, 0, 0, new StringBuilder(), out);
        return out;
    }

    // Extend path, which holds `opened` '(' and `closed` ')', in every legal way.
    private void backtrack(int n, int opened, int closed, StringBuilder path, List<String> out) {
        if (path.length() == 2 * n) {
            out.add(path.toString()); // both counts are n: a balanced string
            return;
        }
        // '(' is legal while fewer than n are written: the string can still be finished.
        if (opened < n) {
            path.append('(');                                 // choose
            backtrack(n, opened + 1, closed, path, out);      // explore
            path.deleteCharAt(path.length() - 1);             // un-choose
        }
        // ')' is legal only while something is open: closed < opened, not closed < n.
        if (closed < opened) {
            path.append(')');
            backtrack(n, opened, closed + 1, path, out);
            path.deleteCharAt(path.length() - 1);
        }
    }
}
