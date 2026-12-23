import java.util.*;

class Solution {
    public int[] dailyTemperatures(int[] temperatures) {
        int n = temperatures.length;
        int[] answer = new int[n]; // Java zero-fills it: days never popped have no warmer day
        // Days still waiting for a warmer day, as indices. Their temperatures never rise from
        // bottom to top: a warmer day would already have popped the colder ones below it.
        // An int array with a top counter is a stack without boxing every index.
        int[] waiting = new int[n];
        int top = 0; // the number of waiting days
        for (int today = 0; today < n; today++) {
            // Today answers every waiting day that is strictly colder, newest first.
            while (top > 0 && temperatures[waiting[top - 1]] < temperatures[today]) {
                int day = waiting[--top];
                answer[day] = today - day;
            }
            waiting[top++] = today; // today now waits for a warmer day of its own
        }
        return answer;
    }
}
