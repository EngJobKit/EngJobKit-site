**Requirements.** Functional: add, edit, move and delete files in a synced folder on desktop, mobile and the web; a change on one device reaches the user's other devices, including ones that were offline; version history and restoring deleted files for 30 days; sharing a folder with other users as viewers or editors. Out of scope: live co-editing inside a document, search inside files, previews. Non-functional: never lose a file or a confirmed edit, and stay highly available; other online devices see a change within seconds; transfers survive flaky networks, move only the bytes that changed and handle files up to 50 GB; a device never sees a half-applied change.

Amber marks the non-functional requirements, each beside the operation it constrains. Grey is out of scope.

```mermaid
flowchart LR
  U((User)) --> E["Add, edit, move and<br/>delete files on any device"]
  U --> S["See changes on<br/>every other device"]
  U --> H["Restore an old version<br/>or a deleted file"]
  U --> SH["Share a folder<br/>with other users"]
  E -.- N1(["Never lose a file or a<br/>confirmed edit, highly available"]):::warn
  E -.- N2(["Resumes after drops, sends only<br/>changed bytes, up to 50 GB"]):::warn
  S -.- N3(["Within seconds, also<br/>after time offline"]):::warn
  S -.- N4(["Never a half-applied<br/>change"]):::warn
  U -.-> X1["Live co-editing"]:::muted
  U -.-> X2["Search inside files"]:::muted
```

**Estimates.** 500M users, 100M of them active each day on 2 to 3 devices.

- **Storage:** 4 GB per user is 2 EB. At about 2 cents per GB a month, 2 × 10⁹ GB × $0.02 ≈ $40M a month, so deduplication and cold tiers are worth real money.
- **Metadata:** 1,000 files per user is 500B files; at ~1 KB each (path, size, 32-byte chunk hashes) that's 500 TB before history and replicas: hundreds of shards.
- **Commits:** 10 changed files per active user a day is 1B a day ≈ 12,000/s, 30,000/s at peak. At ~5 rows each, 150,000 row writes/s is [50 or more primaries at a few thousand writes/s](#/design/learn/building-blocks/estimation-and-benchmarks).
- **Bytes:** at ~1 MB of new chunks per commit, 1 PB a day comes in (about 100 Gbps) and twice that goes out: far too much for API servers, so chunks go straight to and from object storage.
- **Connections:** 150M devices online at peak, each waiting for news; at ~100K per server, about 1,500 notification servers.

Conclusion: three tiers that grow for different reasons: object storage for the bytes (cost), a sharded metadata database (consistency) and a fleet of connection holders.

**API.** JSON over HTTPS for metadata; the file bytes never pass through it.

```text
POST /v1/chunks/check  {hashes: [a1, 9c, 4e]}
  -> 200 {missing: [9c],
          upload_urls: {9c: <signed PUT URL>}}
PUT  <signed PUT URL>     (up to 16 MB, to storage)
  -> 200
POST /v1/commit  {commit_id, namespace_id, path,
                  base_rev, size, chunks: [a1, 9c, 4e]}
  -> 200 {file_id, rev: 18, seq: 9041}
  -> 409 {error: conflict, current_rev: 18}
GET  /v1/changes?namespace_id=ns_42&cursor=9040
  -> 200 {entries: [{seq, op, path, file_id, rev,
                     chunks}], cursor, has_more}
GET  /v1/changes/wait?cursors=ns_42:9041,ns_77:310
  -> 200 {changed: [ns_42]}   (or [] after 90 s)
POST /v1/chunks/urls  {file_id, rev, hashes: [9c]}
  -> 200 {urls: {9c: <signed GET URL>}}
POST /v1/files/{id}/restore  {rev}  -> 200 {rev}
POST /v1/shares  {path, members: [{user_id, role}]}
  -> 201 {namespace_id}
```

- **Check, upload, commit.** The client hashes each chunk (SHA-256) and uploads only the missing ones, each with a [signed URL](#/design/learn/building-blocks/presigned-url-uploads) that pins the hash, so storage rejects bytes that don't match their name. After a dropped connection `check` lists only what's still missing, which is how a 50 GB file [resumes](#/design/learn/building-blocks/multipart-and-resumable-uploads). `commit` gets `400 missing_chunks` if any chunk isn't stored.
- **`base_rev`** is the revision the edit started from (0 for a new file). If the file has moved on, the commit gets `409` (deep dive 3).
- **`commit_id`** makes a retry return the original result ([idempotency keys](#/design/learn/networking/idempotency-keys)). Without it, a commit that timed out but succeeded would fail its own `base_rev` check when resent.
- **`cursor`** is a position in the namespace's journal (deep dive 2). `wait` is a long poll that returns when any listed namespace passes its cursor, saying only which. A cursor older than the journal's 90 days gets `410`, and the device re-lists the tree.
- **Downloads** are authorized per file version: the user's role on its namespace, and hashes that belong to that version. Knowing a hash grants nothing.

**Data model.** Everything hangs off a **namespace**: a user's home folder, or a shared folder. Each namespace lives on one shard of a relational database ([the shard key](#/design/learn/data/choosing-a-partition-key)), so a commit is one local transaction: the tree, the new version and the journal entry change together or not at all. A move changes `parent_id` and `name`, never `file_id`. Chunks are objects in storage under `chunks/<hash>`, indexed in a key-value store sharded by hash ([metadata and blobs](#/design/learn/data/metadata-and-blobs)).

```mermaid
erDiagram
  namespace ||--o{ mount : "placed in members' trees"
  namespace ||--o{ file : "holds the tree"
  namespace ||--o{ journal : "one entry per change"
  file ||--|{ file_version : "one row per revision"
  file_version }o--|{ chunk : "lists, in order"
  namespace {
    id ns_id PK "shard key"
    int last_seq
  }
  mount {
    id user_id PK
    id ns_id PK
    string path
    enum role "viewer or editor"
  }
  file {
    id ns_id PK
    id file_id PK
    id parent_id
    string name
    int current_rev
    bool deleted
  }
  file_version {
    id ns_id PK
    id file_id PK
    int rev PK
    list chunks "ordered hashes"
    id commit_id UK
  }
  journal {
    id ns_id PK
    int seq PK
    id file_id
    int rev
    enum op "add, edit, move, delete"
  }
  chunk {
    string hash PK "SHA-256"
    int size
    enum tier "hot or cold"
  }
```

**Diagram.** Clients keep a local copy of the tree they last synced and a cursor per namespace. Missing chunks go straight to object storage, then the commit goes to the metadata service. Its journal row reaches the notification service by [change data capture](#/design/learn/building-blocks/change-data-capture), which answers the long polls of the devices following that namespace.

```mermaid
flowchart TD
  L((Laptop<br/>local tree, cursors)) -->|"check, commit"| API[Metadata service]
  L ==>|"missing chunks, signed URLs"| OS[(Object storage<br/>chunks by hash)]
  API --> MD[("Metadata DB<br/>sharded by namespace:<br/>tree, versions, journal")]
  API --> CI[(Chunk index<br/>by hash)]
  MD -.->|"journal rows, CDC"| CS[[Change stream]]
  CS --> NS[Notification service<br/>holds long polls]
  NS -.->|"ns_42 changed"| P((Phone))
  P -->|"changes after cursor"| API
  OS ==>|"chunks it lacks"| P
```

One edit, from the laptop to the phone:

```mermaid
sequenceDiagram
  participant L as Laptop
  participant S as Object storage
  participant M as Metadata service
  participant P as Phone
  Note over M,P: the phone holds a long poll:<br/>ns_42 after 9040
  L->>M: check a1, 9c, 4e
  M-->>L: missing 9c, signed URL
  L->>S: PUT 9c
  L->>M: commit report.docx,<br/>base rev 17, chunks a1 9c 4e
  M->>M: one transaction:<br/>rev 18, journal seq 9041
  M-->>L: rev 18, seq 9041
  M-->>P: ns_42 changed
  P->>M: changes after 9040
  M-->>P: report.docx rev 18,<br/>chunks a1 9c 4e, cursor 9041
  P->>S: GET 9c (has a1 and 4e)
  Note over P: write a temp file, rename it,<br/>then save cursor 9041
```

**Deep dives.**

1. **Chunking and deduplication.** Fixed-size 4 MB chunks are simple, but a byte inserted near the start of a file shifts every later boundary, so every hash changes and the whole file uploads again. Content-defined chunking slides a rolling hash (Rabin, or FastCDC's Gear hash) over the bytes and cuts where its low bits are zero, within 1 to 16 MB; an insert changes only the chunks around it, at some cost in client CPU. Use it for large files: most files are under 4 MB and go as one chunk, and compressed formats (zipped office files, video) change throughout, so no chunking helps them. Dedup comes free, but skipping an upload because *anyone* has the hash would let a client probe for other people's files, or claim chunks it never had. So `check` and `commit` count a chunk as present only if this user already references it; other duplicates upload again and overwrite identical bytes under the same key ([naturally idempotent](#/design/learn/reliability/naturally-idempotent-operations)), and storage still keeps one copy.
2. **The journal and the cursor.** The commit appends to `journal` in the same transaction that updates `file` and bumps `namespace.last_seq`, so the journal can't miss or reorder a change. A device applies the entries after its cursor in order and saves the cursor only afterwards; a crash replays a few entries, harmless because "file 7 is now rev 18" applied twice is a no-op. [Short polling](#/design/learn/networking/short-polling) every 5 s from 150M devices is 30M mostly empty requests a second; a [long poll](#/design/learn/networking/long-polling) held 90 s needs under 2M cheap renewals a second and passes any proxy. [WebSockets](#/design/learn/networking/websockets) skip the renewals, but they're stateful connections to drain on every deploy, for two-way frames this design doesn't need. Either way the notification only says "ns_42 changed", so the notifiers stay a map from namespace to waiting connections, and a lost one costs seconds: the next `wait` compares cursors and returns at once. Phones get a mobile push, or sync when opened.
3. **Conflicting edits.** Two offline devices edit `report.docx` from rev 17. Commits to a namespace go through one primary, which applies each only `WHERE current_rev = base_rev` ([optimistic locking](#/design/learn/data/optimistic-locking)), so the laptop makes rev 18 and the phone gets `409`. Last-write-wins would silently drop an edit. Merging suits only formats the service understands (text, CRDT-based documents); most files are opaque, and a bad merge corrupts silently. A conflicted copy, `report (phone's conflicted copy 2026-12-22).docx`, loses nothing and lets the person choose: pick it. The same rule, keep the work, settles the rest: an edit beats a delete; a move and an edit both apply, since the edit targets `file_id`; two new files with one name become `report (1).docx`. One writer per namespace means no [version vectors](#/design/learn/data/version-vectors-and-siblings); they'd matter for peer-to-peer sync or commits accepted in two regions.
4. **Sharing, hot folders and cost.** A shared folder is its own namespace, which each member's `mount` row places in their tree: a change is written once, not once per member, and each device follows the journal with its own cursor. Commits and chunk URLs check `mount.role`. A company folder with 50,000 members is a [hot key](#/design/learn/data/hot-keys): one commit wakes 50,000 devices asking for the same journal page and chunks. Both are immutable, so cache pages by `(ns_id, cursor)`, serve chunks from a CDN, and spread the wakeups over a few seconds. Its commits queue on one `last_seq` row, a few thousand a second: plenty for people. For cost, [lifecycle rules](#/design/learn/building-blocks/keys-metadata-and-lifecycle) move chunks unread for 90 days to an infrequent-access tier at about half the price, still read in milliseconds (archive takes hours). Delete chunks by mark and sweep, not by reference counts that drift across shards: collect live hashes from every version, and delete only unreferenced chunks older than a few days, so one uploaded just before its commit survives.

**The design after the deep dives.** Green marks what they added or changed.

```mermaid
flowchart TD
  C((Clients<br/>content-defined chunks,<br/>conflicted copies)):::good -->|"check, commit<br/>with base_rev"| API[Metadata service<br/>checks mounts and roles]:::good
  C ==>|"new chunks only"| OS[(Object storage<br/>hot and cold tiers)]:::good
  OS -.-> CDN[CDN<br/>chunks by hash]:::good
  CDN ==>|"hot shared folders"| C
  API --> MD[(Metadata DB<br/>shared folders as<br/>mounted namespaces)]:::good
  API <--> JC[(Journal page cache)]:::good
  API --> CI[(Chunk index)]
  MD -.->|CDC| CS[[Change stream]]
  CS --> NS[Notification service<br/>wakeups spread out]:::good
  NS -.-> C
  NS -.->|phones| PN[[Mobile push]]:::good
  GC[Chunk GC<br/>mark and sweep]:::good --> CI
```

**Done.** The biggest risk is deleting data: a client bug that empties a folder syncs everywhere in seconds, so history must restore a folder to a point in time by replaying the journal. If the notification tier fails, devices poll every few minutes and the cursor loses nothing ([graceful degradation](#/design/learn/reliability/graceful-degradation)); a metadata shard failing over pauses its namespaces' commits while clients queue edits locally. Metrics: commit-to-applied time on other devices, conflict rate, upload retries, change stream lag, cost per stored TB. Next: LAN sync, and files fetched only when opened.
