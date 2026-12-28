-- Run this AFTER taking your backup: normal work, then an accident.
INSERT INTO ledger.entries (note, amount_vnd) SELECT CONCAT('after-backup-', seq), seq FROM seq_1_to_20;
-- The accident: a DELETE without the intended WHERE clause.
DELETE FROM ledger.entries;
