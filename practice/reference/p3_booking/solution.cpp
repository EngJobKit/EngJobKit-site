#include <bits/stdc++.h>
using namespace std;

// Design in brief
// ---------------
// - A booking and a hold are the same type, Reservation. Both block nights; they differ
//   only in WHEN they block. One method, Reservation::blocks(ts), answers that, and every
//   availability check goes through it, so Level 3 adds no special cases to Levels 1 and 2.
// - Ids come from per-kind counters that only create touches, and create is only called after
//   validation. A failed call therefore never consumes an id.
// - Pricing lives in one place, Listing::nightPrice. A booking stores its total when it is made
//   ("locked in"), so later price overrides never change an existing booking.

class BookingCalendar {
    struct Listing {
        int price;
        // night -> price for that night. A night with no entry costs the base price.
        unordered_map<int, int> overrides = {};

        int nightPrice(int night) const {
            // find, not overrides[night]: operator[] would add a price of 0 for that night.
            auto it = overrides.find(night);
            return it == overrides.end() ? price : it->second;
        }
    };

    enum class Kind { Booking, Hold };

    // The expiry of a reservation that never expires.
    static constexpr long long NEVER = LLONG_MAX;

    // A booking or a hold. Both block nights; only the rules for when differ.
    struct Reservation {
        Kind kind;
        int seq; // numeric part of the id, so ids sort numerically
        string listingId;
        string guestId;
        int checkIn;
        int checkOut; // exclusive
        long long expiresAt; // holds only
        int total; // bookings only: the price locked in when the booking was made
        bool cancelled = false; // bookings only
        bool confirmed = false; // holds only: once confirmed, its booking blocks instead

        string id() const {
            // Derived rather than stored, so it can never disagree with `kind` and `seq`.
            return (kind == Kind::Booking ? "booking" : "hold") + to_string(seq);
        }

        bool blocks(int ts) const {
            // Does this reservation take its nights at time ts? The one rule every check uses.
            if (kind == Kind::Booking) return !cancelled;
            // A hold blocks until it is confirmed or expires. `<` makes expiry exclusive: at
            // exactly `expiresAt` the hold no longer blocks.
            return !confirmed && ts < expiresAt;
        }

        bool overlaps(int from, int to) const {
            // Half-open ranges [in, out): they overlap iff each one starts before the other ends.
            // Back-to-back stays (one's checkOut == the next one's checkIn) do not overlap.
            return checkIn < to && from < checkOut;
        }
    };

    unordered_map<string, Listing> listings;
    unordered_map<string, Reservation> reservations; // id -> Reservation, bookings and holds
    // How many ids each kind has used: booking ids and hold ids are numbered independently.
    map<Kind, int> counters;

    // -- helpers ------------------------------------------------------------------------
    bool isFree(int ts, const string& listingId, int checkIn, int checkOut) const {
        // Free means no reservation on this listing that blocks at `ts` AND overlaps the range.
        // A plain scan over all reservations is simple and plenty fast for these inputs.
        for (const auto& [id, r] : reservations) {
            if (r.listingId == listingId && r.blocks(ts) && r.overlaps(checkIn, checkOut)) {
                return false;
            }
        }
        return true;
    }

    bool canReserve(int ts, const string& listingId, int checkIn, int checkOut) const {
        // The validity rule book and hold share: a known listing, a non-empty range, free nights.
        return listings.contains(listingId)
            && checkIn < checkOut
            && isFree(ts, listingId, checkIn, checkOut);
    }

    int priceOf(const string& listingId, int checkIn, int checkOut) const {
        const Listing& listing = listings.at(listingId); // a reference: no copy of the overrides
        int total = 0;
        // The loop is half-open as well, so the checkOut night is not charged.
        for (int night = checkIn; night < checkOut; night++) total += listing.nightPrice(night);
        return total;
    }

    // The only code that issues ids: callers validate first, so failures never use one.
    string create(Kind kind, const string& listingId, const string& guestId, int checkIn,
                  int checkOut, long long expiresAt) {
        int seq = ++counters[kind]; // operator[] starts a new counter at 0, so the first is 1
        // The price is computed once, here, and stored. A later setNightPrice cannot change it.
        // A booking made by confirmHold is priced at confirmation time, with the prices then.
        int total = kind == Kind::Booking ? priceOf(listingId, checkIn, checkOut) : 0;
        Reservation r{kind, seq, listingId, guestId, checkIn, checkOut, expiresAt, total};
        reservations.emplace(r.id(), r);
        return r.id();
    }

    Reservation* find(const string& id, Kind kind) {
        // Look up by id, but only accept the right kind: cancel("hold1") and
        // confirmHold("booking1") must both fail. Returns nullptr if there is none, and
        // otherwise a pointer into the map, so callers can change the stored reservation.
        auto it = reservations.find(id);
        return it != reservations.end() && it->second.kind == kind ? &it->second : nullptr;
    }

    vector<const Reservation*> activeBookings() const {
        // Bookings that are not cancelled. Holds are left out: they are not revenue and they
        // never appear in a guest's list. Pointers, to avoid copying every reservation.
        vector<const Reservation*> active;
        for (const auto& [id, r] : reservations) {
            if (r.kind == Kind::Booking && !r.cancelled) active.push_back(&r);
        }
        return active;
    }

public:
    BookingCalendar() {
    }

    // -- Level 1 ------------------------------------------------------------------------
    // Add a listing with a nightly price; return false if it already exists.
    bool addListing(int timestamp, string listingId, int nightlyPrice) {
        // emplace inserts only if the key is new, and `second` says whether it did.
        return listings.emplace(listingId, Listing{nightlyPrice}).second;
    }

    // Book nights checkIn..checkOut-1; return "bookingN", or nullopt if invalid or taken.
    optional<string> book(int timestamp, string listingId, string guestId, int checkIn,
                          int checkOut) {
        // Validate completely before create runs, because create is what takes an id.
        if (!canReserve(timestamp, listingId, checkIn, checkOut)) return nullopt;
        return create(Kind::Booking, listingId, guestId, checkIn, checkOut, NEVER);
    }

    // Cancel a booking, freeing its nights; return false if missing or already cancelled.
    bool cancel(int timestamp, string bookingId) {
        Reservation* r = find(bookingId, Kind::Booking);
        if (!r || r->cancelled) return false;
        // Flip a flag instead of deleting. `blocks` stops counting the booking, so its nights are
        // free again, while the record stays and its id is never reused.
        r->cancelled = true;
        return true;
    }

    // -- Level 2 ------------------------------------------------------------------------
    // Return free listings priced <= maxPrice as "A, B", sorted by price then id.
    string searchAvailable(int timestamp, int checkIn, int checkOut, int maxPrice) {
        // Written to the Level 4 rule. With no price overrides it is identical to Level 2's.
        vector<pair<int, string>> found; // (total price, listing id)
        for (const auto& [listingId, listing] : listings) {
            // Every night must be within maxPrice, and the listing must be free for the whole
            // range. Holds that have not expired count as taken, through isFree.
            bool affordable = true;
            for (int night = checkIn; night < checkOut; night++) {
                if (listing.nightPrice(night) > maxPrice) affordable = false;
            }
            if (affordable && isFree(timestamp, listingId, checkIn, checkOut)) {
                found.emplace_back(priceOf(listingId, checkIn, checkOut), listingId);
            }
        }
        // Pairs sort by their first item, then the second: total price, then listing id.
        sort(found.begin(), found.end());
        string out;
        for (const auto& [total, listingId] : found) {
            if (!out.empty()) out += ", ";
            out += listingId;
        }
        return out;
    }

    // Return the guest's active bookings as "booking1(A, 3-5), ...", by checkIn then id.
    string guestBookings(int timestamp, string guestId) {
        vector<const Reservation*> mine;
        for (const Reservation* r : activeBookings()) {
            if (r->guestId == guestId) mine.push_back(r);
        }
        // Sort on the numeric `seq`, not the id string: as strings "booking10" would come before
        // "booking2".
        sort(mine.begin(), mine.end(), [](const Reservation* a, const Reservation* b) {
            return a->checkIn != b->checkIn ? a->checkIn < b->checkIn : a->seq < b->seq;
        });
        string out;
        for (const Reservation* r : mine) {
            if (!out.empty()) out += ", ";
            out += r->id() + "(" + r->listingId + ", " + to_string(r->checkIn) + "-"
                + to_string(r->checkOut) + ")";
        }
        return out;
    }

    // -- Level 3 ------------------------------------------------------------------------
    // Hold nights for ttl time units; return "holdN", or nullopt on the same failures as book.
    optional<string> hold(int timestamp, string listingId, string guestId, int checkIn,
                          int checkOut, int ttl) {
        // Same validation as book. Only the kind and the expiry differ. The expiry is absolute
        // (timestamp + ttl) and nothing is ever purged: an expired hold simply stops blocking.
        if (!canReserve(timestamp, listingId, checkIn, checkOut)) return nullopt;
        // Widen before adding: with a huge ttl the sum would overflow an int.
        long long expiresAt = (long long)timestamp + ttl;
        return create(Kind::Hold, listingId, guestId, checkIn, checkOut, expiresAt);
    }

    // Turn an active hold into a booking and return its id, or nullopt.
    optional<string> confirmHold(int timestamp, string holdId) {
        Reservation* r = find(holdId, Kind::Hold);
        if (!r || !r->blocks(timestamp)) return nullopt; // missing, expired or already confirmed
        // The hold stops blocking and a booking for the same guest and nights takes its place,
        // so the nights stay taken. The booking gets the next booking id.
        r->confirmed = true;
        // create adds to `reservations` while r still points into it. That is safe because an
        // unordered_map never moves its elements; with a vector, r could be left dangling.
        return create(Kind::Booking, r->listingId, r->guestId, r->checkIn, r->checkOut, NEVER);
    }

    // -- Level 4 ------------------------------------------------------------------------
    // Override the price of one night; return false if the listing doesn't exist.
    bool setNightPrice(int timestamp, string listingId, int night, int price) {
        auto it = listings.find(listingId);
        if (it == listings.end()) return false;
        // Only affects quotes and bookings made from now on; existing bookings keep their total.
        it->second.overrides[night] = price;
        return true;
    }

    // Return the total price of the range, or nullopt if the listing is missing or range empty.
    optional<int> quote(int timestamp, string listingId, int checkIn, int checkOut) {
        // Just a price: the nights do not have to be free.
        if (!listings.contains(listingId) || checkIn >= checkOut) return nullopt;
        return priceOf(listingId, checkIn, checkOut);
    }

    // Return the sum of locked-in totals of the listing's non-cancelled bookings, or nullopt.
    optional<int> hostRevenue(int timestamp, string listingId) {
        if (!listings.contains(listingId)) return nullopt;
        // Sum the stored totals, never recompute from current prices. Cancelled bookings and
        // holds are not included.
        int revenue = 0;
        for (const Reservation* r : activeBookings()) {
            if (r->listingId == listingId) revenue += r->total;
        }
        return revenue;
    }
};
