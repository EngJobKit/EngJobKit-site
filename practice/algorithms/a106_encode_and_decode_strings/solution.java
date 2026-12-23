import java.util.*;

class Solution {
    // Each string becomes its length, a '#', then the string itself: ["ab", ""] -> "2#ab0#".
    // The length says exactly how many characters follow, so a string can contain anything
    // ('#' and digits included) and nothing needs escaping.
    public String encode(List<String> strs) {
        StringBuilder out = new StringBuilder(); // one buffer: + in a loop would copy each time
        for (String s : strs) out.append(s.length()).append('#').append(s);
        return out.toString();
    }

    public List<String> decode(String s) {
        List<String> strs = new ArrayList<>();
        int i = 0; // where the next length starts
        while (i < s.length()) {
            // A length is only digits: read them up to the '#' that ends it.
            int length = 0;
            while (s.charAt(i) != '#') length = length * 10 + (s.charAt(i++) - '0');
            i++; // skip the '#'
            strs.add(s.substring(i, i + length)); // exactly length characters, whatever they are
            i += length; // jump past the data: it is never searched
        }
        return strs;
    }

    public List<String> roundTrip(String[] strs) {
        return decode(encode(Arrays.asList(strs)));
    }
}
