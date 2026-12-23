import java.util.*;

class Solution {
    public int findCircleNum(int[][] isConnected) {
        // The matrix is an undirected graph: city i and city j share an edge when
        // isConnected[i][j] is 1. A province is a connected component, so count the components.
        int n = isConnected.length;
        boolean[] visited = new boolean[n]; // shared by every search: a city is claimed once
        int provinces = 0;
        int[] stack = new int[n]; // each city is pushed at most once, so n slots are enough

        for (int start = 0; start < n; start++) {
            if (visited[start]) continue; // an earlier search reached it: already counted

            // No earlier search reached this city: a new province. Mark all of it.
            provinces++;
            visited[start] = true;
            int top = 0;
            stack[top++] = start;
            while (top > 0) {
                int[] row = isConnected[stack[--top]];
                // A city's neighbours are the 1s in its row.
                for (int other = 0; other < n; other++) {
                    if (row[other] == 1 && !visited[other]) {
                        visited[other] = true; // mark on push, so no city is pushed twice
                        stack[top++] = other;
                    }
                }
            }
        }
        return provinces;
    }
}
