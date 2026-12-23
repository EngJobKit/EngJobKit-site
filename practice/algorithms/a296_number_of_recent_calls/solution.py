from collections import deque


class RecentCounter:
    def __init__(self) -> None:
        # The times of the requests still inside the window, oldest at the front. Times arrive
        # in increasing order, so the deque stays sorted without any effort.
        self.times: deque[int] = deque()

    def ping(self, t: int) -> int:
        self.times.append(t)  # the newest request joins at the back
        # A request older than t - 3000 is out of this window, and of every later one, since
        # later windows start later still. So it can be dropped for good.
        while self.times[0] < t - 3000:
            self.times.popleft()
        # Everything left is in [t - 3000, t].
        return len(self.times)
