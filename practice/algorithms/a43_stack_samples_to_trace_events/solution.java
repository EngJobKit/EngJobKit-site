import java.util.*;

class Solution {
    public List<Event> convert(List<Sample> samples) {
        List<Event> events = new ArrayList<>();
        List<String> prev = List.of(); // the previous sample's stack; empty before the first sample
        for (Sample sample : samples) {
            int time = sample.timestamp();
            List<String> stack = sample.stack();
            // A frame is the same call in both samples only if it and all its callers match:
            // that holds exactly for the longest common prefix of the two stacks. (equals, not
            // ==: two String objects can hold the same name.)
            int common = 0;
            int limit = Math.min(prev.size(), stack.size());
            while (common < limit && prev.get(common).equals(stack.get(common))) common++;
            // prev's frames above the prefix have returned. Walk them backwards so the
            // innermost call ends first (a callee returns before its caller).
            for (int i = prev.size() - 1; i >= common; i--) {
                events.add(new Event("end", time, prev.get(i)));
            }
            // stack's frames above the prefix are new calls: outermost first (a caller is
            // entered before the functions it calls).
            for (int i = common; i < stack.size(); i++) {
                events.add(new Event("start", time, stack.get(i)));
            }
            prev = stack; // a reference to the same list, not a copy: nothing modifies it
        }
        // Calls still on the last stack get no end event: we never see them return.
        return events;
    }
}
