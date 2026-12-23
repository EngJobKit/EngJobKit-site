import java.util.*;

class Solution {
    public int candy(int[] ratings) {
        int n = ratings.length;
        // Left pass: the length of the rising run ending at i, the fewest candies that satisfy
        // the left-neighbor rule on its own.
        int[] candies = new int[n];
        Arrays.fill(candies, 1);
        for (int i = 1; i < n; i++) {
            if (ratings[i] > ratings[i - 1]) candies[i] = candies[i - 1] + 1;
        }
        // Right pass: the same for right neighbors, kept in `right`; each child needs the max.
        int right = 1, total = candies[n - 1];
        for (int i = n - 2; i >= 0; i--) {
            right = ratings[i] > ratings[i + 1] ? right + 1 : 1;
            candies[i] = Math.max(candies[i], right);
            total += candies[i];
        }
        return total;
    }
}
