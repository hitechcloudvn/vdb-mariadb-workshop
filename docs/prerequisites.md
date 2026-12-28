> **English** | [Tiếng Việt](prerequisites.vi.md)

# Prerequisites

Please prepare **before** the workshop (≈ 20 minutes, needs internet):

* A laptop with 8 GB RAM or more, Docker with Compose v2, Git, Python 3.10+.
* Pull the images in advance: `docker pull mariadb:11.4 && docker pull mariadb:11.8`.
* An AI coding agent that supports plugins/MCP (for example Claude Code or Codex) and the official
  MariaDB AI plugins: <https://github.com/mariadb/ai-plugins>.
* Optional, for lab 4 with real embeddings: a key for the HiTechCloud AI gateway
  (<https://ai-hub.hitechcloud.vn>).
* Optional: a vDB MariaDB instance (ordered in <https://my.hitechcloud.vn>) instead of local
  containers. Use a separate database for the workshop.

Smoke test:

```bash
cp .env.example .env && set -a && . ./.env && set +a
docker compose up -d --wait
python -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt
python labs/lablib.py seed labs/01-mcp-least-privilege   # prints "ran …/seed.sql"
```

Knowledge: basic SQL (SELECT, JOIN, CREATE TABLE). No prior MariaDB administration needed.
