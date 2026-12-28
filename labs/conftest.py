"""pytest fixtures for lab checkers."""

from __future__ import annotations

from collections.abc import Iterator
from typing import Any

import pytest
from pymysql.connections import Connection

from lablib import connect


@pytest.fixture
def root() -> Iterator[Connection[Any]]:
    conn = connect("main")
    yield conn
    conn.close()
