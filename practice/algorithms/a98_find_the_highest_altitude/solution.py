class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        # The altitude at each checkpoint is a prefix sum of the gains, and each one is the
        # previous altitude plus one gain. So walk the gains once with a running total, and keep
        # the largest total seen.
        altitude = 0
        highest = 0  # the start, at altitude 0, counts: a trail that only descends returns 0
        for step in gain:
            altitude += step
            highest = max(highest, altitude)
        return highest
