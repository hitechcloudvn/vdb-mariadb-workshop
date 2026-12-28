"""Reference solution for lab 6: full backup, incident, point-in-time recovery.

Runs the MariaDB client tools inside the lab container (``LAB_CONTAINER``, default
``mdbw-db``) so nothing but Docker and Python is needed on the host.
"""

from __future__ import annotations

import os
import re
import subprocess
import sys
from pathlib import Path

LAB = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LAB.parent))

from lablib import connect, env, run_file  # noqa: E402

CONTAINER = os.environ.get("LAB_CONTAINER", "mdbw-db")
BACKUP = "/tmp/ledger-full.sql"
COORDINATES = re.compile(r"MASTER_LOG_FILE='([^']+)',\s*MASTER_LOG_POS=(\d+)")


def in_container(command: str, stdin: bytes | None = None) -> bytes:
    """Run a shell command in the lab container with the root password in MYSQL_PWD."""
    result = subprocess.run(
        [
            "docker",
            "exec",
            "-i",
            "-e",
            f"MYSQL_PWD={env('LAB_ROOT_PASSWORD')}",
            CONTAINER,
            "sh",
            "-c",
            command,
        ],
        input=stdin,
        check=True,
        capture_output=True,
    )
    return result.stdout


def take_backup() -> tuple[str, int]:
    """Consistent dump; --master-data=2 records the binlog coordinates as a comment."""
    in_container(
        f"mariadb-dump -uroot --single-transaction --master-data=2 --databases ledger > {BACKUP}"
    )
    header = in_container(f"head -n 40 {BACKUP}").decode()
    match = COORDINATES.search(header)
    if not match:
        raise SystemExit("binlog coordinates not found in the dump header")
    return match.group(1), int(match.group(2))


def accident_position(binlog: str, start: int) -> int:
    """Position of the GTID event that starts the transaction containing the DELETE."""
    conn = connect()
    try:
        with conn.cursor() as cur:
            cur.execute(f"SHOW BINLOG EVENTS IN '{binlog}' FROM {start}")
            events = cur.fetchall()
    finally:
        conn.close()
    transaction_start = start
    for _log, pos, event_type, _server, _end, _info in events:
        if event_type == "Gtid":
            transaction_start = int(pos)
        if str(event_type).startswith("Delete_rows"):
            return transaction_start
    raise SystemExit("no DELETE found in the binary log")


def restore(binlog: str, start: int, stop: int) -> None:
    in_container(f"mariadb -uroot < {BACKUP}")
    in_container(
        f"mariadb-binlog --database=ledger --start-position={start} --stop-position={stop} "
        f"$(dirname $(mariadb -uroot -N -e 'SELECT @@log_bin_basename'))/{binlog} | mariadb -uroot"
    )


def main() -> None:
    binlog, start = take_backup()
    print(f"backup taken at {binlog}:{start}")
    run_file(LAB / "incident.sql")
    stop = accident_position(binlog, start)
    print(f"replaying {binlog} from {start} to {stop} (just before the DELETE)")
    restore(binlog, start, stop)


if __name__ == "__main__":
    main()
