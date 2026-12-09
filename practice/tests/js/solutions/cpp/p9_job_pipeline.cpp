#include <bits/stdc++.h>
using namespace std;

class JobPipeline {
    struct Stage {
        bool mixed = false;
        int jobs = 0; // identical jobs, unless mixed
        int jobTime = 0;
        vector<int> durations; // one per job in a mixed stage
        vector<string> after;
        int workers = 1;

        vector<long long> finishTimes() const {
            priority_queue<long long, vector<long long>, greater<long long>> free;
            for (int i = 0; i < min<int>(workers, durations.size()); i++) free.push(0);
            vector<long long> finishes;
            for (int duration : durations) {
                long long end = free.top() + duration;
                free.pop();
                free.push(end);
                finishes.push_back(end);
            }
            return finishes;
        }

        long long duration() const {
            if (!mixed) return ((long long)jobs + workers - 1) / workers * jobTime;
            long long last = 0;
            for (long long end : finishTimes()) last = max(last, end);
            return last;
        }

        long long doneBy(long long elapsed) const {
            if (!mixed) {
                long long waves = elapsed / jobTime;
                return waves >= jobs ? jobs : min<long long>(jobs, waves * workers);
            }
            long long done = 0;
            for (long long end : finishTimes()) done += end <= elapsed;
            return done;
        }
    };

    unordered_map<string, Stage> stages;
    vector<string> order; // names in the order added

    void append(const string& name, Stage stage) {
        if (!order.empty()) stage.after = {order.back()};
        stages.emplace(name, std::move(stage));
        order.push_back(name);
    }

    // (start, end) of a stage, remembered in `times`.
    long long visit(const string& name, map<string, pair<long long, long long>>& times) {
        auto known = times.find(name);
        if (known != times.end()) return known->second.second;
        const Stage& stage = stages.at(name);
        long long start = 0;
        for (const string& other : stage.after) start = max(start, visit(other, times));
        long long end = start + stage.duration();
        times[name] = {start, end};
        return end;
    }

    map<string, pair<long long, long long>> schedule() {
        map<string, pair<long long, long long>> times;
        for (const string& name : order) visit(name, times);
        return times;
    }

    bool waitsFor(const string& start, const string& target) {
        unordered_set<string> seen;
        vector<string> stack = {start};
        while (!stack.empty()) {
            string name = stack.back();
            stack.pop_back();
            if (name == target) return true;
            if (seen.insert(name).second) {
                for (const string& other : stages.at(name).after) stack.push_back(other);
            }
        }
        return false;
    }

public:
    JobPipeline() {
    }

    bool addStage(int timestamp, string name, int jobs, int jobTime) {
        if (stages.count(name) || jobs < 0 || jobTime <= 0) return false;
        Stage stage;
        stage.jobs = jobs;
        stage.jobTime = jobTime;
        append(name, stage);
        return true;
    }

    long long jobsCompleted(int timestamp, long long timeLimit) {
        auto times = schedule();
        long long total = 0;
        for (const string& name : order) {
            total += stages.at(name).doneBy(max(0LL, timeLimit - times[name].first));
        }
        return total;
    }

    long long totalTime(int timestamp) {
        long long last = 0;
        for (const auto& [name, span] : schedule()) last = max(last, span.second);
        return last;
    }

    bool setWorkers(int timestamp, string name, int workers) {
        auto it = stages.find(name);
        if (it == stages.end() || workers <= 0) return false;
        it->second.workers = workers;
        return true;
    }

    string slowestStages(int timestamp, int n) {
        vector<pair<long long, string>> ranked; // (-duration, name)
        for (const string& name : order) ranked.emplace_back(-stages.at(name).duration(), name);
        sort(ranked.begin(), ranked.end());
        string out;
        for (int i = 0; i < min<int>(n, ranked.size()); i++) {
            if (i) out += ", ";
            out += ranked[i].second + "(" + to_string(-ranked[i].first) + ")";
        }
        return out;
    }

    bool addMixedStage(int timestamp, string name, const vector<int>& durations) {
        if (stages.count(name)) return false;
        for (int duration : durations) {
            if (duration <= 0) return false;
        }
        Stage stage;
        stage.mixed = true;
        stage.durations = durations;
        append(name, stage);
        return true;
    }

    bool addJob(int timestamp, string name, int duration) {
        auto it = stages.find(name);
        if (it == stages.end() || !it->second.mixed || duration <= 0) return false;
        it->second.durations.push_back(duration);
        return true;
    }

    bool setDependencies(int timestamp, string name, const vector<string>& after) {
        if (!stages.count(name)) return false;
        for (const string& other : after) {
            if (!stages.count(other)) return false;
        }
        for (const string& other : after) {
            if (waitsFor(other, name)) return false;
        }
        stages.at(name).after = after;
        return true;
    }

    string criticalPath(int timestamp) {
        auto times = schedule();
        vector<string> path;
        vector<string> candidates = order;
        while (!candidates.empty()) {
            string latest = candidates[0];
            for (const string& name : candidates) {
                long long end = times[name].second, best = times[latest].second;
                if (end > best || (end == best && name < latest)) latest = name;
            }
            path.push_back(latest);
            candidates = stages.at(latest).after;
        }
        string out;
        for (int i = (int)path.size() - 1; i >= 0; i--) {
            out += path[i];
            if (i) out += " -> ";
        }
        return out;
    }
};
