import java.util.*;

// Design in brief
// ---------------
// - A booking and a hold are the same type, Reservation. Both block nights; they differ
//   only in WHEN they block. One method, Reservation.blocks(ts), answers that, and every
//   availability check goes through it, so Level 3 adds no special cases to Levels 1 and 2.
// - Ids come from per-kind counters that only create touches, and create is only called after
//   validation. A failed call therefore never consumes an id.
// - Pricing lives in one place, Listing.nightPrice. A booking stores its total when it is made
//   ("locked in"), so later price overrides never change an existing booking.

class BookingCalendar {
    private static final class Listing {
        final int price;
        // night -> price for that night. A night with no entry costs the base price.
        final Map<Integer, Integer> overrides = new HashMap<>();

        Listing(int price) {
            this.price = price;
        }

        int nightPrice(int night) {
            return overrides.getOrDefault(night, price);
        }
    }

    // The two kinds of reservation, with their id prefixes: "booking1", "hold1".
    private enum Kind {
        BOOKING("booking"), HOLD("hold");

        final String prefix;

        Kind(String prefix) {
            this.prefix = prefix;
        }
    }

    // A booking or a hold. Both block nights; only the rules for when differ.
    private static final class Reservation {
        final Kind kind;
        final int seq; // numeric part of the id, so ids sort numerically
        final String listingId;
        final String guestId;
        final int checkIn;
        final int checkOut; // exclusive
        final long expiresAt; // holds only
        final int total; // bookings only: the price locked in when the booking was made
        boolean cancelled = false; // bookings only
        boolean confirmed = false; // holds only: once confirmed, its booking blocks instead

        Reservation(Kind kind, int seq, String listingId, String guestId, int checkIn, int checkOut,
                long expiresAt, int total) {
            this.kind = kind;
            this.seq = seq;
            this.listingId = listingId;
            this.guestId = guestId;
            this.checkIn = checkIn;
            this.checkOut = checkOut;
            this.expiresAt = expiresAt;
            this.total = total;
        }

        String id() {
            // Derived rather than stored, so it can never disagree with `kind` and `seq`.
            return kind.prefix + seq;
        }

        boolean blocks(int ts) {
            // Does this reservation take its nights at time ts? The one rule every check uses.
            if (kind == Kind.BOOKING) return !cancelled;
            // A hold blocks until it is confirmed or expires. `<` makes expiry exclusive: at
            // exactly `expiresAt` the hold no longer blocks.
            return !confirmed && ts < expiresAt;
        }

        boolean overlaps(int from, int to) {
            // Half-open ranges [in, out): they overlap iff each one starts before the other ends.
            // Back-to-back stays (one's checkOut == the next one's checkIn) do not overlap.
            return checkIn < to && from < checkOut;
        }
    }

    // The expiry of a reservation that never expires.
    private static final long NEVER = Long.MAX_VALUE;

    private final Map<String, Listing> listings = new HashMap<>();
    private final Map<String, Reservation> reservations = new HashMap<>(); // bookings and holds
    // How many ids each kind has used: booking ids and hold ids are numbered independently.
    private final Map<Kind, Integer> counters = new EnumMap<>(Kind.class);

    public BookingCalendar() {
    }

    // -- helpers ------------------------------------------------------------------------
    private boolean isFree(int ts, String listingId, int checkIn, int checkOut) {
        // Free means no reservation on this listing that blocks at `ts` AND overlaps the range.
        // A plain scan over all reservations is simple and plenty fast for these inputs.
        for (Reservation r : reservations.values()) {
            if (r.listingId.equals(listingId) && r.blocks(ts) && r.overlaps(checkIn, checkOut)) {
                return false;
            }
        }
        return true;
    }

    private boolean canReserve(int ts, String listingId, int checkIn, int checkOut) {
        // The validity rule book and hold share: a known listing, a non-empty range, free nights.
        return listings.containsKey(listingId)
                && checkIn < checkOut
                && isFree(ts, listingId, checkIn, checkOut);
    }

    private int priceOf(String listingId, int checkIn, int checkOut) {
        Listing listing = listings.get(listingId);
        int total = 0;
        // The loop is half-open as well, so the checkOut night is not charged.
        for (int night = checkIn; night < checkOut; night++) total += listing.nightPrice(night);
        return total;
    }

    // The only code that issues ids: callers validate first, so failures never use one.
    private String create(Kind kind, String listingId, String guestId, int checkIn, int checkOut,
            long expiresAt) {
        int seq = counters.merge(kind, 1, Integer::sum); // 1 the first time, then one more
        // The price is computed once, here, and stored. A later setNightPrice cannot change it.
        // A booking made by confirmHold is priced at confirmation time, with the prices then.
        int total = kind == Kind.BOOKING ? priceOf(listingId, checkIn, checkOut) : 0;
        Reservation r =
                new Reservation(kind, seq, listingId, guestId, checkIn, checkOut, expiresAt, total);
        reservations.put(r.id(), r);
        return r.id();
    }

    private Reservation find(String id, Kind kind) {
        // Look up by id, but only accept the right kind: cancel("hold1") and
        // confirmHold("booking1") must both fail. Returns null if there is none.
        Reservation r = reservations.get(id);
        return r != null && r.kind == kind ? r : null;
    }

    private List<Reservation> activeBookings() {
        // Bookings that are not cancelled. Holds are left out: they are not revenue and they
        // never appear in a guest's list.
        List<Reservation> active = new ArrayList<>();
        for (Reservation r : reservations.values()) {
            if (r.kind == Kind.BOOKING && !r.cancelled) active.add(r);
        }
        return active;
    }

    // -- Level 1 ------------------------------------------------------------------------
    /** Add a listing with a nightly price; return false if it already exists. */
    public boolean addListing(int timestamp, String listingId, int nightlyPrice) {
        if (listings.containsKey(listingId)) return false;
        listings.put(listingId, new Listing(nightlyPrice));
        return true;
    }

    /** Book nights checkIn..checkOut-1; return "bookingN", or null if invalid or taken. */
    public String book(int timestamp, String listingId, String guestId, int checkIn, int checkOut) {
        // Validate completely before create runs, because create is what takes an id.
        if (!canReserve(timestamp, listingId, checkIn, checkOut)) return null;
        return create(Kind.BOOKING, listingId, guestId, checkIn, checkOut, NEVER);
    }

    /** Cancel a booking, freeing its nights; return false if missing or already cancelled. */
    public boolean cancel(int timestamp, String bookingId) {
        Reservation r = find(bookingId, Kind.BOOKING);
        if (r == null || r.cancelled) return false;
        // Flip a flag instead of deleting. `blocks` stops counting the booking, so its nights are
        // free again, while the record stays and its id is never reused.
        r.cancelled = true;
        return true;
    }

    // -- Level 2 ------------------------------------------------------------------------
    // One search result: a free listing and what the whole stay costs there.
    private record Offer(int total, String listingId) {}

    /** Return free listings priced <= maxPrice as "A, B", sorted by price then id. */
    public String searchAvailable(int timestamp, int checkIn, int checkOut, int maxPrice) {
        // Written to the Level 4 rule. With no price overrides it is identical to Level 2's.
        List<Offer> found = new ArrayList<>();
        for (Map.Entry<String, Listing> e : listings.entrySet()) {
            // Every night must be within maxPrice, and the listing must be free for the whole
            // range. Holds that have not expired count as taken, through isFree.
            boolean affordable = true;
            for (int night = checkIn; night < checkOut; night++) {
                if (e.getValue().nightPrice(night) > maxPrice) affordable = false;
            }
            if (affordable && isFree(timestamp, e.getKey(), checkIn, checkOut)) {
                found.add(new Offer(priceOf(e.getKey(), checkIn, checkOut), e.getKey()));
            }
        }
        // Total price first, then listing id.
        found.sort((a, b) -> a.total() != b.total()
                ? Integer.compare(a.total(), b.total())
                : a.listingId().compareTo(b.listingId()));
        List<String> ids = new ArrayList<>();
        for (Offer offer : found) ids.add(offer.listingId());
        return String.join(", ", ids);
    }

    /** Return the guest's active bookings as "booking1(A, 3-5), ...", by checkIn then id. */
    public String guestBookings(int timestamp, String guestId) {
        List<Reservation> mine = new ArrayList<>();
        for (Reservation r : activeBookings()) {
            if (r.guestId.equals(guestId)) mine.add(r);
        }
        // Sort on the numeric `seq`, not the id string: as strings "booking10" would come before
        // "booking2".
        mine.sort((a, b) -> a.checkIn != b.checkIn
                ? Integer.compare(a.checkIn, b.checkIn)
                : Integer.compare(a.seq, b.seq));
        List<String> parts = new ArrayList<>();
        for (Reservation r : mine) {
            parts.add(r.id() + "(" + r.listingId + ", " + r.checkIn + "-" + r.checkOut + ")");
        }
        return String.join(", ", parts);
    }

    // -- Level 3 ------------------------------------------------------------------------
    /** Hold nights for ttl time units; return "holdN", or null on the same failures as book. */
    public String hold(int timestamp, String listingId, String guestId, int checkIn, int checkOut,
            int ttl) {
        // Same validation as book. Only the kind and the expiry differ. The expiry is absolute
        // (timestamp + ttl) and nothing is ever purged: an expired hold simply stops blocking.
        if (!canReserve(timestamp, listingId, checkIn, checkOut)) return null;
        // Cast before adding: with a huge ttl the sum would wrap around as an int, and the hold
        // would count as expired from the start.
        long expiresAt = (long) timestamp + ttl;
        return create(Kind.HOLD, listingId, guestId, checkIn, checkOut, expiresAt);
    }

    /** Turn an active hold into a booking and return its id, or null. */
    public String confirmHold(int timestamp, String holdId) {
        Reservation r = find(holdId, Kind.HOLD);
        if (r == null || !r.blocks(timestamp)) return null; // missing, expired or already confirmed
        // The hold stops blocking and a booking for the same guest and nights takes its place,
        // so the nights stay taken. The booking gets the next booking id.
        r.confirmed = true;
        return create(Kind.BOOKING, r.listingId, r.guestId, r.checkIn, r.checkOut, NEVER);
    }

    // -- Level 4 ------------------------------------------------------------------------
    /** Override the price of one night; return false if the listing doesn't exist. */
    public boolean setNightPrice(int timestamp, String listingId, int night, int price) {
        Listing listing = listings.get(listingId);
        if (listing == null) return false;
        // Only affects quotes and bookings made from now on; existing bookings keep their total.
        listing.overrides.put(night, price);
        return true;
    }

    /** Return the total price of the range, or null if the listing is missing or range empty. */
    public Integer quote(int timestamp, String listingId, int checkIn, int checkOut) {
        // Just a price: the nights do not have to be free.
        if (!listings.containsKey(listingId) || checkIn >= checkOut) return null;
        return priceOf(listingId, checkIn, checkOut);
    }

    /** Return the sum of locked-in totals of the listing's non-cancelled bookings, or null. */
    public Integer hostRevenue(int timestamp, String listingId) {
        if (!listings.containsKey(listingId)) return null;
        // Sum the stored totals, never recompute from current prices. Cancelled bookings and
        // holds are not included.
        int revenue = 0;
        for (Reservation r : activeBookings()) {
            if (r.listingId.equals(listingId)) revenue += r.total;
        }
        return revenue;
    }
}
