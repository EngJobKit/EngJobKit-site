import java.util.*;

class Solution {
    public List<List<Integer>> combinationSum(int[] candidates, int target) {
        // Sort a copy, so that the loop below can stop at the first candidate that is too big
        // and the caller's array is left alone.
        int[] sorted = candidates.clone();
        Arrays.sort(sorted);
        List<List<Integer>> out = new ArrayList<>();
        backtrack(sorted, 0, target, new ArrayList<>(), out);
        return out;
    }

    // Fill `remaining` in every way, using only candidates from index `start` on.
    private void backtrack(int[] candidates, int start, int remaining, List<Integer> path,
                           List<List<Integer>> out) {
        if (remaining == 0) {
            out.add(new ArrayList<>(path));  // exactly full: record a copy, since path changes
            return;
        }
        for (int i = start; i < candidates.length; i++) {
            int c = candidates[i];
            if (c > remaining) break;  // it would overshoot, and so would every later one
            path.add(c);  // choose
            // i, not i + 1: c may be used again. Never less than i: going back to a smaller
            // candidate would build the same combination in a second order.
            backtrack(candidates, i, remaining - c, path, out);  // explore
            path.remove(path.size() - 1);  // un-choose, by index: the last element
        }
    }
}
