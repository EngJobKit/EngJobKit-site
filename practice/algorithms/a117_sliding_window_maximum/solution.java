import java.util.*;

class Solution {
    public int[] maxSlidingWindow(int[] nums, int k) {
        int n = nums.length;
        // Indices of the elements that could still be some window's maximum, oldest first.
        // Their values strictly decrease from first to last, so the first is the maximum.
        Deque<Integer> candidates = new ArrayDeque<>();
        int[] result = new int[n - k + 1];
        for (int i = 0; i < n; i++) {
            // An older element <= nums[i] can never be a maximum again: drop it from the back.
            while (!candidates.isEmpty() && nums[candidates.peekLast()] <= nums[i]) {
                candidates.pollLast();
            }
            candidates.offerLast(i);
            // Index i - k has just left the window; if it is still a candidate, it is first.
            if (candidates.peekFirst() == i - k) candidates.pollFirst();
            // Record from the moment the first window is complete.
            if (i >= k - 1) result[i - k + 1] = nums[candidates.peekFirst()];
        }
        return result;
    }
}
