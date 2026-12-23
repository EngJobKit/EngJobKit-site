import java.util.*;

class Solution {
    public String removeStars(String s) {
        // The letters still there, in order. A star always removes the one added most recently,
        // so a StringBuilder works as the stack: append pushes, shortening by one pops.
        StringBuilder kept = new StringBuilder(s.length());
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            if (c == '*') {
                kept.setLength(kept.length() - 1); // the input promises a letter to remove
            } else {
                kept.append(c);
            }
        }
        return kept.toString();
    }
}
