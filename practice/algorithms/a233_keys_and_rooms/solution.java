import java.util.*;

class Solution {
    public boolean canVisitAllRooms(int[][] rooms) {
        // The keys make a directed graph: room i -> room j when room i holds key j. The rooms we
        // can open are exactly the rooms reachable from room 0, so search from it.
        boolean[] seen = new boolean[rooms.length];
        seen[0] = true; // room 0 is unlocked
        ArrayDeque<Integer> stack = new ArrayDeque<>(); // rooms to search: no recursion needed
        stack.push(0);
        int opened = 1;
        while (!stack.isEmpty()) {
            int room = stack.pop();
            for (int key : rooms[room]) {
                if (!seen[key]) { // a new room: mark it now, so it is pushed only once
                    seen[key] = true;
                    opened++;
                    stack.push(key);
                }
            }
        }
        return opened == rooms.length;
    }
}
