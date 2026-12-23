import java.util.*;

class Solution {
    public List<String> summaryRanges(int[] nums) {
        List<String> ranges = new ArrayList<>();
        int n = nums.length;
        int i = 0;
        while (i < n) {
            // nums[i] starts a new run.
            int start = nums[i];
            // The array is sorted and distinct, so if nums[i] + 1 is present at all, it's the next
            // element. Extend the run while it is. nums[i] + 1 can't overflow: it is only computed
            // when a larger int, nums[i + 1], exists, so nums[i] < Integer.MAX_VALUE.
            while (i + 1 < n && nums[i + 1] == nums[i] + 1) i++;
            int end = nums[i]; // a gap follows, or the array ends
            ranges.add(start == end ? String.valueOf(start) : start + "->" + end);
            i++; // the next run starts right after this one
        }
        return ranges;
    }
}
