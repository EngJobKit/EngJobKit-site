The crux is that two things look like "old events" but aren't the same. A window only hides events from one query. Retention destroys them. Mixing the two up breaks either longer windows or the permanence of expiry.

## Approach

Each metric keeps its events sorted by the time they happened. A window is a suffix of that list, found by binary search. Retention is the only thing that deletes, and it runs in one helper, `_held`, that every read and write goes through.

**Data model.** `events: dict[metric, list[(event_time, value)]]`, `retention: dict[metric, int]` and `seen_ids: set[event_id]`.

## How the crux is handled

- Queries slice the list and never remove anything from it.
- `_held(metric, now)` deletes the expired prefix before anyone looks. Expiry is lazy, but nobody can tell.
- `set_retention` calls `_held` with the old setting first. An event that expired while no calls arrived stays gone even if the new retention is longer.
- `insort` keeps late events in time order, so the binary search stays correct.
- Event ids live in their own set, which nothing ever removes from.

## Complexity

With `m` events held for a metric: `count` is O(log m). `average`, `minimum` and `maximum` are O(w) over the `w` events in the window, and `percentile` is O(w log w). `record` appends in O(1), and a late event inserts in O(m).

To go faster for a fixed window: a running sum gives O(1) averages, monotonic deques give O(1) minimum and maximum, and a sorted container gives percentiles without sorting. Say which you'd pick and why if an interviewer asks about scale.

## Common mistakes

- Popping old events from a deque during a query, so a later, longer window comes up short.
- Counting an event that is exactly `window` old.
- Appending late events, which silently breaks the binary search.
- Filtering by retention only at query time, so a longer retention revives expired events.
- Float percentile ranks, or an index that is off by one.

## Key snippet

```python
def _held(self, metric, now):
    events = self.events.get(metric, [])
    keep = self.retention.get(metric)
    if keep is not None:
        del events[: bisect_right(events, now - keep, key=itemgetter(0))]
    return events
```

Remember: windows read, retention deletes.
