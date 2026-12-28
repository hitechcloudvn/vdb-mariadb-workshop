> **English** | [Tiếng Việt](README.vi.md)

# Lab 5 — Prepare to scale: read replicas, pooling, HA

**Goal:** run a GTID read replica locally, understand what changes in the application, and map
it to the high-availability options of vDB MariaDB.

**Time:** 45 minutes · **Servers:** main (primary, `3306`) + replica (`3307`):
`docker compose --profile lab5 up -d --wait`

## Steps

1. Seed the primary: `python labs/lablib.py seed labs/05-scale-replicas`
2. On the **primary**, create `repl@'%'` with `REPLICATION SLAVE` (password `LAB_REPL_PASSWORD`).
3. On the **replica**, point it at the primary with GTID and start it:
   `CHANGE MASTER TO MASTER_HOST='primary', MASTER_USER='repl', MASTER_PASSWORD='…', MASTER_USE_GTID=slave_pos; START SLAVE;`
4. Check `SHOW SLAVE STATUS\G` (both threads `Yes`), write on the primary, read on the replica.
5. Check: `labs/05-scale-replicas/check.sh`

## What changes in the application

* **Read/write split:** writes and read-your-own-writes go to the primary; reports and search can
  go to replicas (replication is asynchronous — expect small lag).
* **Connection pooling:** keep a small pool per process (e.g. 5–20 connections), set connect and
  query timeouts, and retry idempotent work on failover errors (connection lost, read-only).
  Examples for many languages: [vdb-mariadb-snippets](https://github.com/hitechcloudvn/vdb-mariadb-snippets).
* **Replicas are read-only:** `read_only=ON` protects them from accidental writes.

## vDB MariaDB options (managed for you)

High availability: *Single node*, *Primary + 1 Replica (automatic failover)* or *Cluster 3 node*;
additional *read replicas* can be added; private VPC connection; CPU/RAM/storage can be upgraded
independently. Choose them when ordering in the customer portal <https://my.hitechcloud.vn>
(see current prices on the [product page](https://hitechcloud.vn/en/vdb-mariadb/)).

Reference solution: [solution/](solution/).
