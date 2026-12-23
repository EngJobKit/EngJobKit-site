import java.util.*;

class Twitter {
    // A clock that ticks once per tweet: a larger time means a more recent tweet.
    private int time = 0;
    // user -> their tweets as {time, tweetId}, oldest first, so the newest is always last.
    private final Map<Integer, List<int[]>> tweets = new HashMap<>();
    // user -> the users they follow.
    private final Map<Integer, Set<Integer>> following = new HashMap<>();

    public Twitter() {
    }

    public void postTweet(int userId, int tweetId) {
        tweets.computeIfAbsent(userId, k -> new ArrayList<>()).add(new int[] {time++, tweetId});
    }

    public List<Integer> getNewsFeed(int userId) {
        // A k-way merge of the user's list and each followee's, newest first, stopped at 10.
        // Heap entries are {time, tweetId, user, index in that user's list}; newest on top.
        PriorityQueue<int[]> heap = new PriorityQueue<>((a, b) -> Integer.compare(b[0], a[0]));
        Set<Integer> sources = new HashSet<>(following.getOrDefault(userId, Collections.emptySet()));
        sources.add(userId);
        for (int user : sources) {
            List<int[]> list = tweets.get(user);
            if (list == null || list.isEmpty()) continue;
            int[] last = list.get(list.size() - 1);
            heap.add(new int[] {last[0], last[1], user, list.size() - 1});
        }
        List<Integer> feed = new ArrayList<>();
        while (!heap.isEmpty() && feed.size() < 10) {
            int[] top = heap.poll();  // the newest tweet left in any list
            feed.add(top[1]);
            int user = top[2], i = top[3];
            if (i > 0) {
                // The same user's next newest tweet takes its place.
                int[] older = tweets.get(user).get(i - 1);
                heap.add(new int[] {older[0], older[1], user, i - 1});
            }
        }
        return feed;
    }

    public void follow(int followerId, int followeeId) {
        // Your own tweets are always in your feed, so following yourself changes nothing.
        if (followerId != followeeId) {
            following.computeIfAbsent(followerId, k -> new HashSet<>()).add(followeeId);
        }
    }

    public void unfollow(int followerId, int followeeId) {
        Set<Integer> set = following.get(followerId);
        if (set != null) set.remove(followeeId);  // no error if not following
    }
}
