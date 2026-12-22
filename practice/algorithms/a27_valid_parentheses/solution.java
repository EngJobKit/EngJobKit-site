import java.util.*;

class Solution {
    public boolean isValid(String s) {
        // Each closing bracket must close the most recently opened bracket that is still open:
        // last in, first out, so the open brackets go on a stack.
        // Closing bracket -> the opener it closes.
        Map<Character, Character> opener = Map.of(')', '(', ']', '[', '}', '{');
        Deque<Character> stack = new ArrayDeque<>();
        for (char c : s.toCharArray()) {
            if (opener.containsKey(c)) { // a closing bracket
                // Check for an empty stack first: pop() would throw NoSuchElementException
                // (input ")"). And compare with equals: != on two Character objects compares
                // references, not the characters.
                if (stack.isEmpty() || !stack.pop().equals(opener.get(c))) return false;
            } else {
                stack.push(c); // an opening bracket waits for its partner
            }
        }
        // Openers left on the stack were never closed (input "((").
        return stack.isEmpty();
    }
}
