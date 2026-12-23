from bisect import bisect_right


class TimeMap:
    def __init__(self) -> None:
        # For each key, its timestamps and its values, in two lists side by side. Timestamps
        # grow with every set call, so appending keeps each key's timestamps sorted.
        self.times: dict[str, list[int]] = {}
        self.values: dict[str, list[str]] = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.times.setdefault(key, []).append(timestamp)
        self.values.setdefault(key, []).append(value)

    def get(self, key: str, timestamp: int) -> str:
        times = self.times.get(key)
        if times is None:
            return ""  # the key was never set
        # Binary search for the first timestamp after the one asked for. The entry just before
        # it has the largest timestamp at or before it.
        i = bisect_right(times, timestamp)
        # i == 0: every value of this key was set after the requested time.
        return self.values[key][i - 1] if i > 0 else ""
