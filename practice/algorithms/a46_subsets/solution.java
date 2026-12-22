import java.util.*;

class Solution {
    public List<List<Integer>> subsets(int[] nums) {
        List<List<Integer>> out = new ArrayList<>();
        backtrack(nums, 0, new ArrayList<>(), out);
        return out;
    }

    // Record the current subset, then extend it with each element from `start` on.
    private void backtrack(int[] nums, int start, List<Integer> path, List<List<Integer>> out) {
        // Every partial choice is a subset. Add a copy: `path` is one list shared by every call,
        // and out.add(path) would store that same list each time.
        out.add(new ArrayList<>(path));
        for (int i = start; i < nums.length; i++) {
            path.add(nums[i]);                  // choose
            backtrack(nums, i + 1, path, out);  // explore: only elements to the right of nums[i]
            path.remove(path.size() - 1);       // un-choose, by index: the last element
        }
        // No base case is needed: at start == nums.length the loop does nothing.
    }
}
