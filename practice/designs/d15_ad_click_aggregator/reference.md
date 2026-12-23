**Requirements.** Functional: a user clicks an ad and lands on the advertiser's page, and the click is recorded; advertisers query clicks on their ads by campaign, ad, country and device, down to the minute; finance bills each ad's valid clicks per day. Non-functional: the redirect adds under 50 ms and recording never slows or breaks it; dashboards are fresh within a minute and answer in under a second; billing counts each valid click exactly once, loses none and excludes bots; raw clicks are kept for recounts and audits. Out of scope: choosing which ad to show, impressions and conversions, invoicing and payment.

Amber marks the non-functional requirements, each beside the operation it constrains. Grey is out of scope.

```mermaid
flowchart LR
  U((User)) --> CL["Click an ad, land on<br/>the advertiser's page"]
  AD((Advertiser)) --> Q["Query clicks by campaign,<br/>ad, country, device, minute"]
  FI((Finance)) --> B["Bill each ad's<br/>valid clicks per day"]
  CL -.- N1(["Adds under 50 ms, recording<br/>never slows or breaks it"]):::warn
  Q -.- N2(["Fresh within a minute,<br/>answers in under a second"]):::warn
  B -.- N3(["Each valid click once,<br/>none lost, bots excluded"]):::warn
  B -.- N4(["Raw clicks kept<br/>for recounts and audits"]):::warn
  AD -.-> X1["Choosing which<br/>ad to show"]:::muted
  AD -.-> X2["Impressions and<br/>conversions"]:::muted
  FI -.-> X3["Invoicing and<br/>payment"]:::muted
```

**Estimates.** 10B clicks a day ≈ 115,000/s; a 3× daily peak is 350,000/s, and one big campaign can pull 50,000/s onto a single ad. At about 200 bytes a click, the peak is 70 MB/s. [A log partition takes thousands to tens of thousands of small messages a second](#/design/learn/building-blocks/estimation-and-benchmarks), so at 10,000 each that is 35 partitions; take 128 for headroom. Redirects need 35 servers at 10,000/s each, 70 with headroom. Raw clicks are 2 TB a day, about 400 GB compressed, 150 TB a year in object storage: cheap enough to keep. Counts per ad per minute are at most 1M active ads × 1,440 = 1.4B rows a day before the country and device breakdowns; hourly rows are 60 times fewer. So: a partitioned log takes the firehose, queries read pre-aggregated rows and never raw clicks, and one hot ad is more than a partition comfortably takes.

**API.** When the ad server shows an ad, it builds the link's token: `ad_id`, a fresh `click_id` (one per ad shown), the placement and the issue time, signed with an HMAC (a keyed hash) so it can't be forged or edited.

```text
GET /c/{token}                       (the ad's link)
  -> 302, Location: <landing_url>?clk=<click_id>
     Cache-Control: no-store
GET /v1/stats?campaign_id=9912
      &from=2026-12-01T00:00Z&to=2026-12-02T00:00Z
      &granularity=hour&group_by=ad_id,country
  -> 200 {rows: [{ad_id, country, bucket, clicks}],
          final_through: "2026-11-30",
          fresh_through: "2026-12-01T23:58Z"}
GET /internal/billing/clicks?day=2026-11-30
  -> 200 {day, status: FINAL,
          lines: [{ad_id, billable, invalid}]}
```

- **302, never 301, with `no-store`:** a [cached redirect](#/design/learn/networking/redirects-301-vs-302) is a click we never see.
- **The landing URL comes from the ad table,** cached in each click server's memory (1M ads × 300 B = 300 MB), never from the token, so the endpoint can't be used as an open redirect.
- **A bad signature or a token over an hour old still redirects,** but the click is logged as invalid and never billed.
- **Stats** take the advertiser from the [API key or session](#/design/learn/networking/oauth-api-keys-and-mtls), so another advertiser's campaign is a `404`. `final_through` marks the days already recounted and billable, so the dashboard can show today as an estimate.

**Data model.**

- `ad(ad_id PK, advertiser_id, campaign_id, landing_url, status)`: relational, owned by ad management.
- `click(click_id, ad_id, campaign_id, advertiser_id, issued_at, event_time, placement, country, device, ip_hash, valid)`: one event per click on the `clicks` topic (kept 7 days), archived as hourly Parquet files named by partition and first offset, so a retried write replaces the same file.
- `clicks_minute(ad_id, minute, country, device, advertiser_id, campaign_id, clicks, invalid)`, keyed by the first four, with advertiser and campaign copied in for filters; kept 30 days. `clicks_hour` is the same per hour, kept for years.
- `billing_daily(ad_id, day, billable, invalid)`: written only by the batch recount.

```mermaid
erDiagram
  ad ||--o{ clicks_minute : "counted per minute"
  clicks_minute }|--|| clicks_hour : "rolled up into"
  ad ||--o{ billing_daily : "billed per day"
  ad {
    id ad_id PK
    id advertiser_id
    id campaign_id
    string landing_url
    enum status
  }
  clicks_minute {
    id ad_id PK
    timestamp minute PK
    string country PK
    string device PK
    id advertiser_id "copied for filters"
    id campaign_id
    int clicks
    int invalid
  }
  billing_daily {
    id ad_id PK
    date day PK
    int billable
    int invalid
  }
```

**The query store.** "Clicks by country for campaign 9912, hourly, for 30 days" filters on a few columns and sums one over millions of rows. A row store reads whole rows, and a [key-value store](#/design/learn/data/choosing-a-store) answers only precomputed lookups. A columnar OLAP store (ClickHouse, Pinot, Druid) reads just the columns asked for, compressed, at hundreds of millions of rows a second per node, ingests from a log, and keeps the newest row per key, so a rewritten count replaces the old one. Sort by `(advertiser_id, campaign_id, ad_id, time)` so an advertiser's rows sit together.

**Diagram.** Click servers redirect and publish each click to a [partitioned log](#/design/learn/building-blocks/partitions-and-consumer-groups); a stream job counts into the OLAP store, and an archiver copies raw clicks to object storage. If the counter falls behind, clicks wait in the log, which [can be replayed](#/design/learn/building-blocks/queues-vs-logs).

```mermaid
flowchart TD
  U((User)) -->|"GET /c/token"| CS[Click service<br/>verify, redirect]
  CS -->|302| LP["Advertiser's<br/>landing page"]
  CS -->|"click events"| K[[Click log<br/>partitioned by ad_id]]
  K --> AG[Stream aggregator<br/>counts per ad per minute]
  AG --> OL[(OLAP store<br/>minute and hour rows)]
  K --> AR[Archiver]
  AR --> RAW[(Raw clicks<br/>object storage)]
  ADV((Advertiser)) --> QS[Query service]
  QS --> OL
  BI[Billing] -->|"daily totals"| OL
```

The click path, the only part a user waits on:

```mermaid
sequenceDiagram
  participant U as User
  participant C as Click service
  participant L as Click log
  U->>C: GET /c/token
  C->>C: check signature and expiry,<br/>queue the event in memory
  C-->>U: 302 to the landing page
  C->>L: a batch every few ms,<br/>acks=all, idempotent producer
  alt log unreachable
    C->>C: spool to local disk,<br/>replay when it is back
  end
```

**Counting per ad per minute.** The job counts in [1-minute tumbling windows on event time](#/design/learn/building-blocks/event-time-windows-and-watermarks), the click server's timestamp, so a backlog drained after an outage lands in the minutes the clicks happened. The watermark trails the newest event time by 2 minutes; waiting for it would leave dashboards 3 minutes behind, so each open window also fires every 10 s with its count so far, overwriting the last. A click stamped 10:02:40 that turns up at 10:20 (from a spooled batch) is within the allowed lateness of an hour: it re-fires its window and 412 becomes 413. Later clicks go to a side output for the batch recount. Idle partitions are skipped so they don't stall the watermark. Hourly windows feed `clicks_hour` the same way.

**Deep dives.**

1. **Redirect first, record after.** A database write before the 302 puts a database on every click's path (350,000 writes/s), and its outage breaks every ad. A beacon from the publisher's page saves the hop, but ad blockers and closed tabs lose clicks, and anyone can forge one. So the server queues the event in memory and replies; a producer sends batches with `acks=all` and idempotence on, so [the broker drops a retried batch it already stored](#/design/learn/reliability/acknowledgements-and-redelivery). If the log is down, events spool to disk and replay with their original event time. A crashed server loses the milliseconds of clicks in its buffer, under-billing rather than over-billing; if finance objects, append each click to a local disk log before replying, group-committed every few ms.
2. **Counting each click exactly once.** [Delivery is at-least-once](#/design/learn/reliability/delivery-guarantees), so duplicates are certain. [Dedup by `click_id`](#/design/learn/reliability/deduplicating-consumers) in the job's keyed state; that also catches double-clicks and reloads of the same ad shown. Tokens expire after an hour, which bounds the state to about two hours of IDs with the allowed lateness: 800M × 50 bytes ≈ 40 GB in RocksDB across the workers. A [Bloom filter](#/design/learn/building-blocks/bloom-filters) is smaller, but its false positives drop real clicks: fine for analytics, not billing. Checkpoints every 30 s snapshot the seen IDs and open windows with the log offsets, so a restarted job rewinds to a consistent point, and the sink is idempotent: each firing writes the full count, "set to 412", never "add 1" (sequence below). A transactional sink also works but holds each number until a checkpoint. Fraud rules run first (bad tokens, data-center IPs, bot user agents, clicks under a second after render, too many from one IP in a stage keyed by IP), and flagged clicks count as `invalid`, never dropped.
3. **Hot ads.** Keyed by `ad_id`, 50,000 clicks/s on one ad land on one partition and one worker, and lag builds on the ad everyone watches. [Salting the key](#/design/learn/data/hot-keys) spreads it: publish its clicks as `ad_id#n` with `n = hash(click_id) mod 16` (so duplicates still meet) and sum the 16 partials in a second stage, but click servers must know which ads are hot, from a [heavy-hitter detector](#/design/learn/building-blocks/top-k-heavy-hitters) or a campaign flag. What I'd pick: partition the log by `click_id`, so every ad spreads evenly, and pre-aggregate in two stages. Stage 1 dedups, filters and emits a partial count per ad per firing on each worker; stage 2, keyed by `ad_id`, keeps each worker's latest partial for the minute and writes the sum, so a re-fired partial replaces rather than adds. A hot ad becomes under a thousand partials a minute instead of 3 million events, for one extra shuffle.
4. **Reconciling with a batch recount.** The stream can drift (clicks past the allowed lateness, a bad deploy, lost state, fraud found the next day), so billing never reads it. A daily batch job (Spark over the archive) recounts each day at 04:00 UTC, once every spool has drained: it dedups across the whole day, runs the full fraud models, writes `billing_daily` and replaces the day's `clicks_hour` rows, so dashboards converge on the billed number. [Reconciliation](#/design/learn/reliability/reconciliation) compares the two per ad and alerts on a gap over 0.1%, catching a stream bug within a day, not on an invoice. This is the [lambda architecture](#/design/learn/building-blocks/batch-vs-stream-processing): two code paths for one number, so share the dedup and fraud rules as a library. Kappa (replaying the archive through the stream job) keeps one codebase, but whole-day dedup and heavy models are easier in batch. Later corrections are adjustment rows, never edits.

Deep dive 2's crash and replay:

```mermaid
sequenceDiagram
  participant L as Click log
  participant A as Aggregator
  participant O as OLAP store
  A->>A: checkpoint at offset 1,000:<br/>counts, seen click IDs
  L->>A: offsets 1,001 to 1,400
  A->>O: upsert ad 48121, 10:02 = 412
  A-xA: crash before the next checkpoint
  Note over A: restore state as of 1,000
  L->>A: offsets 1,001 to 1,400 again
  A->>O: upsert ad 48121, 10:02 = 412
  Note over O: same key, same value:<br/>the replay changed nothing
```

**The design after the deep dives.** Green marks what they added or changed.

```mermaid
flowchart TD
  U((User)) --> CS[Click service<br/>spools to disk if the log is down]:::good
  CS --> K[[Click log<br/>partitioned by click_id]]:::good
  K --> S1["Stage 1: dedup, fraud rules,<br/>partial counts, checkpointed"]:::good
  S1 --> S2["Stage 2 by ad_id:<br/>sum partials, upsert"]:::good
  S2 --> OL[(OLAP store<br/>minute and hour rows)]
  K -->|archiver| RAW[(Raw clicks<br/>object storage)]
  RAW --> BJ[Daily batch recount<br/>full dedup, fraud models]:::good
  BJ -->|"replace final days"| OL
  BJ --> BD[(billing_daily<br/>what billing reads)]:::good
  OL & BD -.-> RC[Reconciliation<br/>alert on a gap over 0.1%]:::good
  ADV((Advertiser)) --> QS[Query service]
  QS --> OL
```

**Done.** The biggest risk is a silent miscount: dashboards look fine while billing drifts. Reconciliation catches it within a day, and [canary clicks](#/design/learn/reliability/invariants-and-canary-checks) on a test ad at a known rate catch it within minutes. If the stream job stalls, dashboards go stale (`fresh_through` says so) but the log keeps 7 days. Monitor redirect p99, spool size, [consumer lag in seconds](#/design/learn/building-blocks/backpressure-and-consumer-lag), the late-click rate, the invalid rate per publisher and the reconciliation gap. Next: impressions through the same pipeline at 100 times the volume.
