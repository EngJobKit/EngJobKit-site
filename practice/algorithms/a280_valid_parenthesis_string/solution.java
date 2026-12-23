import java.util.*;

class Solution {
    public boolean checkValidString(String s) {
        // The possible counts of unmatched '(' always form a range lo..hi.
        int lo = 0, hi = 0;
        for (char ch : s.toCharArray()) {
            if (ch == '(') {
                lo++;
                hi++;
            } else if (ch == ')') {
                lo--;
                hi--;
            } else { // '*': ')', nothing or '(' widens the range by one each way
                lo--;
                hi++;
            }
            if (hi < 0) return false; // too many ')' even with every '*' as '('
            lo = Math.max(lo, 0);     // negative counts are dead choices
        }
        return lo == 0;
    }
}
