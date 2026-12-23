**Requirements.** Functional: put, get and delete a value by key (keys up to 256 bytes, values up to 1 MB, usually about 1 KB); operators add and remove nodes while it runs. Ask first: when machines fail, should writes keep succeeding, at the risk of conflicts, or be refused so every read is current? Assume the first, an "always writable" store; deep dive 2 covers the other. Non-functional: writes stay available with a node or a zone down; confirmed writes are durable; read p99 under 10 ms; the caller picks each request's consistency; adding nodes adds capacity and moves little data. Out of scope: range scans, secondary indexes, multi-key transactions.

Amber marks the non-functional requirements, each beside the operation it constrains. Grey is out of scope.

```mermaid
flowchart LR
  CA((Client app)) --> PUT["Put and delete<br/>a value by key"]
  CA --> GET["Get a value<br/>by key"]
  OP((Operator)) --> ADD["Add and<br/>remove nodes"]
  PUT -.- N1(["Stays writable with<br/>a node or zone down"]):::warn
  PUT -.- N2(["Durable once<br/>confirmed"]):::warn
  GET -.- N3(["p99 under 10 ms"]):::warn
  GET -.- N4(["Consistency chosen<br/>per request"]):::warn
  ADD -.- N5(["Adds capacity,<br/>moves little data"]):::warn
  CA -.-> X1["Range scans and<br/>secondary indexes"]:::muted
  CA -.-> X2["Multi-key<br/>transactions"]:::muted
```

**Estimates.** Assume 50B keys of about 1 KB with metadata, and 1M operations/s at peak, 70% reads. Storage: 50 TB, or 150 TB with three replicas. Nodes stay about half full (room for compaction and for a failed peer's ranges), so a 4 TB node holds 2 TB: 75 nodes, 100 with headroom. Throughput: 300K writes/s × 3 replicas + 700K reads/s × 2 (R = 2) ≈ 2.3M replica operations/s, 23K per node, within [what one wide-column node does](#/design/learn/building-blocks/throughput-and-capacity-of-one-node). So disk, not traffic, sets the size. The number that shapes the design: if a server fails once in three years, a fleet of 100 loses one every 10 days or so. Repair must be automatic, and rebuilding a node's 2 TB must take minutes, not hours (deep dive 1).

**API.** A binary protocol (gRPC or custom TCP) through a client library; any node accepts any request. Operators add and remove nodes through an admin API, deliberately: membership never changes because of a missed heartbeat.

```text
get(key, consistency=QUORUM)
  -> {values: [bytes], context}
put(key, value, context?, consistency=QUORUM, ttl_s?)
  -> {context}
delete(key, context?, consistency=QUORUM) -> {}
```

- **`consistency`** is ONE, QUORUM or ALL: how many of the key's N = 3 replicas must answer (R for reads, W for writes).
- **`values`** usually holds one value; several are siblings, concurrent writes the store couldn't order (deep dive 3).
- **`context`** is an opaque version vector. A read-modify-write passes back the context from its `get`, telling the store which versions the new value replaces.
- **Errors.** `UNAVAILABLE`: too few replicas are up, so nothing is written. `TIMEOUT`: the outcome is unknown and the write may be on some replicas, but a retry is safe, since the same value written twice is harmless.

**Data model.** Each node stores records `(key, value or tombstone, version, expires_at)`, where `version` is a version vector of a few `(node, counter)` pairs, or a timestamp in a last-write-wins keyspace. The shared cluster state is small: the ring (each node's tokens, its positions on the hash ring) and each node's zone and status. Nodes also hold hints: writes kept for a peer that was down.

```mermaid
erDiagram
  node ||--o{ token : "owns 16 to 256"
  token ||--o{ record : "keys hashed into its arc"
  node {
    id node_id PK
    string zone
    enum status "up, down, leaving"
    int heartbeat "gossiped"
  }
  token {
    int position PK "64-bit hash"
    id node_id FK
  }
  record {
    bytes key PK
    bytes value "or a tombstone"
    map version "version vector"
    timestamp expires_at "optional"
  }
```

**The storage engine on each node.** An embedded [LSM tree](#/design/learn/data/lsm-trees) such as RocksDB: a write is appended to the write-ahead log, added to the in-memory memtable and acknowledged; full memtables are flushed as sorted, immutable SSTables. Every replica write becomes a sequential append, so disks absorb the three writes behind each client write. A get checks the memtable, then the SSTables newest first, skipping files whose [Bloom filter](#/design/learn/building-blocks/bloom-filters) rules the key out; at 10 bits a key, a node's 1.5B keys need about 2 GB of filters, so most gets cost one disk read. Two choices to state:

- **Fsync.** Syncing each write costs up to a millisecond; group commit syncs a batch every few milliseconds. Some stores sync every 10 s and rely on the replicas in other zones.
- **Compaction** merges SSTables and drops old versions. Size-tiered rewrites each byte a few times, but reads check more files and a big merge briefly needs its size again in free disk. Leveled reads about one file per level but rewrites each byte 10 or more times. Pick leveled for this read-mostly load.

A delete writes a tombstone, which compaction may drop only after a grace period (say 10 days) longer than any replica goes unrepaired. Dropped sooner, repair resurrects the value from a replica that missed the delete.

**Diagram.** Any node can coordinate: it hashes the key onto the ring, finds its N = 3 replicas (the next three distinct nodes clockwise), sends to all three and answers once W (or R) reply. A small consensus store (etcd) holds the ring; nodes and client libraries cache it.

```mermaid
flowchart TD
  C((Client app)) --> CL[Client library<br/>list of seed nodes]
  CL --> CO[Any node as coordinator<br/>hashes the key]
  CO --> R1[(Replica 1<br/>LSM store)]
  CO --> R2[(Replica 2<br/>LSM store)]
  CO --> R3[(Replica 3<br/>LSM store)]
  RC[(Ring config<br/>tokens to nodes)] -.-> CO
  OP((Operator)) -->|"add, remove nodes"| RC
```

A get asks one replica for the value and the others for a hash of it, and returns the newest version (or the siblings) once R answer. A write with one replica down:

```mermaid
sequenceDiagram
  participant A as Coordinator (replica A)
  participant B as Replica B
  participant C as Replica C (down)
  participant D as Node D (next on ring)
  Note over A: put(k, v) with W = 2
  A->>A: append to log, version A:4
  par replicate
    A->>B: write k
  and
    A-xC: write k, no reply
  end
  B-->>A: stored
  Note over A: 2 of 3 stored, so reply ok
  A->>D: hold k as a hint for C
  Note over C,D: C is back 20 minutes later
  D->>C: hand off k
  C-->>D: stored, D drops the hint
```

**Deep dives.**

**1. Partitioning and placement.** Hash keys (Murmur3, 64-bit) onto a ring: with [consistent hashing](#/design/learn/data/consistent-hashing), the 101st node takes about 1% of the data. Many tokens per node ([virtual nodes](#/design/learn/building-blocks/virtual-nodes)) even out the arcs and scatter a failed node's ranges over dozens of peers, which makes rebuilds fast: 2 TB from one neighbor at 100 MB/s takes 6 hours, from 50 peers at the new node's 1 GB/s about 35 minutes, shrinking the window in which a second failure leaves one copy. A key's replicas are the next three distinct physical nodes clockwise, in three zones, so a zone outage costs one copy of each key. Clients cache the ring and go straight to a replica. The alternative, a fixed set of partitions (say 4,096) moved whole, is even and simple, but its count is fixed up front. Each token is also a range to repair, and with many tokens almost any two failed nodes share a range, which is why a common default fell from 256 tokens per node to 16, placed by a smarter allocator. No placement fixes a [hot key](#/design/learn/data/hot-keys): spread its reads with R = 1, or cache it in the client.

**2. Replication and tunable consistency.** Each request picks its W or R, since [operations need different guarantees](#/design/learn/data/picking-a-guarantee-per-operation). QUORUM (W = R = 2 of N = 3, so W + R > N) is the default: reads overlap the latest write, and both survive one replica down. W = 1 is fastest but can lose a confirmed write; R = 1 suits data that may be stale. Waiting for the second-fastest of three replicas also hides one slow node from the p99. But [overlap isn't linearizability](#/design/learn/data/leaderless-replication-and-quorums): concurrent writes still conflict, and a sloppy quorum (deep dive 4) drops the overlap. For compare-and-set or always-current reads, make each of 4,096 fixed partitions a [Raft group](#/design/learn/data/how-raft-works) whose leader orders every write.

| | Leaderless quorums | Raft leader per partition |
| --- | --- | --- |
| A write waits for | W of 3 replicas | The leader and one follower |
| Reads | R replicas, newest wins | The leader, always current |
| Conflicts | Yes: versions and merging | None; compare-and-set is easy |
| A node fails | No pause | Partitions it led pause a second or two for an election |
| Network partition | Both sides write | [Only the majority side](#/design/learn/reliability/split-brain-and-quorums) |
| [PACELC](#/design/learn/data/cap-and-pacelc) | PA/EL | PC/EC |

Choose leaderless for data that must always take writes and can be merged (carts, sessions, device readings), and Raft where a stale read or a lost update is a bug (inventory, locks, metadata). Raft here means about 120 groups per node, so batch their heartbeats and spread the leaders evenly.

**3. Conflicting writes.** Concurrent writes through two coordinators, or on both sides of a partition, create versions neither saw. [Last-write-wins](#/design/learn/data/last-write-wins) keeps the highest timestamp: simple, but one write silently vanishes and clock skew can make the older one win, so keep it for write-once keys and caches. [Version vectors](#/design/learn/data/version-vectors-and-siblings) detect concurrency instead: versions where neither vector dominates come back together as siblings, with a merged context, and the client merges them (a cart takes the union) and writes back with that context, replacing both. Key the vectors by server, not by client, so they stay a few entries long. [CRDTs](#/design/learn/data/crdts) let the store merge counters and sets itself. Make last-write-wins the default and version vectors opt-in per keyspace.

**4. Failure detection and repair.** Each second, every node gossips its `(node, generation, heartbeat, status)` table to a random peer, both keeping the higher counters, so news reaches 100 nodes in about log2(100) ≈ 7 rounds. A phi accrual detector turns each peer's heartbeat gaps into a level of suspicion instead of a fixed timeout, so a slow network doesn't raise false alarms. "Down" only changes routing: the node keeps its ranges, since a reboot mustn't trigger a 2 TB copy. Three repairs work at different time scales:

- **Hinted handoff**, minutes to hours. A write for a down replica goes to the next healthy node with a hint (the write path above); counting it toward W is the sloppy quorum. A down node misses about 9K writes/s, 32 GB an hour across its peers, so keep hints for three hours.
- **Read repair**, on every read. When the R replies disagree, the coordinator writes the newest back. Cold keys may never be read, though.
- **Anti-entropy**, in the background. Two replicas of a range build Merkle trees (each leaf hashes a slice of the keys, each parent its children), compare roots, descend only where hashes differ and exchange just those slices.

```tree
values: 7c 3a e1 51 9b d4 66
caption: replica A: four slices of a range, hashed up to one root
---
values: 2f 3a 08 51 9b d4 c3
highlight: 2f 08 c3
caption: replica B: the roots differ, then only the right half, then slice 4
```

Replicas that agree exchange one hash; with 32K leaves, a few bad slices cost 15 levels of comparisons, not a 2 TB stream. Building a tree reads the whole range, so repair runs continuously at low priority and must cover every range within the tombstone grace period.

**The design after the deep dives.** Green marks what they added or changed.

```mermaid
flowchart TD
  C((Client app)) --> SC[Client library<br/>caches the ring]:::good
  SC -->|"straight to a replica"| CO[Coordinator<br/>W and R per request]
  CO --> Z1[(Replica, zone 1<br/>leveled LSM)]:::good
  CO --> Z2[(Replica, zone 2<br/>leveled LSM)]:::good
  CO --> Z3[(Replica, zone 3<br/>leveled LSM)]:::good
  CO -.->|"replica down"| HH[Hints on the<br/>next healthy node]:::good
  HH -.->|"hand off on return"| Z3
  CO -.->|"stale reply"| RR[Read repair]:::good
  AE[Merkle-tree<br/>anti-entropy]:::good -.- Z1
  AE -.- Z2
  G[Gossip and phi<br/>failure detector]:::good -.-> CO
  RC[(Ring config<br/>virtual nodes)]:::good -.-> SC
```

**Done.** The biggest risk is a second failure during a zone outage: keys the failed node shares with the lost zone drop to one replica, so QUORUM reads fail for them while writes go on through hints. Fast rebuilds and an alert on any range below two live replicas cover it. Monitor p99 by consistency level, pending hints, time since each range's last repair, compaction backlog, disk use (alert at 60%) and sibling counts. Back up with snapshots, cheap because SSTables are immutable: [replication is not a backup](#/design/learn/reliability/backups). Next: multiple regions (local quorums, asynchronous replication between regions) and range scans, which need range partitioning.
