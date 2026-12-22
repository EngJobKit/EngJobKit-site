import java.util.*;

// Design in brief
// ---------------
// - Every public method starts with advance(timestamp). It runs the scheduled payments that
//   are due, in (due, seq) order, BEFORE the method does its own work. That is the rule the
//   problem states, and putting it in one place means no method can forget it.
// - A payment is applied at its due time, not at the later call that notices it, and its
//   balance change is logged at that due time. That is what makes getBalance correct.
// - Each Account keeps an append-only history of (timestamp, balance), so getBalance is a
//   binary search instead of a replay.
// - A public id maps to an Account object. Merged-away accounts stay in `incarnations`, so
//   their history can still be queried, and re-creating an id builds a brand-new Account.

class Bank {
    // The account's balance from `timestamp` on, until the next entry.
    private record BalanceChange(long timestamp, int balance) {}

    private static final class Account {
        final int createdAt;
        // The account exists for createdAt <= t < deletedAt; MAX_VALUE while it is still alive.
        int deletedAt = Integer.MAX_VALUE;
        int balance = 0;
        // Money sent out: transfers and executed scheduled payments. topSpenders ranks by this.
        int outgoing = 0;
        // Appended to on every balance change, in time order, so it can be binary searched.
        final List<BalanceChange> history = new ArrayList<>();

        Account(int createdAt) {
            this.createdAt = createdAt;
        }
    }

    private enum Status { PENDING, DONE, SKIPPED, CANCELLED }

    private static final class Payment {
        final long due; // a long, because timestamp + delay could pass the largest int
        final int seq; // creation order; also the number in "paymentN"
        final String paymentId;
        // The Account object, not its id: mergeAccounts re-points this to the target. That is
        // safe while the payment sits in the queue, because `account` is not part of the ordering.
        // Changing `due` or `seq` there would silently break the heap, so those are final.
        Account account;
        final int amount;
        Status status = Status.PENDING;

        Payment(long due, int seq, Account account, int amount) {
            this.due = due;
            this.seq = seq;
            this.paymentId = "payment" + seq;
            this.account = account;
            this.amount = amount;
        }
    }

    private final Map<String, Account> accounts = new HashMap<>(); // live accounts only
    // Every account that ever used an id, oldest first.
    private final Map<String, List<Account>> incarnations = new HashMap<>();
    // A min-heap: poll gives the earliest due first and breaks ties by creation order, exactly
    // the order the problem requires payments to run in.
    private final PriorityQueue<Payment> queue = new PriorityQueue<>((a, b) ->
            a.due != b.due ? Long.compare(a.due, b.due) : Integer.compare(a.seq, b.seq));
    // payment id -> Payment, for cancelPayment. Its size also numbers the next payment, because
    // ids are never reused.
    private final Map<String, Payment> payments = new HashMap<>();

    public Bank() {
    }

    // -- helpers: time engine and the only code that changes a balance -----------------
    private void advance(int timestamp) {
        // Run every payment due at or before `timestamp`. The heap hands them over in
        // (due, seq) order, which is also the order they must be applied in.
        while (!queue.isEmpty() && queue.peek().due <= timestamp) {
            Payment payment = queue.poll();
            // Cancelled payments are not removed from the heap when cancelled (removing from
            // the middle of a heap is a linear search); they are dropped here when they surface.
            if (payment.status != Status.PENDING) continue; // cancelled: lazy deletion
            Account account = payment.account;
            if (account.balance >= payment.amount) {
                // Logged at the payment's DUE time, not at `timestamp`, so a later getBalance
                // for any timeAt sees the withdrawal at the moment it really happened.
                setBalance(account, payment.due, account.balance - payment.amount);
                account.outgoing += payment.amount;
                payment.status = Status.DONE;
            } else {
                // Would overdraw: skipped, never retried, and it does NOT count as outgoing.
                payment.status = Status.SKIPPED;
            }
        }
    }

    private void setBalance(Account account, long timestamp, int balance) {
        // The only place a balance changes. Updating it and logging history together means
        // the history can never miss a change.
        account.balance = balance;
        account.history.add(new BalanceChange(timestamp, balance));
    }

    // -- Level 1 ------------------------------------------------------------------------
    /** Create a new account; return false if the account already exists. */
    public boolean createAccount(int timestamp, String accountId) {
        // Every public method starts with advance, even ones that do not touch payments:
        // one uniform rule is easier to get right than a per-method judgement call.
        advance(timestamp);
        if (accounts.containsKey(accountId)) return false;
        Account account = new Account(timestamp);
        // The first history entry sits at the creation time, so getBalance always finds an
        // entry for any timeAt inside the account's lifetime.
        setBalance(account, timestamp, 0);
        accounts.put(accountId, account);
        // Newest last: getBalance scans from the newest incarnation backwards.
        incarnations.computeIfAbsent(accountId, id -> new ArrayList<>()).add(account);
        return true;
    }

    /** Add amount to the account and return the new balance, or null if it doesn't exist. */
    public Integer deposit(int timestamp, String accountId, int amount) {
        advance(timestamp);
        Account account = accounts.get(accountId);
        if (account == null) return null;
        setBalance(account, timestamp, account.balance + amount);
        return account.balance;
    }

    /** Move amount from fromId to toId and return the sender's new balance, or null. */
    public Integer transfer(int timestamp, String fromId, String toId, int amount) {
        advance(timestamp);
        Account sender = accounts.get(fromId);
        Account receiver = accounts.get(toId);
        // Reject an unknown account, a transfer to oneself, or insufficient funds. Nothing has
        // been changed yet, so every failure leaves the bank untouched. The null checks come
        // first, so sender.balance is never read from a missing account.
        if (sender == null || receiver == null || fromId.equals(toId) || sender.balance < amount) {
            return null;
        }
        setBalance(sender, timestamp, sender.balance - amount);
        setBalance(receiver, timestamp, receiver.balance + amount);
        sender.outgoing += amount; // only the sender "spends"; the receiver's total is unchanged
        return sender.balance;
    }

    // -- Level 2 ------------------------------------------------------------------------
    /** Return the top n accounts by total outgoing money, as "id(total), ...". */
    public String topSpenders(int timestamp, int n) {
        advance(timestamp);
        // Only live accounts are ranked, so a merged-away account drops out (its total moved to
        // the merge target). Outgoing descending (b before a), then id ascending.
        List<Map.Entry<String, Account>> ranked = new ArrayList<>(accounts.entrySet());
        ranked.sort((a, b) -> {
            int byOutgoing = Integer.compare(b.getValue().outgoing, a.getValue().outgoing);
            return byOutgoing != 0 ? byOutgoing : a.getKey().compareTo(b.getKey());
        });
        List<String> parts = new ArrayList<>();
        for (int i = 0; i < Math.min(n, ranked.size()); i++) {
            parts.add(ranked.get(i).getKey() + "(" + ranked.get(i).getValue().outgoing + ")");
        }
        return String.join(", ", parts);
    }

    // -- Level 3 ------------------------------------------------------------------------
    /** Schedule a withdrawal at timestamp + delay; return "paymentN", or null. */
    public String schedulePayment(int timestamp, String accountId, int amount, int delay) {
        advance(timestamp);
        Account account = accounts.get(accountId);
        if (account == null) return null;
        // A failed schedule never creates a Payment, so it never consumes an id.
        int seq = payments.size() + 1;
        // Cast before adding: `timestamp + delay` alone would be computed as an int.
        Payment payment = new Payment((long) timestamp + delay, seq, account, amount);
        payments.put(payment.paymentId, payment);
        // This only registers the payment. No money moves until advance reaches its due time.
        queue.add(payment);
        return payment.paymentId;
    }

    /** Cancel a pending payment of this account; return false if that isn't possible. */
    public boolean cancelPayment(int timestamp, String accountId, String paymentId) {
        advance(timestamp);
        Payment payment = payments.get(paymentId);
        // Only a payment that has not run, been skipped or been cancelled can be cancelled.
        if (payment == null || payment.status != Status.PENDING) return false;
        // Compare with the account's CURRENT object; != on objects asks "a different object?",
        // which is what we want here. This also covers a missing account (get returns null,
        // which is never payment.account), and after a merge the payment belongs to the target,
        // so only the target's id works.
        if (payment.account != accounts.get(accountId)) return false;
        // Marking it is enough: advance discards cancelled payments when they come due.
        payment.status = Status.CANCELLED;
        return true;
    }

    // -- Level 4 ------------------------------------------------------------------------
    /** Move source's balance, outgoing and pending payments to target, then delete source. */
    public boolean mergeAccounts(int timestamp, String targetId, String sourceId) {
        // advance runs first, so payments due up to now have already hit the OLD accounts.
        advance(timestamp);
        Account target = accounts.get(targetId);
        Account source = accounts.get(sourceId);
        if (target == null || source == null || target == source) return false;
        accounts.remove(sourceId); // the id is free to be re-created as a brand-new account
        // Pending payments follow the money: re-point them from the source to the target. A
        // PriorityQueue iterates in no particular order, which is fine: we visit all of them.
        for (Payment payment : queue) {
            if (payment.account == source) payment.account = target;
        }
        // Totals carry over, so topSpenders ranks the merged account by its combined outgoing.
        target.outgoing += source.outgoing;
        // One history entry at the merge time. The target's earlier entries are not touched, so
        // its earlier balances stay unchanged.
        setBalance(target, timestamp, target.balance + source.balance);
        // Close the source's lifetime. It stays in `incarnations`, so getBalance still answers
        // for times before the merge.
        source.deletedAt = timestamp;
        return true;
    }

    /** Return the account's balance right after all operations at timeAt, or null. */
    public Integer getBalance(int timestamp, String accountId, int timeAt) {
        advance(timestamp);
        // An id can be deleted by a merge and re-created, and each Account has its own history.
        // So find the incarnation that was alive at timeAt, newest first.
        List<Account> versions = incarnations.getOrDefault(accountId, new ArrayList<>());
        for (int i = versions.size() - 1; i >= 0; i--) {
            Account account = versions.get(i);
            // Half-open lifetime: alive from createdAt up to, but not including, deletedAt.
            if (account.createdAt <= timeAt && timeAt < account.deletedAt) {
                return balanceAt(account.history, timeAt);
            }
        }
        return null;
    }

    private static int balanceAt(List<BalanceChange> history, int timeAt) {
        // Binary search for the position after the last entry with timestamp <= timeAt. The
        // entry just before it is the balance after ALL operations at timeAt, even when several
        // share that timestamp. (Collections.binarySearch may land on any one of them.)
        int lo = 0;
        int hi = history.size();
        while (lo < hi) {
            int mid = (lo + hi) / 2;
            if (history.get(mid).timestamp() <= timeAt) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        // There is always one: history starts at createdAt and timeAt >= createdAt.
        return history.get(lo - 1).balance();
    }
}
