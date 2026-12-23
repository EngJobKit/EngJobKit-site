from bisect import bisect_right


class Solution:
    def jobScheduling(self, startTime: list[int], endTime: list[int], profit: list[int]) -> int:
        # Sort the jobs by end time. Then the jobs that a job can follow (those that end by the
        # time it starts) are always a prefix of the sorted list: if one job ends early enough,
        # so does every job that ends before it.
        jobs = sorted(zip(endTime, startTime, profit, strict=True))
        ends = [end for end, _, _ in jobs]

        # best[i] = the most profit from the first i jobs in this order (best[0] = 0: no jobs).
        # The i-th job (index i - 1) is either
        #   skipped: best[i - 1], or
        #   taken:   its profit + best[k], where the first k jobs are the ones that end by its
        #            start. They are the only earlier jobs it is compatible with.
        best = [0] * (len(jobs) + 1)
        for i, (_, start, gain) in enumerate(jobs):
            # bisect_right counts the ends <= start, so a job that ends exactly when this one
            # starts is allowed (touching is fine). The ends are sorted, so this is a binary
            # search: O(log n) instead of scanning back through every earlier job.
            k = bisect_right(ends, start)  # k <= i: this job and later ones end after `start`
            best[i + 1] = max(best[i], gain + best[k])
        return best[-1]
