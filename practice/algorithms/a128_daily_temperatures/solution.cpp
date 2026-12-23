#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<int> dailyTemperatures(vector<int>& temperatures) {
        int n = temperatures.size();
        vector<int> answer(n, 0);  // days never popped keep 0: no warmer day comes
        // Days still waiting for a warmer day, as indices. Their temperatures never rise from
        // bottom to top: a warmer day would already have popped the colder ones below it.
        vector<int> waiting;  // a vector used as a stack: back() is the top
        for (int today = 0; today < n; today++) {
            // Today answers every waiting day that is strictly colder, newest first.
            while (!waiting.empty() && temperatures[waiting.back()] < temperatures[today]) {
                int day = waiting.back();
                waiting.pop_back();
                answer[day] = today - day;
            }
            waiting.push_back(today);  // today now waits for a warmer day of its own
        }
        return answer;
    }
};
