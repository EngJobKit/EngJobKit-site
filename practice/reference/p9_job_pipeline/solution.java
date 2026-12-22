import java.util.*;

// Design in brief
// ---------------
// - Two separate concerns. A stage's WORK knows how long it takes and how many of its jobs are
//   done after a given time. The PIPELINE only decides when each stage starts.
// - Identical jobs are arithmetic (waves of `workers` jobs), never a loop: there can be 10^9.
// - Uneven jobs are simulated with a min-heap of the times at which workers become free.
// - Every stage records what it waits for from the start (the previous stage), so dependencies
//   later just replace that list.
// - Times and counts are longs everywhere: 10^9 jobs of a few units each already pass an int.

class JobPipeline {
    private interface Work {
        long duration(int workers);

        long doneBy(int workers, long elapsed);
    }

    private record UniformWork(int jobs, int jobTime) implements Work {
        public long duration(int workers) {
            // Ceiling division, without doubles. The cast makes the whole expression 64-bit;
            // casting only the result would be too late, after an int had already overflowed.
            long waves = ((long) jobs + workers - 1) / workers;
            return waves * jobTime;
        }

        public long doneBy(int workers, long elapsed) {
            // Only whole waves finish: a job can't be split between workers.
            // No more than `jobs` waves are ever needed. Capping them first keeps the product
            // below 2^62, even for a huge `elapsed`.
            long waves = Math.min(jobs, elapsed / jobTime);
            return Math.min(jobs, waves * workers);
        }
    }

    private record MixedWork(List<Integer> durations) implements Work {
        private List<Long> finishTimes(int workers) {
            // When each worker is next free; the head of the queue is the earliest. Workers beyond
            // the number of jobs would never get one, so don't make room for them.
            PriorityQueue<Long> free = new PriorityQueue<>();
            for (int i = 0; i < Math.min(workers, durations.size()); i++) free.add(0L);
            List<Long> finishes = new ArrayList<>();
            for (int duration : durations) {
                long end = free.poll() + duration; // the earliest-free worker takes the job
                free.add(end);
                finishes.add(end);
            }
            return finishes;
        }

        public long duration(int workers) {
            // The maximum: the last job handed out is not always the last to finish.
            long last = 0;
            for (long end : finishTimes(workers)) last = Math.max(last, end);
            return last;
        }

        public long doneBy(int workers, long elapsed) {
            // Jobs are listed in input order, not finish order, so check every one of them.
            long done = 0;
            for (long end : finishTimes(workers)) {
                if (end <= elapsed) done++;
            }
            return done;
        }
    }

    private static final class Stage {
        final Work work;
        List<String> after; // the stages that must finish before this one starts
        int workers = 1;

        Stage(Work work, List<String> after) {
            this.work = work;
            this.after = after;
        }

        long duration() {
            return work.duration(workers);
        }
    }

    // When a stage starts and ends on the pipeline's own clock.
    private record Span(long start, long end) {}

    // A LinkedHashMap keeps the order the stages were added; a HashMap wouldn't.
    private final Map<String, Stage> stages = new LinkedHashMap<>();
    private String lastAdded = null; // stages are never removed, so this is always the last one

    public JobPipeline() {
    }

    // -- helpers ------------------------------------------------------------------------
    private void append(String name, Work work) {
        List<String> after = new ArrayList<>();
        if (lastAdded != null) after.add(lastAdded);
        stages.put(name, new Stage(work, after));
        lastAdded = name;
    }

    // The span of every stage: each starts when the last stage it waits for ends.
    private Map<String, Span> schedule() {
        Map<String, Span> times = new HashMap<>();
        for (String name : stages.keySet()) visit(name, times);
        return times;
    }

    // Returns when a stage ends, after working out its span if that hasn't been done yet.
    private long visit(String name, Map<String, Span> times) {
        if (!times.containsKey(name)) {
            Stage stage = stages.get(name);
            // Dependencies are acyclic (setDependencies rejects loops), so this memoized walk can
            // calculate each stage once, after calculating all its prerequisites.
            long start = 0;
            for (String other : stage.after) start = Math.max(start, visit(other, times));
            times.put(name, new Span(start, start + stage.duration()));
        }
        return times.get(name).end();
    }

    // Whether `start` is `target`, or waits for it directly or through others.
    private boolean waitsFor(String start, String target) {
        Set<String> seen = new HashSet<>();
        Deque<String> stack = new ArrayDeque<>();
        stack.push(start);
        while (!stack.isEmpty()) {
            String name = stack.pop();
            if (name.equals(target)) return true;
            if (seen.add(name)) { // false for a name that was already there
                for (String other : stages.get(name).after) stack.push(other);
            }
        }
        return false;
    }

    // -- Level 1 ------------------------------------------------------------------------
    /** Append a stage of identical jobs; return false if it exists or a number is invalid. */
    public boolean addStage(int timestamp, String name, int jobs, int jobTime) {
        if (stages.containsKey(name) || jobs < 0 || jobTime <= 0) return false;
        append(name, new UniformWork(jobs, jobTime));
        return true;
    }

    /** Return how many jobs are finished by timeLimit. */
    public long jobsCompleted(int timestamp, long timeLimit) {
        Map<String, Span> times = schedule();
        long total = 0;
        for (Map.Entry<String, Stage> e : stages.entrySet()) {
            Stage stage = e.getValue();
            // 0 for a stage that starts after the limit.
            long elapsed = Math.max(0, timeLimit - times.get(e.getKey()).start());
            total += stage.work.doneBy(stage.workers, elapsed);
        }
        return total;
    }

    /** Return when the last job finishes, or 0 with no stages. */
    public long totalTime(int timestamp) {
        long last = 0;
        for (Span span : schedule().values()) last = Math.max(last, span.end());
        return last;
    }

    // -- Level 2 ------------------------------------------------------------------------
    // One line of the ranking.
    private record Ranked(String name, long duration) {}

    /** Set a stage's worker count; return false for a missing stage or workers <= 0. */
    public boolean setWorkers(int timestamp, String name, int workers) {
        Stage stage = stages.get(name);
        if (stage == null || workers <= 0) return false;
        stage.workers = workers;
        return true;
    }

    /** Return up to n longest stages as "build(12), test(10)", longest first, then name. */
    public String slowestStages(int timestamp, int n) {
        // Work out each duration once, before sorting: a mixed stage has to be simulated, and a
        // comparator that did that would repeat it for every comparison.
        List<Ranked> ranked = new ArrayList<>();
        for (Map.Entry<String, Stage> e : stages.entrySet()) {
            ranked.add(new Ranked(e.getKey(), e.getValue().duration()));
        }
        // Long.compare, not a subtraction cast to int, which can come out with the wrong sign.
        ranked.sort((a, b) -> a.duration() != b.duration()
                ? Long.compare(b.duration(), a.duration())
                : a.name().compareTo(b.name()));
        List<String> parts = new ArrayList<>();
        for (int i = 0; i < Math.min(n, ranked.size()); i++) {
            parts.add(ranked.get(i).name() + "(" + ranked.get(i).duration() + ")");
        }
        return String.join(", ", parts);
    }

    // -- Level 3 ------------------------------------------------------------------------
    /** Append a stage with one duration per job; return false for invalid input. */
    public boolean addMixedStage(int timestamp, String name, int[] durations) {
        if (stages.containsKey(name)) return false;
        List<Integer> jobs = new ArrayList<>(); // a growable copy: addJob appends to it
        for (int duration : durations) {
            if (duration <= 0) return false; // nothing has been stored yet, so just leave
            jobs.add(duration);
        }
        append(name, new MixedWork(jobs));
        return true;
    }

    /** Add a job to a mixed stage; return false if it can't be added. */
    public boolean addJob(int timestamp, String name, int duration) {
        Stage stage = stages.get(name);
        if (stage == null || duration <= 0) return false;
        // instanceof with a name: tests the type and, if it matches, gives us a MixedWork.
        if (!(stage.work instanceof MixedWork mixed)) return false;
        mixed.durations().add(duration);
        return true;
    }

    // -- Level 4 ------------------------------------------------------------------------
    /** Make a stage wait for the stages in after; return false for a missing one or a loop. */
    public boolean setDependencies(int timestamp, String name, String[] after) {
        if (!stages.containsKey(name)) return false;
        for (String other : after) {
            if (!stages.containsKey(other)) return false;
        }
        // A loop would appear if any new prerequisite is `name` or already waits for it.
        for (String other : after) {
            if (waitsFor(other, name)) return false;
        }
        stages.get(name).after = new ArrayList<>(Arrays.asList(after));
        return true;
    }

    /** Return the chain that sets the total time, as "build -> test -> deploy". */
    public String criticalPath(int timestamp) {
        Map<String, Span> times = schedule();
        List<String> path = new ArrayList<>();
        Collection<String> candidates = stages.keySet();
        while (!candidates.isEmpty()) {
            // The latest to finish; the name that sorts first breaks ties.
            String latest = null;
            for (String name : candidates) {
                if (latest == null) {
                    latest = name;
                    continue;
                }
                long end = times.get(name).end();
                long best = times.get(latest).end();
                if (end > best || (end == best && name.compareTo(latest) < 0)) latest = name;
            }
            path.add(latest);
            candidates = stages.get(latest).after;
        }
        // Walking from the final stage toward prerequisites builds the path backward.
        Collections.reverse(path);
        return String.join(" -> ", path);
    }
}
