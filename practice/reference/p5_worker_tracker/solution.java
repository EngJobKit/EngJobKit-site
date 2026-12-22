import java.util.*;

// Design in brief
// ---------------
// - A completed session is stored as an immutable (start, end, position, compensation) copy,
//   taken from the worker when the session is closed. A promotion only ever applies while the
//   worker is OUT of a session, so those values equal the ones at the session's start.
//   Promotions therefore never need to rewrite history, and salary can read each session's own
//   rate.
// - promote() only records a pending promotion. register() applies it lazily, at the first
//   entry at or after its startTimestamp.
// - Double-time periods are kept merged and non-overlapping, so a session's bonus is a plain
//   sum of overlaps with no unit counted twice.

class WorkerTracker {
    // A completed session, with the position and pay in effect when it started. Records can't be
    // changed after they are built, which is exactly what we want of the past.
    private record Session(int start, int end, String position, int compensation) {}

    // A pending promotion is never edited, only applied (and cleared) or left alone.
    private record Promotion(String position, int compensation, int startTimestamp) {}

    // A double-time period [start, end).
    private record Period(int start, int end) {}

    private static final class Worker {
        // The CURRENT position and pay. Past sessions keep their own copies.
        String position;
        int compensation;
        // Entry time of the current session; null while out. Integer rather than an int with a
        // special value such as 0 or -1, which could be mistaken for a real time.
        Integer openSince = null;
        Promotion pending = null; // at most one scheduled promotion at a time
        final List<Session> sessions = new ArrayList<>(); // completed sessions only

        Worker(String position, int compensation) {
            this.position = position;
            this.compensation = compensation;
        }

        int timeIn(String wanted) {
            // Time spent in `wanted`, counted from completed sessions only. A worker who has since
            // been promoted away keeps the time they spent in their old position.
            int total = 0;
            for (Session s : sessions) {
                if (s.position().equals(wanted)) total += s.end() - s.start();
            }
            return total;
        }
    }

    private final Map<String, Worker> workers = new HashMap<>();
    private List<Period> doublePeriods = new ArrayList<>(); // sorted, merged, non-overlapping

    public WorkerTracker() {
    }

    // -- helpers ------------------------------------------------------------------------
    // Length of the intersection of the half-open ranges [start, end) and [lo, hi).
    private static int overlap(int start, int end, int lo, int hi) {
        // Disjoint ranges make the difference negative, so clamp it to 0.
        return Math.max(0, Math.min(end, hi) - Math.max(start, lo));
    }

    // -- Level 1 ------------------------------------------------------------------------
    /** Add a worker paid compensation per time unit; return false if the worker exists. */
    public boolean addWorker(int timestamp, String workerId, String position, int compensation) {
        if (workers.containsKey(workerId)) return false;
        workers.put(workerId, new Worker(position, compensation));
        return true;
    }

    /** Alternate between entering and leaving; return "registered" or "invalid_request". */
    public String register(int timestamp, String workerId) {
        Worker worker = workers.get(workerId);
        if (worker == null) return "invalid_request";
        // One method toggles the worker: out -> in on one call, in -> out on the next.
        if (worker.openSince == null) { // entering: a due promotion applies first
            Promotion promotion = worker.pending;
            // `>=`: a promotion that starts exactly at this entry applies to this very session.
            if (promotion != null && timestamp >= promotion.startTimestamp()) {
                worker.position = promotion.position();
                worker.compensation = promotion.compensation();
                worker.pending = null;
            }
            worker.openSince = timestamp;
        } else { // leaving: store what was true when the session started
            // The promotion could not have been applied mid-session, so the worker's current
            // position and pay are still the ones from the session's start.
            worker.sessions.add(
                    new Session(worker.openSince, timestamp, worker.position, worker.compensation));
            worker.openSince = null;
        }
        return "registered";
    }

    /** Return the total time across completed sessions, or null for a missing worker. */
    public Integer get(int timestamp, String workerId) {
        Worker worker = workers.get(workerId);
        if (worker == null) return null;
        // Only completed sessions count: an open session adds nothing until the worker leaves.
        int total = 0;
        for (Session s : worker.sessions) total += s.end() - s.start();
        return total;
    }

    // -- Level 2 ------------------------------------------------------------------------
    // One line of the ranking.
    private record Ranked(String workerId, int time) {}

    /** List the top n workers in position by time held in it, as "w1(20), w2(10)". */
    public String topNWorkers(int timestamp, int n, String position) {
        // Only workers whose CURRENT position matches are listed, but each one is ranked by the
        // time of the sessions they spent in that position (see Worker.timeIn). Workers with
        // 0 time are included.
        List<Ranked> ranked = new ArrayList<>();
        for (Map.Entry<String, Worker> e : workers.entrySet()) {
            Worker worker = e.getValue();
            // equals, not ==: two strings with the same text can be different objects.
            if (worker.position.equals(position)) {
                ranked.add(new Ranked(e.getKey(), worker.timeIn(position)));
            }
        }
        // Time descending (b before a), then id ascending.
        ranked.sort((a, b) -> a.time() != b.time()
                ? Integer.compare(b.time(), a.time())
                : a.workerId().compareTo(b.workerId()));
        List<String> parts = new ArrayList<>();
        for (int i = 0; i < Math.min(n, ranked.size()); i++) {
            parts.add(ranked.get(i).workerId() + "(" + ranked.get(i).time() + ")");
        }
        return String.join(", ", parts);
    }

    // -- Level 3 ------------------------------------------------------------------------
    /** Schedule a promotion from the first entry at or after startTimestamp. */
    public String promote(int timestamp, String workerId, String newPosition, int newCompensation,
            int startTimestamp) {
        Worker worker = workers.get(workerId);
        // One pending promotion per worker: a second one is refused until register() applies
        // the first.
        if (worker == null || worker.pending != null) return "invalid_request";
        // Only record it. Nothing about the worker changes until their next qualifying entry.
        worker.pending = new Promotion(newPosition, newCompensation, startTimestamp);
        return "success";
    }

    /** Return pay for completed sessions inside [startTs, endTs), or null if missing. */
    public Integer calcSalary(int timestamp, String workerId, int startTs, int endTs) {
        Worker worker = workers.get(workerId);
        if (worker == null) return null;
        int total = 0;
        for (Session s : worker.sessions) {
            // Clip the session to the window. An empty result means no overlap at all.
            int lo = Math.max(s.start(), startTs);
            int hi = Math.min(s.end(), endTs);
            if (lo >= hi) continue;
            // Double time pays each doubled unit twice: one extra copy of it. Measure the
            // overlap against the CLIPPED range, so double time outside the window is not paid.
            // The periods are merged and disjoint, so no unit is counted twice here.
            int doubled = 0;
            for (Period d : doublePeriods) doubled += overlap(lo, hi, d.start(), d.end());
            // Pay at the session's own stored rate, not the worker's current one.
            total += (hi - lo + doubled) * s.compensation();
        }
        return total;
    }

    // -- Level 4 ------------------------------------------------------------------------
    /** Make every unit of time inside [startTs, endTs) pay double, for all workers. */
    public void setDoubleTime(int timestamp, int startTs, int endTs) {
        // Why merge: two overlapping double-time periods must not pay triple on the shared
        // part. Sort all periods by start, then fold: a period that starts at or before the end
        // of the previous one extends it; otherwise it begins a new one. (`<=` also joins
        // periods that merely touch, which changes no overlap length.)
        List<Period> periods = new ArrayList<>(doublePeriods);
        periods.add(new Period(startTs, endTs));
        periods.sort((a, b) -> Integer.compare(a.start(), b.start()));
        List<Period> merged = new ArrayList<>();
        for (Period p : periods) {
            int last = merged.size() - 1;
            if (last >= 0 && p.start() <= merged.get(last).end()) {
                Period previous = merged.get(last);
                // max, because the new period may lie entirely inside the previous one.
                merged.set(last, new Period(previous.start(), Math.max(previous.end(), p.end())));
            } else {
                merged.add(p);
            }
        }
        doublePeriods = merged;
    }
}
