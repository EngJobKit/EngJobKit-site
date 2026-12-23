**Hint 1.** The simplest design keeps one list of every tweet in posting order. A feed walks back
from the newest end, keeping the tweets whose author is the reader or someone they follow, until
it has 10. What does that cost a reader who follows two quiet users in a network that posts
thousands of tweets a second?

**Hint 2.** Keep each user's tweets in a list of their own, in posting order, so a feed only
touches the lists of the reader and the people they follow. The ids don't tell you which tweet is
newer, so stamp each tweet with a counter that goes up by one per tweet.

**Hint 3.** Each of those lists is already sorted by time. Taking the 10 newest from k sorted
lists is a k-way merge, as in [Merge k Sorted Lists](#/algo/problem/a42_merge_k_sorted_lists):
keep a heap holding the newest tweet not yet taken from each list.

**Hint 4.** Push `(-time, tweetId, user, index)` for the last tweet of each list (`heapq` is a
min-heap, so negate the time). Pop the newest, add its id to the feed, and push the tweet before
it in the same user's list. Stop after 10 pops or when the heap is empty. Keep the follows in a
dict of sets, use `discard` to unfollow, and add the reader to the set of sources when you build
the feed.
