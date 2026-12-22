import java.util.*;

class Solution {
    public int[] nextGreaterElements(int[] nums) {
        int n = nums.length;
        int[] answer = new int[n];
        Arrays.fill(answer, -1); // positions that are never popped keep -1: nothing is greater
        // Positions still waiting for a greater number. Their values never increase from bottom to
        // top, because a new number first pops everything smaller than itself.
        Deque<Integer> waiting = new ArrayDeque<>(); // the usual choice for a stack in Java
        // Two trips round the circle: the second lets the numbers at the start answer the
        // positions near the end.
        for (int i = 0; i < 2 * n; i++) {
            int x = nums[i % n];
            while (!waiting.isEmpty() && nums[waiting.peek()] < x) {
                answer[waiting.pop()] = x; // x is the first greater number this position has met
            }
            if (i < n) waiting.push(i); // each position waits once: only the first trip pushes
        }
        return answer;
    }
}
