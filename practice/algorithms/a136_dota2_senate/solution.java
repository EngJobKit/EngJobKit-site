import java.util.*;

class Solution {
    public String predictPartyVictory(String senate) {
        // Greedy: on their turn, a senator removes the opposing senator who would act next
        // (wrapping around into the next round). Any other opponent acts later, so removing the
        // next one is never worse.
        int n = senate.length();
        // The senators of each party who still vote, in the order of their next turns.
        Deque<Integer> radiant = new ArrayDeque<>();
        Deque<Integer> dire = new ArrayDeque<>();
        for (int i = 0; i < n; i++) {
            if (senate.charAt(i) == 'R') radiant.add(i);
            else dire.add(i);
        }
        while (!radiant.isEmpty() && !dire.isEmpty()) {
            // The smaller front acts first and removes the other front.
            int r = radiant.poll(), d = dire.poll();
            // The one who acted votes again next round: + n puts it behind this round's indices.
            if (r < d) radiant.add(r + n);
            else dire.add(d + n);
        }
        return radiant.isEmpty() ? "Dire" : "Radiant";
    }
}
