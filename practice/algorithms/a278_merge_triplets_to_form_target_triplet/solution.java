import java.util.*;

class Solution {
    public boolean mergeTriplets(int[][] triplets, int[] target) {
        // The merge of every safe triplet so far (values are at least 1, so 0 means none yet).
        int a = 0, b = 0, c = 0;
        for (int[] t : triplets) {
            // Merges only raise values, so a triplet above the target anywhere is useless.
            if (t[0] > target[0] || t[1] > target[1] || t[2] > target[2]) continue;
            // A safe triplet can't overshoot, so merging it in never hurts.
            a = Math.max(a, t[0]);
            b = Math.max(b, t[1]);
            c = Math.max(c, t[2]);
        }
        return a == target[0] && b == target[1] && c == target[2];
    }
}
