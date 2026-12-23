Start from a positive whole number `n` and keep replacing it with the sum of the squares of its
digits. If the numbers ever reach 1, `n` is **happy** (and the process stays at 1, since
1² = 1). Otherwise they go round a loop forever without touching 1, and `n` is not happy.

Return `True` if `n` is happy and `False` otherwise.

**Example 1**

```
Input:  n = 23
Output: True
```

2² + 3² = 13, then 1² + 3² = 10, then 1² + 0² = 1.

**Example 2**

```
Input:  n = 11
Output: False
```

11 becomes 1² + 1² = 2, and from there the numbers fall into a loop that never reaches 1:

```mermaid
flowchart LR
  a((11)) --> b((2))
  b --> c((4)):::bad
  c --> d((16)):::bad
  d --> e((37)):::bad
  e --> f((58)):::bad
  f --> g((89)):::bad
  g --> h((145)):::bad
  h --> i((42)):::bad
  i --> j((20)):::bad
  j --> c
```

**Example 3**

```
Input:  n = 1
Output: True
```

The number is 1 already.

**Constraints**

- `1 <= n <= 2^31 - 1`
