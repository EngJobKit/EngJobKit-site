import java.util.*;

class Solution {
    public int minMeetingRooms(int[][] intervals) {
        // Book the meetings in order of start time, the way the day unfolds. clone() leaves the
        // caller's order alone; comparingInt avoids the overflow-prone a[0] - b[0].
        int[][] meetings = intervals.clone();
        Arrays.sort(meetings, Comparator.comparingInt(m -> m[0]));

        // One entry per room: the time its latest meeting ends. The room that frees up first is
        // on top, and it is the only room a new meeting needs to look at.
        PriorityQueue<Integer> rooms = new PriorityQueue<>();
        for (int[] meeting : meetings) {
            int start = meeting[0], end = meeting[1];
            if (!rooms.isEmpty() && rooms.peek() <= start) {
                rooms.poll();  // the earliest room is free by now: reuse it
            }
            rooms.add(end);  // either the reused room or a new one, busy until `end`
        }
        return rooms.size();  // rooms are reused, never closed
    }
}
