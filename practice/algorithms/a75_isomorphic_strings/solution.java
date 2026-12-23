import java.util.*;

class Solution {
    public boolean isIsomorphic(String s, String t) {
        // Each character's partner so far, in both directions, indexed by character code (ASCII
        // fits in 128 slots). 0 means "no partner yet", which no printable character is.
        // sToT keeps every character of s renamed the same way; tToS stops two characters of s
        // from sharing one new name.
        char[] sToT = new char[128];
        char[] tToS = new char[128];
        for (int i = 0; i < s.length(); i++) {
            char a = s.charAt(i), b = t.charAt(i);
            if (sToT[a] == 0 && tToS[b] == 0) {
                // Both are new: record the pair in both directions.
                sToT[a] = b;
                tToS[b] = a;
            } else if (sToT[a] != b || tToS[b] != a) {
                // At least one of them is already paired with a different character.
                return false;
            }
        }
        // Every pair agreed with both tables: they describe one renaming that turns s into t.
        return true;
    }
}
