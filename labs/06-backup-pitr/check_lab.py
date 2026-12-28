"""Lab 6 checker: the ledger is restored to the moment just before the accident."""

from __future__ import annotations

from typing import Any

from pymysql.connections import Connection

from lablib import scalar


def test_all_rows_before_the_accident_are_back(root: Connection[Any]) -> None:
    assert scalar(root, "SELECT COUNT(*) FROM ledger.entries") == 120


def test_rows_written_after_the_backup_are_back(root: Connection[Any]) -> None:
    count = scalar(root, "SELECT COUNT(*) FROM ledger.entries WHERE note LIKE 'after-backup-%'")
    assert count == 20, "restore the dump AND replay the binary log up to the accident"


def test_amounts_are_intact(root: Connection[Any]) -> None:
    assert scalar(root, "SELECT SUM(amount_vnd) FROM ledger.entries") == 5_050_000 + 210
