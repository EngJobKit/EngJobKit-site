#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<tuple<string, int, string>> convert(vector<pair<int, vector<string>>>& samples) {
        vector<tuple<string, int, string>> events;
        // The previous sample's stack; empty before the first sample. A span is a view of a
        // vector that lives elsewhere (in samples), so `prev = stack` below copies no strings.
        span<const string> prev;
        for (const auto& [time, stack] : samples) {  // const auto&: don't copy each sample
            // A frame is the same call in both samples only if it and all its callers match:
            // that holds exactly for the longest common prefix of the two stacks.
            size_t common = 0;
            const size_t limit = min(prev.size(), stack.size());
            while (common < limit && prev[common] == stack[common]) common++;
            // prev's frames above the prefix have returned. Walk them backwards so the
            // innermost call ends first (a callee returns before its caller). i is one past
            // the frame, because an unsigned index can't go below 0: `i >= common` with common = 0
            // would never be false.
            for (size_t i = prev.size(); i > common; i--) {
                events.emplace_back("end", time, prev[i - 1]);
            }
            // stack's frames above the prefix are new calls: outermost first (a caller is
            // entered before the functions it calls).
            for (size_t i = common; i < stack.size(); i++) {
                events.emplace_back("start", time, stack[i]);
            }
            prev = stack;
        }
        // Calls still on the last stack get no end event: we never see them return.
        return events;
    }
};
