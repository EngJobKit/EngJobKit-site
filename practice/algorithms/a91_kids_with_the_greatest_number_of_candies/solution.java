import java.util.*;

class Solution {
    public boolean[] kidsWithCandies(int[] candies, int extraCandies) {
        // Every kid is compared with the same number: the most anyone holds now. The extras go
        // to one kid at a time, so this maximum never changes. Find it once, before the loop.
        int most = 0;
        for (int count : candies) most = Math.max(most, count);

        boolean[] result = new boolean[candies.length];
        for (int i = 0; i < candies.length; i++) {
            // A tie for the most counts as the most, hence >= rather than >.
            result[i] = candies[i] + extraCandies >= most;
        }
        return result;
    }
}
