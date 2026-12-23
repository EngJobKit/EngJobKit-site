#include <bits/stdc++.h>
using namespace std;

class LRUCache {
    int capacity;
    // (key, value) pairs in order of use, least recent first. std::list is a doubly linked
    // list, and its iterators stay valid while other elements are added and removed.
    list<pair<int, int>> order;
    // key -> its place in the list: find an entry in O(1), then move or erase it in O(1).
    unordered_map<int, list<pair<int, int>>::iterator> where;

public:
    LRUCache(int capacity) : capacity(capacity) {}

    int get(int key) {
        auto it = where.find(key);
        if (it == where.end()) return -1;
        // Reading a key counts as using it: move its node to the back, without copying.
        order.splice(order.end(), order, it->second);
        return it->second->second;
    }

    void put(int key, int value) {
        auto it = where.find(key);
        if (it != where.end()) {
            it->second->second = value;  // an update, and now the most recently used
            order.splice(order.end(), order, it->second);
            return;
        }
        if ((int)where.size() == capacity) {
            where.erase(order.front().first);  // full: evict the least recently used
            order.pop_front();
        }
        order.push_back({key, value});
        where[key] = prev(order.end());
    }
};
