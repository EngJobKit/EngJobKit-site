#include <bits/stdc++.h>
using namespace std;

class Solution {
    // Reads a stream only from the front, one value at a time, as if it were a live feed.
    struct Feed {
        const vector<int>& stream;  // a reference: copying the stream would defeat the point
        size_t read = 0;            // how many values have been read

        optional<int> next() {  // nullopt marks the end
            if (read == stream.size()) return nullopt;
            return stream[read++];
        }
    };

public:
    vector<int> kCommon(vector<vector<int>>& streams, int k) {
        vector<Feed> feeds;
        for (const vector<int>& stream : streams) feeds.push_back({stream});

        // One entry per stream that still has values: (head, stream index). The heap never holds
        // more than x entries, however long the streams are. priority_queue puts the largest
        // entry on top by default; greater<> makes it the smallest.
        priority_queue<pair<int, int>, vector<pair<int, int>>, greater<>> heap;
        for (int i = 0; i < (int)feeds.size(); i++) {
            if (optional<int> head = feeds[i].next()) heap.push({*head, i});
        }

        vector<int> found;
        // With fewer than k streams left, every unread value is in fewer than k streams.
        while ((int)heap.size() >= k) {
            // The smallest head is the smallest value not handled yet. Every stream containing
            // it has it at the front right now (their smaller values are all handled).
            int value = heap.top().first;
            int count = 0;
            while (!heap.empty() && heap.top().first == value) {
                int i = heap.top().second;
                heap.pop();
                count++;  // each stream has one entry, so this counts streams, not copies
                optional<int> head = feeds[i].next();
                while (head == value) head = feeds[i].next();  // skip its other copies of value
                if (head) heap.push({*head, i});  // the stream's next, larger value
            }
            if (count >= k) found.push_back(value);
        }
        return found;
    }
};
