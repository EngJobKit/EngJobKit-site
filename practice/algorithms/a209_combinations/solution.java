import java.util.*;

class Solution {
    public List<List<Integer>> combine(int n, int k) {
        List<List<Integer>> out = new ArrayList<>();
        backtrack(n, k, 1, new ArrayList<>(), out);
        return out;
    }

    // Complete `path` in every way, choosing numbers from `start` to n.
    private void backtrack(int n, int k, int start, List<Integer> path, List<List<Integer>> out) {
        if (path.size() == k) {
            out.add(new ArrayList<>(path));  // k numbers: record a copy, and go no deeper
            return;
        }
        int need = k - path.size();
        // The next number is followed by need - 1 bigger ones, all at most n, so it can be at
        // most n - need + 1: a bigger one leaves too few numbers to finish.
        for (int x = start; x <= n - need + 1; x++) {
            path.add(x);                         // choose
            backtrack(n, k, x + 1, path, out);   // explore: only bigger numbers
            path.remove(path.size() - 1);        // un-choose, by index: the last element
        }
    }
}
