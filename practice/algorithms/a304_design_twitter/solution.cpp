#include <bits/stdc++.h>
using namespace std;

class Twitter {
    int time = 0;  // ticks once per tweet: a larger time means a more recent tweet
    // user -> their tweets as {time, tweetId}, oldest first, so the newest is always last.
    unordered_map<int, vector<pair<int, int>>> tweets;
    // user -> the users they follow.
    unordered_map<int, unordered_set<int>> following;

public:
    Twitter() {}

    void postTweet(int userId, int tweetId) { tweets[userId].push_back({time++, tweetId}); }

    vector<int> getNewsFeed(int userId) {
        // A k-way merge of the user's list and each followee's, newest first, stopped at 10.
        // Entries are {time, user, index in that user's list}; priority_queue is a max-heap,
        // so the newest tweet is on top. Times are unique, so ties never happen.
        priority_queue<tuple<int, int, int>> heap;
        auto push = [&](int user, int i) { heap.push({tweets[user][i].first, user, i}); };
        auto add = [&](int user) {
            auto it = tweets.find(user);
            if (it != tweets.end() && !it->second.empty()) push(user, it->second.size() - 1);
        };
        add(userId);
        auto it = following.find(userId);
        if (it != following.end()) {
            for (int user : it->second) add(user);
        }
        vector<int> feed;
        while (!heap.empty() && feed.size() < 10) {
            int user = get<1>(heap.top()), i = get<2>(heap.top());  // the newest tweet left
            heap.pop();
            feed.push_back(tweets[user][i].second);
            if (i > 0) push(user, i - 1);  // the same user's next newest takes its place
        }
        return feed;
    }

    void follow(int followerId, int followeeId) {
        // Your own tweets are always in your feed, so following yourself changes nothing.
        if (followerId != followeeId) following[followerId].insert(followeeId);
    }

    void unfollow(int followerId, int followeeId) {
        auto it = following.find(followerId);
        if (it != following.end()) it->second.erase(followeeId);  // no error if not following
    }
};
