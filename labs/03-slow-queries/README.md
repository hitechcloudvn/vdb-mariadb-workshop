> **English** | [Tiếng Việt](README.vi.md)

# Lab 3 — Find slow queries and tune indexes

**Goal:** make the two queries in [queries.sql](queries.sql) use indexes — Q1 without a filesort —
while adding at most three secondary indexes to `perf.orders`.

**Time:** 40 minutes · **Server:** main

## Steps

1. Seed (50 000 orders, no secondary index): `python labs/lablib.py seed labs/03-slow-queries`
2. Run both queries a few times, then look at their plans:
   `EXPLAIN FORMAT=JSON <query>` — note `access_type: ALL` and `filesort`.
3. Optional: produce a report with
   [vdb-mariadb-slow-query-advisor](https://github.com/hitechcloudvn/vdb-mariadb-slow-query-advisor)
   (`vdb-sqa --schema perf`), or ask your agent (through the read-only MCP account of lab 1) to
   explain the plans.
4. Add the indexes. Rule of thumb: equality columns first, then the ORDER BY column (or one range
   column).
5. Check: `labs/03-slow-queries/check.sh`

## Discussion

* Why does `(customer_id, status, created_at)` remove the filesort for Q1, but `(created_at,
  customer_id)` does not?
* Each index costs disk, memory and write time — that is why the checker limits the count.
* On vDB MariaDB, test index changes on a read replica or staging copy first; the optional DBA
  service can help with query tuning.

Reference solution: [solution/solution.sql](solution/solution.sql).
