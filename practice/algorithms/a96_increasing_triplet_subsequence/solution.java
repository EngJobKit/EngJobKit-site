import java.util.*;

class Solution {
    public boolean increasingTriplet(int[] nums) {
        // first: the smallest value so far. second: the smallest value so far that has a smaller
        // value somewhere before it. MAX_VALUE stands for "not set yet"; a real MAX_VALUE in the
        // input is harmless, because x <= second sends it to second, never to "found".
        int first = Integer.MAX_VALUE, second = Integer.MAX_VALUE;
        for (int x : nums) {
            if (x <= first) {
                first = x; // a new smallest value; it may sit after second, which is fine
            } else if (x <= second) {
                second = x; // first < x: a pair ending at x, with a lower end than before
            } else {
                return true; // second < x, and something before second was smaller
            }
        }
        // <= in both tests keeps equal values out: 2, 2, 2 is not increasing.
        return false;
    }
}
