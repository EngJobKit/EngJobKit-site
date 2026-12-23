**Requirements.** Functional: a rider gets a fare quote, requests a ride and is matched with a nearby driver who accepts; the rider watches the driver arrive and drive; the driver marks arrival, start and end; the rider pays when the trip ends. Drivers go online and stream their location. Out of scope: shared and scheduled rides, driver onboarding and payouts. Non-functional: most riders matched within 15 s, and a retry never makes a second ride; a driver never holds two rides at once, and every trip step is durable; the rider's map is at most a few seconds behind; 250,000 location updates a second, where losing one is fine; the fare is charged exactly once.

Amber marks the non-functional requirements, each beside the operation it constrains. Grey is out of scope.

```mermaid
flowchart LR
  R((Rider)) --> Q["Get a quote and<br/>request a ride"]
  R --> W["Watch the driver<br/>arrive and drive"]
  R --> P["Pay when the<br/>trip ends"]
  D((Driver)) --> O["Go online and<br/>stream location"]
  D --> A["Accept an offer,<br/>run the trip"]
  Q -.- N1(["Most matched in 15 s,<br/>a retry makes no second ride"]):::warn
  W -.- N2(["At most a few<br/>seconds behind"]):::warn
  P -.- N3(["Charged<br/>exactly once"]):::warn
  O -.- N4(["250,000 updates/s,<br/>losing one is fine"]):::warn
  A -.- N5(["Never two rides at once,<br/>every step durable"]):::warn
  R -.-> X1["Shared and<br/>scheduled rides"]:::muted
  D -.-> X2["Onboarding<br/>and payouts"]:::muted
```

**Estimates.** Assume 1M drivers online at peak and 20M rides a day: 230 rides/s on average, 500/s at peak. Locations: 1M drivers every 4 s = 250,000 writes/s, [3 Redis nodes flat out at 100K operations/s](#/design/learn/building-blocks/estimation-and-benchmarks), 6 to 10 with headroom; at ~200 bytes a driver the index is only 200 MB, so it is sharded for writes, not size. Kept durably, a day of pings would be up to 22B rows (2 TB), so they go to a log. Trips last about 20 minutes with the pickup: 500/s × 1,200 s = 600,000 at once, and at 6 state changes each, 3,000 writes/s, one relational primary's limit, so shard by city. Pushing each trip's driver position every 4 s is 150,000 messages/s over about 3M sockets (drivers plus riders with the app open): 30 gateways at 100K each, plus headroom. Conclusion: locations are a throughput problem, assignment and trips a correctness problem at modest rates, live updates a connection problem.

**API.** Changes to a ride are retryable HTTPS requests; each app also holds a [WebSocket](#/design/learn/networking/websockets) for pushes and, from drivers, the location stream, far cheaper than 250,000 HTTPS requests a second.

```text
rider, HTTPS
POST /v1/quotes  {pickup, dropoff, product}
  -> 201 {quote_id, fare, surge, eta_s, expires_at}
POST /v1/rides   Idempotency-Key
     {quote_id, payment_method}
  -> 201 Ride (MATCHING)
GET  /v1/rides/{id}          -> 200 Ride
POST /v1/rides/{id}/cancel   -> 200 Ride (CANCELLED)

driver, HTTPS
POST /v1/drivers/me/status   {online}
POST /v1/rides/{id}/accept
  -> 200 Ride (DRIVER_ASSIGNED) | 409 offer_expired
POST /v1/rides/{id}/events   Idempotency-Key
     {type: ARRIVED | STARTED | ENDED | CANCELLED,
      version, at, lat, lng}
  -> 200 Ride | 409 current Ride

socket frames
driver -> server  loc    {lat, lng, heading, ts}
server -> driver  offer  {ride_id, pickup, eta_s,
                          fare, expires_at}
server -> rider   driver {lat, lng, heading, eta_s}
server -> both    ride   {ride_id, status, version}
```

- **The quote locks the price.** `quote_id` is a signed token holding the fare, the surge and a 2-minute expiry, so the rider pays what they saw even if surge rises a second later.
- **Requesting is [idempotent](#/design/learn/networking/idempotency-keys).** A retry returns the same ride, and a unique index on the rider's active ride answers a second request with a new key with `409 ride_in_progress`.
- **Driver events carry the `version` the app saw** ([optimistic locking](#/design/learn/data/optimistic-locking)) and their own key. `at` comes from the phone, so an "ended" sent from a tunnel is billed for when it happened.
- **Location frames get no ack;** the next one replaces a lost one, and `ts` drops one that arrives late. **Pushes are hints:** a reconnecting app reads `GET /v1/rides/{id}` and ignores frames older than its `version`.

**Data model.** Live positions are in memory and disposable: per cell, `driver_id → (lat, lng, heading, status, ts)` with a 30 s TTL, where status is only a hint. What must not be lost or doubled is in PostgreSQL, sharded by city so a city's rides and drivers share a shard and assignment is a local transaction. `ride_event` is the append-only history, offers included, so dispatch knows whom it has asked and disputes have evidence; `driver.status` is what stops a driver getting two rides.

```mermaid
erDiagram
  ride ||--o{ ride_event : "every transition and offer"
  driver |o--o{ ride : "drives"
  ride {
    id id PK
    id city_id "shard key"
    id rider_id
    id driver_id FK
    enum status
    int version
    int fare
    string idempotency_key UK "per rider"
  }
  ride_event {
    id ride_id PK
    int seq PK
    string type
    timestamp at
  }
  driver {
    id id PK
    id city_id
    enum status
    id ride_id "offered or current"
    timestamp offer_expires_at
  }
```

**The trip's states.** Each arrow is a conditional update (deep dive 3).

```mermaid
stateDiagram-v2
  [*] --> MATCHING: ride requested
  MATCHING --> DRIVER_ASSIGNED: a driver accepts
  MATCHING --> NO_DRIVERS: nobody in 2 min
  DRIVER_ASSIGNED --> MATCHING: driver cancels
  DRIVER_ASSIGNED --> ARRIVED: driver at pickup
  ARRIVED --> IN_PROGRESS: trip started
  IN_PROGRESS --> COMPLETED: trip ended
  MATCHING --> CANCELLED: rider cancels
  DRIVER_ASSIGNED --> CANCELLED: rider cancels
  ARRIVED --> CANCELLED: no-show, fee
  COMPLETED --> [*]: fare charged
```

**Diagram.** Positions flow through the gateways into an in-memory geo index. The ride service stores each request and hands it to dispatch, which finds nearby drivers and offers the ride through the gateways. Every change is stored, then pushed to both apps.

```mermaid
flowchart TD
  D((Driver app)) <-->|WebSocket| GW[Connection gateways]
  R((Rider app)) <-->|WebSocket| GW
  R -->|"HTTPS: quote,<br/>request, cancel"| RS[Ride service]
  D -->|"HTTPS: accept,<br/>trip events"| RS
  GW -->|"position every 4 s"| LOC[Location service]
  LOC --> GEO[(In-memory geo index<br/>by cell)]
  RS --> DB[(Trip DB<br/>rides, drivers, events)]
  RS --> DS[Dispatch]
  DS -->|"available drivers<br/>near the pickup"| GEO
  RS --> PR[Pricing<br/>quotes and surge]
  RS -->|"charge at the end"| PAY[Payments]
  RS -->|"status changes"| GW
  GW --- REG[(Connection registry<br/>user to gateway)]
```

**Dispatch, one driver at a time.** Each offer holds the driver for 10 s, then the next candidate gets it.

```mermaid
sequenceDiagram
  participant R as Rider
  participant DS as Dispatch
  participant D1 as Driver 1
  participant D2 as Driver 2
  R->>DS: request ride r7, key k1
  Note over DS: r7 MATCHING,<br/>ranked by ETA: D1, D2
  DS->>D1: offer r7, D1 held 10 s
  Note over DS,D1: no answer in 10 s:<br/>release D1, hold D2
  DS->>D2: offer r7
  D2->>DS: accept
  Note over DS: one transaction:<br/>D2 ON_TRIP,<br/>r7 DRIVER_ASSIGNED
  DS-->>R: matched: D2, 4 min away
  D1->>DS: late accept
  DS-->>D1: 409 offer expired
```

The hold and the accept, both on the city's shard:

```sql
-- offer: hold the driver for this ride
UPDATE driver SET status = 'OFFERED', ride_id = :r,
  offer_expires_at = now() + interval '10 s'
WHERE id = :d AND status = 'AVAILABLE';

-- accept: one transaction, each must change 1 row
UPDATE driver SET status = 'ON_TRIP'
WHERE id = :d AND ride_id = :r AND status = 'OFFERED'
  AND offer_expires_at > now();
UPDATE ride SET status = 'DRIVER_ASSIGNED',
  driver_id = :d, version = version + 1
WHERE id = :r AND status = 'MATCHING';
```

**Deep dives.**

1. **Ingesting 250,000 positions a second.** Durable writes are wrong for data that is stale in 4 s. [Keep positions in memory](#/design/learn/building-blocks/moving-objects), overwritten in place with a TTL and [sharded by location](#/design/learn/building-blocks/sharding-by-location) so a nearby query touches one or two shards: by city first (even 100,000 drivers is 25,000 writes/s, a quarter of a node), with [geohash](#/design/learn/building-blocks/geohash) or S2 cells of about 1 km inside, and a hot city split by cell ranges or by a [quadtree](#/design/learn/building-blocks/quadtrees) where drivers crowd. When a driver changes cell the entry moves; a missed removal just expires. The index needs no replicas: a dead shard's replacement refills from the next round of pings. Every ping also goes to a log (Kafka, by driver) that feeds the recorded route (fare distance, disputes), surge's supply counts and ETA models, off the hot path. Parked drivers can report every 15 s instead of 4.
2. **Dispatch without double assignment.** [Query the pickup's cell and its neighbors](#/design/learn/building-blocks/nearby-search), keep available drivers, and rank about ten by road ETA, not straight-line distance: a driver 300 m away across a river can be 10 minutes out. Offer to one at a time: broadcasting and taking the first acceptance is faster, but shows the rest a ride that vanishes. Two nearby requests can pick the same driver, so the offer is a [hold that expires](#/design/learn/data/holds-that-expire), taken by an [atomic conditional update](#/design/learn/reliability/atomic-conditional-updates) on the driver's status (the SQL above). Correctness never waits on a timer: the accept checks the expiry itself, and a sweeper frees holds a crashed dispatcher left. A Redis `SET driver:907 r7 NX PX 10000` lease is faster, but a failover can lose it, so it is at most a first filter, with the database update as the [fencing check](#/design/learn/reliability/distributed-locks-and-fencing-tokens). Dispatch work is queued per city, so another dispatcher resumes a `MATCHING` ride from its events. In dense areas, matching a batch of requests every 2 s for the least total pickup time beats greedy nearest-first.
3. **The trip as a state machine.** Each transition is a conditional update on status and version, plus a `ride_event` row and an [outbox](#/design/learn/reliability/the-outbox-pattern) event in the same transaction, so a step is durable and announced or didn't happen. Races resolve themselves: a cancel and an "arrived" both update `WHERE status = 'DRIVER_ASSIGNED'`; one commits, the other gets `409` with the current ride. The driver app queues events while offline and replays them in order with their keys, so a repeated "end trip" returns the stored result. At `COMPLETED`, the fare is charged through the [payments system](#/design/question/d07_payments) with the ride ID as its idempotency key, so a redelivered event can't [charge twice](#/design/learn/reliability/charging-a-card-exactly-once); declines and unknown outcomes are settled there, and the trip stays completed.
4. **Live updates, ETAs and surge.** Gateways only hold sockets ([scaling WebSockets](#/design/learn/networking/scaling-websockets)). Rather than a registry lookup for each of 150,000 messages a second, each live trip gets a pub/sub channel that its rider's and driver's gateways subscribe to: the location service publishes every ping there, the ride service every status change. A reconnecting app reads the ride first, so nothing depends on a push, and between pings it moves the car along the road. ETAs come from a routing service over the road graph with live speeds learned from the ping log, cached per pair of cells for a minute. Surge: a stream job counts requests and available drivers per cell over a sliding minute ([windows](#/design/learn/building-blocks/event-time-windows-and-watermarks)) and turns the ratio into a multiplier, smoothed and capped so neighboring cells don't flicker; the quote locks it in.

**The design after the deep dives.** Green marks what they added or changed.

```mermaid
flowchart TD
  D((Driver)) <-->|WebSocket| GW[Connection gateways<br/>pub/sub channel per ride]:::good
  R((Rider)) <-->|WebSocket| GW
  R -->|HTTPS| RS[Ride service<br/>state machine,<br/>idempotency keys]:::good
  GW <-->|"pings in,<br/>positions out"| LOC[Location service<br/>drops stale pings]:::good
  LOC --> GEO[(In-memory geo index<br/>sharded by cell, TTL 30 s)]:::good
  LOC -.-> K[[Ping log<br/>routes, speeds, supply]]:::good
  K --> PR[Pricing<br/>surge per cell]:::good
  RS -->|quotes| PR
  RS --> DB[(Trip DB sharded by city<br/>with outbox)]:::good
  RS --> DS[Dispatch<br/>queue per city, holds]:::good
  DS --> GEO
  DS --> ETA[Routing and ETA<br/>road graph, live speeds]:::good
  DB -.->|"outbox events"| GW
  RS -->|"key = ride ID"| PAY[Payments]
```

**Done.** The biggest risk is a hot cell: a stadium emptying sends 5,000 requests to a few cells in a minute. Split that cell's shard, batch the matching, and let surge spread the demand. A failed trip database shard stops new rides in one city only; running each city as an independent [cell](#/design/learn/reliability/cell-based-architecture) keeps it that way. Monitor time to match (p50, p95), offer acceptance, requests with no driver, position age, ETA error and rides stuck in one state. Next: shared rides, which change matching the most.
