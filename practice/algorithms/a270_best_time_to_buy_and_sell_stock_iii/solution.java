import java.util.*;

class Solution {
    public int maxProfit(int[] prices) {
        // One state per step of "buy, sell, buy, sell": the best profit so far (cash spent counts
        // as negative) for someone who has finished that step by today. The holding states start
        // at a value no real plan can reach: the lowest profit after a buy is -10^5.
        int buy1 = Integer.MIN_VALUE / 2, buy2 = Integer.MIN_VALUE / 2;
        int sell1 = 0, sell2 = 0;

        for (int p : prices) {
            // Keep yesterday's value, or take today's trade from the previous step. Reading the
            // predecessor's value from today means buying and selling on the same day, which adds
            // 0, so plans with fewer trades show up in sell2 too.
            buy1 = Math.max(buy1, -p);
            sell1 = Math.max(sell1, buy1 + p);
            buy2 = Math.max(buy2, sell1 - p);
            sell2 = Math.max(sell2, buy2 + p);
        }
        return sell2; // >= sell1 >= 0: two trades, one, or none
    }
}
