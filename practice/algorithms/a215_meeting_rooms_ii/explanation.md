## Understand the problem

Each meeting needs a room for the stretch `start <= t < end`. Rooms can be reused as soon as
their meeting ends, so the question becomes: **what is the largest number of meetings running at
the same moment?** At that moment, every one of them needs its own room, so fewer rooms can't
work. And that many rooms are always enough: hand out rooms in order of start time, and a new
meeting only finds all rooms busy when that many meetings really are running.

```intervals
meetings: [1,10] [2,5] [4,8] [5,9] [9,12]
peak: [4,5]
caption: Example 1 sorted: three meetings run at once between 4 and 5
```

| `intervals` | Answer | Why |
|---|---|---|
| `[[0, 1000000]]` | 1 | one meeting |
| `[[10, 20], [20, 30], [0, 10]]` | 1 | back to back: a room freed at 20 is reused at 20 |
| `[[1, 5], [4, 9]]` | 2 | they overlap from 4 to 5 |
| `[[1, 20], [2, 19], [3, 18], [4, 17]]` | 4 | nested: all four run between 4 and 17 |
| `[[2, 3], [2, 3], [2, 3], [1, 4]]` | 4 | identical meetings each need a room |

Say the tie rule out loud: a meeting ending at `t` frees its room for one starting at `t`. That
`<=` versus `<` is the most common bug.

## Brute force

The count of running meetings only goes **up** when a meeting starts, so the peak happens at some
start time. For each start time, count the meetings running then:

```python
best = 0
for t, _ in intervals:
    best = max(best, sum(1 for s, e in intervals if s <= t < e))
```

That's **O(n²)**: 100 million checks for 10,000 meetings, too slow in Python.

A more natural first attempt keeps a list of rooms (each room's end time) and, for each meeting
in start order, scans the list for a free room. It is correct, but it costs O(n · rooms), which
is O(n²) again when most meetings overlap.

## The key insight: only the room that frees up first matters

Book the meetings in order of start time. When a meeting starts, you don't need to scan all the
rooms: look at the one whose meeting **ends earliest**. If it's free by now, use it. If it's
still busy, every other room is busy too, since they all end later, so a new room is needed.

"The smallest end time, over and over, while end times keep changing" is the job of a
[min-heap](#/algo/learn/data-structures/heaps). Keep one entry per room, the end time of its
latest meeting:

- **Peek** at the top: the earliest-free room, O(1).
- **Reuse** it: replace its end time with the new meeting's end, O(log n).
- **Open** a room: push a new end time, O(log n).

Here is Example 1, sorted to `[1,10] [2,5] [4,8] [5,9] [9,12]`. The array is the heap as Python
stores it, with the smallest end time at index 0:

```array
label: rooms
values: 10
caption: [1,10]: no rooms yet, open one. 1 room
---
label: rooms
values: 5 10
highlight: 0
caption: [2,5]: the earliest room ends at 10 > 2, busy: open one. 2 rooms
---
label: rooms
values: 5 10 8
highlight: 2
caption: [4,8]: the earliest ends at 5 > 4, still busy: open one. 3 rooms
---
label: rooms
values: 8 10 9
highlight: 0 2
caption: [5,9]: the room ending at 5 is free at 5: reuse it (5 becomes 9)
---
label: rooms
values: 9 10 12
highlight: 0 2
caption: [9,12]: the room ending at 8 is free: reuse it. Still 3 rooms
```

Rooms are only ever added or reused, never removed, so the heap's final size is the answer.

## The solution

```solution
```

**Why it's correct.** Meetings are booked in start order, so when a meeting starts, every room's
current end time belongs to a meeting that started earlier. If the earliest of those ends by
`start`, a room is free and we take it. If not, every booked room is in use at `start`, so the
meetings using them, plus the new one, are all running at that moment: we need one more room than
we have, and opening one is forced. So the heap only grows when the number of meetings running
at once proves it must, and its size is the largest such number.

Details that matter:

- **`<=` when checking the top.** A room whose meeting ends at `start` is free. With `<`, Example
  2 needs two rooms instead of one.
- **Sort by start.** Booking in input order breaks the argument. With `[[5, 8], [1, 5]]`, the
  meeting at 5 is booked first, so `[1, 5]` finds the only room busy until 8 and opens a second,
  though one room is enough.
- **Reuse at most one room per meeting.** Popping every finished room (a `while` loop) is also
  correct, but then the heap's size changes both ways and you must track its maximum. The version
  above keeps the finished rooms in the heap until they're reused, so the size is the answer.

## Two other ways to count

**Sweep line.** The count only changes at starts (+1) and ends (−1). Sort the `2n` events, with an
end before a start at the same time, and track the running count's maximum. This is exactly
[Number of Airplanes in the Sky](#/algo/problem/a18_number_of_airplanes_in_the_sky).

**Two sorted lists.** Sort the start times and the end times separately. Walk the starts; each
start opens a room unless the earliest unused end time is `<=` it, in which case that end frees a
room first:

```python
starts = sorted(s for s, _ in intervals)
ends = sorted(e for _, e in intervals)
rooms = e = 0
for s in starts:
    if ends[e] <= s:
        e += 1  # a meeting ended by now: its room is reused
    else:
        rooms += 1  # every room is busy: open one
return rooms
```

Splitting the meetings apart loses which start belongs to which end, and that's fine: only the
count of running meetings matters. The heap version keeps the pairing, which is what you need to
say *which* room each meeting gets.

## Complexity

- **Time: O(n log n)**: the sort, then one heap operation, O(log n), per meeting.
- **Space: O(n)** for the sorted copy and the heap, which holds one entry per room, up to `n`.

## Pitfalls and variations

- **Counting overlapping pairs.** Three meetings that overlap pairwise need three rooms, but a
  meeting overlapping two others that don't overlap each other needs only two. The answer is the
  most meetings at one moment, not the number of overlaps.
- **Assign the rooms.** Push `(end, room_number)` pairs and return the room each meeting got.
  With numbered rooms and "always use the lowest-numbered free room", keep a second heap of free
  room numbers.
- **A fixed number of rooms, and meetings wait for one** (they start late and keep their
  length): pop the earliest-free room; if it frees up after the meeting's start, the meeting
  starts when the room frees. Same heap, one more line.
- **Can one person attend everything?** is the one-room case:
  [Meeting Rooms](#/algo/problem/a214_meeting_rooms).
- **Weighted versions**, such as Car Pooling (each trip carries several passengers, check a
  capacity), use the sweep line with `+passengers` and `-passengers`.
- See the [intervals pattern](#/algo/learn/patterns/intervals), in particular
  [counting overlaps with a sweep line](#/algo/learn/patterns/counting-overlaps-with-a-sweep-line).
