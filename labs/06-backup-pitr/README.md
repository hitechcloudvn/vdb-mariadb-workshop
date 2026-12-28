> **English** | [Tiếng Việt](README.vi.md)

# Lab 6 — Backup and point-in-time recovery (PITR) basics

**Goal:** take a consistent backup, survive an accidental `DELETE`, and restore the data to the
moment just before the accident using the binary log.

**Time:** 45 minutes · **Server:** main (binary logging is on in `compose.yaml`)

## Steps

1. Seed (100 entries): `python labs/lablib.py seed labs/06-backup-pitr`
2. Take a full logical backup that records the binlog coordinates:
   `docker exec -e MYSQL_PWD=… mdbw-db sh -c 'mariadb-dump -uroot --single-transaction --master-data=2 --databases ledger > /tmp/ledger-full.sql'`
3. Run [incident.sql](incident.sql): 20 new entries, then a `DELETE` without `WHERE`.
4. Find where the accident starts: `SHOW BINLOG EVENTS IN '<file>' FROM <pos>` → the `Gtid` event
   just before `Delete_rows`.
5. Restore the dump, then replay the binlog from the backup position up to (not including) the
   accident: `mariadb-binlog --database=ledger --start-position=… --stop-position=… <file> | mariadb`
6. Check: `labs/06-backup-pitr/check.sh` — 120 entries must be back.

## Discussion

* A dump alone loses everything written after it; the binlog closes the gap.
* `mariadb-backup` (physical) is faster for large data; the PITR idea is the same.
* Practise restores regularly — an untested backup is a hope, not a backup.
* On vDB MariaDB, backups are handled by HiTechCloud with a retention of 7 days (included), 14 or
  30 days, chosen in the customer portal.

Reference solution: [solution/solve.py](solution/solve.py).
