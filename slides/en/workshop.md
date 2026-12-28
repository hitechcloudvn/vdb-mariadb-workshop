---
marp: true
lang: en
title: AI agents (MCP) + MariaDB — Workshop
paginate: true
footer: "CC BY 4.0 · HiTechCloud · Not official material of the MariaDB Foundation / MariaDB plc"
---

# AI agents (MCP) + MariaDB

### Hands-on workshop for Vietnamese AI startups

6 labs · from a safe MCP account to Vietnamese RAG, scaling and recovery

<!-- Facilitator note: introduce yourself, the goals, and check that everyone can run docker compose. -->

---

## Today

1. Connect an agent to MariaDB through the **official MCP** — least-privilege account
2. Design a schema with an agent — **the checker decides**
3. Find slow queries and tune indexes
4. **MariaDB Vector** + Vietnamese embeddings for RAG
5. Prepare to scale: replicas, connection pooling, HA
6. Backup and point-in-time recovery (PITR)

Every lab: `seed.sql` → you work → `check.sh` says **pass / not yet**

---

## Before we start

- An independent HiTechCloud project, **not** endorsed by the MariaDB Foundation or MariaDB plc
- All workshop containers are **disposable** — no real data
- Passwords live in `.env`, never committed
- Use local containers **or** a vDB MariaDB instance (10.11 / 11.4 / 11.8 LTS)

---

## Setup

```bash
git clone https://github.com/hitechcloudvn/vdb-mariadb-workshop.git
cd vdb-mariadb-workshop
cp .env.example .env          # change the passwords
set -a; . ./.env; set +a
docker compose up -d --wait   # MariaDB 11.4
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
```

---

# Lab 1 · MCP + least privilege

---

## What MCP is, and why to be careful

- **Model Context Protocol**: a standard way for agents to call tools — here, database queries
- Official MariaDB AI plugins: skills + an MCP server inside `mariadb-shell`
  - `github.com/mariadb/ai-plugins`
- Agents do unexpected things → **the DB account is the security boundary**, not the prompt
- The older Python `MariaDB/mcp` server is deprecated — use the official plugins

---

## Install

```text
# Claude Code
/plugin marketplace add mariadb/ai-plugins
/plugin install dev@mariadb

# Codex
codex plugin marketplace add mariadb/ai-plugins
codex plugin add dev@mariadb

# Configure once
mariadb-shell -- mcp setup
```

Passwords live in the shell secret store, not in a config file.

---

## The agent's account

```sql
CREATE USER 'mcp_reader'@'%' IDENTIFIED BY '…'
  WITH MAX_USER_CONNECTIONS 5 MAX_STATEMENT_TIME 10;
GRANT SELECT, SHOW VIEW ON startup.* TO 'mcp_reader'@'%';
```

- Read-only, one schema, limited connections and run time
- On vDB: add an IP allow list + TLS with the CA from the customer portal

→ `labs/01-mcp-least-privilege` · verify with `check.sh`

---

# Lab 2 · Schema design with an agent

---

## The agent proposes, humans review

- Give a clear **specification**: tables, keys, constraints, collation
- Ask the agent to **propose DDL first**, not to run it
- Review: money types (`DECIMAL`, never `FLOAT`), foreign keys, `ON DELETE`, indexes
- `utf8mb4_uca1400_vietnamese_ai_ci`: Vietnamese alphabet order, tones ignored (`nguyên` = `Nguyễn`)
- Fully mark-free search (`pho` = `phở`): `utf8mb4_uca1400_ai_ci`
- The automated checker is the referee

→ `labs/02-schema-design`

---

# Lab 3 · Slow queries & indexes

---

## Read the plan

```sql
EXPLAIN FORMAT=JSON
SELECT id, total_vnd FROM perf.orders
WHERE customer_id = 42 AND status = 'paid'
ORDER BY created_at DESC LIMIT 10;
```

- `access_type: ALL` → full table scan
- `filesort` → an extra sort pass
- Sources: `performance_schema` digests, the slow query log

---

## Composite index rule of thumb

1. **Equality** columns first (`customer_id`, `status`)
2. Then the **ORDER BY** column (`created_at`) — or **one** range column
3. Don't add indexes everywhere: each one costs disk, RAM and write time

Helper: `vdb-mariadb-slow-query-advisor` (read-only, Markdown/JSON reports)

→ `labs/03-slow-queries`

---

# Lab 4 · MariaDB Vector + Vietnamese RAG

---

## MariaDB Vector

- `VECTOR(n)` type, `VEC_DISTANCE_COSINE`, `VEC_FromText`
- `VECTOR INDEX … M=8 DISTANCE=cosine` (HNSW graph)
- Needs **MariaDB 11.8** — vDB MariaDB offers 11.8 LTS, 11.4 LTS and 10.11 LTS
- Data and vectors **in one place**: transactions, privileges, backups like any table

---

## Nearest-neighbour query

```sql
CREATE TABLE kb_docs (
  id INT PRIMARY KEY, title VARCHAR(200), body TEXT,
  embedding VECTOR(4) NOT NULL,
  VECTOR INDEX (embedding) M=8 DISTANCE=cosine);

SELECT title FROM kb_docs
ORDER BY VEC_DISTANCE_COSINE(embedding, VEC_FromText('[0.92,0.12,0.02,0.01]'))
LIMIT 3;
```

---

## Real Vietnamese embeddings

- OpenAI-compatible HiTechCloud AI gateway: `/embeddings`, `/chat/completions`, `/rerank`
- No hard-coded model names — use `GET /models`
- NFC normalisation and Vietnamese sentence splitting before chunking
- Hybrid search: vector + FULLTEXT (accent-insensitive) → answers with citations
- Starter kit: `hitechcloudvn/vdb-mariadb-vector-rag-vi`

→ `labs/04-vector-rag`

---

# Lab 5 · Prepare to scale

---

## Replicas, pooling, HA

- **GTID replica**: `CHANGE MASTER TO … MASTER_USE_GTID=slave_pos`
- Writes → primary; reports/search → replica (small lag)
- **Small pool** per process + timeouts + retry on failover
- vDB MariaDB: Single node · Primary + 1 Replica (automatic failover) · Cluster 3 node · extra read replicas · private VPC

→ `labs/05-scale-replicas`

---

# Lab 6 · Backup & PITR

---

## Dump + binlog = back to the exact moment

1. `mariadb-dump --single-transaction --master-data=2`
2. Incident: a `DELETE` without `WHERE`
3. Find the incident in the binlog (`SHOW BINLOG EVENTS`)
4. Restore the dump → replay the binlog up to **just before** the incident

> An untested backup is a hope, not a backup.

→ `labs/06-backup-pitr`

---

## Wrap-up

- Agents are most useful with **narrow privileges** and **automatic verification**
- Data, vectors, privileges, backups — one familiar database
- Tune with `EXPLAIN`, not gut feeling
- Docs: each lab's README · facilitator guide · `docs/`

**Thank you!** Questions?
