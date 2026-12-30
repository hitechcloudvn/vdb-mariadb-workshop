<p align="center"><img src="images/banner-en.png" alt="Workshop: AI agents (MCP) and MariaDB"></p>

# Workshop: AI agents (MCP) and MariaDB: showcase

**English** · [Tiếng Việt](SHOWCASE.vi.md) · [Back to README](../../README.md)

Six hands-on labs with automatic checks, slides and a facilitator guide in two languages.

Download: [PowerPoint](vdb-mariadb-workshop-en.pptx) · [PDF](vdb-mariadb-workshop-en.pdf)

## Learning by doing, with a checker

| Before | With this project |
| --- | --- |
| People watch slides and forget them | Each topic ends with a lab on a real MariaDB server |
| The facilitator must check every laptop | check.sh tells each person what is still missing |
| Nobody knows if the exercises still work | CI runs every lab: it must fail before the solution and pass after it |

## The six labs

<img src="images/features-en.png" alt="Lab 1: safe agent access; Lab 2: schema design; Lab 3: slow queries; Lab 4: MariaDB Vector; Lab 5: prepare to scale; Lab 6: backup and recovery">

## Screenshots

**Title slide of the Vietnamese deck**

<img src="../../docs/presentation/images/shot-slide-title-vi.png" alt="Title slide of the Vietnamese deck">

**Lab 1: what MCP is and why to be careful**

<img src="../../docs/presentation/images/shot-slide-mcp-en.png" alt="Lab 1: what MCP is and why to be careful">

**Lab 3: composite index rules (Vietnamese deck)**

<img src="../../docs/presentation/images/shot-slide-index-vi.png" alt="Lab 3: composite index rules (Vietnamese deck)">

**Lab 4: nearest-neighbour query**

<img src="../../docs/presentation/images/shot-slide-vector-en.png" alt="Lab 4: nearest-neighbour query">

## How a lab works

<img src="images/flow-en.png" alt="Seed → Work → Check → Compare">

## What is in the repository

| Part | What it does |
| --- | --- |
| labs/ | Six folders: README, seed data, checker and solution |
| slides/vi, slides/en | Marp slides, built to HTML and PDF |
| docs/agenda.md | Half-day and full-day schedules |
| docs/prerequisites.md | What participants install before the session |
| docs/facilitator-guide.md | Notes for the person who leads the workshop |
| compose.yaml | Local MariaDB, extra profiles for labs 4 and 5 |
| scripts/ | Build the slides, run a lab with its solution |

## Prepare your first lab

1. Read docs/prerequisites.md and install Docker and Python
2. Copy .env.example, change the passwords, start the containers
3. Seed lab 1 and run its check.sh

```bash
git clone \
  https://github.com/hitechcloudvn/vdb-mariadb-workshop
cd vdb-mariadb-workshop
cp .env.example .env    # change the passwords first
set -a && . ./.env && set +a
docker compose up -d --wait
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt

python labs/lablib.py seed labs/01-mcp-least-privilege
labs/01-mcp-least-privilege/check.sh   # fails until solved
```

## For participants and facilitators

- **Containers are throwaway.** Never load real data into the workshop servers
- **Labs 5 and 6 are local.** Labs 1 to 4 also work on a vDB MariaDB service
- **Two licences.** Slides and texts are CC BY 4.0 with attribution to HiTechCloud. Code is Apache-2.0

## Deck preview

[<img src="images/deck-en.png" alt="Deck preview">](vdb-mariadb-workshop-en.pdf)
