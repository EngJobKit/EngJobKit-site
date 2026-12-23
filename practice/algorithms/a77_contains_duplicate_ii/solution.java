import java.util.*;

class Solution {
    public boolean containsNearbyDuplicate(int[] nums, int k) {
        // The values at the (up to) k indices just before i: the only ones close enough to pair
        // with nums[i].
        Set<Integer> window = new HashSet<>();
        for (int i = 0; i < nums.length; i++) {
            // add returns false when the value is already there: an equal value at most k back.
            if (!window.add(nums[i])) return true;
            // Slide: the value at i - k is too far from i + 1, the next index to be checked.
            // The window's values are all distinct, so this removes exactly that one element.
            // With k = 0 it removes nums[i] straight away.
            if (i >= k) window.remove(nums[i - k]);
        }
        return false;
    }
}
