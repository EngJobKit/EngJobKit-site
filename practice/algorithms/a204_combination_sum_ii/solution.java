import java.util.*;

class Solution {
    public List<List<Integer>> combinationSum2(int[] candidates, int target) {
        // Sort a copy: copies of a value end up side by side, so a repeat is spotted by comparing
        // with the element before it, and the loop can stop at the first candidate that is too
        // big. The caller's array is left alone.
        int[] sorted = candidates.clone();
        Arrays.sort(sorted);
        List<List<Integer>> out = new ArrayList<>();
        backtrack(sorted, 0, target, new ArrayList<>(), out);
        return out;
    }

    // Fill `remaining` in every way, using each element from index `start` on at most once.
    private void backtrack(int[] candidates, int start, int remaining, List<Integer> path,
                           List<List<Integer>> out) {
        if (remaining == 0) {
            out.add(new ArrayList<>(path));  // exactly full: record a copy, since path changes
            return;
        }
        for (int i = start; i < candidates.length; i++) {
            int c = candidates[i];
            // The same value as the previous option has already been tried in this place of the
            // combination. i > start, not i > 0: the first option may repeat the value chosen
            // just before (that is how [1, 1, 4] is built).
            if (i > start && c == candidates[i - 1]) continue;
            if (c > remaining) break;  // it would overshoot, and so would every later one
            path.add(c);  // choose
            backtrack(candidates, i + 1, remaining - c, path, out);  // explore: each used once
            path.remove(path.size() - 1);  // un-choose, by index: the last element
        }
    }
}
