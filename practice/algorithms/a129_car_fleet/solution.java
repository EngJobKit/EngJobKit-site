import java.util.*;

class Solution {
    public int carFleet(int target, int[] position, int[] speed) {
        int n = position.length;
        // Only the cars ahead can slow a car down, so go from the car nearest the destination
        // backwards. Pair each position with its speed before sorting.
        int[][] cars = new int[n][];
        for (int i = 0; i < n; i++) cars[i] = new int[] {position[i], speed[i]};
        Arrays.sort(cars, (a, b) -> Integer.compare(b[0], a[0])); // nearest the target first

        int fleets = 0;
        double ahead = 0; // when the fleet just ahead arrives: the latest arrival so far
        for (int[] car : cars) {
            double solo = (double) (target - car[0]) / car[1]; // hours on an empty road
            if (solo > ahead) {
                // It can't reach the fleet ahead before the destination: a new fleet.
                fleets++;
                ahead = solo;
            }
            // Otherwise it catches up, at the destination at the latest, and joins that fleet.
            // Equal fractions give equal doubles, so "exactly at the destination" works.
        }
        return fleets;
    }
}
