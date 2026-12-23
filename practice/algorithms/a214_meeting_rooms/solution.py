from itertools import pairwise


class Solution:
    def canAttendMeetings(self, intervals: list[list[int]]) -> bool:
        # In order of start time, a clash always shows up between two neighbours: if a meeting
        # clashes with any earlier one, it clashes with the meeting just before it.
        # sorted() makes a copy, so the caller's list keeps its order.
        meetings = sorted(intervals)
        # For each neighbouring pair, b starts no earlier than a, so they're fine exactly when b
        # starts at or after a's end (starting the moment a ends is allowed). all() stops at the
        # first clash, and is True for zero or one meeting, which have no pairs.
        return all(b[0] >= a[1] for a, b in pairwise(meetings))
