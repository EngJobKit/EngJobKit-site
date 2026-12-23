import java.util.*;

class MyQueue {
    // New values go on top of inbox. outbox holds older values with the oldest on top.
    private final Deque<Integer> inbox = new ArrayDeque<>();
    private final Deque<Integer> outbox = new ArrayDeque<>();

    public MyQueue() {}

    public void push(int x) {
        inbox.push(x);
    }

    public int pop() {
        refill();
        return outbox.pop();
    }

    public int peek() {
        refill();
        return outbox.peek();
    }

    public boolean empty() {
        return inbox.isEmpty() && outbox.isEmpty();
    }

    // Pour only when outbox is empty: everything in inbox is newer than everything in outbox.
    // Pouring reverses the order, so inbox's oldest value ends up on top of outbox.
    private void refill() {
        if (outbox.isEmpty()) {
            while (!inbox.isEmpty()) outbox.push(inbox.pop());
        }
    }
}
