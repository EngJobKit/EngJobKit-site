class Solution:
    def rangeBitwiseAnd(self, left: int, right: int) -> int:
        # The answer is the binary prefix that left and right have in common, followed by zeros.
        # Every number in between starts with that prefix too, so those bits survive the AND.
        # Below it, the range runs through some "prefix 0 111...1" and the next number,
        # "prefix 1 000...0": every lower bit is 0 in one of the two, so it ANDs to 0.
        shift = 0
        while left != right:
            # Drop the last bit of both until only the shared prefix is left.
            left >>= 1
            right >>= 1
            shift += 1
        # Put the prefix back where it was, with zeros in the bits we dropped.
        return left << shift
