## Understand the problem

Every value is in `nums` twice except one, and we return that one. The pairs can be anywhere: in
`[7, 3, 5, 3, 7]` the two 7s are at opposite ends. Edge cases worth saying out loud:

- **One element**: `[12]` → 12.
- **The single number at either end**, or 0, or negative: `[4, 0, 4]` → 0, `[-4, 9, 9]` → -4.
- The input always has an odd length, `2k + 1`.

## Brute force: count each value

For each value, count how many times it appears and return the one seen once:

```python
def single_number(nums: list[int]) -> int:
    for x in nums:
        if nums.count(x) == 1:
            return x
```

Each `count` scans the whole list, so this is **O(n²)**: 9 × 10^8 comparisons for 3 × 10^4
numbers. The time-limited tests reject it.

## Better: remember what you've seen

A set fixes the time. Add a value the first time you see it and remove it the second time. Pairs
come and go, and at the end the set holds only the single number:

```python
seen = set()
for x in nums:
    if x in seen:
        seen.remove(x)
    else:
        seen.add(x)
return seen.pop()
```

That's **O(n) time and O(n) space**, the usual [hashing](#/algo/learn/patterns/hashing) trade:
memory to replace a scan with a lookup. Two other answers are worth knowing. Sorting puts each
pair side by side, so compare `nums[0]` with `nums[1]`, `nums[2]` with `nums[3]`, and so on:
O(n log n) time. And `2 * sum(set(nums)) - sum(nums)` counts every value twice and subtracts what
is there, leaving the single number, but the set is O(n) space again.

The tests can't measure memory, so all of these pass. The follow-up asks for O(1) extra space, and
that's what the interviewer is waiting for.

## The key insight: XOR cancels pairs

XOR (`^`) compares two numbers bit by bit, and a result bit is 1 where the two bits differ. Three
facts follow:

- `x ^ x == 0`: a number cancels itself.
- `x ^ 0 == x`: 0 changes nothing.
- `a ^ b == b ^ a` and `(a ^ b) ^ c == a ^ (b ^ c)`: the order doesn't matter.

So XOR all the numbers together. We can regroup them in any order, so pair up the equal values:
each pair becomes 0, and what's left is the single number. Bit by bit, a result bit is 1 when an
odd number of the inputs have that bit set, and the pairs always contribute an even number:

```grid
collabels: 2 1 0
rowlabels: 7 3 5 3 7 XOR
1 1 1
0 1 1
1 0 1
0 1 1
1 1 1
1 0 1
highlight: 2,0 2,2 5,0 5,2
caption: each column's 1s from the pairs come in twos and cancel; 5's bits are left
```

A single variable is all the memory it takes. Its value along the way means nothing on its own;
only the end matters:

```grid
collabels: 0 1 2 3 4
rowlabels: x result
7 3 5 3 7
7 4 1 2 5
highlight: 1,4
caption: result after each step: 7, 7^3 = 4, 4^5 = 1, 1^3 = 2, 2^7 = 5
```

Negative numbers need no special case. In two's complement, `-4` is a pattern of bits like any
other, and its two copies cancel exactly as positive ones do; in Python, whose integers act as if
they had infinitely many sign bits, those cancel too. The
[bit manipulation](#/algo/learn/data-structures/bit-manipulation) page has the operators and their
rules.

## The solution

```solution
```

**Why it works.** XOR is associative and commutative, so the result is the same as if the list
were sorted with each pair side by side: `(a ^ a) ^ (b ^ b) ^ ... ^ s = 0 ^ 0 ^ ... ^ s = s`.

## Complexity

- **Time: O(n)**: one XOR per number.
- **Space: O(1)**: one integer, against O(n) for the set (see
  [space complexity](#/algo/learn/complexity/space-complexity)).

| Approach | Time | Extra space |
|---|---|---|
| Count each value | O(n²) | O(1) |
| Sort, compare pairs | O(n log n) | O(1) to O(n), depending on the sort |
| Set or dict | O(n) | O(n) |
| XOR | O(n) | O(1) |

## Pitfalls and variations

- **Using `+` or `|` instead of `^`.** OR keeps bits that appear twice; only XOR cancels.
- **Starting from `nums[0]` and XORing all of `nums`.** That counts the first number twice and
  cancels it. Start from 0, or skip index 0.
- **Every other value appears three times** (Single Number II). XOR doesn't cancel triples. Count
  the 1s in each bit position and take the count modulo 3: the remainder is the single number's
  bit.
- **Two values appear once** (Single Number III). XOR of everything is `a ^ b`, which isn't 0
  since `a != b`. Any bit set in it is a bit where they differ: `d & -d` picks the lowest. Split
  the numbers by that bit and XOR each group separately; each group holds one of the two, and
  every pair falls in one group.
- **A missing number from 0 to n.** XOR the indices together with the values: everything present
  appears twice and cancels. See [Missing Number](#/algo/problem/a289_missing_number).
- **Find the extra letter** in a shuffled copy of a string with one letter added: XOR the
  character codes of both strings.

[Counting Bits](#/algo/problem/a55_counting_bits) covers more of the XOR tricks.
