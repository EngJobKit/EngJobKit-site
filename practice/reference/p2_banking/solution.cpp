#include <bits/stdc++.h>
using namespace std;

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
    struct Account {
        int createdAt;
        // The account exists for createdAt <= t < deletedAt; INT_MAX while it is still alive.
        int deletedAt = INT_MAX;
        int balance = 0;
        // Money sent out: transfers and executed scheduled payments. topSpenders ranks by this.
        int outgoing = 0;
        // (timestamp, balance), appended on every balance change, in time order, so it can be
        // binary searched.
        vector<pair<long long, int>> history = {};
    };

    enum class Status { Pending, Done, Skipped, Cancelled };

    struct Payment {
        long long due; // 64-bit, because timestamp + delay could pass the largest int
        int seq; // creation order; also the number in "paymentN"
        // A pointer to the account, not its id: mergeAccounts re-points this to the target. That
        // is safe while the payment sits in the queue, because it is not part of the ordering.
        Account* account;
        int amount;
        Status status = Status::Pending;
    };

    // priority_queue puts the LARGEST item on top, so this says "a runs after b" to get the
    // earliest due first, ties broken by creation order: exactly the order the problem requires.
    struct RunsLater {
        bool operator()(const Payment* a, const Payment* b) const {
            return a->due != b->due ? a->due > b->due : a->seq > b->seq;
        }
    };

    // Every account that ever used an id, oldest first. This map owns the accounts. They are
    // held by unique_ptr so that they never move: in a plain vector<Account>, adding one could
    // relocate the others and leave every Account* below dangling.
    unordered_map<string, vector<unique_ptr<Account>>> incarnations;
    unordered_map<string, Account*> accounts; // live accounts only
    // payment id -> Payment, for cancelPayment. Its size also numbers the next payment, because
    // ids are never reused. An unordered_map never moves its elements, so pointing into it is safe.
    unordered_map<string, Payment> payments;
    priority_queue<Payment*, vector<Payment*>, RunsLater> queue;

    // -- helpers: time engine and the only code that changes a balance -----------------
    void advance(int timestamp) {
        // Run every payment due at or before `timestamp`. The heap hands them over in
        // (due, seq) order, which is also the order they must be applied in.
        while (!queue.empty() && queue.top()->due <= timestamp) {
            Payment& payment = *queue.top();
            queue.pop(); // drops the pointer; the Payment itself lives on in `payments`
            // Cancelled payments are not removed from the heap when cancelled (priority_queue
            // can't remove from the middle); they are dropped here when they surface.
            if (payment.status != Status::Pending) continue; // cancelled: lazy deletion
            Account& account = *payment.account;
            if (account.balance >= payment.amount) {
                // Logged at the payment's DUE time, not at `timestamp`, so a later getBalance
                // for any timeAt sees the withdrawal at the moment it really happened.
                setBalance(account, payment.due, account.balance - payment.amount);
                account.outgoing += payment.amount;
                payment.status = Status::Done;
            } else {
                // Would overdraw: skipped, never retried, and it does NOT count as outgoing.
                payment.status = Status::Skipped;
            }
        }
    }

    static void setBalance(Account& account, long long timestamp, int balance) {
        // The only place a balance changes. Updating it and logging history together means
        // the history can never miss a change.
        account.balance = balance;
        account.history.emplace_back(timestamp, balance);
    }

    Account* find(const string& accountId) const {
        // The live account, or nullptr. Not accounts[accountId]: that would add a null entry
        // for an unknown id, and topSpenders would then trip over it.
        auto it = accounts.find(accountId);
        return it == accounts.end() ? nullptr : it->second;
    }

public:
    Bank() {
    }

    // -- Level 1 ------------------------------------------------------------------------
    // Create a new account; return false if the account already exists.
    bool createAccount(int timestamp, string accountId) {
        // Every public method starts with advance, even ones that do not touch payments:
        // one uniform rule is easier to get right than a per-method judgement call.
        advance(timestamp);
        if (find(accountId)) return false;
        // Newest last: getBalance scans from the newest incarnation backwards.
        auto& versions = incarnations[accountId];
        versions.push_back(make_unique<Account>(Account{timestamp}));
        Account& account = *versions.back();
        // The first history entry sits at the creation time, so getBalance always finds an
        // entry for any timeAt inside the account's lifetime.
        setBalance(account, timestamp, 0);
        accounts[accountId] = &account;
        return true;
    }

    // Add amount to the account and return the new balance, or nullopt if it doesn't exist.
    optional<int> deposit(int timestamp, string accountId, int amount) {
        advance(timestamp);
        Account* account = find(accountId);
        if (!account) return nullopt;
        setBalance(*account, timestamp, account->balance + amount);
        return account->balance;
    }

    // Move amount from fromId to toId and return the sender's new balance, or nullopt.
    optional<int> transfer(int timestamp, string fromId, string toId, int amount) {
        advance(timestamp);
        Account* sender = find(fromId);
        Account* receiver = find(toId);
        // Reject an unknown account, a transfer to oneself, or insufficient funds. Nothing has
        // been changed yet, so every failure leaves the bank untouched. The null checks come
        // first, so sender->balance is never read through a null pointer.
        if (!sender || !receiver || sender == receiver || sender->balance < amount) return nullopt;
        setBalance(*sender, timestamp, sender->balance - amount);
        setBalance(*receiver, timestamp, receiver->balance + amount);
        sender->outgoing += amount; // only the sender "spends"; the receiver's total is unchanged
        return sender->balance;
    }

    // -- Level 2 ------------------------------------------------------------------------
    // Return the top n accounts by total outgoing money, as "id(total), ...".
    string topSpenders(int timestamp, int n) {
        advance(timestamp);
        // Only live accounts are ranked, so a merged-away account drops out (its total moved to
        // the merge target). Sorting (-outgoing, id) pairs gives outgoing descending, then id
        // ascending.
        vector<pair<int, string>> ranked;
        for (const auto& [id, account] : accounts) ranked.emplace_back(-account->outgoing, id);
        sort(ranked.begin(), ranked.end());
        string out;
        for (int i = 0; i < min<int>(n, ranked.size()); i++) {
            if (i > 0) out += ", ";
            out += ranked[i].second + "(" + to_string(-ranked[i].first) + ")";
        }
        return out;
    }

    // -- Level 3 ------------------------------------------------------------------------
    // Schedule a withdrawal at timestamp + delay; return "paymentN", or nullopt.
    optional<string> schedulePayment(int timestamp, string accountId, int amount, int delay) {
        advance(timestamp);
        Account* account = find(accountId);
        if (!account) return nullopt;
        // A failed schedule never creates a Payment, so it never consumes an id.
        int seq = (int)payments.size() + 1;
        string paymentId = "payment" + to_string(seq);
        // Widen before adding: `timestamp + delay` alone would be computed as an int.
        payments[paymentId] = Payment{(long long)timestamp + delay, seq, account, amount};
        // This only registers the payment. No money moves until advance reaches its due time.
        queue.push(&payments[paymentId]);
        return paymentId;
    }

    // Cancel a pending payment of this account; return false if that isn't possible.
    bool cancelPayment(int timestamp, string accountId, string paymentId) {
        advance(timestamp);
        auto it = payments.find(paymentId);
        // Only a payment that has not run, been skipped or been cancelled can be cancelled.
        if (it == payments.end() || it->second.status != Status::Pending) return false;
        // Compare with the account that has this id NOW. This also covers a missing account
        // (nullptr is never the payment's account), and after a merge the payment belongs to
        // the target, so only the target's id works.
        if (it->second.account != find(accountId)) return false;
        // Marking it is enough: advance discards cancelled payments when they come due.
        it->second.status = Status::Cancelled;
        return true;
    }

    // -- Level 4 ------------------------------------------------------------------------
    // Move source's balance, outgoing and pending payments to target, then delete source.
    bool mergeAccounts(int timestamp, string targetId, string sourceId) {
        // advance runs first, so payments due up to now have already hit the OLD accounts.
        advance(timestamp);
        Account* target = find(targetId);
        Account* source = find(sourceId);
        if (!target || !source || target == source) return false;
        // The id is free to be re-created as a brand-new account. Only the pointer goes: the
        // Account stays alive in `incarnations`.
        accounts.erase(sourceId);
        // Pending payments follow the money: re-point them from the source to the target. A
        // priority_queue can't be looped over, so go through `payments`. Finished ones get
        // re-pointed as well, which is harmless: nothing reads their account again.
        for (auto& [id, payment] : payments) {
            if (payment.account == source) payment.account = target;
        }
        // Totals carry over, so topSpenders ranks the merged account by its combined outgoing.
        target->outgoing += source->outgoing;
        // One history entry at the merge time. The target's earlier entries are not touched, so
        // its earlier balances stay unchanged.
        setBalance(*target, timestamp, target->balance + source->balance);
        // Close the source's lifetime, so getBalance still answers for times before the merge.
        source->deletedAt = timestamp;
        return true;
    }

    // Return the account's balance right after all operations at timeAt, or nullopt.
    optional<int> getBalance(int timestamp, string accountId, int timeAt) {
        advance(timestamp);
        auto versions = incarnations.find(accountId);
        if (versions == incarnations.end()) return nullopt;
        // An id can be deleted by a merge and re-created, and each Account has its own history.
        // So find the incarnation that was alive at timeAt, newest first.
        for (auto it = versions->second.rbegin(); it != versions->second.rend(); ++it) {
            const Account& account = **it; // iterator -> unique_ptr -> Account
            // Half-open lifetime: alive from createdAt up to, but not including, deletedAt.
            if (account.createdAt <= timeAt && timeAt < account.deletedAt) {
                // upper_bound returns the first entry with timestamp > timeAt, so the entry
                // just before it is the balance after ALL operations at timeAt. There is always
                // one: history starts at createdAt and timeAt >= createdAt.
                // (Comparing with the pair {timeAt, INT_MAX} makes only the timestamp matter.)
                auto next = upper_bound(account.history.begin(), account.history.end(),
                                        pair<long long, int>(timeAt, INT_MAX));
                return prev(next)->second;
            }
        }
        return nullopt;
    }
};
