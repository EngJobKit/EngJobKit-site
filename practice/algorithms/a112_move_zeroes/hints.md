**Hint 1.** With a second array it's easy: copy the non-zero numbers in order, then fill the rest
with zeros. Now do the same inside `nums` itself. Where would each non-zero number be written?

**Hint 2.** The k-th non-zero number belongs at index `k`. Keep a `write` index for the next free
slot at the front, and a `read` index that scans every element.

**Hint 3.** Because `write` never passes `read`, writing a non-zero at `write` can only overwrite
something already read: nothing is lost. After the scan, fill `nums[write:]` with zeros.

**Hint 4.** To do it in one pass, **swap** `nums[read]` and `nums[write]` instead of copying. The
elements between `write` and `read` are always zeros, so each swap moves a zero back to where the
non-zero came from.
