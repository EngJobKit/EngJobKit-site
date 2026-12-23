import java.util.*;

class Solution {
    public int singleNumber(int[] nums) {
        int result = 0;
        for (int bit = 0; bit < 32; bit++) {
            // How many numbers have this bit set? A value that appears three times adds 0 or 3
            // to the count, so the count modulo 3 is the single number's bit.
            int count = 0;
            for (int x : nums) {
                count += (x >>> bit) & 1; // >>> shifts in zeros; with & 1 either shift works
            }
            if (count % 3 != 0) {
                result |= 1 << bit;
            }
        }
        // Setting bit 31 makes the int negative, which is exactly right for a negative answer.
        return result;
    }
}
