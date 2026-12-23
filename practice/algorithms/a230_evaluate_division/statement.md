You are given some facts about the ratios between variables. Each `equations[i] = [a, b]` comes
with `values[i]`, and together they state that `a / b = values[i]`. Every variable is a string,
and every value is positive.

For each `queries[j] = [c, d]`, work out `c / d` from the facts. If it can't be worked out,
because a variable never appears in `equations` or because nothing links `c` to `d`, the answer
is `-1.0`. Return the answers in the order of the queries.

The facts never contradict each other. Answers within `10^-5` of the exact value (relative, for
values above 1) are accepted.

**Example 1**

```
Input:  equations = [["x", "y"], ["y", "z"]], values = [4.0, 0.5],
        queries = [["x", "z"], ["z", "x"], ["y", "y"], ["w", "w"]]
Output: [2.0, 0.5, 1.0, -1.0]
```

`x / z = (x / y) · (y / z) = 4.0 · 0.5 = 2.0`, and `z / x` is its inverse. `y / y` is 1. Nothing is
known about `w`, so even `w / w` is `-1.0`.

**Example 2**

```
Input:  equations = [["a1", "b1"], ["b1", "c1"], ["d1", "e1"]], values = [2.5, 4.0, 3.0],
        queries = [["a1", "c1"], ["c1", "b1"], ["a1", "e1"], ["e1", "d1"]]
Output: [10.0, 0.25, -1.0, 0.3333333333333333]
```

`a1 / c1 = 2.5 · 4.0`. No fact links the group `a1, b1, c1` to the group `d1, e1`, so `a1 / e1`
is unknown.

**Example 3**

```
Input:  equations = [["m", "n"], ["o", "n"], ["o", "p"]], values = [3.0, 1.5, 2.0],
        queries = [["m", "p"], ["p", "o"]]
Output: [4.0, 0.5]
```

`m / p = (m / n) · (n / o) · (o / p) = 3.0 · (1 / 1.5) · 2.0 = 4.0`. The middle fact is used the
other way round: `o / n = 1.5`, so `n / o = 1 / 1.5`.

**Constraints**

- `1 <= len(equations) <= 200` and `len(values) == len(equations)`
- `1 <= len(queries) <= 200`
- Each variable is 1 to 5 lowercase letters and digits; `a != b` in every equation.
- `0.0 < values[i] <= 20.0`
