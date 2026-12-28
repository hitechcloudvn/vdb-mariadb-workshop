"""Helpers shared by the lab checkers and the reference solutions.

Usage:
    python labs/lablib.py seed  labs/03-slow-queries     # run seed*.sql
    python labs/lablib.py solve labs/03-slow-queries     # run the reference solution

File naming decides the target server: ``*.vector.sql`` -> vector (11.8) server,
``*.replica.sql`` -> replica, everything else -> main server. ``${VAR}`` placeholders
are filled from environment variables (e.g. ``${LAB_MCP_PASSWORD}``).
"""

from __future__ import annotations

import os
import re
import subprocess
import sys
from pathlib import Path
from string import Template
from typing import Any

import pymysql
from pymysql.connections import Connection

PORTS = {
    "main": ("LAB_PORT", 3306),
    "replica": ("LAB_REPLICA_PORT", 3307),
    "vector": ("LAB_VECTOR_PORT", 3308),
}
_STATEMENT_END = re.compile(r";\s*$", re.MULTILINE)


def env(name: str, default: str | None = None) -> str:
    value = os.environ.get(name, default)
    if value is None:
        raise SystemExit(f"environment variable {name} is required (see .env.example)")
    return value


def connect(
    server: str = "main",
    user: str = "root",
    password: str | None = None,
    database: str | None = None,
) -> Connection[Any]:
    port_var, default_port = PORTS[server]
    return pymysql.connect(
        host=env("LAB_HOST", "127.0.0.1"),
        port=int(env(port_var, str(default_port))),
        user=user,
        password=env("LAB_ROOT_PASSWORD") if password is None else password,
        database=database,
        charset="utf8mb4",
        autocommit=True,
        connect_timeout=10,
    )


def scalar(conn: Connection[Any], sql: str, args: tuple[Any, ...] | None = None) -> Any:
    """First column of the first row (or None). Without args, ``%`` needs no escaping."""
    with conn.cursor() as cur:
        cur.execute(sql, args)
        row = cur.fetchone()
    return row[0] if row else None


def target_of(path: Path) -> str:
    suffixes = path.name.split(".")
    if "vector" in suffixes:
        return "vector"
    if "replica" in suffixes:
        return "replica"
    return "main"


def statements(sql: str) -> list[str]:
    no_comments = "\n".join(line for line in sql.splitlines() if not line.lstrip().startswith("--"))
    return [s.strip() for s in _STATEMENT_END.split(no_comments) if s.strip()]


def run_file(path: Path) -> None:
    sql = Template(path.read_text(encoding="utf-8")).substitute(os.environ)
    conn = connect(target_of(path))
    try:
        with conn.cursor() as cur:
            for statement in statements(sql):
                cur.execute(statement)
                if cur.description:
                    cur.fetchall()
    finally:
        conn.close()
    print(f"ran {path}")


def seed(lab: Path) -> None:
    for path in sorted(lab.glob("seed*.sql")):
        run_file(path)


def solve(lab: Path) -> None:
    solution = lab / "solution"
    script = solution / "solve.py"
    if script.exists():
        subprocess.run([sys.executable, str(script)], check=True)
        return
    for path in sorted(solution.glob("*.sql")):
        run_file(path)


def main(argv: list[str]) -> None:
    if len(argv) != 2 or argv[0] not in {"seed", "solve"}:
        raise SystemExit("usage: lablib.py seed|solve <lab-directory>")
    lab = Path(argv[1])
    seed(lab) if argv[0] == "seed" else solve(lab)


if __name__ == "__main__":
    main(sys.argv[1:])
