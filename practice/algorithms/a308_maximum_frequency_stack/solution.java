import java.util.*;

class FreqStack {
    // val -> how many copies of it are in the stack right now.
    private final Map<Integer, Integer> freq = new HashMap<>();
    // groups.get(f - 1) is a stack of the values that have reached frequency f, in the order
    // they got there. A value with 3 copies is in the first three groups, once per copy.
    private final List<Deque<Integer>> groups = new ArrayList<>();

    public FreqStack() {
    }

    public void push(int val) {
        int f = freq.merge(val, 1, Integer::sum);
        if (f > groups.size()) groups.add(new ArrayDeque<>());  // a new highest frequency
        groups.get(f - 1).push(val);
    }

    public int pop() {
        // The top group holds the most frequent values, and its top is the one that reached
        // that frequency last: the one closest to the top of the stack.
        Deque<Integer> top = groups.get(groups.size() - 1);
        int val = top.pop();
        freq.merge(val, -1, Integer::sum);
        // When the top group empties, the next group down becomes the top: it holds val.
        if (top.isEmpty()) groups.remove(groups.size() - 1);
        return val;
    }
}
