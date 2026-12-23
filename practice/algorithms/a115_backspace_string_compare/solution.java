import java.util.*;

class Solution {
    public boolean backspaceCompare(String s, String t) {
        // Compare the two final texts from their last letters backwards, without building them.
        // Read from the right, a letter's fate is already known: it survives unless a # after it
        // is still waiting to delete something.
        int i = s.length() - 1, j = t.length() - 1;
        while (true) {
            i = lastKept(s, i); // the next surviving letter of each text, or -1
            j = lastKept(t, j);
            // One text has no letters left: they're equal only if the other has none either.
            if (i < 0 || j < 0) return i < 0 && j < 0;
            if (s.charAt(i) != t.charAt(j)) return false;
            i--; // both survivors matched: step past them
            j--;
        }
    }

    // The index of the last letter at or before k that no backspace deletes, or -1.
    private int lastKept(String keys, int k) {
        int skip = 0; // backspaces seen (to the right) that haven't deleted a letter yet
        for (; k >= 0; k--) {
            if (keys.charAt(k) == '#') {
                skip++;
            } else if (skip > 0) {
                skip--; // a later # deletes this letter
            } else {
                return k; // nothing deletes it: it's in the final text
            }
        }
        return -1;
    }
}
