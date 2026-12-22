import java.util.*;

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
    // The discount applies to sales with start <= timestamp < end.
    private record Discount(int percent, int start, int end) {}

    // Money in or out: a sale is positive, a refund negative.
    private record LedgerEntry(int timestamp, long amount) {}

    private static final class Product {
        int price; // the current price; each sale copies it (after discounts) into its order line
        int stock = 0;
        int sold = 0; // net of returns
        final List<Discount> discounts = new ArrayList<>();

        Product(int price) {
            this.price = price;
        }
    }

    // What an order keeps about one sku. (The provided OrderLine record is only the request.)
    private static final class SoldLine {
        final int qty;
        final int unitPrice; // fixed at the moment of sale
        int returned = 0; // units already returned; qty - returned can still be returned

        SoldLine(int qty, int unitPrice) {
            this.qty = qty;
            this.unitPrice = unitPrice;
        }
    }

    private final Map<String, Product> products = new HashMap<>();
    private final Map<String, Map<String, SoldLine>> orders = new HashMap<>(); // id -> sku -> line
    private final List<LedgerEntry> ledger = new ArrayList<>();
    // Shared by sell and placeOrder. It is only advanced after validation has passed, so a
    // failed order never uses up an id.
    private int nextOrder = 1;

    public Inventory() {
    }

    // -- helpers ------------------------------------------------------------------------
    private static int unitPrice(Product product, int timestamp) {
        // Of the discounts active at `timestamp` only the LARGEST applies; they do not stack.
        // Starting from 0 covers "no discount active".
        int percent = 0;
        for (Discount d : product.discounts) {
            if (d.start() <= timestamp && timestamp < d.end()) {
                percent = Math.max(percent, d.percent());
            }
        }
        // Integer maths: multiply first, then divide, which rounds down as the problem asks and
        // avoids doubles entirely. The cast to long is for the product: a price above about 21
        // million times 100 no longer fits in an int, even though the final result does.
        return (int) ((long) product.price * (100 - percent) / 100);
    }

    // -- Level 1 ------------------------------------------------------------------------
    /** Add a product with 0 stock; return false if it already exists. */
    public boolean addProduct(int timestamp, String sku, int price) {
        if (products.containsKey(sku)) return false;
        products.put(sku, new Product(price));
        return true;
    }

    /** Add qty units of stock and return the new level; null if missing or qty <= 0. */
    public Integer restock(int timestamp, String sku, int qty) {
        Product product = products.get(sku);
        if (product == null || qty <= 0) return null;
        product.stock += qty;
        return product.stock;
    }

    /** Sell qty units and return an id "order1", "order2", ..., or null if the sale fails. */
    public String sell(int timestamp, String sku, int qty) {
        // The single order path: a one-line order. This is why Level 2 needs no second id counter.
        return placeOrder(timestamp, Arrays.asList(new OrderLine(sku, qty)));
    }

    // -- Level 2 ------------------------------------------------------------------------
    /** Sell all (sku, qty) lines as one order sharing sell's ids; all or nothing, else null. */
    public String placeOrder(int timestamp, List<OrderLine> lines) {
        if (lines.isEmpty()) return null; // an empty order is invalid
        // merge combines repeated skus: ("A", 2) and ("A", 3) become one line of 5. Stock has to
        // be checked against the COMBINED quantity, not line by line. The totals are longs: two
        // huge quantities could wrap around to a negative int, which would pass the stock check.
        Map<String, Long> wanted = new HashMap<>();
        for (OrderLine line : lines) { // 1. validate every line
            if (!products.containsKey(line.sku()) || line.qty() <= 0) return null;
            wanted.merge(line.sku(), (long) line.qty(), Long::sum);
        }
        for (Map.Entry<String, Long> e : wanted.entrySet()) { // 2. validate the combined stock
            if (products.get(e.getKey()).stock < e.getValue()) return null;
        }
        // 3. only now commit. Nothing below can fail, so the order really is all or nothing.
        // Stock is never touched in the loops above: deducting during validation would leave a
        // half-applied order behind when a later line failed.
        String orderId = "order" + nextOrder++;
        Map<String, SoldLine> order = new HashMap<>();
        for (Map.Entry<String, Long> e : wanted.entrySet()) {
            Product product = products.get(e.getKey());
            int qty = e.getValue().intValue(); // fits: it is at most the stock
            // The price is looked up once, at the order's timestamp, and stored in the line.
            int unit = unitPrice(product, timestamp);
            product.stock -= qty;
            product.sold += qty;
            order.put(e.getKey(), new SoldLine(qty, unit));
            ledger.add(new LedgerEntry(timestamp, (long) unit * qty)); // one entry per sku
        }
        orders.put(orderId, order);
        return orderId;
    }

    /** Return up to n products with units sold > 0 as "A(4), B(2)", most sold, then sku. */
    public String topSellers(int timestamp, int n) {
        // `sold` is already net of returns (returnItems reduces it), so returned units drop out
        // of the ranking by themselves. Products at 0 are left out.
        List<Map.Entry<String, Product>> ranked = new ArrayList<>();
        for (Map.Entry<String, Product> e : products.entrySet()) {
            if (e.getValue().sold > 0) ranked.add(e);
        }
        // Most sold first (b before a), then sku.
        ranked.sort((a, b) -> {
            int bySold = Integer.compare(b.getValue().sold, a.getValue().sold);
            return bySold != 0 ? bySold : a.getKey().compareTo(b.getKey());
        });
        List<String> parts = new ArrayList<>();
        for (int i = 0; i < Math.min(n, ranked.size()); i++) {
            parts.add(ranked.get(i).getKey() + "(" + ranked.get(i).getValue().sold + ")");
        }
        return String.join(", ", parts);
    }

    // -- Level 3 ------------------------------------------------------------------------
    /** Change the price for future sales only; return false for a missing product. */
    public boolean setPrice(int timestamp, String sku, int price) {
        Product product = products.get(sku);
        if (product == null) return false;
        // Only the product changes. Existing order lines keep the unit price they were sold at.
        product.price = price;
        return true;
    }

    /** Put units from an order back in stock; return the refund at the unit price paid. */
    public Integer returnItems(int timestamp, String orderId, String sku, int qty) {
        // Two lookups, either of which can miss: an unknown order, or a sku not in that order.
        Map<String, SoldLine> order = orders.get(orderId);
        SoldLine line = order == null ? null : order.get(sku);
        // Compare with the units NOT YET returned, so partial and repeated returns work while
        // returning more than was sold, or the same units twice, fails.
        if (line == null || qty <= 0 || qty > line.qty - line.returned) return null;
        line.returned += qty;
        Product product = products.get(sku);
        product.stock += qty; // back on the shelf
        product.sold -= qty; // and no longer counted as sold
        // Refund at the price paid in this order, never today's price.
        int refund = qty * line.unitPrice;
        // A negative entry: revenue nets refunds in the window they were ISSUED, not the window
        // of the original sale.
        ledger.add(new LedgerEntry(timestamp, -refund));
        return refund;
    }

    // -- Level 4 ------------------------------------------------------------------------
    /** Discount sales made in [startTs, endTs); return false for a missing product. */
    public boolean addDiscount(int timestamp, String sku, int percent, int startTs, int endTs) {
        Product product = products.get(sku);
        if (product == null) return false;
        // Just record it. The discount is applied by unitPrice at sale time, so sales made
        // before or after the window, and sales already made, are not affected.
        product.discounts.add(new Discount(percent, startTs, endTs));
        return true;
    }

    /** Return sales made in [startTs, endTs) minus refunds issued in that window. */
    public int revenue(int timestamp, int startTs, int endTs) {
        // Sales are positive entries and refunds negative ones, each with its own timestamp,
        // so one windowed sum gives the net. The window is half-open, like every other range.
        long total = 0; // the running sum can be larger than the net result, so not an int
        for (LedgerEntry entry : ledger) {
            if (startTs <= entry.timestamp() && entry.timestamp() < endTs) total += entry.amount();
        }
        return (int) total;
    }
}
