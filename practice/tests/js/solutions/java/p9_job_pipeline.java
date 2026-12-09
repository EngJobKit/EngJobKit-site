import java.util.*;

class JobPipeline {
    private static final class Stage {
        final int jobs; // identical jobs, unless durations is set
        final int jobTime;
        final List<Integer> durations; // one per job in a mixed stage, else null
        List<String> after = new ArrayList<>();
        int workers = 1;

        Stage(int jobs, int jobTime, List<Integer> durations) {
            this.jobs = jobs;
            this.jobTime = jobTime;
            this.durations = durations;
        }

        long[] finishTimes() {
            PriorityQueue<Long> free = new PriorityQueue<>();
            for (int i = 0; i < Math.min(workers, durations.size()); i++) free.add(0L);
            long[] finishes = new long[durations.size()];
            for (int i = 0; i < finishes.length; i++) {
                finishes[i] = free.poll() + durations.get(i);
                free.add(finishes[i]);
            }
            return finishes;
        }

        long duration() {
            if (durations == null) return ((long) jobs + workers - 1) / workers * jobTime;
            long last = 0;
            for (long end : finishTimes()) last = Math.max(last, end);
            return last;
        }

        long doneBy(long elapsed) {
            if (durations == null) {
                long waves = elapsed / jobTime;
                return waves >= jobs ? jobs : Math.min(jobs, waves * workers);
            }
            long done = 0;
            for (long end : finishTimes()) {
                if (end <= elapsed) done++;
            }
            return done;
        }
    }

    private final Map<String, Stage> stages = new LinkedHashMap<>();
    private String lastAdded = null;

    public JobPipeline() {
    }

    private void append(String name, Stage stage) {
        if (lastAdded != null) stage.after.add(lastAdded);
        stages.put(name, stage);
        lastAdded = name;
    }

    // {start, end} of a stage, remembered in `times`.
    private long visit(String name, Map<String, long[]> times) {
        long[] known = times.get(name);
        if (known != null) return known[1];
        Stage stage = stages.get(name);
        long start = 0;
        for (String other : stage.after) start = Math.max(start, visit(other, times));
        long end = start + stage.duration();
        times.put(name, new long[] {start, end});
        return end;
    }

    private Map<String, long[]> schedule() {
        Map<String, long[]> times = new HashMap<>();
        for (String name : stages.keySet()) visit(name, times);
        return times;
    }

    private boolean waitsFor(String start, String target) {
        Set<String> seen = new HashSet<>();
        Deque<String> stack = new ArrayDeque<>();
        stack.push(start);
        while (!stack.isEmpty()) {
            String name = stack.pop();
            if (name.equals(target)) return true;
            if (seen.add(name)) {
                for (String other : stages.get(name).after) stack.push(other);
            }
        }
        return false;
    }

    public boolean addStage(int timestamp, String name, int jobs, int jobTime) {
        if (stages.containsKey(name) || jobs < 0 || jobTime <= 0) return false;
        append(name, new Stage(jobs, jobTime, null));
        return true;
    }

    public long jobsCompleted(int timestamp, long timeLimit) {
        Map<String, long[]> times = schedule();
        long total = 0;
        for (Map.Entry<String, Stage> e : stages.entrySet()) {
            total += e.getValue().doneBy(Math.max(0, timeLimit - times.get(e.getKey())[0]));
        }
        return total;
    }

    public long totalTime(int timestamp) {
        long last = 0;
        for (long[] span : schedule().values()) last = Math.max(last, span[1]);
        return last;
    }

    public boolean setWorkers(int timestamp, String name, int workers) {
        Stage stage = stages.get(name);
        if (stage == null || workers <= 0) return false;
        stage.workers = workers;
        return true;
    }

    public String slowestStages(int timestamp, int n) {
        List<String> names = new ArrayList<>(stages.keySet());
        names.sort((a, b) -> {
            int byDuration = Long.compare(stages.get(b).duration(), stages.get(a).duration());
            return byDuration != 0 ? byDuration : a.compareTo(b);
        });
        List<String> parts = new ArrayList<>();
        for (int i = 0; i < Math.min(n, names.size()); i++) {
            parts.add(names.get(i) + "(" + stages.get(names.get(i)).duration() + ")");
        }
        return String.join(", ", parts);
    }

    public boolean addMixedStage(int timestamp, String name, int[] durations) {
        if (stages.containsKey(name)) return false;
        List<Integer> jobs = new ArrayList<>();
        for (int duration : durations) {
            if (duration <= 0) return false;
            jobs.add(duration);
        }
        append(name, new Stage(0, 0, jobs));
        return true;
    }

    public boolean addJob(int timestamp, String name, int duration) {
        Stage stage = stages.get(name);
        if (stage == null || stage.durations == null || duration <= 0) return false;
        stage.durations.add(duration);
        return true;
    }

    public boolean setDependencies(int timestamp, String name, String[] after) {
        if (!stages.containsKey(name)) return false;
        for (String other : after) {
            if (!stages.containsKey(other)) return false;
        }
        for (String other : after) {
            if (waitsFor(other, name)) return false;
        }
        stages.get(name).after = new ArrayList<>(Arrays.asList(after));
        return true;
    }

    public String criticalPath(int timestamp) {
        Map<String, long[]> times = schedule();
        List<String> path = new ArrayList<>();
        Collection<String> candidates = stages.keySet();
        while (!candidates.isEmpty()) {
            String latest = null;
            for (String name : candidates) {
                if (latest == null || times.get(name)[1] > times.get(latest)[1]
                        || (times.get(name)[1] == times.get(latest)[1] && name.compareTo(latest) < 0)) {
                    latest = name;
                }
            }
            path.add(latest);
            candidates = stages.get(latest).after;
        }
        Collections.reverse(path);
        return String.join(" -> ", path);
    }
}
