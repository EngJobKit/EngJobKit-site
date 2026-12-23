"""Tests for Design Twitter.

No test has a time limit. The usual slow design keeps every tweet in one list and scans it from
the newest end for the reader's sources (Brute). It is slowest for a quiet reader in a busy
network, but the largest such test that fits in about 100 KB (1,800 tweets, then 2,000 feed
requests) takes it only about 75 ms in Python against about 2 ms for the heap merge, and the
Java and C++ references, at a tenth of the limit, would need more than half of the 4 ms that
leaves. So the large tests check correctness, and the explanation says why the interviewer
still wants the merge."""

import random

TWEET_IDS = range(10_001)


def mixed_calls(n, seed, users, follows=0.15):
    """n random calls among `users` users, each tweet id used once. Users follow and unfollow
    each other (themselves too, now and then) and read their feeds throughout."""
    rng = random.Random(seed)
    ids = rng.sample(TWEET_IDS, n)
    ops = [["Twitter"]]
    for i in range(n):
        r = rng.random()
        a, b = rng.randint(1, users), rng.randint(1, users)
        if r < 0.45:
            ops.append(["postTweet", a, ids[i]])
        elif r < 0.45 + follows:
            ops.append(["follow", a, b])
        elif r < 0.45 + follows + 0.08:
            ops.append(["unfollow", a, b])
        else:
            ops.append(["getNewsFeed", a])
    return ops


def quiet_reader(seed, others, rounds):
    """User 1 follows users 2 and 3, who post now and then, in a network where users 4 to 500
    post `others` tweets. User 1 reads the feed throughout and unfollows and refollows user 3."""
    rng = random.Random(seed)
    ids = rng.sample(TWEET_IDS, others + 3 * rounds)
    ops = [["Twitter"], ["follow", 1, 2], ["follow", 1, 3]]
    k = 0
    for r in range(rounds):
        for _ in range(others // rounds):
            ops.append(["postTweet", rng.randint(4, 500), ids[k]])
            k += 1
        if r % 3 == 0:
            ops.append(["postTweet", rng.choice((2, 3)), ids[k]])
            k += 1
        if r % 7 == 3:
            ops.append(["unfollow", 1, 3])
        if r % 7 == 5:
            ops.append(["follow", 1, 3])
        ops.append(["getNewsFeed", 1])
    return ops


def big_following(seed):
    """User 1 follows 200 users, who post most of 600 tweets, and reads the feed every so
    often: each read merges up to 201 lists."""
    rng = random.Random(seed)
    ids = rng.sample(TWEET_IDS, 600)
    ops = [["Twitter"]] + [["follow", 1, u] for u in range(2, 202)]
    for i in range(600):
        ops.append(["postTweet", rng.randint(1, 250), ids[i]])
        if i % 20 == 19:
            ops.append(["getNewsFeed", 1])
            ops.append(["getNewsFeed", rng.randint(2, 250)])
    return ops


SHOWN = [
    {
        "name": "Example 1",
        "ops": [
            ["Twitter"],
            ["postTweet", 1, 60],
            ["postTweet", 2, 50],
            ["getNewsFeed", 1],
            ["follow", 1, 2],
            ["getNewsFeed", 1],
            ["unfollow", 1, 2],
            ["getNewsFeed", 1],
        ],
        "expect": [None, None, None, [60], None, [50, 60], None, [60]],
    },
    {
        "name": "Example 2",
        "ops": [
            ["Twitter"],
            ["follow", 2, 1],
            ["postTweet", 1, 40],
            ["postTweet", 2, 7],
            ["postTweet", 1, 93],
            ["postTweet", 2, 18],
            ["postTweet", 1, 65],
            ["postTweet", 2, 2],
            ["postTweet", 1, 71],
            ["postTweet", 2, 30],
            ["postTweet", 1, 88],
            ["postTweet", 2, 54],
            ["postTweet", 1, 9],
            ["postTweet", 2, 26],
            ["getNewsFeed", 2],
            ["getNewsFeed", 1],
        ],
        "expect": [None] * 14 + [[26, 9, 54, 88, 30, 71, 2, 65, 18, 93], [9, 88, 71, 65, 93, 40]],
    },
    {
        "name": "Example 3",
        "ops": [
            ["Twitter"],
            ["postTweet", 5, 3],
            ["follow", 5, 5],
            ["unfollow", 5, 5],
            ["getNewsFeed", 5],
            ["unfollow", 5, 8],
            ["getNewsFeed", 8],
        ],
        "expect": [None, None, None, None, [3], None, []],
    },
]

HIDDEN = [
    {
        "name": "nothing posted",
        "ops": [["Twitter"], ["getNewsFeed", 1], ["follow", 1, 2], ["getNewsFeed", 1]],
        "expect": [None, [], None, []],
    },
    {
        "name": "followed before the first tweet",
        "ops": [
            ["Twitter"],
            ["follow", 3, 4],
            ["getNewsFeed", 3],
            ["postTweet", 4, 11],
            ["getNewsFeed", 3],
            ["getNewsFeed", 4],
        ],
        "expect": [None, None, [], None, [11], [11]],
    },
    {
        "name": "unfollowing hides old tweets too",
        "ops": [
            ["Twitter"],
            ["follow", 1, 2],
            ["postTweet", 2, 5],
            ["postTweet", 1, 6],
            ["getNewsFeed", 1],
            ["unfollow", 1, 2],
            ["getNewsFeed", 1],
            ["follow", 1, 2],
            ["getNewsFeed", 1],
        ],
        "expect": [None, None, None, None, [6, 5], None, [6], None, [6, 5]],
    },
    {
        "name": "following twice, unfollowing once",
        "ops": [
            ["Twitter"],
            ["postTweet", 2, 8],
            ["follow", 1, 2],
            ["follow", 1, 2],
            ["unfollow", 1, 2],
            ["getNewsFeed", 1],
        ],
        "expect": [None, None, None, None, None, []],
    },
    {
        "name": "following is one-way and not passed on",
        "ops": [
            ["Twitter"],
            ["follow", 1, 2],
            ["follow", 2, 3],
            ["postTweet", 3, 30],
            ["postTweet", 2, 20],
            ["postTweet", 1, 10],
            ["getNewsFeed", 1],
            ["getNewsFeed", 2],
            ["getNewsFeed", 3],
        ],
        "expect": [None, None, None, None, None, None, [10, 20], [20, 30], [30]],
    },
    {
        "name": "the newest ten of one busy user",
        "ops": [["Twitter"]]
        + [["postTweet", 7, tweet] for tweet in (5, 3, 9, 1, 0, 8, 2, 6, 4, 10000, 7, 11)]
        + [["getNewsFeed", 7]],
        "expect": [None] * 13 + [[11, 7, 10000, 4, 6, 2, 8, 0, 1, 9]],
    },
    {
        "name": "user ids 1 and 500",
        "ops": [
            ["Twitter"],
            ["postTweet", 500, 1],
            ["follow", 1, 500],
            ["postTweet", 1, 2],
            ["getNewsFeed", 1],
            ["getNewsFeed", 500],
        ],
        "expect": [None, None, None, None, [2, 1], [1]],
    },
    {"name": "300 random calls, 4 users", "ops": mixed_calls(300, 3, 4)},
    {"name": "800 random calls, 30 users", "ops": mixed_calls(800, 4, 30, follows=0.25)},
    {"name": "following 200 users", "ops": big_following(5)},
    {"name": "a quiet reader in a busy network", "ops": quiet_reader(6, 1000, 200)},
]


def random_cases(rng: random.Random):
    for _ in range(200):
        yield mixed_calls(rng.randint(1, 40), rng.random(), rng.randint(1, 4))


class Brute:
    """Every tweet in one list, newest last. A feed scans it from the newest end and keeps the
    tweets whose author is the reader or someone the reader follows, up to 10."""

    def __init__(self):
        self.tweets = []  # (userId, tweetId) in posting order
        self.following = {}

    def postTweet(self, userId, tweetId):
        self.tweets.append((userId, tweetId))

    def getNewsFeed(self, userId):
        sources = self.following.get(userId, set()) | {userId}
        feed = []
        for author, tweet in reversed(self.tweets):
            if author in sources:
                feed.append(tweet)
                if len(feed) == 10:
                    break
        return feed

    def follow(self, followerId, followeeId):
        self.following.setdefault(followerId, set()).add(followeeId)

    def unfollow(self, followerId, followeeId):
        self.following.get(followerId, set()).discard(followeeId)
