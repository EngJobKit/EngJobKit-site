#include <bits/stdc++.h>
using namespace std;

class Solution {
    struct Offer {
        vector<int> items;
        int cost;
    };

    // The remaining needs -> the cheapest way to buy exactly those items. A map, because a vector
    // has an order (<) but no std::hash: an unordered_map would need a hand-written hash.
    using Memo = map<vector<int>, int>;

public:
    int shoppingOffers(vector<int>& price, vector<vector<int>>& special, vector<int>& needs) {
        // Keep the offers worth trying, each as (items, cost).
        vector<Offer> offers;
        for (const vector<int>& offer : special) {
            vector<int> items(offer.begin(), offer.end() - 1);
            int cost = offer.back();
            bool hasItems = ranges::any_of(items, [](int q) { return q > 0; });
            // An offer with no items never changes the needs, so trying it would recurse on the
            // same state forever. An offer costing at least its items at full price can always
            // be swapped for buying those items one by one, so it never helps.
            if (hasItems && cost < fullPrice(items, price)) {
                offers.push_back({std::move(items), cost});
            }
        }
        // Top-down DP, "helper + memo". The memo is local: its answers depend on price and
        // special, so it must not outlive this call.
        Memo memo;
        return cheapest(needs, price, offers, memo);
    }

private:
    int fullPrice(const vector<int>& quantities, const vector<int>& price) {
        return inner_product(quantities.begin(), quantities.end(), price.begin(), 0);
    }

    // The lowest price for buying exactly `needs`. The memo is passed by reference: by value,
    // every call would fill in its own copy and nothing would be remembered.
    int cheapest(const vector<int>& needs, const vector<int>& price, const vector<Offer>& offers,
                 Memo& memo) {
        auto known = memo.find(needs);
        if (known != memo.end()) return known->second;  // different orders of offers lead here
        // Option 1: buy everything that's left at full price (0 when nothing is left).
        int best = fullPrice(needs, price);
        // Option 2: use one offer that fits, then buy what's left as cheaply as possible. The
        // order of offers doesn't matter, so trying each one "first" covers every plan.
        for (const auto& [items, cost] : offers) {
            vector<int> left = needs;
            for (size_t i = 0; i < left.size(); i++) left[i] -= items[i];
            if (ranges::min(left) < 0) continue;  // it holds more of some item than we still need
            best = min(best, cost + cheapest(left, price, offers, memo));
        }
        memo[needs] = best;
        return best;
    }
};
