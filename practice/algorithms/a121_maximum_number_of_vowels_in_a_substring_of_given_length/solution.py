class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        vowels = set("aeiou")
        count = 0  # vowels in the window s[right - k + 1 .. right]
        best = 0
        for right, c in enumerate(s):
            if c in vowels:
                count += 1  # s[right] enters the window
            if right >= k and s[right - k] in vowels:
                count -= 1  # s[right - k] leaves it
            if right >= k - 1:  # the window is full: it is a real candidate
                best = max(best, count)
                if best == k:
                    return k  # all vowels: no window can do better, so stop early
        return best
