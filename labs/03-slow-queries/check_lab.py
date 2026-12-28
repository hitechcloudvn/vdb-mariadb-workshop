"""Lab 3 checker: Q1 and Q2 from queries.sql use indexes, Q1 without filesort."""

from __future__ import annotations

import json
from collections.abc import Iterator
from pathlib import Path
from typing import Any

from pymysql.connections import Connection

from lablib import scalar, statements

QUERIES = statements((Path(__file__).parent / "queries.sql").read_text(encoding="utf-8"))
MAX_SECONDARY_INDEXES = 3


def _walk(node: Any) -> Iterator[tuple[str, Any]]:
    if isinstance(node, dict):
        for key, value in node.items():
            yield key, value
            yield from _walk(value)
    elif isinstance(node, list):
        for item in node:
            yield from _walk(item)


def _plan(conn: Connection[Any], sql: str) -> dict[str, Any]:
    plan: dict[str, Any] = json.loads(scalar(conn, f"EXPLAIN FORMAT=JSON {sql}"))
    return plan


def _access(plan: dict[str, Any]) -> dict[str, str]:
    return {
        v["table_name"]: v.get("access_type", "")
        for k, v in _walk(plan)
        if k == "table" and isinstance(v, dict) and "table_name" in v
    }


def test_q1_uses_index_without_filesort(root: Connection[Any]) -> None:
    plan = _plan(root, QUERIES[0])
    assert _access(plan)["orders"] in {"ref", "range"}, _access(plan)
    assert not any(k == "filesort" for k, _ in _walk(plan)), "Q1 still needs a filesort"


def test_q2_avoids_full_scan_of_orders(root: Connection[Any]) -> None:
    access = _access(_plan(root, QUERIES[1]))
    assert access["o"] in {"range", "ref"}, access
    assert access["c"] == "eq_ref", access


def test_no_index_spam(root: Connection[Any]) -> None:
    count = scalar(
        root,
        "SELECT COUNT(DISTINCT INDEX_NAME) FROM information_schema.STATISTICS "
        "WHERE TABLE_SCHEMA='perf' AND TABLE_NAME='orders' AND INDEX_NAME <> 'PRIMARY'",
    )
    assert count <= MAX_SECONDARY_INDEXES, f"{count} secondary indexes: every index slows writes"
