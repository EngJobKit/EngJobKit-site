**Hint 1.** The number of rooms needed is the largest number of meetings running at the same
moment: fewer rooms can't work at that moment, and that many always can. Counting the meetings
that are running at each start time is correct but O(n²).

**Hint 2.** Go through the meetings in order of start time, as a person booking rooms would. When
a meeting starts, which of the rooms in use is worth looking at to see if one is free?

**Hint 3.** Only the room that frees up **earliest** matters: if even that one is still busy,
every room is. Keep the end times of the rooms in a min-heap, so the earliest is always on top.

**Hint 4.** For each meeting in start order: if `heap[0] <= start`, that room is free, so replace
its end time with this meeting's end (`heapreplace`); otherwise open a new room (`heappush`). The
heap's size at the end is the number of rooms.
