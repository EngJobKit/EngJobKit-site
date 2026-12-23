import java.util.*;

class RecentCounter {
    // The times of the requests still inside the window, oldest at the front.
    private final ArrayDeque<Integer> times = new ArrayDeque<>();

    public RecentCounter() {}

    public int ping(int t) {
        times.addLast(t);
        // Times only grow, so a request older than t - 3000 is out of every later window too.
        while (times.peekFirst() < t - 3000) times.pollFirst();
        return times.size();
    }
}
