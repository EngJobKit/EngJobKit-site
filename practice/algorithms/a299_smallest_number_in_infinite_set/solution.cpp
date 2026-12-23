#include <bits/stdc++.h>
using namespace std;

class SmallestInfiniteSet {
    // Every integer from next upward is still in the set: one number stands for all of them.
    int next = 1;
    // The numbers below next that were popped and then added back. A std::set does the jobs of
    // Python's heap and set at once: it keeps them sorted and ignores a number added twice.
    set<int> returned;

public:
    SmallestInfiniteSet() {}

    int popSmallest() {
        // Everything in returned is below next, so its smallest wins if it has one.
        if (!returned.empty()) {
            int smallest = *returned.begin();
            returned.erase(returned.begin());
            return smallest;
        }
        return next++;
    }

    void addBack(int num) {
        // A number at or above next was never popped: it's still in the set.
        if (num < next) returned.insert(num);
    }
};
