import java.util.*;

class Solution {
    public int evalRPN(String[] tokens) {
        // Values that are waiting for an operator. An operator always takes the two most recent
        // ones, so they live on a stack.
        Deque<Integer> stack = new ArrayDeque<>();
        for (String token : tokens) {
            // A switch on the whole string: "-6" starts with '-' but is a number, so it falls
            // through to the default branch.
            switch (token) {
                case "+", "-", "*", "/" -> {
                    // The top of the stack is the RIGHT operand: in "7 2 -" it is the 2.
                    int b = stack.pop();
                    int a = stack.pop();
                    stack.push(switch (token) {
                        case "+" -> a + b;
                        case "-" -> a - b;
                        case "*" -> a * b;
                        default -> a / b; // Java's int division already truncates toward zero
                    });
                }
                default -> stack.push(Integer.parseInt(token));
            }
        }
        // A valid expression leaves exactly one value: the result.
        return stack.pop();
    }
}
