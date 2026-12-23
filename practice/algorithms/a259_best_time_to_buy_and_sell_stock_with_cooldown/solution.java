import java.util.*;

class Solution {
    public int maxProfit(int[] prices) {
        // The best profit so far in each of the three states at the end of a day:
        //   hold: you own a share
        //   sold: you sold today, so tomorrow is a cooldown day
        //   rest: you own nothing and are free to buy tomorrow
        // Before day 0, hold and sold are impossible. UNREACHABLE stands for minus infinity: far
        // below any real profit, yet adding a price to it can't overflow, as it would from
        // Integer.MIN_VALUE.
        final int UNREACHABLE = Integer.MIN_VALUE / 2;
        int hold = UNREACHABLE, sold = UNREACHABLE, rest = 0;

        for (int p : prices) {
            // Every new value must come from yesterday's values, so compute all three before
            // overwriting any of them.
            int newHold = Math.max(hold, rest - p); // keep holding, or buy (never right after a sale)
            int newSold = hold + p;                 // sell the share held yesterday
            int newRest = Math.max(rest, sold);     // keep resting, or finish a cooldown
            hold = newHold;
            sold = newSold;
            rest = newRest;
        }

        // Ending with a share is never best, so the answer owns nothing.
        return Math.max(sold, rest);
    }
}
