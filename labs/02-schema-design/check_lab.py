"""Lab 2 checker: the shopvn schema meets the specification in the lab README."""

from __future__ import annotations

from collections.abc import Iterator
from typing import Any

import pymysql
import pytest
from pymysql.connections import Connection

from lablib import connect, scalar

TABLES = ("customers", "products", "orders", "order_items")
VI_COLLATION = "utf8mb4_uca1400_vietnamese_ai_ci"
FOREIGN_KEYS = {
    ("orders", "customer_id", "customers"),
    ("order_items", "order_id", "orders"),
    ("order_items", "product_id", "products"),
}


@pytest.fixture
def shop() -> Iterator[Connection[Any]]:
    conn = connect(database="shopvn")
    conn.autocommit(False)
    yield conn
    conn.rollback()
    conn.close()


def _rows(conn: Connection[Any], sql: str) -> list[tuple[Any, ...]]:
    with conn.cursor() as cur:
        cur.execute(sql)
        return list(cur.fetchall())


@pytest.mark.parametrize("table", TABLES)
def test_tables_are_innodb_with_primary_key(shop: Connection[Any], table: str) -> None:
    engine = scalar(
        shop,
        "SELECT ENGINE FROM information_schema.TABLES "
        "WHERE TABLE_SCHEMA='shopvn' AND TABLE_NAME=%s",
        (table,),
    )
    assert engine == "InnoDB", f"{table}: missing or not InnoDB"
    pk = scalar(
        shop,
        "SELECT COUNT(*) FROM information_schema.TABLE_CONSTRAINTS WHERE TABLE_SCHEMA='shopvn' "
        "AND TABLE_NAME=%s AND CONSTRAINT_TYPE='PRIMARY KEY'",
        (table,),
    )
    assert pk == 1, f"{table}: no primary key"


def test_foreign_keys(shop: Connection[Any]) -> None:
    rows = _rows(
        shop,
        "SELECT TABLE_NAME, COLUMN_NAME, REFERENCED_TABLE_NAME FROM "
        "information_schema.KEY_COLUMN_USAGE WHERE TABLE_SCHEMA='shopvn' "
        "AND REFERENCED_TABLE_NAME IS NOT NULL",
    )
    assert {tuple(r) for r in rows} >= FOREIGN_KEYS


def test_unique_email(shop: Connection[Any]) -> None:
    rows = _rows(
        shop,
        "SELECT INDEX_NAME FROM information_schema.STATISTICS WHERE TABLE_SCHEMA='shopvn' "
        "AND TABLE_NAME='customers' AND COLUMN_NAME='email' AND NON_UNIQUE=0 AND SEQ_IN_INDEX=1",
    )
    assert rows, "customers.email must be unique"


def test_vietnamese_collation_on_names(shop: Connection[Any]) -> None:
    for table, column in (("customers", "full_name"), ("products", "name")):
        collation = scalar(
            shop,
            "SELECT COLLATION_NAME FROM information_schema.COLUMNS WHERE TABLE_SCHEMA='shopvn' "
            "AND TABLE_NAME=%s AND COLUMN_NAME=%s",
            (table, column),
        )
        assert collation == VI_COLLATION, f"{table}.{column} uses {collation}"


def test_money_is_exact(shop: Connection[Any]) -> None:
    types = _rows(
        shop,
        "SELECT TABLE_NAME, COLUMN_NAME, DATA_TYPE FROM information_schema.COLUMNS "
        "WHERE TABLE_SCHEMA='shopvn' AND COLUMN_NAME LIKE '%price%'",
    )
    assert types, "no price columns found"
    for table, column, data_type in types:
        assert data_type in {"decimal", "bigint", "int"}, f"{table}.{column} is {data_type}"


def test_vietnamese_order_and_tone_insensitive_search(shop: Connection[Any]) -> None:
    with shop.cursor() as cur:
        cur.executemany(
            "INSERT INTO customers (email, full_name) VALUES (%s, %s)",
            [
                ("an@example.com", "Nguyễn Văn An"),
                ("dung@example.com", "Dũng"),
                ("dao@example.com", "Đào"),
            ],
        )
        # Tone marks are ignored, case too ...
        cur.execute("SELECT COUNT(*) FROM customers WHERE full_name = 'NGUYÊN VĂN AN'")
        assert cur.fetchone() == (1,)
        # ... while Đ is its own letter after D in the Vietnamese alphabet.
        cur.execute(
            "SELECT full_name FROM customers WHERE email IN ('dung@example.com', "
            "'dao@example.com') ORDER BY full_name"
        )
        assert [r[0] for r in cur.fetchall()] == ["Dũng", "Đào"]


def test_check_constraint_on_quantity(shop: Connection[Any]) -> None:
    with shop.cursor() as cur:
        cur.execute(
            "INSERT INTO customers (email, full_name) VALUES ('an@example.com', 'Nguyễn Văn An')"
        )
        cur.execute("INSERT INTO products (sku, name, price_vnd) VALUES ('CF-1', 'Cà phê', 45000)")
        product_id = cur.lastrowid
        customer = scalar(shop, "SELECT id FROM customers WHERE email = 'an@example.com'")
        cur.execute("INSERT INTO orders (customer_id) VALUES (%s)", (customer,))
        order_id = cur.lastrowid
        with pytest.raises(pymysql.MySQLError):
            cur.execute(
                "INSERT INTO order_items (order_id, product_id, quantity, unit_price_vnd) "
                "VALUES (%s, %s, 0, 45000)",
                (order_id, product_id),
            )
