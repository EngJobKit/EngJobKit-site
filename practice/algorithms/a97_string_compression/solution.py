class Solution:
    def compress(self, chars: list[str]) -> int:
        # Two indices over the same list: `read` scans the input group by group, and `write` is
        # where the next character of the output goes. A group of c characters compresses to at
        # most c characters (1 for c == 1; 1 + digits(c) <= c for c >= 2), so `write` never
        # passes `read` and we never overwrite a character before reading it.
        write = 0
        read = 0
        n = len(chars)
        while read < n:
            ch = chars[read]
            start = read
            while read < n and chars[read] == ch:  # find the end of this group
                read += 1
            count = read - start

            chars[write] = ch
            write += 1
            if count > 1:
                # One entry per digit: 12 is "1", "2". str(count) has at most 4 digits here,
                # so it is O(1) extra space.
                for digit in str(count):
                    chars[write] = digit
                    write += 1
        # chars[:write] is the compressed form; whatever is left after it doesn't matter.
        return write
