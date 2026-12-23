class Solution:
    def canVisitAllRooms(self, rooms: list[list[int]]) -> bool:
        # The keys make a directed graph: room i -> room j when room i holds key j. The rooms we
        # can open are exactly the rooms reachable from room 0, so search from it.
        seen = [False] * len(rooms)
        seen[0] = True  # room 0 is unlocked
        stack = [0]  # rooms we can open but haven't searched yet (an explicit stack: no recursion)
        opened = 1
        while stack:
            room = stack.pop()
            for key in rooms[room]:
                if not seen[key]:  # a new room: mark it now, so it is pushed only once
                    seen[key] = True
                    opened += 1
                    stack.append(key)
        return opened == len(rooms)
