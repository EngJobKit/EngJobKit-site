import java.util.*;

class Solution {
    public int[] minInterval(int[][] intervals, int[] queries) {
        // Sweep the intervals by left end while answering the queries from smallest to largest.
        int[][] byLeft = intervals.clone();
        Arrays.sort(byLeft, Comparator.comparingInt(iv -> iv[0]));
        // The positions of the queries, in increasing order of value, so each answer can go
        // back where its query was.
        Integer[] order = new Integer[queries.length];
        for (int j = 0; j < order.length; j++) order[j] = j;
        Arrays.sort(order, Comparator.comparingInt(j -> queries[j]));

        int[] answers = new int[queries.length];
        // The intervals that have started, smallest size first, as {size, right}. Some may have
        // ended already; they're dropped when they reach the top.
        PriorityQueue<int[]> started = new PriorityQueue<>(Comparator.comparingInt(e -> e[0]));
        int i = 0;
        for (int j : order) {
            int q = queries[j];
            while (i < byLeft.length && byLeft[i][0] <= q) {
                started.add(new int[] {byLeft[i][1] - byLeft[i][0] + 1, byLeft[i][1]});
                i++;
            }
            // Ended before q means ended before every later query too: drop it for good.
            while (!started.isEmpty() && started.peek()[1] < q) started.poll();
            answers[j] = started.isEmpty() ? -1 : started.peek()[0];
        }
        return answers;
    }
}
