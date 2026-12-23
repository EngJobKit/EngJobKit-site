#include <bits/stdc++.h>
using namespace std;

class Solution {
    using Graph = unordered_map<string, unordered_map<string, double>>;

public:
    vector<double> calcEquation(vector<vector<string>>& equations, vector<double>& values,
                                vector<vector<string>>& queries) {
        // A weighted graph: graph[a][b] is the value of a / b. Each fact gives an edge both ways,
        // since a / b = v also says b / a = 1 / v.
        Graph graph;
        for (size_t i = 0; i < equations.size(); i++) {
            const string& a = equations[i][0];
            const string& b = equations[i][1];
            graph[a][b] = values[i];
            graph[b][a] = 1 / values[i];
        }

        vector<double> answers;
        for (const vector<string>& q : queries) answers.push_back(ratio(graph, q[0], q[1]));
        return answers;
    }

private:
    // start / goal, or -1.0 if the facts don't determine it.
    double ratio(const Graph& graph, const string& start, const string& goal) {
        // A variable no equation mentions: nothing is known about it, not even x / x.
        // (find, not graph[x]: operator[] would quietly add the variable.)
        if (graph.find(start) == graph.end() || graph.find(goal) == graph.end()) return -1.0;

        // BFS from start, carrying for every variable x reached the value of start / x.
        // Moving along an edge x -> y multiplies by x / y. The facts are consistent, so every
        // path gives the same product, and each variable needs visiting only once.
        unordered_map<string, double> found{{start, 1.0}};
        queue<string> pending;
        pending.push(start);
        while (!pending.empty()) {
            string x = pending.front();
            pending.pop();
            if (x == goal) return found[x];
            for (const auto& [y, xOverY] : graph.at(x)) {
                if (!found.count(y)) {
                    found[y] = found[x] * xOverY;
                    pending.push(y);
                }
            }
        }
        return -1.0;  // goal is in a different group: no chain of facts links the two
    }
};
