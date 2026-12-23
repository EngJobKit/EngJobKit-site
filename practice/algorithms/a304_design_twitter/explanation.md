## Understand the problem

Four of the five methods only record things. All the work is in `getNewsFeed`: from the reader's
own tweets and those of everyone they follow right now, return the 10 newest, newest first.

Take this sequence, in which user 1 follows users 2 and 3:

| Time | Call | User 1's feed afterwards |
|---|---|---|
| 0 | `postTweet(2, 15)` | `[15]` |
| 1 | `postTweet(1, 40)` | `[40, 15]` |
| 2 | `postTweet(3, 22)` | `[22, 40, 15]` |
| 3 | `postTweet(2, 37)` | `[37, 22, 40, 15]` |
| 4 | `postTweet(3, 8)` | `[8, 37, 22, 40, 15]` |
| 5 | `postTweet(1, 93)` | `[93, 8, 37, 22, 40, 15]` |
| 6 | `postTweet(2, 51)` | `[51, 93, 8, 37, 22, 40, 15]` |

The ids are in no particular order, so "newest" has to come from when each tweet was posted.

Cases to settle before designing anything:

- **Ids aren't times.** Sorting by tweet id gives the wrong feed (Example 1).
- **Fewer than 10 tweets**: return them all. **None**: return `[]`.
- **Following yourself, or unfollowing yourself**, changes nothing: your own tweets are always in.
- **Unfollowing someone you don't follow**, or following someone twice, changes nothing.
- **Unfollowing hides old tweets too**, because the feed is computed from the current follows.
- **Following isn't passed on**: the feed holds the reader's followees, not theirs.

## The simple design: one list of every tweet

Store each tweet as `(userId, tweetId)` in one list, in posting order, and for a feed walk back
from the newest end:

```python
def getNewsFeed(self, userId: int) -> list[int]:
    sources = self.following.get(userId, set()) | {userId}
    feed = []
    for author, tweet in reversed(self.tweets):  # newest first
        if author in sources:
            feed.append(tweet)
            if len(feed) == 10:
                break
    return feed
```

It is correct, and a feed for someone whose friends post a lot stops early. But the walk is
**O(T)** for `T` tweets in the whole network: a reader who follows two quiet users reads past
every tweet anyone else has posted since, on every refresh. In a real network that is millions of
tweets per feed.

The second design people reach for keeps a list per user and, for a feed, gathers every tweet of
the reader and their followees and sorts them. Its cost is **O(m log m)** for the `m` tweets
those users have ever posted, which keeps growing for as long as they keep posting.

The tests here can't catch these designs by their time. A quiet reader in a busy network is the
right trap, but the biggest one that fits in a test (1,800 tweets, then 2,000 feed requests)
costs the single list less than a tenth of a second in Python: too little room for a time limit
that rejects it and that the heap merge still passes comfortably in every language. Expect the interviewer to ask what happens with a billion
tweets, which is exactly where they fall over.

## The key insight: merge the lists, newest first

Keep a list of tweets per user, in posting order, and stamp each tweet with a counter that goes
up by one per tweet. Each list is then sorted by time, and a feed only needs the lists of the
reader and their followees. Here are the three lists from the sequence above, written `id@time`:

```array
label: user 1
values: 40@1 93@5
---
label: user 2
values: 15@0 37@3 51@6
---
label: user 3
values: 22@2 8@4
caption: each user's tweets, oldest first: the newest is always last
```

The 10 newest tweets across `k` sorted lists is a **k-way merge**, cut short at 10, the same as
in [Merge k Sorted Lists](#/algo/problem/a42_merge_k_sorted_lists) but newest first. A
[heap](#/algo/learn/data-structures/heaps) holds the newest tweet not yet taken from each list.
The newest of those is the newest tweet left anywhere, so pop it, add it to the feed, and push the
tweet before it in the same list. Below are the heap's contents in the order `heapq` stores them,
with the top (the next tweet out) highlighted:

```array
label: heap
values: 51@6 93@5 8@4
highlight: 0
caption: start: the last tweet of each list. Feed: empty
---
label: heap
values: 93@5 8@4 37@3
highlight: 0
caption: popped 51 and pushed user 2's next, 37. Feed: 51
---
label: heap
values: 8@4 37@3 40@1
highlight: 0
caption: popped 93 and pushed user 1's next, 40. Feed: 51 93
---
label: heap
values: 37@3 40@1 22@2
highlight: 0
caption: popped 8 and pushed user 3's next, 22. Feed: 51 93 8
---
label: heap
values: 22@2 40@1 15@0
highlight: 0
caption: popped 37 and pushed 15. Feed: 51 93 8 37
```

Three more pops empty the heap, giving the feed `[51, 93, 8, 37, 22, 40, 15]`. With more tweets,
the loop would stop after the tenth pop. The heap never holds more than one tweet per list, and
the lists of users the reader doesn't follow are never touched.

## The solution

```solution
```

**Why it's correct.** Each list is sorted by time, and the heap holds the newest untaken tweet of
every list. Any tweet still in a list is older than the one of its list in the heap, so the heap's
top is the newest tweet not yet in the feed. Popping it ten times gives the ten newest in order.

What to watch for:

- **A counter, not the tweet id**, orders the tweets. Times are unique, so heap entries never tie,
  and `heapq` never goes on to compare the rest of the tuple.
- **The reader joins the sources only inside `getNewsFeed`.** Adding them to their own follow
  set, or allowing `follow(u, u)` into it, invites bugs: building the sources as
  `[userId] + list(following)` would then list the reader twice and duplicate their tweets.
- **`discard`, not `remove`**, for unfollow: `remove` raises `KeyError` when the user wasn't
  followed.
- **`dict.get` instead of a `defaultdict`** when reading. Looking up a `defaultdict` adds an empty
  entry for every user who merely asks for a feed.

## Complexity

With `k` the number of users the reader follows:

| Method | Time |
|---|---|
| `Twitter()` | O(1) |
| `postTweet(userId, tweetId)` | O(1), an append |
| `follow`, `unfollow` | O(1) on average, a set operation |
| `getNewsFeed(userId)` | O(k + 10 log k): build the heap in O(k), then at most 10 pops and pushes |

Compare O(T) for the single list, where `T` counts every tweet in the network. Space is
**O(T + F)** for `T` tweets and `F` follow relationships, and O(k) more during a feed for the
heap and the set of sources.

## Pitfalls and variations

- **Sorting by tweet id**, or returning the feed oldest first.
- **Returning more than 10**, for example by collecting everything and forgetting to cut it.
- **A simpler merge that is also fine**: take the last 10 tweets of each source list, sort those
  at most `10(k + 1)` tweets, and keep the first 10. That is O(k log k), barely worse, and an
  interviewer will usually accept it if you say why it is bounded.
- **Follow-up: millions of readers.** This design computes the feed when it is read ("pull" or
  fan-out on read). The alternative is to push each new tweet into every follower's stored feed
  when it is posted (fan-out on write): reads become a lookup, writes cost one insert per
  follower. That is a disaster for an account with 50 million followers, so real systems mix the
  two, pulling only for the accounts with huge followings.
- **Follow-up: older pages.** Pass the time of the last tweet shown and run the same merge over
  tweets older than it.
- **Follow-up: memory.** If only feeds are ever read, each user's list can keep just their last
  10 tweets.

The [heaps and top-k](#/algo/learn/patterns/heaps-and-top-k) pattern covers k-way merges, and
[hash maps and sets](#/algo/learn/data-structures/hash-maps-and-sets) the O(1) follow and unfollow.
