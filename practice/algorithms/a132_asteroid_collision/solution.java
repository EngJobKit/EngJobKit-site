import java.util.*;

class Solution {
    public int[] asteroidCollision(int[] asteroids) {
        // The survivors so far, left to right: some left-movers, then some right-movers. An int
        // array with a size counter is the stack, and its first `size` cells are the answer.
        int[] survivors = new int[asteroids.length];
        int size = 0;
        for (int rock : asteroids) {
            boolean alive = true;
            // Only a rock moving left can hit anything. It meets the survivors nearest first,
            // which is the top of the stack, for as long as they are moving right.
            while (alive && rock < 0 && size > 0 && survivors[size - 1] > 0) {
                int top = survivors[size - 1];
                if (top <= -rock) size--;      // the top is no bigger: it explodes
                if (top >= -rock) alive = false; // the top is no smaller: the rock explodes
            }
            if (alive) survivors[size++] = rock;
        }
        return Arrays.copyOf(survivors, size);
    }
}
