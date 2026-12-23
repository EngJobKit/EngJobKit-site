#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<vector<int>> floodFill(vector<vector<int>>& image, int sr, int sc, int color) {
        const int start = image[sr][sc];
        // Nothing would change, and without this check the fill would never end: a repainted
        // pixel would still match `start`.
        if (start == color) return image;

        const int rows = image.size(), cols = image[0].size();
        // Depth-first search with an explicit stack; repainting a pixel marks it as visited.
        image[sr][sc] = color;
        vector<pair<int, int>> stack = {{sr, sc}};
        while (!stack.empty()) {
            auto [r, c] = stack.back();  // a copy: pop_back would leave a reference dangling
            stack.pop_back();
            for (auto [dr, dc] : {pair{1, 0}, {-1, 0}, {0, 1}, {0, -1}}) {
                int nr = r + dr, nc = c + dc;
                if (nr < 0 || nr >= rows || nc < 0 || nc >= cols) continue;  // off the image
                if (image[nr][nc] == start) {
                    image[nr][nc] = color;  // repaint when pushed, so nothing is pushed twice
                    stack.push_back({nr, nc});
                }
            }
        }
        return image;  // changed in place, and returned (as a copy) as the signature asks
    }
};
