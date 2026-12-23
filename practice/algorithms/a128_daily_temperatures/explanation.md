## Understand the problem

For each day, look forward and stop at the first day that is **strictly** warmer. The answer is the
distance to it, or 0 if there is none. Example 1, day by day:

```grid
rowlabels: day temp wait
0 1 2 3 4 5 6
61 58 63 59 59 66 60
2 1 3 2 1 0 0
highlight: 2,2 2,5
caption: day 2 waits 3 days, and nothing after day 5 is warmer than 66
```

Cases worth saying out loud:

- **Equal isn't warmer.** Day 3 (59) doesn't stop at day 4 (also 59); it waits until day 5.
- **The first warmer day, not the warmest.** Day 0 (61) stops at 63 on day 2, even though 66
  comes later.
- **The last day always gets 0**, and so does any day that is at least as warm as every day
  after it.
- **The answer is a distance**, so the solution has to know where each day is, not only its
  temperature.

## Brute force: scan forward from every day

```python
n = len(temperatures)
answer = [0] * n
for i in range(n):
    for j in range(i + 1, n):
        if temperatures[j] > temperatures[i]:
            answer[i] = j - i
            break
```

That's **O(n²)**. The scan stops early when a warmer day is close, so the bad case is when it isn't:
a long run of equal or falling temperatures, where every scan runs to the end. With 100,000 days that
is 5 billion steps.

## The key insight: let each day answer the days before it

The brute force makes every day search forward. Turn it round: walk through the days once, and let
each new day **answer** the earlier days it is warmer than.

Which earlier days can still be answered? Only the ones that haven't found a warmer day yet: call
them **waiting**. And they have a shape. If a waiting day were colder than a waiting day after it,
that later day would have answered it already. So from the oldest to the newest, the waiting days'
temperatures **never go up**. The coldest is always the newest.

That means a new day only has to look at the newest waiting days. It answers them one by one while
they are colder, and stops at the first one that isn't: everything older is at least as warm.
"Newest first" is a [stack](#/algo/learn/data-structures/stacks-and-queues), and one whose values
are kept in order is a
[monotonic stack](#/algo/learn/patterns/stacks-and-monotonic-stacks).

Example 1, at the two days that answer something. Each cell is day:temperature:

```array
label: waiting
direction: vertical
values: 0:61 1:58
pointers: top=1
caption: day 2 (63) arrives: both waiting days are colder
---
label: waiting
direction: vertical
values: 2:63
pointers: top=0
highlight: 0
caption: day 1 gets 2 - 1 = 1, day 0 gets 2 - 0 = 2. Then day 2 waits
```

```array
label: waiting
direction: vertical
values: 2:63 3:59 4:59
pointers: top=2
caption: day 5 (66) arrives. Day 4 (59) didn't pop day 3: equal isn't warmer
---
label: waiting
direction: vertical
values: 5:66
pointers: top=0
highlight: 0
caption: day 4 gets 1, day 3 gets 2, day 2 gets 3. Then day 5 waits
```

After day 6 (60) is pushed, the loop ends with days 5 and 6 still waiting. Nothing warmer came, so
their answers stay 0, which is how the list started.

Here is the same pass on the days themselves:

```array
label: temps
values: 61 58 63 59 59 66 60
pointers: today=4
highlight: 2 3 4
caption: before day 5: days 2, 3 and 4 are waiting (63, 59, 59)
---
label: temps
values: 61 58 63 59 59 66 60
pointers: today=5
highlight: 5
dim: 0..4
caption: 66 answers all three. Days 0 to 4 are finished for good
```

## The solution

```solution
```

**Why it's correct.** A day is popped by the first later day that is warmer than it. Every day
between them was pushed above it and was no warmer, so it didn't pop it. And a warmer day can't
skip it: every day above it on the stack is no warmer than it, so a day warm enough to pop it pops
all of those first and the `while` loop gets down to it.

The stack holds **indices**: the temperature is one lookup away (`temperatures[waiting[-1]]`), and
the index is what turns "day `today` answers day `day`" into the distance `today - day`.

## Complexity

- **Time: O(n).** The `while` inside the `for` looks quadratic, but count pushes and pops instead:
  each day is pushed once and popped at most once, so the `while` runs at most n times in the whole
  pass. That is the [amortized](#/algo/learn/complexity/amortized-analysis) argument, and worth
  saying out loud, because an interviewer will ask.
- **Space: O(n)** for the stack, when the temperatures never rise and every day waits. The answer
  list is O(n) too, but it is the output.

## Pitfalls and variations

- **Popping on `<=`.** Then an equal day "answers" the one before it: `[70, 70, 71]` would give
  `[1, 1, 0]` instead of `[2, 1, 0]`.
- **Storing temperatures instead of indices.** The stack can then say who was answered, but not
  how far away it was, or which slot of the answer to fill.
- **Forgetting the days left on the stack.** Starting the answer at 0 handles them. If the "no
  warmer day" value were something else, such as `-1`, fill it in first.

**Right to left, with no stack.** Go backwards and reuse the answers already found. To find day
`i`'s warmer day, start at `j = i + 1`. If day `j` isn't warmer, then nothing before day `j`'s own
warmer day is either, so jump straight there with `j += answer[j]`. If `answer[j]` is 0, there is
nothing to find:

```python
answer = [0] * len(temperatures)
for i in range(len(temperatures) - 2, -1, -1):
    j = i + 1
    while temperatures[j] <= temperatures[i] and answer[j]:
        j += answer[j]  # skip the days that day j already knows aren't warmer
    if temperatures[j] > temperatures[i]:
        answer[i] = j - i
```

It is also O(n) overall, with O(1) extra space.

**Using the small range of temperatures.** There are only 71 possible values. Going backwards,
keep `next_day[t]`, the nearest later day with temperature `t`, and for each day check the 70 or
fewer warmer values: O(71 · n). Worth mentioning, but the stack doesn't depend on the range.

**Follow-ups on the same stack:**

- **A circular list**, where the days repeat after the last one: go round twice, as in
  [Next Greater Element in a Circular Array](#/algo/problem/a53_next_greater_element_circular).
- **The next colder day**: flip the comparison, so the stack's temperatures never go down.
- **How many days since the last warmer day** (the stock span problem): go left to right, pop
  every waiting day that isn't warmer than today, and the day left on top is the last warmer one.
- **[Largest Rectangle in Histogram](#/algo/problem/a54_largest_rectangle_in_histogram)** uses
  the nearest smaller bar on both sides, found by one pop.
