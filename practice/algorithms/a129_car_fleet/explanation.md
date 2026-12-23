## Understand the problem

Follow Example 1 on the road. The car at mile 2 (6 mph) reaches the car at mile 5 (2 mph) after
0.75 hours, at mile 6.5, and slows to 2 mph. That pair reaches the car at mile 10 (1 mph) after 5
hours, at mile 15, and slows again. Those three cars arrive together after 10 hours, the time the
slowest of them needs. The car at mile 14 was never caught and arrived after 2 hours: 2 fleets.

The order of the meetings doesn't matter, only the result: **a fleet arrives when its slowest car
would arrive on its own.** And a car can't arrive before the cars ahead of it. Those two facts
are the whole problem.

Things to settle before coding (see
[clarify and work examples](#/algo/learn/approach/clarify-and-work-examples)):

- **Catching up exactly at the destination** counts as joining (Example 2). Equal times mean one
  fleet.
- **Faster doesn't mean it catches up.** In Example 3 every car behind is faster but starts too far
  back.
- **Joining a fleet never speeds it up.** The fleet keeps the slowest speed.
- **The input isn't sorted by position**, and a car's speed belongs to its position, so they must
  move together if you sort.

## Brute force: compare every pair

Simulating the meetings works, but it means finding the next meeting, merging, and repeating, with
fractional times everywhere: O(n) per meeting and up to n − 1 meetings.

A simpler O(n²) rule comes from the facts above. Call `(target - position) / speed` a car's
**solo time**, its time on an empty road. If some car ahead has a solo time at least as large, our
car would reach the destination no later than it, and since it can't pass, it must catch up with
it (or with the fleet that car is in) by the destination. If every car ahead has a smaller solo
time, nothing ahead is slow enough to catch, so our car **leads** a fleet of its own:

```python
fleets = 0
for i in range(n):
    if all(solo[j] < solo[i] for j in range(n) if position[j] > position[i]):
        fleets += 1
```

That is **O(n²)**: 5 billion pairs for 100,000 cars.

## The key insight: arrival time is a running maximum

Sort the cars by position, **nearest the destination first**. The front car is never held up, so
it arrives at its solo time. The next car arrives at its own solo time or with the car ahead,
whichever is later. And so on:

> arrives(car) = max(solo(car), arrives(car just ahead))

So the arrival times are a running maximum of the solo times, and the cars of one fleet are the
ones that share a value of it. A new fleet starts exactly when the running maximum strictly grows.
This is [running state in one pass](#/algo/learn/patterns/running-state-in-one-pass): one number
replaces the inner loop of the brute force.

```grid
collabels: 14 10 5 2
rowlabels: solo arrives
2 10 7.5 3
2 10 10 10
highlight: 0,0 0,1 1,0 1,1
caption: cars nearest the destination first. The maximum grows twice: 2 fleets
```

The same scan, one car at a time, with `ahead` the arrival time of the fleet just in front:

```array
label: solo
values: 2 10 7.5 3
pointers: car=0
highlight: 0
caption: mile 14: nothing ahead. A new fleet, arriving at 2 h. ahead = 2
---
label: solo
values: 2 10 7.5 3
pointers: car=1
highlight: 0 1
caption: mile 10: 10 > 2, it can never catch up. A new fleet. ahead = 10
---
label: solo
values: 2 10 7.5 3
pointers: car=2
highlight: 0 1
dim: 2
caption: mile 5: 7.5 <= 10, it catches up and arrives at 10 h
---
label: solo
values: 2 10 7.5 3
pointers: car=3
highlight: 0 1
dim: 2 3
caption: mile 2: 3 <= 10, it joins the same fleet. 2 fleets in all
```

### The stack version

The solution most often shown keeps a [stack](#/algo/learn/patterns/stacks-and-monotonic-stacks)
of fleet arrival times: push each car's time, and pop it again if it is no larger than the time
below it, because that car merged. The stack's times then strictly increase from bottom to top,
and its size is the answer. Only the top is ever compared, so a single variable does the same job,
which is what the solution uses. Mention the stack if the interviewer expects it.

A real monotonic stack appears if you go the other way, from the car **farthest** from the
destination. A new car is ahead of everything on the stack, so it pops every fleet behind it that
is fast enough to catch it (solo time no larger than its own), then pushes its own time:

```array
label: stack
direction: vertical
values: 3
pointers: top=0
caption: from the back: mile 2 needs 3 h. Push it
---
label: stack
direction: vertical
values: 7.5
pointers: top=0
caption: mile 5 needs 7.5 h. The car behind it (3 h) catches it: pop 3, push 7.5
---
label: stack
direction: vertical
values: 10
pointers: top=0
caption: mile 10 needs 10 h: pop 7.5, push 10
---
label: stack
direction: vertical
values: 10 2
pointers: top=1
highlight: 1
caption: mile 14 needs 2 h: nothing behind catches it. 2 fleets
```

### Are floats safe?

The comparison `solo > ahead` on doubles has to get equal times right, as in Example 2. It does
here. Each division is correctly rounded, so two equal fractions such as 10/3 and 20/6 give the
same double. And with every value at most 10⁶, two different fractions differ by at least about
one part in 10¹², while a double's rounding error is about one part in 10¹⁶. If you'd rather not
argue it, compare `a/b` with `c/d` exactly as `a * d` against `c * b`. The products reach 10¹², so
that needs a 64-bit integer in Java and C++.

## The solution

```solution
```

**Why it's correct.** Going from the front, `ahead` is always the arrival time of the fleet just in
front, which is the largest solo time seen so far. A car with a solo time no larger than `ahead`
reaches the destination no earlier than that fleet would let it, so it is in that fleet. A car with
a larger time arrives later than everything in front of it, so it is in none of their fleets and
starts a new one. Each new fleet is counted once, at its front car.

## Complexity

- **Time: O(n log n)** for the sort. The scan after it is O(n).
- **Space: O(n)** for the sorted pairs.

Positions are integers below `target`, so a counting-sort-style array of size `target`, indexed by
position, avoids the comparison sort: O(n + target). Worth a sentence in an interview, not the code.
See [sorting](#/algo/learn/data-structures/sorting-and-searching) for when a non-comparison sort
applies.

## Pitfalls and variations

- **Comparing with the car just ahead instead of its fleet.** In `target = 12`,
  `position = [10, 8, 0]`, `speed = [1, 4, 6]`, the car at mile 8 needs only 1 hour, but it is
  stuck behind the car at mile 10 until 2 hours. The car at mile 0 needs 2 hours, so it joins them:
  1 fleet, not 2.
- **`>=` instead of `>`.** Cars that meet exactly at the destination are then counted as two
  fleets.
- **Integer division.** In Java and C++, `(target - pos) / spd` with two `int`s truncates 7 / 2 to
  3. Cast to `double` first.
- **Sorting the positions alone.** Each speed has to travel with its position: sort pairs, or sort
  indices by position.
- **Sorting the wrong way.** Going from the back with the running maximum gives the wrong answer;
  going from the back needs the popping stack above.

**Follow-up: the size of each fleet**, or which cars are in it: start a new group whenever a car
starts a new fleet, and add the other cars to the current group.

**Follow-up: when does each car first catch up with the car ahead?** That is a harder version.
Go from the front again, keeping a stack of the cars ahead that might be caught. Pop a car if it is
at least as fast as the current one, or if it merges into a car ahead of it before the current one
could reach it. The car left on top is the one it catches. It is the same monotonic stack idea as
[Daily Temperatures](#/algo/problem/a128_daily_temperatures) and
[Next Greater Element in a Circular Array](#/algo/problem/a53_next_greater_element_circular),
with catch-up times instead of values.
