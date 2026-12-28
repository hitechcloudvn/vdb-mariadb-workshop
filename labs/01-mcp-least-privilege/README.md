> **English** | [Tiếng Việt](README.vi.md)

# Lab 1 — Official MariaDB AI plugins + a least-privilege MCP account

**Goal:** connect an AI coding agent to MariaDB through the official MCP server in `mariadb-shell`,
using an account that can only read the `startup` database.

**Time:** 30 minutes · **Server:** main (`127.0.0.1:3306`, or your vDB MariaDB instance)

## Steps

1. Load the seed: `python labs/lablib.py seed labs/01-mcp-least-privilege`
2. Install the official plugins ([mariadb/ai-plugins](https://github.com/mariadb/ai-plugins)):
   * Claude Code: `/plugin marketplace add mariadb/ai-plugins` then `/plugin install dev@mariadb`
   * Codex: `codex plugin marketplace add mariadb/ai-plugins` then `codex plugin add dev@mariadb`
3. Create the account the agent will use. Requirements:
   * name `mcp_reader`, host `%`, password from `LAB_MCP_PASSWORD`;
   * only `SELECT` and `SHOW VIEW` on `startup.*` — nothing global, no other schema;
   * at most 5 connections (`MAX_USER_CONNECTIONS`) and 10 s per statement (`MAX_STATEMENT_TIME`).
4. Configure the MCP connection once: `mariadb-shell -- mcp setup`. Add a connection for
   `mcp_reader`, keep the password in the shell secret store (not in a file) and allow only the paths
   you need.
5. Ask the agent: *"List the tables in startup and count customers per city."* Then ask it to
   delete a customer and observe the refusal from the server.
6. Check: `labs/01-mcp-least-privilege/check.sh`

## Why

An agent will eventually try something you did not expect. The database account, not the prompt,
is the security boundary. On vDB MariaDB, also restrict the client IPs (allow list) and use TLS
with the CA certificate from the customer portal.

<details><summary>Hint</summary>

`CREATE USER … IDENTIFIED BY … WITH MAX_USER_CONNECTIONS 5 MAX_STATEMENT_TIME 10;` then
`GRANT SELECT, SHOW VIEW ON startup.* TO …;`
</details>

Reference solution: [solution/solution.sql](solution/solution.sql).
