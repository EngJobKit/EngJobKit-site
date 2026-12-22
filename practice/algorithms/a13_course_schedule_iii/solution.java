import java.util.*;

class Solution {
    public int scheduleCourse(int[][] courses) {
        // Earliest deadline first: any set of courses that can be taken on time can be taken in
        // lastDay order, so decide course by course in that order. clone copies only the outer
        // array, which is enough to leave the caller's order alone.
        int[][] byLastDay = courses.clone();
        Arrays.sort(byLastDay, Comparator.comparingInt(course -> course[1]));

        // The durations of the courses taken so far. PriorityQueue is a min-heap by default;
        // the reversed order puts the longest on top.
        PriorityQueue<Integer> taken = new PriorityQueue<>(Comparator.reverseOrder());
        int day = 0; // the day on which the courses taken so far finish

        for (int[] course : byLastDay) {
            int duration = course[0], lastDay = course[1];
            taken.add(duration);
            day += duration;
            if (day > lastDay) { // late (finishing exactly on lastDay is fine)
                // Drop the longest course taken so far, which may be this one. The count is the
                // same as before this course, every remaining course finishes no later than
                // before, and the total is as small as it can be for that count. One drop is
                // enough: the longest is at least as long as this course, so we finish no later
                // than the previous finishing day, which met an earlier deadline.
                day -= taken.remove();
            }
        }
        return taken.size();
    }
}
