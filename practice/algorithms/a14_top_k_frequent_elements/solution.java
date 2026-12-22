import java.util.*;

class Solution {
    public int[] topKFrequent(int[] nums, int k) {
        // Step 1: count each value in one pass (value -> count). merge stores 1 for a new value
        // and adds 1 to the count of a known one.
        Map<Integer, Integer> counts = new HashMap<>();
        for (int x : nums) counts.merge(x, 1, Integer::sum);

        // Step 2: bucket sort by count. A count is a whole number from 1 to nums.length, so
        // buckets.get(c) can hold the values that appear exactly c times: no comparisons needed.
        // (A list of lists, because Java can't create an array of a generic type.)
        List<List<Integer>> buckets = new ArrayList<>();
        for (int c = 0; c <= nums.length; c++) buckets.add(new ArrayList<>());
        counts.forEach((value, count) -> buckets.get(count).add(value));

        // Walk from the highest possible count down, collecting values until there are k.
        int[] top = new int[k];
        int size = 0;
        for (int count = nums.length; count >= 1; count--) {
            for (int value : buckets.get(count)) {
                top[size++] = value;
                if (size == k) return top;
            }
        }
        // Only reached if k is larger than the number of distinct values.
        return Arrays.copyOf(top, size);
    }
}
