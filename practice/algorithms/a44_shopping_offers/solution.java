import java.util.*;

class Solution {
    private record Offer(int[] items, int cost) {}

    public int shoppingOffers(int[] price, int[][] special, int[] needs) {
        int n = price.length;
        // Keep the offers worth trying, each as (items, cost).
        List<Offer> offers = new ArrayList<>();
        for (int[] offer : special) {
            int cost = offer[n];
            int itemCount = 0, fullPrice = 0;
            for (int i = 0; i < n; i++) {
                itemCount += offer[i];
                fullPrice += offer[i] * price[i];
            }
            // An offer with no items never changes the needs, so trying it would recurse on the
            // same state forever. An offer costing at least its items at full price can always
            // be swapped for buying those items one by one, so it never helps.
            if (itemCount > 0 && cost < fullPrice) {
                offers.add(new Offer(Arrays.copyOf(offer, n), cost));
            }
        }
        // Top-down DP, "helper + memo": the memo maps the remaining needs to the cheapest way to
        // buy exactly those items. The key is a List, not an int[]: arrays hash and compare by
        // identity, so two arrays with equal contents would be different keys.
        List<Integer> start = new ArrayList<>();
        for (int need : needs) start.add(need);
        return cheapest(start, price, offers, new HashMap<>());
    }

    // The lowest price for buying exactly `needs`.
    private int cheapest(List<Integer> needs, int[] price, List<Offer> offers,
            Map<List<Integer>, Integer> memo) {
        Integer known = memo.get(needs);
        if (known != null) return known; // solved already: different orders of offers lead here
        // Option 1: buy everything that's left at full price (0 when nothing is left).
        int best = 0;
        for (int i = 0; i < price.length; i++) best += needs.get(i) * price[i];
        // Option 2: use one offer that fits, then buy what's left as cheaply as possible. The
        // order of offers doesn't matter, so trying each one "first" covers every plan.
        for (Offer offer : offers) {
            // A new list each time: `needs` is a key in the memo, and a key must never change.
            List<Integer> left = new ArrayList<>(price.length);
            for (int i = 0; i < price.length; i++) left.add(needs.get(i) - offer.items()[i]);
            if (Collections.min(left) < 0) continue; // it holds more of some item than we need
            best = Math.min(best, offer.cost() + cheapest(left, price, offers, memo));
        }
        memo.put(needs, best);
        return best;
    }
}
