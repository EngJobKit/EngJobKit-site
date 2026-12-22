import java.util.*;

class Solution {
    public int maxProfit(int[] prices) {
        // The best trade that sells on day j buys at the cheapest price on or before day j, so one
        // pass only needs two running numbers instead of comparing every pair of days.
        int lowest = Integer.MAX_VALUE; // cheapest price so far; larger than any real price
        int best = 0; // not trading is always allowed, so the answer is never negative
        for (int price : prices) {
            // On a new low this "buys and sells" the same day for 0, which is harmless. Updating
            // lowest first also means the subtraction below never uses MAX_VALUE.
            lowest = Math.min(lowest, price);
            best = Math.max(best, price - lowest); // the best trade that sells today
        }
        return best;
    }
}
