#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    Node* cloneGraph(Node* node) {
        // An empty graph has nothing to copy.
        if (!node) return nullptr;
        // Each original node -> its copy. This is the visited set (a node in here is copied, or
        // being copied) and the lookup for linking to copies made earlier. The keys are pointers,
        // compared by address, so this works even if two nodes shared a value.
        unordered_map<Node*, Node*> copies;
        return copyOf(node, copies);
    }

private:
    // copies is passed by reference: with a copy of the map, each call would miss the nodes the
    // other calls had recorded, and the recursion would never end.
    Node* copyOf(Node* original, unordered_map<Node*, Node*>& copies) {
        auto it = copies.find(original);
        if (it != copies.end()) return it->second;

        Node* copy = new Node(original->val);
        // Record the copy BEFORE visiting the neighbours. Every edge goes both ways, so some
        // neighbour leads straight back here; it must find this copy rather than start another
        // (which would recurse forever).
        copies[original] = copy;
        for (Node* neighbor : original->neighbors) {
            // Same order as the original's list. copyOf returns the existing copy for a node
            // already seen, or copies it (and everything reachable from it) now.
            copy->neighbors.push_back(copyOf(neighbor, copies));
        }
        return copy;
    }
};
