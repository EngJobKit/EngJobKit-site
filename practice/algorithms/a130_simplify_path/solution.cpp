#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    string simplifyPath(string path) {
        // The directories from the root down to where we are. ".." leaves the directory entered
        // most recently, so they form a stack.
        vector<string> dirs;
        // getline with '/' as the delimiter splits the path; "//" gives an empty piece.
        stringstream pieces(path);
        string part;
        while (getline(pieces, part, '/')) {
            if (part == "..") {
                if (!dirs.empty()) dirs.pop_back();  // the root has no parent
            } else if (!part.empty() && part != ".") {
                dirs.push_back(part);  // any other piece is a name, even "..."
            }
        }
        // A "/" before every name. With no names left the answer is the root.
        string result;
        for (const string& dir : dirs) result += "/" + dir;
        return result.empty() ? "/" : result;
    }
};
