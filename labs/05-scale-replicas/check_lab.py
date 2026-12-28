"""Lab 5 checker: a read-only replica that follows the primary."""

from __future__ import annotations

import time
import uuid
from collections.abc import Iterator
from typing import Any

import pymysql
import pytest
from pymysql.connections import Connection
from pymysql.cursors import DictCursor

from lablib import connect, scalar

WAIT_SECONDS = 30


@pytest.fixture
def replica() -> Iterator[Connection[Any]]:
    conn = connect("replica")
    yield conn
    conn.close()


def _status(replica: Connection[Any]) -> dict[str, Any]:
    with replica.cursor(DictCursor) as cur:
        cur.execute("SHOW SLAVE STATUS")
        row = cur.fetchone()
    assert row, "replication is not configured on the replica"
    return dict(row)


def test_replication_threads_running(replica: Connection[Any]) -> None:
    deadline = time.monotonic() + WAIT_SECONDS
    status = _status(replica)
    while time.monotonic() < deadline and status["Slave_SQL_Running"] != "Yes":
        time.sleep(1)
        status = _status(replica)
    assert status["Slave_IO_Running"] == "Yes", status.get("Last_IO_Error")
    assert status["Slave_SQL_Running"] == "Yes", status.get("Last_SQL_Error")
    assert status["Using_Gtid"] in {"Slave_Pos", "Current_Pos"}


def test_replica_is_read_only(replica: Connection[Any]) -> None:
    assert scalar(replica, "SELECT @@read_only") == 1


def test_writes_reach_the_replica(root: Connection[Any], replica: Connection[Any]) -> None:
    marker = f"check-{uuid.uuid4().hex[:8]}"
    with root.cursor() as cur:
        cur.execute("INSERT INTO appdata.events (name) VALUES (%s)", (marker,))
    deadline = time.monotonic() + WAIT_SECONDS
    while time.monotonic() < deadline:
        try:
            found = scalar(
                replica, "SELECT COUNT(*) FROM appdata.events WHERE name = %s", (marker,)
            )
        except pymysql.MySQLError:
            found = 0
        if found == 1:
            break
        time.sleep(0.5)
    assert found == 1, "the row written on the primary did not reach the replica"
    assert scalar(replica, "SELECT COUNT(*) FROM appdata.events WHERE name = 'thanh toán'") == 1
