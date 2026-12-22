## Understand the problem

From each position, walk forwards round the circle and stop at the first strictly greater number.
Example 1, position by position:

```grid
rowlabels: i nums answer
0 1 2 3 4
3 8 4 1 6
8 -1 6 6 8
highlight: 2,4
caption: only the 6 at the end has to go round to find its answer
```

Cases worth saying out loud:

- **The largest number has no answer.** It goes all the way round and gets `-1`, and so does every
  copy of it.
- **Equal isn't greater**: in `[4, 4, 4]` every answer is `-1`.
- **The first greater number, not the greatest**: in `[6, 2, 4, 9, 5]` the 2 gets 4, not 9.
- **The walk covers at most n - 1 other positions.** After that you're back where you started.

## Brute force: walk from every position

```python
n = len(nums)
answer = [-1] * n
for i in range(n):
    for step in range(1, n):
        x = nums[(i + step) % n]
        if x > nums[i]:
            answer[i] = x
            break
```

`% n` does the wrapping: position n is position 0 again. This is **O(n²)** time. A falling list is
the bad case: in 9, 7, 5, 2, every number walks past all the smaller ones and round to the 9. With
100,000 numbers that is about 5 billion steps.

## The plain version first: a stack of waiting positions

Ignore the circle for now. The brute force asks each number to look ahead for its answer. Turn it
round: let each new number look **back** at the ones still waiting, and answer those it beats.

Say 4 and then 1 are waiting when 6 arrives. 6 is the first greater number for both, so both are
finished and never matter again. A number that 6 doesn't beat, such as an 8, keeps waiting.

So the waiting numbers never increase in the order they arrived: if a smaller one came before a
greater one, the greater one would already have answered it. The newest waiting number is the
smallest, and a new number only has to check from the newest back, stopping at the first it can't
beat. "Newest first" is a stack, and because its values are in order it's called a
[monotonic stack](#/algo/learn/patterns/stacks-and-monotonic-stacks):

```array
label: stack
direction: vertical
values: 8 4 1
pointers: top=2
caption: 8, 4 and 1 are waiting when 6 arrives
---
label: stack
direction: vertical
values: 8 6
pointers: top=1
highlight: 1
caption: 6 pops 1 and 4 (both get answer 6), then waits on top of 8
```

## The key insight: go round twice

After one trip through the list, some positions are still waiting: nothing to their right is
greater. In Example 1 those are the 8 and the final 6. In a circle, what follows the last element
is the start of the list, so just **keep going**: read the same numbers a second time, with
`i` running from 0 to `2n - 1` and `nums[i % n]` as the value.

```array
label: nums
values: 3 8 4 1 6 3 8 4 1 6
pointers: i=4
highlight: 1 4
dim: 5..9
caption: after the first trip, 8 and 6 are still waiting
---
label: nums
values: 3 8 4 1 6 3 8 4 1 6
pointers: i=5
highlight: 1 4
dim: 0 2 3 6..9
caption: second trip: 3 beats neither of them
---
label: nums
values: 3 8 4 1 6 3 8 4 1 6
pointers: i=6
highlight: 1
dim: 0 2 3 4 7..9
caption: 8 beats 6: its answer is 8. The other 8 isn't smaller, so it stays
---
label: nums
values: 3 8 4 1 6 3 8 4 1 6
pointers: i=9
highlight: 1
dim: 0 2..8
caption: the end: 8 was never beaten, so its answer stays -1
```

**Two trips are enough.** By the end of the second trip, every position has been followed by all
the other numbers. If none of them popped it, nothing is greater.

**Push only on the first trip.** The second trip is there to answer positions that already wait.
Each position needs one answer, so there's no reason to push it again.

## The solution

```solution
```

The stack holds **positions**, not values, because the answer has to be written to the right place
in the list. The value is one lookup away: `nums[waiting[-1]]`.

**Why it's correct.** A position is popped by the first later number greater than it. Any number
before that one was not greater, and a greater number can't slip by: every number above the position
in the stack is no greater than it is, so whatever beats the position beats all of those first and
the `while` loop gets down to it.

## Complexity

- **Time: O(n).** The `while` inside the `for` looks quadratic, but count the total work rather
  than the worst step. Each position is pushed once and popped at most once: 2n loop steps plus at
  most n pops. That's an [amortized](#/algo/learn/complexity/amortized-analysis) O(1) per step.
- **Space: O(n)** for the stack, when the list is falling and everybody waits.

## Pitfalls and variations

- **Popping equal numbers.** `<=` instead of `<` gives a 4 the answer 4. Only a strictly greater
  number may pop.
- **Forgetting the leftovers.** Whatever is still on the stack at the end has no answer. Filling
  the list with `-1` first takes care of it.
- **Copying the list.** Running the plain version on `nums + nums` works, but `i % n` does the same
  without the copy.
- **When `-1` can be a real value.** Here the numbers are never negative, so `-1` can only mean
  "none". If they could be, ask what to return instead: `None`, or the position of the answer.
- **How far away is the next greater number?** `i` keeps counting on the second trip, so the
  distance for position `j` is simply `i - j` at the moment it's popped.
- **Next smaller number.** Flip the comparison: pop while the waiting value is larger.

**One trip, starting at the largest number.** No walk ever goes past the largest number: it answers
everything smaller, and nothing answers it. So find its position `m`, start there, and make one trip
that ends on `m` again. That's n + 1 steps instead of 2n, the same O(n):

```python
m = nums.index(max(nums))
for i in range(m, m + n + 1):
    x = nums[i % n]
    while waiting and nums[waiting[-1]] < x:
        answer[waiting.pop()] = x
    waiting.append(i % n)
```

**From right to left.** You can also keep the stack of *candidate answers* instead of waiting
positions. Going backwards, a number hides every smaller or equal one behind it, so pop those; what
is then on top is the answer:

```python
candidates = []
for i in range(2 * n - 1, -1, -1):
    x = nums[i % n]
    while candidates and candidates[-1] <= x:
        candidates.pop()
    answer[i % n] = candidates[-1] if candidates else -1
    candidates.append(x)
```

[Largest Rectangle in Histogram](#/algo/problem/a54_largest_rectangle_in_histogram) takes the same
stack one step further: there, a pop tells you where a bar ends on both sides.
