import java.util.*;

class Solution {
    public boolean canAttendMeetings(int[][] intervals) {
        // In order of start time, a clash always shows up between two neighbours: if a meeting
        // clashes with any earlier one, it clashes with the meeting just before it.
        // clone() copies the outer array, so the caller's order is left alone, and comparingInt
        // avoids the a[0] - b[0] habit, which overflows when values are far apart.
        int[][] meetings = intervals.clone();
        Arrays.sort(meetings, Comparator.comparingInt(m -> m[0]));
        for (int i = 1; i < meetings.length; i++) {
            // Strictly before: starting at the moment the previous meeting ends is fine.
            if (meetings[i][0] < meetings[i - 1][1]) return false;
        }
        return true;  // also covers zero or one meeting
    }
}
