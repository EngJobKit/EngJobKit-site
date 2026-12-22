#include <bits/stdc++.h>
using namespace std;

// Design in brief
// ---------------
// - Two separate concerns. A stage's WORK knows how long it takes and how many of its jobs are
//   done after a given time. The PIPELINE only decides when each stage starts.
// - Identical jobs are arithmetic (waves of `workers` jobs), never a loop: there can be 10^9.
// - Uneven jobs are simulated with a min-heap of the times at which workers become free.
// - Every stage records what it waits for from the start (the previous stage), so dependencies
//   later just replace that list.
// - Times and counts are long long everywhere: 10^9 jobs of a few units each already pass an int.

class JobPipeline {
    struct UniformWork {
        int jobs;
        int jobTime;

        long long duration(int workers) const {
            // Ceiling division, without doubles. The cast makes the whole expression 64-bit;
            // casting only the result would be too late, after an int had already overflowed.
            long long waves = ((long long)jobs + workers - 1) / workers;
            return waves * jobTime;
        }

        long long doneBy(int workers, long long elapsed) const {
            // Only whole waves finish: a job can't be split between workers.
            // No more than `jobs` waves are ever needed. Capping them first keeps the product
            // below 2^62, even for a huge `elapsed`.
            long long waves = min<long long>(jobs, elapsed / jobTime);
            return min<long long>(jobs, waves * workers);
        }
    };

    struct MixedWork {
        vector<int> durations;

        vector<long long> finishTimes(int workers) const {
            // When each worker is next free. greater<> turns priority_queue, which puts the
            // largest on top, into a min-heap. Workers beyond the number of jobs would never get
            // one, so don't make room for them.
            priority_queue<long long, vector<long long>, greater<long long>> free;
            for (int i = 0; i < min<int>(workers, durations.size()); i++) free.push(0);
            vector<long long> finishes;
            for (int duration : durations) {
                long long end = free.top() + duration; // the earliest-free worker takes the job
                free.pop();
                free.push(end);
                finishes.push_back(end);
            }
            return finishes;
        }

        long long duration(int workers) const {
            // The maximum: the last job handed out is not always the last to finish.
            long long last = 0;
            for (long long end : finishTimes(workers)) last = max(last, end);
            return last;
        }

        long long doneBy(int workers, long long elapsed) const {
            // Jobs are listed in input order, not finish order, so check every one of them.
            long long done = 0;
            for (long long end : finishTimes(workers)) {
                if (end <= elapsed) done++;
            }
            return done;
        }
    };

    struct Stage {
        // One or the other. A variant holds the value itself, so there is no base class and
        // nothing to allocate; std::visit calls the lambda with whichever type is inside.
        variant<UniformWork, MixedWork> work;
        vector<string> after; // the stages that must finish before this one starts
        int workers = 1;

        long long duration() const {
            return std::visit([&](const auto& w) { return w.duration(workers); }, work);
        }

        long long doneBy(long long elapsed) const {
            return std::visit([&](const auto& w) { return w.doneBy(workers, elapsed); }, work);
        }
    };

    // When each stage starts and ends on the pipeline's own clock: name -> (start, end).
    using Times = unordered_map<string, pair<long long, long long>>;

    unordered_map<string, Stage> stages;
    vector<string> order; // stage names in the order they were added, which the map doesn't keep

    // -- helpers ------------------------------------------------------------------------
    void append(const string& name, const variant<UniformWork, MixedWork>& work) {
        vector<string> after;
        if (!order.empty()) after.push_back(order.back());
        stages.emplace(name, Stage{work, after});
        order.push_back(name);
    }

    // The span of every stage: each starts when the last stage it waits for ends.
    Times schedule() const {
        Times times;
        for (const string& name : order) visit(name, times);
        return times;
    }

    // Returns when a stage ends, after working out its span if that hasn't been done yet.
    // `times` is a reference, so the whole recursion fills in one table.
    long long visit(const string& name, Times& times) const {
        auto known = times.find(name);
        if (known != times.end()) return known->second.second;
        const Stage& stage = stages.at(name);
        // Dependencies are acyclic (setDependencies rejects loops), so this memoized walk can
        // calculate each stage once, after calculating all its prerequisites.
        long long start = 0;
        for (const string& other : stage.after) start = max(start, visit(other, times));
        long long end = start + stage.duration();
        times[name] = {start, end};
        return end;
    }

    // Whether `start` is `target`, or waits for it directly or through others.
    bool waitsFor(const string& start, const string& target) const {
        unordered_set<string> seen;
        vector<string> stack = {start};
        while (!stack.empty()) {
            string name = stack.back(); // a copy: pop_back destroys the original
            stack.pop_back();
            if (name == target) return true;
            if (seen.insert(name).second) { // false for a name that was already there
                for (const string& other : stages.at(name).after) stack.push_back(other);
            }
        }
        return false;
    }

public:
    JobPipeline() {
    }

    // -- Level 1 ------------------------------------------------------------------------
    // Append a stage of identical jobs; return false if it exists or a number is invalid.
    bool addStage(int timestamp, string name, int jobs, int jobTime) {
        if (stages.contains(name) || jobs < 0 || jobTime <= 0) return false;
        append(name, UniformWork{jobs, jobTime});
        return true;
    }

    // Return how many jobs are finished by timeLimit.
    long long jobsCompleted(int timestamp, long long timeLimit) {
        Times times = schedule();
        long long total = 0;
        for (const auto& [name, stage] : stages) {
            // 0 for a stage that starts after the limit. (0LL, because max needs both sides to
            // have the same type.)
            total += stage.doneBy(max(0LL, timeLimit - times.at(name).first));
        }
        return total;
    }

    // Return when the last job finishes, or 0 with no stages.
    long long totalTime(int timestamp) {
        long long last = 0;
        for (const auto& [name, span] : schedule()) last = max(last, span.second);
        return last;
    }

    // -- Level 2 ------------------------------------------------------------------------
    // Set a stage's worker count; return false for a missing stage or workers <= 0.
    bool setWorkers(int timestamp, string name, int workers) {
        auto it = stages.find(name);
        if (it == stages.end() || workers <= 0) return false;
        it->second.workers = workers;
        return true;
    }

    // Return up to n longest stages as "build(12), test(10)", longest first, then name.
    string slowestStages(int timestamp, int n) {
        // (-duration, name): sorts by longest first, then name. Each duration is worked out once,
        // here, because a mixed stage has to be simulated to get it.
        vector<pair<long long, string>> ranked;
        for (const auto& [name, stage] : stages) ranked.emplace_back(-stage.duration(), name);
        sort(ranked.begin(), ranked.end());
        string out;
        for (int i = 0; i < min<int>(n, ranked.size()); i++) {
            if (i > 0) out += ", ";
            out += ranked[i].second + "(" + to_string(-ranked[i].first) + ")";
        }
        return out;
    }

    // -- Level 3 ------------------------------------------------------------------------
    // Append a stage with one duration per job; return false for invalid input.
    bool addMixedStage(int timestamp, string name, const vector<int>& durations) {
        if (stages.contains(name)) return false;
        for (int duration : durations) {
            if (duration <= 0) return false;
        }
        append(name, MixedWork{durations}); // copies the vector: addJob appends to our own one
        return true;
    }

    // Add a job to a mixed stage; return false if it can't be added.
    bool addJob(int timestamp, string name, int duration) {
        auto it = stages.find(name);
        if (it == stages.end() || duration <= 0) return false;
        // get_if gives a pointer to the MixedWork, or nullptr if the stage holds a UniformWork.
        MixedWork* mixed = get_if<MixedWork>(&it->second.work);
        if (!mixed) return false;
        mixed->durations.push_back(duration);
        return true;
    }

    // -- Level 4 ------------------------------------------------------------------------
    // Make a stage wait for the stages in after; return false for a missing one or a loop.
    bool setDependencies(int timestamp, string name, const vector<string>& after) {
        if (!stages.contains(name)) return false;
        for (const string& other : after) {
            if (!stages.contains(other)) return false;
        }
        // A loop would appear if any new prerequisite is `name` or already waits for it.
        for (const string& other : after) {
            if (waitsFor(other, name)) return false;
        }
        stages.at(name).after = after;
        return true;
    }

    // Return the chain that sets the total time, as "build -> test -> deploy".
    string criticalPath(int timestamp) {
        Times times = schedule();
        vector<string> path;
        vector<string> candidates = order;
        while (!candidates.empty()) {
            // The latest to finish; the name that sorts first breaks ties.
            string latest = candidates[0];
            for (const string& name : candidates) {
                long long end = times.at(name).second, best = times.at(latest).second;
                if (end > best || (end == best && name < latest)) latest = name;
            }
            path.push_back(latest);
            candidates = stages.at(latest).after;
        }
        // Walking from the final stage toward prerequisites builds the path backward.
        reverse(path.begin(), path.end());
        string out;
        for (size_t i = 0; i < path.size(); i++) {
            if (i > 0) out += " -> ";
            out += path[i];
        }
        return out;
    }
};
