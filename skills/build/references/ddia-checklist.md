# DDIA Checklist (`T2` Data-Intensive Only)

Load this reference only after `build` confirms `T2` with concrete throughput, latency, durability, or consistency numbers. Document every non-obvious trade-off as an ADR in `docs/adr/`.

## 1. Data Model & Evolution
- **Source of truth vs. derived state**: Name the single authoritative store for every entity; treat caches, search indexes, and materialized views as rebuildable projections.
- **Schema evolution**: Enforce forward and backward compatibility (additive columns, versioned event envelopes, expand-and-contract migrations) so rolling deploys never break in-flight readers or writers.

## 2. Storage & Partitioning
- **Engine & write amplification**: Match storage engine to workload (B-tree for read-heavy point lookups vs. LSM-tree compaction budgets for write-heavy append workloads).
- **Partition key & hot spots**: Choose composite partition/sort keys that distribute write/read load evenly; add key salting or request coalescing where skew (celebrity keys, tenant spikes) is possible.

## 3. Replication & Consistency
- **Read-after-write & monotonicity**: Identify flows where users must see their own writes immediately (route those reads to the leader or pin causal version tokens).
- **Conflict & split-brain handling**: Define explicit behavior under network partitions or failover (last-write-wins risks data loss; prefer single-writer ownership, compare-and-set, or CRDTs where concurrent writes occur).

## 4. Transactions, Atomicity & Idempotency
- **Isolation level**: State whether Read Committed, Snapshot Isolation (MVCC), or Serializable is required to prevent write skew (e.g., double-booking, balance overdrafts).
- **Idempotency everywhere**: Require client-supplied or deterministic idempotency keys on all retried mutations and external webhooks.
- **Transactional outbox**: Never dual-write to DB + message broker without an outbox or CDC; atomic DB state + event publication must not drift.

## 5. Streams, Queues & Backpressure
- **Bounded capacity**: Set explicit queue limits, timeouts, and backpressure signals (429/shed load) before queues exhaust memory.
- **Delivery & replay**: Design consumers to be idempotent under at-least-once delivery; route poison pills to a dead-letter queue after bounded retries with exponential backoff + jitter.

## 6. Verification Under Faults
- Verify with concrete failure tests: duplicate delivery, out-of-order events, downstream timeout/circuit-breaker trip, and migration rollback safety.
