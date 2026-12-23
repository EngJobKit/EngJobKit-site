import java.util.*;

class Solution {
    public List<List<Integer>> permute(int[] nums) {
        List<List<Integer>> out = new ArrayList<>();
        backtrack(nums, new boolean[nums.length], new ArrayList<>(), out);
        return out;
    }

    // Fill the remaining places of `path` in every way, with the elements not used yet.
    private void backtrack(int[] nums, boolean[] used, List<Integer> path,
                           List<List<Integer>> out) {
        if (path.size() == nums.length) {
            out.add(new ArrayList<>(path));  // every element placed: record a copy
            return;
        }
        // Every index, not a start index onwards: an element left of the last one chosen may
        // still come next, as long as it isn't in the path yet.
        for (int i = 0; i < nums.length; i++) {
            if (used[i]) continue;
            used[i] = true;  // choose
            path.add(nums[i]);
            backtrack(nums, used, path, out);  // explore
            path.remove(path.size() - 1);  // un-choose, by index: the last element
            used[i] = false;               // free again for the next branch
        }
    }
}
