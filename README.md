> **English** | [Tiếng Việt](README.vi.md)

# vdb-mariadb-workshop

[![CI](https://github.com/hitechcloudvn/vdb-mariadb-workshop/actions/workflows/ci.yml/badge.svg)](https://github.com/hitechcloudvn/vdb-mariadb-workshop/actions/workflows/ci.yml)

Workshop curriculum **"AI agents (MCP) + MariaDB"** for Vietnamese AI startups: slides in Vietnamese
and English, six hands-on labs with automated checkers, a facilitator guide and agendas.

> Independent project by HiTechCloud. Not an official product of, and not endorsed by, the MariaDB
> Foundation or MariaDB plc. MariaDB is a trademark of MariaDB plc / MariaDB Foundation.

## Labs

| # | Lab | You will | Server |
|---|---|---|---|
| 1 | [MCP + least privilege](labs/01-mcp-least-privilege/) | install the official MariaDB AI plugins, create a read-only MCP account | 10.11 / 11.4 / 11.8 |
| 2 | [Schema design with an agent](labs/02-schema-design/) | turn a spec into DDL with Vietnamese collation, FKs, CHECKs | 10.11 / 11.4 / 11.8 |
| 3 | [Slow queries & indexes](labs/03-slow-queries/) | read `EXPLAIN FORMAT=JSON`, add composite indexes | 10.11 / 11.4 / 11.8 |
| 4 | [MariaDB Vector RAG](labs/04-vector-rag/) | `VECTOR(n)`, vector index, nearest neighbours, Vietnamese embeddings | 11.8 |
| 5 | [Prepare to scale](labs/05-scale-replicas/) | GTID read replica, pooling, HA options | 10.11 / 11.4 / 11.8 |
| 6 | [Backup & PITR](labs/06-backup-pitr/) | dump + binlog replay to just before an accident | 10.11 / 11.4 / 11.8 |

vDB MariaDB offers 11.8 LTS, 11.4 LTS and 10.11 LTS; MariaDB Vector (lab 4) needs 11.8. Every lab
works with the local containers in `compose.yaml`; labs 1–4 also work against a vDB MariaDB instance.

Each lab has `seed.sql`, a `README` (EN + VI), a reference solution and `check.sh` (pytest) that
validates the expected end state. CI runs **seed → checker must fail → solution → checker must
pass** for every lab on MariaDB 10.11, 11.4 and 11.8.

## Quick start

```bash
git clone https://github.com/hitechcloudvn/vdb-mariadb-workshop.git
cd vdb-mariadb-workshop
cp .env.example .env && set -a && . ./.env && set +a   # change the passwords first
docker compose up -d --wait                            # + --profile lab4 / --profile lab5 when needed
python -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt
python labs/lablib.py seed labs/01-mcp-least-privilege
labs/01-mcp-least-privilege/check.sh                   # fails until you complete the lab
```

Facilitators: `scripts/run-lab.sh 01` runs a whole lab with its reference solution.

## Material

* Slides (Marp): [Vietnamese](slides/vi/workshop.md) · [English](slides/en/workshop.md) — HTML and
  PDF builds are attached to each [release](https://github.com/hitechcloudvn/vdb-mariadb-workshop/releases)
  and produced by `scripts/build-slides.sh`.
* [Agenda (half day / full day)](docs/agenda.md) · [Prerequisites](docs/prerequisites.md) ·
  [Facilitator guide](docs/facilitator-guide.md)

## Related projects

* Official MariaDB AI plugins and MCP server: <https://github.com/mariadb/ai-plugins>
* [vdb-mariadb-vector-rag-vi](https://github.com/hitechcloudvn/vdb-mariadb-vector-rag-vi) — Vietnamese RAG starter kit
* [vdb-mariadb-slow-query-advisor](https://github.com/hitechcloudvn/vdb-mariadb-slow-query-advisor) — read-only index advisor
* vDB MariaDB: <https://hitechcloud.vn/en/vdb-mariadb/> (see current prices on the product page)

## License

* Workshop content (slides, lab texts, guides): [CC BY 4.0](LICENSE-CC-BY-4.0.txt) — attribution "HiTechCloud".
* Code (checkers, scripts, SQL, compose file): [Apache-2.0](LICENSE).
