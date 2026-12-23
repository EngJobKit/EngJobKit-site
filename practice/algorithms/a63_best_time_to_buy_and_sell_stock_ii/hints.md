**Hint 1.** Write out the profit of one trade, buying on day `i` and selling on day `j`, as a sum
of the day-to-day changes between them. What does that say about trades that span a fall?

**Hint 2.** A trade from 2 to 9 through prices `2, 4, 6, 9` earns the same as three one-day
trades `2 to 4`, `4 to 6`, `6 to 9`. So every plan can be broken into one-day pieces.

**Hint 3.** Among one-day pieces, which ones would you ever want? A piece over a falling day
loses money, and a piece over a rising day earns money, independently of all the others.

**Hint 4.** Add up `prices[i] - prices[i - 1]` for every day where it's positive. That's the
answer, in one pass with O(1) space.
