import heapq


class Twitter:
    def __init__(self) -> None:
        # A clock that ticks once per tweet: a larger time means a more recent tweet. Tweet ids
        # say nothing about order, so the time is stored next to each one.
        self.time = 0
        # user -> their tweets as (time, tweetId), oldest first. Appending keeps the order, so
        # a user's newest tweet is always the last one.
        self.tweets: dict[int, list[tuple[int, int]]] = {}
        # user -> the users they follow.
        self.following: dict[int, set[int]] = {}

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets.setdefault(userId, []).append((self.time, tweetId))
        self.time += 1

    def getNewsFeed(self, userId: int) -> list[int]:
        # The feed draws on the user's own tweets and those of everyone they follow. Each of
        # those lists is sorted by time, so this is a k-way merge, stopped after 10 tweets.
        sources = self.following.get(userId, set()) | {userId}
        # A max-heap of the newest tweet not yet taken from each list. heapq is a min-heap, so
        # the time goes in negated. Times are unique, so tuples never compare past it.
        heap = []
        for user in sources:
            tweets = self.tweets.get(user)
            if tweets:
                time, tweet = tweets[-1]
                heap.append((-time, tweet, user, len(tweets) - 1))
        heapq.heapify(heap)  # O(k) for k lists
        feed = []
        while heap and len(feed) < 10:
            _, tweet, user, i = heapq.heappop(heap)  # the newest tweet left in any list
            feed.append(tweet)
            if i > 0:
                # The next newest tweet of the same user takes its place in the heap.
                time, older = self.tweets[user][i - 1]
                heapq.heappush(heap, (-time, older, user, i - 1))
        return feed

    def follow(self, followerId: int, followeeId: int) -> None:
        # A user's own tweets are always in their feed, so following yourself changes nothing;
        # leaving yourself out of the set keeps unfollow(u, u) harmless too.
        if followerId != followeeId:
            self.following.setdefault(followerId, set()).add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        # discard, unlike remove, does nothing when followerId wasn't following followeeId.
        self.following.get(followerId, set()).discard(followeeId)
