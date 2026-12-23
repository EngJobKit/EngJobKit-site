import java.util.*;

class Solution {
    public String simplifyPath(String path) {
        // The directories from the root down to where we are. ".." leaves the directory entered
        // most recently, so they form a stack. An ArrayList used at its end keeps them in root-
        // first order, ready for String.join.
        List<String> dirs = new ArrayList<>();
        // split("/") gives an empty piece for "//"; trailing empty pieces are dropped.
        for (String part : path.split("/")) {
            if (part.equals("..")) {
                if (!dirs.isEmpty()) dirs.remove(dirs.size() - 1); // the root has no parent
            } else if (!part.isEmpty() && !part.equals(".")) {
                dirs.add(part); // any other piece is a name, even "..."
            }
        }
        // A "/" before every name. With no names left this is "/", the root.
        return "/" + String.join("/", dirs);
    }
}
