A small company wants to grow its capital before going public, and has time to finish at most `k`
projects, one after another. It starts with capital `w`.

There are `n` projects. Project `i` can only be started if the company's current capital is at
least `capital[i]`; starting it costs nothing, the capital is just a requirement. Finishing it adds
`profits[i]` to the capital. Each project can be done at most once.

Choose the projects and their order to make the final capital as large as possible, and return it.

**Example 1**

```
Input:  k = 2, w = 1, profits = [2, 5, 3], capital = [0, 4, 1]
Output: 9
```

With capital 1, projects 0 and 2 are affordable. Doing project 2 first raises the capital to 4,
which unlocks project 1; doing it raises the capital to 1 + 3 + 5 = 9.

**Example 2**

```
Input:  k = 3, w = 0, profits = [1, 2, 3], capital = [1, 1, 2]
Output: 0
```

Every project needs capital of at least 1, so none can be started, and the capital stays 0.

**Example 3**

```
Input:  k = 5, w = 2, profits = [4, 1], capital = [2, 0]
Output: 7
```

Both projects get done (2 + 4 + 1 = 7). There are fewer projects than `k`, so the company stops
early.

**Constraints**

- `1 <= k <= 10^5`
- `0 <= w <= 10^9`
- `n == len(profits) == len(capital)`, and `1 <= n <= 10^5`
- `0 <= profits[i] <= 10^4`
- `0 <= capital[i] <= 10^9`
- The answer fits in a 32-bit signed integer.
