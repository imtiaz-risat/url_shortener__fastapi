# Load Test Findings

Task mix: `GET /redirect/` weight 8, `POST /shorten/` new 1, `POST /shorten/` existing 1. `docker stats` recorded every second. Files: `results/c0_*`. Latencies in ms.

Notes:The table starts small and grows during stages A-B. The DB has no indexes on `short_url` / `long_url` until stage C. Each run is a single sample.

## A. 50 users, 2 min, small table, no indexes

| Run | API limits | DB limits | RPS | p50 | p95 | p99 | API CPU avg | DB CPU avg |
|---|---|---|---|---|---|---|---|---|
| No limits | none | none | **492** | 33 | 440 | 850 | 95% | 30% |
| 1 | 0.5 CPU / 256M | 1 CPU / 512M | 103 | 190 | 2,000 | 3,700 | 49% (cap) | 23% |
| 2 | 1 CPU / 512M | 1 CPU / 512M | 420 | 39 | 520 | 970 | 96% (cap) | 61% |
| 3 | 1 CPU / 512M | 0.25 CPU / 256M | 67 | 620 | 1,700 | 2,400 | 35% | 24% (cap) |
| 4 | 0.5 CPU / 128M | 0.25 CPU / 256M | 56 | 800 | 1,900 | 2,600 | 31% | 24% (cap) |

- **Throughput is set by whichever container hits its CPU cap**: API at 0.5 CPU gives about 100 RPS, API at 1 CPU about 420 RPS, DB at 0.25 CPU about 55-65 RPS.
- **The DB at 0.25 CPU is the tightest limit**, even on a small table: 6-7x lower RPS than run 2.
- Memory is irrelevant here: 128M vs 512M API made no difference (about 115 MiB used).
- Run 1 vs 4 differ mostly by the DB limit, not the API memory.

## B. Step-up, API 0.5 CPU / DB 0.5 CPU, small table

Ramp 20/s, 90 s per step.

| Users | RPS | p50 | p95 | p99 | Failures | API CPU | DB CPU |
|---|---|---|---|---|---|---|---|
| 50 | 94 | 210 | 2,200 | 3,600 | 0 | 48% | 40% |
| 100 | 89 | 230 | 4,800 | 8,000 | 0 | 49% | 43% |
| 200 | 83 | 290 | 9,500 | 16,000 | 8 | 48% | 43% |
| 400 | 76 | 310 | 21,000 | 31,000 | 314 (4.6%) | 49% | 44% |
| 800 | 76 | 370 | 31,000 | 34,000 | 1,600 (23.5%) | 49% | 32% |

- **Capacity is about 90 RPS, reached already at 50 users**; the API sits at its 0.5 CPU cap in every step. More users only add queueing: p95 grows about linearly with users.
- Throughput slowly declines with load (94 to 76 RPS) as the table grows and overload overhead rises.
- Failures are connection errors (status 0) and 500s. The 30-35 s tails at 800 users match the default 30 s SQLAlchemy pool wait (pool_size 10 + max_overflow 10), so pool exhaustion is likely, but not confirmed in logs.

## C. 200 users, 110-128k rows (API 0.5 CPU / DB 0.5 CPU unless noted)

Ramp 20/s, 90 s, memory limits 256M.

| | No index | Indexed | Indexed + API 1 CPU |
|---|---|---|---|
| RPS | 18 | 87 | **443** |
| p50 | 11,000 | 210 | 38 |
| p95 | 20,000 | 11,000 | 2,400 |
| p99 | 23,000 | 21,000 | 4,700 |
| Failures | 6 | 22 | 0 |
| API CPU avg | 14% | 50% (cap) | 94% (cap) |
| DB CPU avg | 48% (cap) | 9% | 15% |
| Peak memory API / DB | 127 / 69 MiB | 129 / 76 MiB | 124 / 66 MiB |

- **Without indexes the DB is the bottleneck.** A `short_url` lookup is a sequential scan (about 79 ms per query in `EXPLAIN ANALYZE`); `/shorten/` scans on `long_url` the same way.
- **Indexes: 18 to 87 RPS (4.8x)**, and DB CPU goes from capped (48%) to idle (9%). With an index the lookup takes 0.117 ms (Index Scan).
- **API CPU is the next limit**: 0.5 to 1 CPU gives 87 to 443 RPS (5x, more than linear because queueing collapses).
- **At API 1 CPU the server is saturated** (API 94% of its limit, DB only 15%). Capacity is about 440 RPS.
- p95 at 1 CPU is still 2.4 s while p50 is 38 ms: at 200 users with no think time the queue is long and uneven. This is saturation, not a slow endpoint.

## Overall

1. **The API's CPU is the first bottleneck, then the DB.** With indexes, the DB has plenty of room (15% of 0.5 CPU at 443 RPS). Without them, the DB limits first.
2. **Rough capacity (indexed, 110k rows): about 90 RPS per 0.5 API CPU, about 440 RPS at 1 CPU**, one process.
3. **Users beyond saturation only add latency and failures**.
4. `/shorten/` is consistently about 30-50% slower at p50 than `/redirect/`.
5. Memory was never a constraint (all runs under about 170 MiB per container).