A network has `n` servers, labelled `1` to `n`, and one-way links between them.
`times[i] = [u, v, w]` means a message sent from server `u` arrives at server `v` after `w`
milliseconds. A link only works in its own direction.

Server `k` sends a message at time 0, and every server that receives it passes it on along all of
its outgoing links straight away. Return the time at which the **last** server receives the
message. If some server never receives it, return `-1`.

**Example 1**

```
Input:  times = [[1, 2, 4], [1, 3, 1], [3, 2, 2], [2, 4, 1]], n = 4, k = 1
Output: 4
```

Server 3 receives the message at time 1. The direct link to server 2 would take 4, but going
through server 3 gets it there at time 3, and server 4 at time 4.

```mermaid
flowchart LR
  s1((1)):::accent -->|4| s2((2))
  s1 -->|1| s3((3))
  s3 -->|2| s2
  s2 -->|1| s4((4)):::good
```

**Example 2**

```
Input:  times = [[2, 1, 3], [2, 3, 5]], n = 3, k = 2
Output: 5
```

Server 1 receives it at time 3 and server 3 at time 5.

**Example 3**

```
Input:  times = [[1, 2, 1], [3, 2, 1]], n = 3, k = 1
Output: -1
```

The link between 3 and 2 points from 3 to 2, so nothing ever reaches server 3.

**Constraints**

- `1 <= k <= n <= 10^4`
- `0 <= len(times) <= 2 * 10^4`
- `times[i] = [u, v, w]` with `1 <= u, v <= n`, `u != v` and `0 <= w <= 10^4`.
- No two links share the same `(u, v)` pair.
