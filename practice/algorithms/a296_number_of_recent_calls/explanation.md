## Understand the problem

Each `ping(t)` asks: how many requests have times in `[t - 3000, t]`? Both ends count, and the new
request is always one of them, so the answer is at least 1.

Example 1, one call at a time:

| Call | Window | Requests inside | Returns |
|---|---|---|---|
| `ping(500)` | [-2500, 500] | 500 | 1 |
| `ping(1500)` | [-1500, 1500] | 500, 1500 | 2 |
| `ping(3500)` | [500, 3500] | 500, 1500, 3500 | 3 |
| `ping(3501)` | [501, 3501] | 1500, 3500, 3501 | 3 |

Cases worth saying out loud:

- **The edge of the window.** A request exactly 3,000 ms old still counts; one 3,001 ms old
  doesn't.
- **A long quiet spell** empties the window except for the new request.
- **A burst.** Times are distinct whole milliseconds, so a window holds at most 3,001 requests,
  but it can hold that many.

## Brute force: keep everything, count every time

```python
def ping(self, t: int) -> int:
    self.times.append(t)
    return sum(1 for x in self.times if x >= t - 3000)
```

It's correct, but each call scans the whole history: O(n) per call and O(n²) for n calls, with
memory that grows forever. Keeping only the window but rebuilding the list on every call
(`[x for x in self.times if x >= t - 3000]`) is better, yet still costs up to 3,001 steps per
call during a burst.

## The key insight: the window only moves forward

Times increase, so each window starts later than the one before. A request that falls out of the
window can never come back into a later one, and it can be forgotten for good.

And requests fall out in the order they came in: the oldest first. New ones join at one end, old
ones leave from the other. That is a
[queue](#/algo/learn/data-structures/stacks-and-queues), and the window is a
[sliding window](#/algo/learn/patterns/sliding-window) whose left edge only moves right.

Example 1, followed by `ping(6600)`:

```array
label: queue
values: 500 1500 3500
pointers: front=0 back=3
caption: ping(3500): 500 >= 3500 - 3000, so nothing leaves. Return 3
---
label: queue
values: 500 1500 3500 3501
pointers: front=1 back=4
dim: 0
caption: ping(3501): 500 < 501, so it leaves from the front. Return 3
---
label: queue
values: 1500 3500 3501 6600
pointers: front=3 back=4
dim: 0..2
caption: ping(6600): the window starts at 3600, so three leave. Return 1
```

## The solution

```solution
```

**Why it works.** After each call the deque holds exactly the requests in `[t - 3000, t]`: the
new one is appended, and the loop removes from the front every request older than `t - 3000`.
The deque is sorted, because times arrive in increasing order, so once the front is recent
enough, everything behind it is too.

**What to watch for.** The loop condition is `< t - 3000`, not `<=`: a request exactly 3,000 ms
old stays. The loop can't empty the deque, because `t` itself is never too old.

## Complexity

| Method | Time | Why |
|---|---|---|
| `ping` | O(1) amortized | each request is appended once and removed at most once |

One call can remove many requests, after a quiet spell, but over n calls there are at most n
removals in total: an [amortized](#/algo/learn/complexity/amortized-analysis) bound. **Space:
O(w)**, where w is the most requests in one window: at most 3,001, whatever n is.

## Pitfalls and variations

- **`list.pop(0)` instead of a deque.** It shifts every remaining item, O(w) per removal. In
  Java use `ArrayDeque`, in C++ `queue` or `deque`.
- **Off by one at the edge.** `t - 3000` itself is inside the window. Example 1's third call is
  there to catch this.
- **Binary search instead of a queue.** Keep every time in a list (it's sorted) and return
  `len(times) - bisect_left(times, t - 3000)`. That's O(log n) per call, with all history kept.
  It's the better design if callers may later ask about windows of other sizes.

**Follow-up: many requests in the same millisecond.** If times can repeat and arrive by the
million, store `(time, count)` pairs instead of one entry per request, or use a fixed ring of
3,000 buckets, one per millisecond, each holding its time and its count. Memory is then O(3000)
however busy the server is. This is the usual hit-counter design question.
