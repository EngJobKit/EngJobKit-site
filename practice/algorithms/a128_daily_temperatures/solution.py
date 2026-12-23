class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        answer = [0] * len(temperatures)  # days never popped keep 0: no warmer day comes
        # Days still waiting for a warmer day, as indices. Their temperatures never rise from
        # bottom to top: a warmer day would already have popped the colder ones below it.
        waiting: list[int] = []
        for today, temp in enumerate(temperatures):
            # Today answers every waiting day that is strictly colder. They are all at the top,
            # newest first, so stop at the first day that is as warm as today or warmer.
            while waiting and temperatures[waiting[-1]] < temp:
                day = waiting.pop()
                answer[day] = today - day  # the index is what turns the answer into a distance
            waiting.append(today)  # today now waits for a warmer day of its own
        return answer
