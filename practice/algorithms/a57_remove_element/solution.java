import java.util.*;

class Solution {
    public int removeElement(int[] nums, int val) {
        // Read and write pointers: every element is read once, and each one that isn't val is
        // copied to the next write position. Everything before write is the answer so far.
        int write = 0;
        for (int read = 0; read < nums.length; read++) {
            if (nums[read] != val) {
                nums[write++] = nums[read];  // write <= read, so nothing unread is overwritten
            }
        }
        return write;  // the kept elements fill nums[0..write - 1]
    }
}
