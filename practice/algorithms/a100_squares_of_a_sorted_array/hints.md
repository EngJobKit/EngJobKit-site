**Hint 1.** Squaring then sorting is correct and O(n log n). For O(n), use the fact that `nums` is
already sorted: where in `nums` can the **largest** square come from?

**Hint 2.** The largest square belongs to the number with the largest absolute value, and that is
either the first element (very negative) or the last one (very positive). Never anything in the
middle.

**Hint 3.** Put a pointer at each end. Compare the absolute values there; the larger one's square
is the largest square still unplaced. Where does it go in the result?

**Hint 4.** Fill the result from the back: write the larger end's square into the last free slot
and move that pointer inward. After n steps every slot is filled, in sorted order.
