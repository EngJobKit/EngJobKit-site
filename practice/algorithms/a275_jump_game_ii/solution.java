import java.util.*;

class Solution {
    public int jump(int[] nums) {
        // BFS by levels without a queue: the indices reachable in at most k jumps form a prefix,
        // so each level is a window. end closes the current window; farthest is where the next
        // window will end.
        int jumps = 0, end = 0, farthest = 0;
        for (int i = 0; i < nums.length - 1; i++) { // no jump is needed out of the last index
            farthest = Math.max(farthest, i + nums[i]);
            if (i == end) {
                // The whole window has been seen: one more jump reaches up to farthest.
                jumps++;
                end = farthest;
                if (end >= nums.length - 1) break;
            }
        }
        return jumps;
    }
}
