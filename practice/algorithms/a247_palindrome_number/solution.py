class Solution:
    def isPalindrome(self, x: int) -> bool:
        # A minus sign has no partner at the other end, so no negative number is a palindrome.
        # A number ending in 0 would have to start with 0, and only 0 itself does.
        if x < 0 or (x % 10 == 0 and x != 0):
            return False

        # Reverse the back half of the digits, with no string. Each step moves the last digit of
        # x onto the end of back: 12321 -> (1232, 1) -> (123, 12) -> (12, 123). Once back is at
        # least as large as what is left of x, we have reached the middle.
        back = 0
        while x > back:
            back = back * 10 + x % 10  # append x's last digit to back
            x //= 10  # and remove it from x

        # An even number of digits leaves two equal halves (1221 -> 12 and 12). An odd number
        # leaves the middle digit at the end of back, and it pairs with itself, so drop it
        # (12321 -> 12 and 123).
        return x == back or x == back // 10
