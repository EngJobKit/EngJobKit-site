import java.util.*;

class Solution {
    public int maxProfit(int k, int[] prices) {
        int n = prices.length;

        // Each trade needs its own rising stretch, and n days have at most n / 2 of them. When k
        // reaches that, the limit never binds: take every rise. Checking first also keeps a huge
        // k (up to 10^9) from allocating huge arrays below.
        if (k >= n / 2) {
            int total = 0;
            for (int i = 1; i < n; i++) {
                total += Math.max(0, prices[i] - prices[i - 1]);
            }
            return total;
        }

        // buy[t]: best profit while holding the share of trade t; starts below any real value.
        // sell[t]: best profit with at most t trades completed; sell[0] stays 0.
        int[] buy = new int[k + 1];
        int[] sell = new int[k + 1];
        Arrays.fill(buy, Integer.MIN_VALUE / 2); // room to add a price without overflowing

        for (int p : prices) {
            for (int t = 1; t <= k; t++) {
                // Keep yesterday's value, or make this step today. Reading values already updated
                // today means a same-day buy and sell, which adds 0.
                buy[t] = Math.max(buy[t], sell[t - 1] - p);
                sell[t] = Math.max(sell[t], buy[t] + p);
            }
        }
        return sell[k];
    }
}
