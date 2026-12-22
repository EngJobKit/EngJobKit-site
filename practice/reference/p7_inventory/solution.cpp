#include <bits/stdc++.h>
using namespace std;

// Design in brief
// ---------------
// - There is ONE order path: sell is placeOrder with a single line. Validation, id allocation
//   and bookkeeping exist once, so single and multi-line sales cannot drift apart.
// - placeOrder validates everything first and only then changes state. A failed order changes
//   nothing and does not consume an order id.
// - Each order line stores the unit price actually paid. Refunds and revenue read that, never
//   the product's current price, so later price changes and discounts cannot rewrite the past.
// - Money flows through a ledger of (timestamp, +sale or -refund), so revenue is a plain sum
//   over a window.

class Inventory {
    struct Discount {
        int percent;
        int start; // the discount applies to sales with start <= timestamp < end
        int end;
    };

    struct Product {
        int price; // the current price; each sale copies it (after discounts) into its order line
        int stock = 0;
        int sold = 0; // net of returns
        vector<Discount> discounts = {};
    };

    struct OrderLine {
        int qty;
        int unitPrice; // fixed at the moment of sale
        int returned = 0; // units already returned; qty - returned can still be returned
    };

    unordered_map<string, Product> products;
    unordered_map<string, unordered_map<string, OrderLine>> orders; // order id -> sku -> line
    vector<pair<int, long long>> ledger; // (timestamp, +sale or -refund)
    // Shared by sell and placeOrder. It is only advanced after validation has passed, so a
    // failed order never uses up an id.
    int nextOrder = 1;

    // -- helpers ------------------------------------------------------------------------
    static int unitPrice(const Product& product, int timestamp) {
        // Of the discounts active at `timestamp` only the LARGEST applies; they do not stack.
        // Starting from 0 covers "no discount active".
        int percent = 0;
        for (const Discount& d : product.discounts) {
            if (d.start <= timestamp && timestamp < d.end) percent = max(percent, d.percent);
        }
        // Integer maths: multiply first, then divide, which rounds down as the problem asks and
        // avoids doubles entirely. The cast is for the product: a price above about 21 million
        // times 100 no longer fits in an int, even though the final result does.
        return (int)((long long)product.price * (100 - percent) / 100);
    }

public:
    Inventory() {
    }

    // -- Level 1 ------------------------------------------------------------------------
    // Add a product with 0 stock; return false if it already exists.
    bool addProduct(int timestamp, string sku, int price) {
        // emplace inserts only if the key is new, and `second` says whether it did.
        return products.emplace(sku, Product{price}).second;
    }

    // Add qty units of stock and return the new level; nullopt if missing or qty <= 0.
    optional<int> restock(int timestamp, string sku, int qty) {
        // find, not products[sku]: operator[] would add a free product for an unknown sku.
        auto it = products.find(sku);
        if (it == products.end() || qty <= 0) return nullopt;
        it->second.stock += qty;
        return it->second.stock;
    }

    // Sell qty units and return an id "order1", "order2", ..., or nullopt if the sale fails.
    optional<string> sell(int timestamp, string sku, int qty) {
        // The single order path: a one-line order. This is why Level 2 needs no second id counter.
        return placeOrder(timestamp, {{sku, qty}});
    }

    // -- Level 2 ------------------------------------------------------------------------
    // Sell all (sku, qty) lines as one order sharing sell's ids; all or nothing, else nullopt.
    optional<string> placeOrder(int timestamp, const vector<pair<string, int>>& lines) {
        if (lines.empty()) return nullopt; // an empty order is invalid
        // Adding into a map combines repeated skus: {"A", 2} and {"A", 3} become one line of 5.
        // Stock has to be checked against the COMBINED quantity, not line by line. The totals are
        // 64-bit, so that a few huge quantities can't overflow and slip past the stock check.
        unordered_map<string, long long> wanted;
        for (const auto& [sku, qty] : lines) { // 1. validate every line
            if (!products.contains(sku) || qty <= 0) return nullopt;
            wanted[sku] += qty; // operator[] starts a new total at 0
        }
        for (const auto& [sku, qty] : wanted) { // 2. validate stock for the combined quantities
            if (products.at(sku).stock < qty) return nullopt;
        }
        // 3. only now commit. Nothing below can fail, so the order really is all or nothing.
        // Stock is never touched in the loops above: deducting during validation would leave a
        // half-applied order behind when a later line failed.
        string orderId = "order" + to_string(nextOrder++);
        unordered_map<string, OrderLine> order;
        for (const auto& [sku, total] : wanted) {
            int qty = (int)total; // fits: it is at most the stock
            Product& product = products.at(sku); // the & matters: a copy would lose the changes
            // The price is looked up once, at the order's timestamp, and stored in the line.
            int unit = unitPrice(product, timestamp);
            product.stock -= qty;
            product.sold += qty;
            order[sku] = OrderLine{qty, unit};
            ledger.emplace_back(timestamp, (long long)unit * qty); // one ledger entry per sku
        }
        orders[orderId] = std::move(order);
        return orderId;
    }

    // Return up to n products with units sold > 0 as "A(4), B(2)", most sold, then sku.
    string topSellers(int timestamp, int n) {
        // `sold` is already net of returns (returnItems reduces it), so returned units drop out
        // of the ranking by themselves. Products at 0 are left out.
        vector<pair<int, string>> ranked; // (-sold, sku): sorts by most sold, then sku
        for (const auto& [sku, product] : products) {
            if (product.sold > 0) ranked.emplace_back(-product.sold, sku);
        }
        sort(ranked.begin(), ranked.end());
        string out;
        for (int i = 0; i < min<int>(n, ranked.size()); i++) {
            if (i > 0) out += ", ";
            out += ranked[i].second + "(" + to_string(-ranked[i].first) + ")";
        }
        return out;
    }

    // -- Level 3 ------------------------------------------------------------------------
    // Change the price for future sales only; return false for a missing product.
    bool setPrice(int timestamp, string sku, int price) {
        auto it = products.find(sku);
        if (it == products.end()) return false;
        // Only the product changes. Existing order lines keep the unit price they were sold at.
        it->second.price = price;
        return true;
    }

    // Put units from an order back in stock; return the refund at the unit price paid.
    optional<int> returnItems(int timestamp, string orderId, string sku, int qty) {
        // Two lookups, either of which can miss: an unknown order, or a sku not in that order.
        auto order = orders.find(orderId);
        if (order == orders.end()) return nullopt;
        auto found = order->second.find(sku);
        if (found == order->second.end()) return nullopt;
        OrderLine& line = found->second;
        // Compare with the units NOT YET returned, so partial and repeated returns work while
        // returning more than was sold, or the same units twice, fails.
        if (qty <= 0 || qty > line.qty - line.returned) return nullopt;
        line.returned += qty;
        Product& product = products.at(sku);
        product.stock += qty; // back on the shelf
        product.sold -= qty; // and no longer counted as sold
        // Refund at the price paid in this order, never today's price.
        int refund = qty * line.unitPrice;
        // A negative entry: revenue nets refunds in the window they were ISSUED, not the window
        // of the original sale.
        ledger.emplace_back(timestamp, -refund);
        return refund;
    }

    // -- Level 4 ------------------------------------------------------------------------
    // Discount sales made in [startTs, endTs); return false for a missing product.
    bool addDiscount(int timestamp, string sku, int percent, int startTs, int endTs) {
        auto it = products.find(sku);
        if (it == products.end()) return false;
        // Just record it. The discount is applied by unitPrice at sale time, so sales made
        // before or after the window, and sales already made, are not affected.
        it->second.discounts.push_back({percent, startTs, endTs});
        return true;
    }

    // Return sales made in [startTs, endTs) minus refunds issued in that window.
    int revenue(int timestamp, int startTs, int endTs) {
        // Sales are positive entries and refunds negative ones, each with its own timestamp,
        // so one windowed sum gives the net. The window is half-open, like every other range.
        long long total = 0; // the running sum can be larger than the net result, so not an int
        for (const auto& [ts, amount] : ledger) {
            if (startTs <= ts && ts < endTs) total += amount;
        }
        return (int)total;
    }
};
