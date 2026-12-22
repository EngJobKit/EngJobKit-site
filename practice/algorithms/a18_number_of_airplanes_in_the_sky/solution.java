import java.util.*;

class Solution {
    /** Something that changes the number of planes in the sky: +1 or -1, at a time. */
    private record Event(int time, int change) {}

    public int countOfAirplanes(int[][] airplanes) {
        // Only takeoffs and landings change the number of planes in the sky, so turn every
        // flight into two events: +1 when it takes off, -1 when it lands.
        List<Event> events = new ArrayList<>();
        for (int[] flight : airplanes) {
            int takeoff = flight[0], landing = flight[1];
            events.add(new Event(takeoff, 1));
            events.add(new Event(landing, -1));
        }

        // Sweep the events in time order. The tie-break matters: at equal times -1 sorts before
        // +1, so a plane landing at t leaves the sky before one taking off at t is counted, and
        // the count never reads higher than it really was.
        events.sort(Comparator.comparingInt(Event::time).thenComparingInt(Event::change));

        int inSky = 0, most = 0;
        for (Event event : events) {
            inSky += event.change();
            most = Math.max(most, inSky);
        }
        return most;
    }
}
