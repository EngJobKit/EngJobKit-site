import java.util.*;

class Solution {
    public void moveZeroes(int[] nums) {
        // Read and write pointers. The k-th non-zero number belongs at index k, so write is the
        // next slot for a non-zero, and read scans every element once.
        // Invariant: nums[0..write) holds the non-zeros seen so far, in their original order, and
        // nums[write..read) holds only zeros.
        int write = 0;
        for (int read = 0; read < nums.length; read++) {
            if (nums[read] != 0) {
                // nums[write] is a zero (or this same element, if no zero has been seen yet), so
                // the swap moves the non-zero forward and the zero back to where it came from.
                int value = nums[read];
                nums[read] = nums[write];
                nums[write] = value;
                write++;
            }
        }
    }
}
