> **English** | [Tiếng Việt](README.vi.md)

# Lab 4 — MariaDB Vector + Vietnamese embeddings (RAG)

**Goal:** store embeddings in a `VECTOR` column with a vector index and retrieve the nearest
documents for a question.

**Time:** 45 minutes · **Server:** vector — MariaDB **11.8** (`127.0.0.1:3308` via
`docker compose --profile lab4 up -d`, or a vDB MariaDB 11.8 instance)

> vDB MariaDB offers 11.8 LTS, 11.4 LTS and 10.11 LTS; MariaDB Vector needs 11.8.

## Steps

1. Seed: `python labs/lablib.py seed labs/04-vector-rag` — table `rag.kb_source` with six
   Vietnamese documents and toy 4-dimensional embeddings in `emb_json`.
2. Create `rag.kb_docs (id, title, body, embedding VECTOR(4) NOT NULL)` with
   `VECTOR INDEX (embedding) M=8 DISTANCE=cosine`.
3. Copy the rows: `VEC_FromText(emb_json)` converts the JSON array to a vector.
4. Query the nearest documents:
   ```sql
   SELECT title FROM rag.kb_docs
   ORDER BY VEC_DISTANCE_COSINE(embedding, VEC_FromText('[0.92,0.12,0.02,0.01]')) LIMIT 2;
   ```
5. Check: `labs/04-vector-rag/check.sh`

## Going further: real embeddings

Toy vectors keep the lab deterministic. For real Vietnamese embeddings call the OpenAI-compatible
HiTechCloud AI gateway (`https://ai-hub.hitechcloud.vn/gateway/v1/embeddings`, key from
<https://ai-hub.hitechcloud.vn>; list models with `GET /models` — no model name is fixed here) and
use the dimension of the model in `VECTOR(n)`. A complete starter kit with Vietnamese chunking, hybrid
search and citations: [vdb-mariadb-vector-rag-vi](https://github.com/hitechcloudvn/vdb-mariadb-vector-rag-vi).

Reference solution: [solution/solution.vector.sql](solution/solution.vector.sql).
