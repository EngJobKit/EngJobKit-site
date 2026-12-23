import heapq


class Solution:
    def minMeetingRooms(self, intervals: list[list[int]]) -> int:
        # One entry per room: the time its latest meeting ends. A min-heap keeps the room that
        # frees up first on top, and that is the only room a new meeting needs to look at.
        rooms: list[int] = []
        # Book the meetings in order of start time, the way the day unfolds.
        for start, end in sorted(intervals):
            if rooms and rooms[0] <= start:
                # The earliest room is free by now (a meeting ending at `start` is fine): give
                # it to this meeting. Pop that end time and push the new one in one step.
                heapq.heapreplace(rooms, end)
            else:
                # Even the earliest room is still busy, so every room is: open a new one.
                heapq.heappush(rooms, end)
        # A room is never closed, only reused, so the heap's size is the number of rooms.
        return len(rooms)
