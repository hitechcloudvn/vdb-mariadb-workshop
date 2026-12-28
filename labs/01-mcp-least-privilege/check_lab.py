"""Lab 1 checker: a least-privilege account for the MCP connection."""

from __future__ import annotations

from typing import Any

import pymysql
import pytest
from pymysql.connections import Connection

from lablib import connect, env, scalar

ALLOWED = {"SELECT", "SHOW VIEW"}


def _grants(root: Connection[Any]) -> list[str]:
    with root.cursor() as cur:
        cur.execute("SHOW GRANTS FOR 'mcp_reader'@'%'")
        return [str(r[0]) for r in cur.fetchall()]


def test_account_exists(root: Connection[Any]) -> None:
    assert scalar(root, "SELECT COUNT(*) FROM mysql.user WHERE user = 'mcp_reader'") == 1


def test_only_read_privileges_on_startup(root: Connection[Any]) -> None:
    grants = _grants(root)
    global_grant = next(g for g in grants if " ON *.* " in g)
    assert global_grant.startswith("GRANT USAGE ON *.*"), global_grant
    scoped = [g for g in grants if " ON *.* " not in g]
    assert scoped, "no schema-level grant found"
    for grant in scoped:
        assert "`startup`.*" in grant, grant
        privileges = {p.strip() for p in grant[len("GRANT ") : grant.index(" ON ")].split(",")}
        assert privileges <= ALLOWED, privileges


def test_resource_limits(root: Connection[Any]) -> None:
    with root.cursor() as cur:
        cur.execute(
            "SELECT max_user_connections, max_statement_time FROM mysql.user "
            "WHERE user = 'mcp_reader'"
        )
        row = cur.fetchone()
    assert row is not None
    assert 0 < int(row[0]) <= 10, "set MAX_USER_CONNECTIONS (e.g. 5)"
    assert 0 < float(row[1]) <= 30, "set MAX_STATEMENT_TIME in seconds (e.g. 10)"


def test_can_read_but_not_write() -> None:
    conn = connect(user="mcp_reader", password=env("LAB_MCP_PASSWORD"), database="startup")
    try:
        assert scalar(conn, "SELECT COUNT(*) FROM customers") == 3
        with conn.cursor() as cur:
            for statement in (
                "INSERT INTO customers (full_name, city) VALUES ('x', 'y')",
                "DROP TABLE invoices",
                "CREATE TABLE t (id INT)",
                "SELECT COUNT(*) FROM internal_hr.nothing",
            ):
                with pytest.raises(pymysql.MySQLError):
                    cur.execute(statement)
    finally:
        conn.close()
