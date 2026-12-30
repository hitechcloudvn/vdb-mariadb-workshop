<p align="center"><img src="docs/presentation/images/banner-en.png" alt="Workshop: AI agents (MCP) and MariaDB: Six hands-on labs with automatic checks, slides and a facilitator guide in two languages"></p>

# Workshop: AI agents (MCP) and MariaDB

**English** · [Tiếng Việt](README.vi.md)

Everything you need to run a half-day or full-day workshop, written for Vietnamese AI startups. People learn to connect an agent to MariaDB safely, design a schema, fix slow queries, search with MariaDB Vector, add a read replica and recover from an accident. Slides, lab texts and guides are in Vietnamese and English. You can also do the labs alone, with Docker on your laptop.

> Independent project by HiTechCloud. Not an official product of, and not endorsed by, the MariaDB Foundation or MariaDB plc. MariaDB is a trademark of MariaDB plc / MariaDB Foundation.

**Showcase**: [features, flow, components](docs/presentation/SHOWCASE.md) · **Overview deck**: [PowerPoint](docs/presentation/vdb-mariadb-workshop-en.pptx), [PDF](docs/presentation/vdb-mariadb-workshop-en.pdf)

<p align="center"><img src="docs/presentation/images/features-en.png" alt="The six labs: Lab 1: safe agent access; Lab 2: schema design; Lab 3: slow queries; Lab 4: MariaDB Vector; Lab 5: prepare to scale; Lab 6: backup and recovery"></p>

<p align="center">
<img src="docs/presentation/images/shot-slide-title-vi.png" width="32%" alt="Title slide of the Vietnamese deck">
<img src="docs/presentation/images/shot-slide-mcp-en.png" width="32%" alt="Lab 1: what MCP is and why to be careful">
<img src="docs/presentation/images/shot-slide-index-vi.png" width="32%" alt="Lab 3: composite index rules (Vietnamese deck)">
<img src="docs/presentation/images/shot-slide-vector-en.png" width="32%" alt="Lab 4: nearest-neighbour query">
</p>

## How it works

<p align="center"><img src="docs/presentation/images/flow-en.png" alt="Seed → Work → Check → Compare"></p>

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

* Slides (Marp): [Vietnamese](slides/vi/workshop.md) · [English](slides/en/workshop.md). HTML and
  PDF builds are attached to each [release](https://github.com/hitechcloudvn/vdb-mariadb-workshop/releases)
  and produced by `scripts/build-slides.sh`.
* [Agenda (half day / full day)](docs/agenda.md) · [Prerequisites](docs/prerequisites.md) ·
  [Facilitator guide](docs/facilitator-guide.md)

## Related projects

* Official MariaDB AI plugins and MCP server: <https://github.com/mariadb/ai-plugins>
* [vdb-mariadb-vector-rag-vi](https://github.com/hitechcloudvn/vdb-mariadb-vector-rag-vi): Vietnamese RAG starter kit
* [vdb-mariadb-slow-query-advisor](https://github.com/hitechcloudvn/vdb-mariadb-slow-query-advisor): read-only index advisor
* vDB MariaDB: <https://hitechcloud.vn/en/vdb-mariadb/> (see current prices on the product page)

## CI

[![CI](https://github.com/hitechcloudvn/vdb-mariadb-workshop/actions/workflows/ci.yml/badge.svg)](https://github.com/hitechcloudvn/vdb-mariadb-workshop/actions/workflows/ci.yml)

## License

* Workshop content (slides, lab texts, guides): [CC BY 4.0](LICENSE-CC-BY-4.0.txt), attribution "HiTechCloud".
* Code (checkers, scripts, SQL, compose file): [Apache-2.0](LICENSE).

## Project documents

[License](LICENSE) · [Security policy](SECURITY.md) · [Contributing](CONTRIBUTING.md) · [Code of conduct](CODE_OF_CONDUCT.md) · [Support](SUPPORT.md) · [Changelog](CHANGELOG.md)
