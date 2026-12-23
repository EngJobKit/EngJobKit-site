Design a small social network in which users post short messages (tweets), follow each other and
read a news feed of recent tweets. Implement the class `Twitter`:

- `Twitter()` creates the network, with no tweets and no one following anyone.
- `postTweet(userId, tweetId)` records that `userId` posted a new tweet with the id `tweetId`.
  Every tweet has a different id, and the ids say nothing about order: a later tweet can have a
  smaller id.
- `getNewsFeed(userId)` returns the ids of the **10 most recent** tweets in the user's feed, most
  recent first, or all of them if there are fewer. The feed holds the user's own tweets and the
  tweets of everyone the user follows at the time of the call.
- `follow(followerId, followeeId)` makes `followerId` follow `followeeId`. Following someone you
  already follow changes nothing.
- `unfollow(followerId, followeeId)` makes `followerId` stop following `followeeId`. Unfollowing
  someone you don't follow changes nothing.

Users always see their own tweets, so following or unfollowing yourself changes nothing. Following
is one-way and isn't passed on: if user 1 follows user 2 and user 2 follows user 3, user 1 doesn't
see user 3's tweets. And because the feed depends on who the user follows now, unfollowing someone
also removes their older tweets from it.

`postTweet`, `follow` and `unfollow` should take constant time, and `getNewsFeed` should cost time
that depends on how many users the reader follows, not on how many tweets the whole network has
posted.

Each test makes a sequence of calls on one new `Twitter` and checks what every call returns. In
the examples, `->` shows a call's result; the other calls return nothing.

**Example 1**

```
Twitter()
postTweet(1, 60)
postTweet(2, 50)
getNewsFeed(1)    -> [60]
follow(1, 2)
getNewsFeed(1)    -> [50, 60]
unfollow(1, 2)
getNewsFeed(1)    -> [60]
```

Tweet 50 was posted after tweet 60, so once user 1 follows user 2 it comes first: the feed is in
order of time, not of id. After the unfollow, user 2's tweet leaves the feed again.

**Example 2**

```
Twitter()
follow(2, 1)
postTweet(1, 40)
postTweet(2, 7)
postTweet(1, 93)
postTweet(2, 18)
postTweet(1, 65)
postTweet(2, 2)
postTweet(1, 71)
postTweet(2, 30)
postTweet(1, 88)
postTweet(2, 54)
postTweet(1, 9)
postTweet(2, 26)
getNewsFeed(2)    -> [26, 9, 54, 88, 30, 71, 2, 65, 18, 93]
getNewsFeed(1)    -> [9, 88, 71, 65, 93, 40]
```

User 2's feed has all 12 tweets to choose from and returns the 10 most recent: `40` and `7`, the
two oldest, are left out. User 1 follows no one, so their feed is their own six tweets.

**Example 3**

```
Twitter()
postTweet(5, 3)
follow(5, 5)
unfollow(5, 5)
getNewsFeed(5)    -> [3]
unfollow(5, 8)
getNewsFeed(8)    -> []
```

Unfollowing yourself doesn't hide your own tweets, and unfollowing someone you never followed does
nothing. User 8 has posted nothing and follows no one, so their feed is empty.

**Constraints**

- `1 <= userId, followerId, followeeId <= 500`
- `0 <= tweetId <= 10^4`, and no two tweets have the same id.
- At most `3 * 10^4` calls in total.
