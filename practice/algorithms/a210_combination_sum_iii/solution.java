import java.util.*;

class Solution {
    public List<List<Integer>> combinationSum3(int k, int n) {
        List<List<Integer>> out = new ArrayList<>();
        backtrack(k, 1, n, new ArrayList<>(), out);
        return out;
    }

    // Complete `path` with digits from `start` to 9 so that they add up to `remaining`.
    private void backtrack(int k, int start, int remaining, List<Integer> path,
                           List<List<Integer>> out) {
        if (path.size() == k) {
            // k digits: an answer only if they hit the sum exactly; never go deeper.
            if (remaining == 0) out.add(new ArrayList<>(path));
            return;
        }
        for (int x = start; x <= 9; x++) {
            if (x > remaining) break;  // it would overshoot, and so would every later digit
            path.add(x);  // choose
            // x + 1: each digit at most once, and each set built in increasing order only.
            backtrack(k, x + 1, remaining - x, path, out);  // explore
            path.remove(path.size() - 1);  // un-choose, by index: the last element
        }
    }
}
