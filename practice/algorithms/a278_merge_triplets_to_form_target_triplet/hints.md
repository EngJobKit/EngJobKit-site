**Hint 1.** A merge takes the larger value in each position, so values only ever go up. What
does that mean for a triplet with a value **bigger** than the target's in some position?

**Hint 2.** It can never take part: once merged in, that position stays too big forever. Set
those triplets aside. Can merging one of the others ever overshoot the target?

**Hint 3.** No: every value in the others is at most the target's, so merging them all in is
never worse than merging only some. Their combined merge is the best triplet you can build.

**Hint 4.** So the answer is `True` exactly when the merge of every triplet that fits under the
target (in all three positions) equals the target. One pass, keeping the running merge.
