import java.util.*;

class Solution {
    public int maxProfit(int[] prices) {
        // Any trade's profit is the sum of the daily changes it holds through, so the best total
        // is the sum of the positive daily changes: hold the share over every rise and no fall.
        int profit = 0;
        for (int day = 1; day < prices.length; day++) {
            profit += Math.max(0, prices[day] - prices[day - 1]);
        }
        return profit;
    }
}
