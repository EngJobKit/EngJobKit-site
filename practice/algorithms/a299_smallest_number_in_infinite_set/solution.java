import java.util.*;

class SmallestInfiniteSet {
    // Every integer from next upward is still in the set: one number stands for all of them.
    private int next = 1;
    // The numbers below next that were popped and then added back. A TreeSet does the jobs of
    // Python's heap and set at once: it keeps them sorted and ignores a number added twice.
    private final TreeSet<Integer> returned = new TreeSet<>();

    public SmallestInfiniteSet() {}

    public int popSmallest() {
        // Everything in returned is below next, so its smallest wins if it has one.
        if (!returned.isEmpty()) return returned.pollFirst();
        return next++;
    }

    public void addBack(int num) {
        // A number at or above next was never popped: it's still in the set.
        if (num < next) returned.add(num);
    }
}
