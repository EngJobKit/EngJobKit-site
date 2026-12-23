import java.util.*;

class Solution {
    public List<List<Integer>> subsetsWithDup(int[] nums) {
        // Sort a copy, so that copies of a value sit side by side and a repeat can be spotted by
        // comparing an element with the one before it. The caller's array is left alone.
        int[] sorted = nums.clone();
        Arrays.sort(sorted);
        List<List<Integer>> out = new ArrayList<>();
        backtrack(sorted, 0, new ArrayList<>(), out);
        return out;
    }

    // Record the current subset, then extend it with each element from `start` on.
    private void backtrack(int[] nums, int start, List<Integer> path, List<List<Integer>> out) {
        out.add(new ArrayList<>(path));  // every node is a distinct subset: record a copy
        for (int i = start; i < nums.length; i++) {
            // A value equal to the previous option was already tried in this place of the
            // subset. i > start, not i > 0: the first option may repeat the value chosen just
            // before (that is how [5, 5] is built).
            if (i > start && nums[i] == nums[i - 1]) continue;
            path.add(nums[i]);                  // choose
            backtrack(nums, i + 1, path, out);  // explore: only elements to the right
            path.remove(path.size() - 1);       // un-choose, by index: the last element
        }
    }
}
