"""Lab 4 checker (MariaDB 11.8): vector table, vector index, nearest-neighbour search."""

from __future__ import annotations

from collections.abc import Iterator
from typing import Any

import pytest
from pymysql.connections import Connection

from lablib import connect, scalar

NEAREST = (
    "SELECT title FROM kb_docs ORDER BY VEC_DISTANCE_COSINE(embedding, VEC_FromText(%s)) LIMIT %s"
)


@pytest.fixture
def rag() -> Iterator[Connection[Any]]:
    conn = connect("vector", database="rag")
    yield conn
    conn.close()


def test_server_supports_vector(rag: Connection[Any]) -> None:
    version = str(scalar(rag, "SELECT VERSION()"))
    major, minor = (int(x) for x in version.split(".")[:2])
    assert (major, minor) >= (11, 8), f"MariaDB Vector needs 11.8, got {version}"


def test_table_has_vector_column_and_cosine_index(rag: Connection[Any]) -> None:
    ddl = _show_create(rag)
    assert "`embedding` vector(4) NOT NULL" in ddl, ddl
    assert "VECTOR KEY" in ddl and "cosine" in ddl, ddl


def _show_create(conn: Connection[Any]) -> str:
    with conn.cursor() as cur:
        cur.execute("SHOW CREATE TABLE kb_docs")
        row = cur.fetchone()
    assert row is not None
    return str(row[1])


def test_all_documents_loaded(rag: Connection[Any]) -> None:
    assert scalar(rag, "SELECT COUNT(*) FROM kb_docs") == 6


@pytest.mark.parametrize(
    ("query_vector", "expected"),
    [
        ("[0.92, 0.12, 0.02, 0.01]", {"Phở bò", "Bánh mì"}),
        ("[0.03, 0.10, 0.05, 0.99]", {"MariaDB Vector"}),
        ("[0.05, 0.90, 0.30, 0.01]", {"Vịnh Hạ Long", "Đà Lạt"}),
    ],
)
def test_nearest_neighbours(rag: Connection[Any], query_vector: str, expected: set[str]) -> None:
    with rag.cursor() as cur:
        cur.execute(NEAREST, (query_vector, len(expected)))
        titles = {str(r[0]) for r in cur.fetchall()}
    assert titles == expected
