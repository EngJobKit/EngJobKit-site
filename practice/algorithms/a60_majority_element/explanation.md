## Understand the problem

The majority element fills more than half of the array, so there is exactly one, and the problem
promises it exists.

| `nums` | Answer | Why |
|---|---|---|
| `[5, 1, 5]` | 5 | 2 of 3 |
| `[3, 8, 8, 3, 8, 3, 8]` | 8 | 4 of 7; 3 has 3 |
| `[-4]` | -4 | 1 of 1 |
| `[1, 2, 1, 2, 1, 1]` | 1 | 4 of 6: "more than half" means at least n / 2 + 1 |

"More than half" is strict: in `[1, 2, 1, 2]` neither value is a majority, which is why the
promise matters. Ask whether you may rely on it; if not, you'll need to verify the answer.

## Brute force

Count each element's copies and return the first that fills more than half:

```python
for x in nums:
    if nums.count(x) > len(nums) // 2:
        return x
```

Each `count()` scans the whole array, so this is **O(n²)**. The worst input puts all the other
values first, so `n / 2` scans happen before the majority is reached.

Two better answers come quickly, and both are worth saying out loud:

- **A hash map of counts** ([hashing](#/algo/learn/patterns/hashing)): one pass, return the value
  whose count passes `n / 2`. **O(n) time, O(n) space.**
- **Sort, then take the middle:** the majority fills more than half, so whatever its position,
  its block covers index `n // 2`. **O(n log n) time.**

```array
label: sorted
values: 3 3 3 8 8 8 8
pointers: mid=3
highlight: 3..6
caption: the block of 8s is longer than half, so it must cover the middle
```

The follow-up asks for O(1) space without sorting.

## The key insight: cancel out pairs of different values

Remove any two elements with **different** values. At most one of them is a copy of the majority,
and the rest of the array shrinks by two, so the majority still fills more than half of what's left.
Keep removing pairs until no two different values remain: everything left is the same value, and
it must be the majority.

That's the idea behind **Boyer-Moore voting**, done in one pass with
[running state](#/algo/learn/patterns/running-state-in-one-pass): a `candidate` and a `count` of
its copies that haven't been cancelled yet.

- If `count == 0`, everything seen so far has cancelled out in pairs: `x` becomes the candidate.
- If `x == candidate`, it's one more unmatched copy: `count += 1`.
- Otherwise `x` cancels one copy of the candidate: `count -= 1`.

`nums = [3, 8, 8, 3, 8, 3, 8]`:

```grid
collabels: 3 8 8 3 8 3 8
rowlabels: candidate count
3 3 8 8 8 8 8
1 0 1 0 1 0 1
highlight: 0,6 1,6
caption: each 3 cancels an 8. The 8 left standing at the end is the answer
```

The count drops to 0 three times, and each time the elements so far form cancelled pairs. The
candidate after the last element is 8.

A run of the majority first, then the others, works the same way:

```grid
collabels: 4 4 4 1 2
rowlabels: candidate count
4 4 4 4 4
1 2 3 2 1
highlight: 1,4
caption: 1 and 2 each cancel one 4; one 4 is still unmatched
```

## The solution

```solution
```

**Why it's correct.** Each time `count` drops back to 0, the elements read so far split into
pairs of different values (every decrement paired an element with one copy of the candidate). So
the majority fills at most half of that prefix, and therefore more than half of the rest of the
array. Now look at the last stretch, from the final time `count` was 0 to the end. In it, `count`
is the candidate's copies minus all other elements, and it stays above 0, so the candidate fills
more than half of the stretch. The majority also fills more than half of it. Two different values
can't both fill more than half, so the candidate is the majority.

The answer is only guaranteed because a majority exists. For `[1, 2, 3]` the vote ends with 3,
which is not a majority. Without the promise, make a second pass to count the candidate's copies.

## Complexity

- **Time: O(n).** One pass, constant work per element.
- **Space: O(1).** Two variables.

The tests reject the O(n²) counting loop, but they can't tell voting from a hash map or sorting:
those are fast too, and memory use isn't measured. In an interview, the hash map is a fine first
answer, and the follow-up is O(1) space, which is voting.

## Pitfalls and variations

- **Returning the most frequent value seen so far**, or the candidate with the highest count
  during the pass: the count is a margin over cancelled pairs, not a frequency.
- **Assuming a majority** when the problem doesn't promise one: verify with a second pass.
- **`n / 2` with integer division:** "more than `n // 2`" is right for both odd and even `n`.
- **Elements that appear more than `n / 3` times** (at most two such values): keep two
  candidates and two counts. An element that matches neither decrements both, cancelling a triple
  of different values. Verify both candidates with a second pass.
- **Bit by bit:** for each of the 32 bits, the majority's bit is whichever value more than half of
  the numbers have there. Also O(1) space, O(32n) time.
