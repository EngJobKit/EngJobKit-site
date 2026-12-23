**Requirements.** Functional: crawl from seed URLs, following links to new pages; store each page (HTML, headers, fetch time) for a search indexer, which reads new and changed pages as a stream; recrawl to keep copies fresh; operators can block a host or cap its budget. Non-functional: polite above all (obey robots.txt, one request at a time per host with pauses, back off when a site struggles); about 10B fetches a month; each URL once per cycle, duplicate content stored once; important pages at most a day stale; survives traps, hostile pages and machine failures. Out of scope: pages behind logins, images and video, rendering JavaScript.

Amber marks the non-functional requirements, each beside the operation it constrains. Grey is out of scope.

```mermaid
flowchart LR
  OP((Operator)) --> CR["Crawl from seeds,<br/>following links"]
  OP --> HB["Block a host,<br/>cap its budget"]
  IX((Indexer)) --> RD["Read new and<br/>changed pages"]
  SO((Site owner)) --> RB["Set rules in<br/>robots.txt"]
  CR -.- N1(["10B fetches a month,<br/>each URL once a cycle"]):::warn
  CR -.- N2(["Survives traps, hostile<br/>pages, machine failures"]):::warn
  RD -.- N3(["Important pages a day<br/>stale at most, no duplicates"]):::warn
  RB -.- N4(["Always obeyed, one<br/>request at a time"]):::warn
  OP -.-> X1["Pages behind logins"]:::muted
  IX -.-> X2["Images and video"]:::muted
  IX -.-> X3["Rendering JavaScript"]:::muted
```

**Estimates.** 10B fetches a month ÷ 2.6M s ≈ 4,000 pages/s, steady, since the crawler sets its own pace.

- **Bandwidth and connections:** about 100 KB of HTML a page, so 400 MB/s ≈ 3.2 Gbps, [within one server's network card](#/design/learn/building-blocks/throughput-and-capacity-of-one-node). A fetch takes about a second (DNS, handshakes, the reply), so about 4,000 are in flight, which async I/O fits on a few machines.
- **Politeness is the real limit.** At one request per host every few seconds, 4,000 pages/s needs over 10,000 hosts in progress at once, and a 100M-page site at one page a second takes 100M s, over 3 years. So the frontier must interleave thousands of hosts, and big sites need page budgets.
- **Links:** about 50 a page, so 200,000 "seen this URL?" checks a second, mostly for URLs we know: better answered in memory than by a database read each (deep dive 2).
- **Storage:** 10B × 100 KB = 1 PB a month, about 250 TB gzipped: object storage. Metadata for 50B known URLs × 200 bytes = 10 TB (30 TB replicated) in a sharded store.

So a few dozen machines can fetch; politeness, dedupe and what to fetch next shape the design.

**API.** Internal only: an operator API and an event stream for the indexer.

```text
POST /v1/seeds  {urls, priority}
  -> 202 {accepted, rejected}
PUT  /v1/hosts/{host}/policy
     {blocked?, page_budget?, max_rate?}
  -> 200 HostPolicy
```

Each fetch publishes `{url, status, fetched_at, changed, content_hash, simhash, duplicate_of, body: {file, offset, length}}` to a `pages` topic; the body itself stays in the page store.

Toward websites, each request names the crawler and a contact link in its `User-Agent`, and a recrawl is a [conditional GET](#/design/learn/networking/http-caching) with the last `ETag` and `Last-Modified`.

| The site answers | The crawler |
| --- | --- |
| `200` | Stores the body, extracts links, compares the hash with the last fetch |
| `304` | Unchanged: stores nothing, moves the next recrawl further out |
| `301`, `308` | Enqueues the target as a new URL ([`302`, `307`](#/design/learn/networking/redirects-301-vs-302): follows, keeps the original); at most 5 hops |
| `404`, `410` | Tells the indexer to drop the page; rechecks rarely |
| `429`, `503` | Slows the whole host: waits [`Retry-After`](#/design/learn/networking/rate-limiting-429-and-retry-after), else doubles its delay |
| Timeout, `5xx` | [Retries with backoff](#/design/learn/reliability/retries-with-backoff-and-jitter); repeated failures pause the host |

**Data model.** URL and host rows are written constantly (every new link, every fetch), so they go in a [wide-column store built on LSM trees](#/design/learn/data/lsm-trees), partitioned by host so one crawl node owns a host's rows. `url_hash` is a 64-bit hash of the normalized URL (among 50B URLs, about 70 pairs collide). `content` has one row per distinct body, so an exact duplicate costs one lookup. Bodies are appended to [1 GB compressed files in object storage](#/design/learn/building-blocks/keys-metadata-and-lifecycle) (the WARC format web archives use), and `body_ref` is (file, offset, length): 10B small objects would cost a request each.

```mermaid
erDiagram
  host ||--o{ url : "its URLs, one partition"
  url }o--|| content : "same body, one row"
  host {
    string host PK
    string ip "cached DNS answer"
    text robots_txt
    int crawl_delay_s
    timestamp next_allowed_at
    int page_budget
  }
  url {
    string host PK
    bigint url_hash PK
    string url
    float priority
    float change_rate
    timestamp next_fetch_at
    string etag
    bigint content_hash FK
    string body_ref
  }
  content {
    bigint content_hash PK
    string canonical_url
  }
```

**Diagram.** Fetchers take URLs from the frontier, check robots.txt, and store each page. Parsers send unseen links back to the frontier, hash the content and publish an event for the indexer.

```mermaid
flowchart TD
  OP((Operator)) -->|seeds| FR[URL frontier<br/>what to fetch next]
  FR <--> US[(URL and host store)]
  FR --> F[Fetchers]
  F --> DNS[DNS resolver]
  F -->|"robots.txt, then pages"| WEB((Websites))
  F --> PS[(Page store<br/>object storage)]
  F --> P[Parsers<br/>links and hashes]
  P --> SEEN{"Seen this<br/>URL before?"}
  SEEN -->|new| FR
  P --> CH[(Content hashes)]
  P -.->|"page events"| IX[[Pages topic<br/>to the indexer]]
```

**Deep dives.**

**1. The URL frontier: priority and politeness.** One FIFO queue ignores importance, and since most links point to their own site, it hits one host request after request. **Front queues** hold URLs by priority (importance of the page and host, staleness, distance from a seed), drained with a bias toward high so low priority is slow but never starved. **Back queues** hold one host each, and a heap orders the hosts by when each may next be fetched. A fetcher pops the earliest ready host, fetches one URL and pushes the host back at now + max(crawl-delay, 10 × that fetch's duration, 1 s): a page that took 0.4 s means a 4 s pause, and slow sites get longer ones.

```mermaid
flowchart LR
  IN([New and due URLs]) --> PR{Prioritizer}
  PR --> F1[[High]]
  PR --> F2[[Medium]]
  PR --> F3[[Low]]
  F1 & F2 & F3 -->|"biased pick"| RT[Route by host]
  RT --> B1[[a.example queue]]
  RT --> B2[[b.example queue]]
  B1 & B2 --> H["Heap of hosts by<br/>next allowed time"]
  H -->|"earliest ready host"| FE[Fetcher]
```

Each host's robots.txt is fetched first and cached up to 24 hours: a 404 allows everything, a 5xx allows nothing until it can be read, and `Crawl-delay`, though not standard, is honored. A [token bucket](#/design/learn/building-blocks/token-bucket) per IP protects shared-hosting servers that carry thousands of sites.

To scale, each back queue keeps its head in memory and the rest on disk, and the frontier is split by host with [consistent hashing](#/design/learn/building-blocks/consistent-hashing): hosts map to 1,024 partitions ([fixed hash slots](#/design/learn/building-blocks/hash-slots-and-rendezvous-hashing)) shared among the crawl nodes, and a host's queue, timer, robots rules and DNS answer live on one node, so politeness needs no coordination. Parsers send links for other hosts through a topic keyed by host, which the nodes read as one [consumer group](#/design/learn/building-blocks/partitions-and-consumer-groups). A dead node's partitions move; the new owner rebuilds their queues from `next_fetch_at` with fresh timers, so a move never bursts a site. A huge host isn't a hot spot, since politeness caps its rate; its problem is coverage.

**2. Deduplicating URLs and content.** Normalize first, or one page has many names: lowercase the host, drop the default port and `#fragment`, resolve `../`, sort query parameters, strip session IDs and `utm_*`, prefer a declared `rel="canonical"`. Then test a 64-bit hash against the seen set, 200,000 times a second:

| Option | Memory for 50B URLs | Trade-off |
| --- | --- | --- |
| Exact set of 64-bit hashes | 400 GB | Exact, at 7 times the memory |
| [Bloom filter](#/design/learn/building-blocks/bloom-filters), 1% false positives | About 60 GB | 1% of new URLs wrongly look seen and are skipped |
| Batch-merge new links into the on-disk URL table | Little | Sequential I/O; links wait minutes |

I'd pick the Bloom filter, sharded with the frontier so checks stay local (3 GB on each of 20 nodes). A false positive skips a new URL, acceptable for a crawl that can't fetch everything; rebuilding the filter each cycle with new hash seeds gives a skipped URL a fresh chance. Overfilled, its false-positive rate passes 1%, so size it for next cycle's count.

About 30% of pages copy another (mirrors, print views, one article at several URLs). An exact body hash in `content` catches identical copies: the URL is marked `duplicate_of` the canonical one and the indexer skips it. Near-copies differing in ads or a date need SimHash, a 64-bit fingerprint in which similar pages differ in few bits. Split the fingerprint into 6 blocks: a match within 3 bits agrees exactly on at least 3 of them, so 20 tables (one per choice of 3 blocks) find it in 20 lookups. That stores each fingerprint 20 times, so start by comparing within a host, where most near-duplicates live.

**3. Freshness: when to recrawl.** Pages change at very different rates (a news front page every few minutes, an old article never), and the fetch budget is fixed. Estimate each page's change rate from history and adapt its interval: halve it when a recrawl finds a change (down to an hour), grow it by half when not (up to 60 days). A recrawl scheduler feeds due URLs to the frontier ranked by importance × the chance of a change. A page that changes faster than we can afford to fetch deserves fewer fetches, not more: our copy is stale minutes after each one. Count a change only when the SimHash moves by more than a few bits, otherwise a timestamp makes every page look changed. Cheap signals help: conditional GETs turn unchanged pages into bodiless `304`s, and sitemaps and RSS feeds surface new pages within minutes. Measure freshness by refetching a daily sample.

**4. Fetchers, DNS and hostile pages.** Fetchers use async I/O, one event loop holding thousands of connections, since a fetch is a second of waiting and a few ms of work. DNS is the hidden bottleneck: uncached, 4,000 fetches a second means 4,000 lookups to resolvers that may throttle us. Each node runs a caching resolver, keeps answers for [their TTL](#/design/learn/networking/dns-as-a-routing-tool) (at least minutes), and resolves a host as soon as it gets a back queue.

Traps generate URLs without end: a calendar's "next month" link, session IDs, nesting paths (`/a/b/a/b/...`), every combination of search filters. Cap URL length (2 KB) and depth, drop repeated path segments, budget pages per host by importance, and stop a host whose new pages are mostly near-duplicates. Against hostile servers: [a total deadline](#/design/learn/reliability/timeouts-and-deadlines) per fetch (30 s), so a server dripping a byte a second can't hold a connection; a 10 MB size cap; a decompression-ratio limit against gzip bombs; parsers sandboxed with memory and CPU limits. If parsers or storage fall behind, fetchers slow down ([backpressure](#/design/learn/building-blocks/backpressure-and-consumer-lag)).

**The design after the deep dives.** Green marks what they added or changed. The operator API is as before.

```mermaid
flowchart TD
  RS[Recrawl scheduler<br/>importance × odds of change]:::good --> FR
  FR[URL frontier on each crawl node<br/>priority, then per-host queues]:::good --> F[Async fetchers<br/>deadlines, size caps]:::good
  F --> DNS[Local caching resolver<br/>resolves ahead]:::good
  F -->|"conditional GET"| WEB((Websites))
  F --> PS[(Page store<br/>1 GB WARC files)]
  F --> P[Sandboxed parsers<br/>normalize links]:::good
  P -->|"links keyed by host"| LT[[Links topic<br/>1,024 partitions]]:::good
  LT --> BF{"Bloom filter on<br/>the owning node"}:::good
  BF -->|new| FR
  P --> CH[(Exact hashes and<br/>SimHash tables)]:::good
  P -.-> IX[[Pages topic<br/>to the indexer]]
  FR <--> US[(URL and host store<br/>change rates, next fetch)]:::good
```

**Done.** The biggest remaining limit is coverage of big sites, which politeness caps. A dead node's in-flight fetches repeat, which is harmless: GETs are safe to repeat and dedupe absorbs the copies. The worst failure is a release that ignores robots.txt or crawls too fast, so roll out to a slice of hosts first and keep a global stop switch. Monitor pages a second, errors by type, hosts backed off, the duplicate rate, sampled freshness and site-owner complaints. Next: a rendering pool for pages empty without JavaScript (10 to 100 times the cost per page), and link analysis feeding priorities.
