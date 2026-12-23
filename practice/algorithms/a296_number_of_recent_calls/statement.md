A server wants to know how busy it has been lately. Write the class `RecentCounter`, which counts
requests in a sliding window of 3,000 milliseconds:

- `RecentCounter()` starts with no requests.
- `ping(t)` records a new request at time `t`, in milliseconds, and returns how many requests
  have been made in the 3,000 milliseconds up to and including it: the requests whose time is in
  `[t - 3000, t]`, both ends included, the new one among them.

Every call's `t` is larger than the one before.

**Example 1**

```
RecentCounter()
ping(500)    → 1
ping(1500)   → 2
ping(3500)   → 3
ping(3501)   → 3
```

At 3500 the window is `[500, 3500]`, and the request at 500 sits exactly on its edge, so it
counts. At 3501 the window starts at 501 and the request at 500 has left: 1500, 3500 and 3501
remain.

```array
label: requests
values: 500 1500 3500
highlight: 0..2
caption: ping(3500): the window [500, 3500] holds all three
---
label: requests
values: 500 1500 3500 3501
highlight: 1..3
dim: 0
caption: ping(3501): the window [501, 3501] has lost the request at 500
```

**Example 2**

```
RecentCounter()
ping(100)    → 1
ping(200)    → 2
ping(9000)   → 1
ping(9001)   → 2
```

After a long quiet spell, both early requests are far outside the window of 9000.

**Constraints**

- `1 <= t <= 10^9`
- Each call's `t` is strictly larger than the previous call's.
- At most 10,000 calls in total.
