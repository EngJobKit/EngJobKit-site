import java.util.*;

class Solution {
    public int[] partitionLabels(String s) {
        int[] last = new int[26]; // the last index of each letter
        for (int i = 0; i < s.length(); i++) last[s.charAt(i) - 'a'] = i;
        List<Integer> sizes = new ArrayList<>();
        int start = 0, end = 0; // the current piece starts at start and must reach end
        for (int i = 0; i < s.length(); i++) {
            // The piece must hold every copy of this letter.
            end = Math.max(end, last[s.charAt(i) - 'a']);
            if (i == end) {
                // No letter seen since start appears after i: the earliest cut that works.
                sizes.add(end - start + 1);
                start = i + 1;
            }
        }
        int[] out = new int[sizes.size()];
        for (int k = 0; k < out.length; k++) out[k] = sizes.get(k);
        return out;
    }
}
