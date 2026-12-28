-- Lab 6 seed: a ledger with 100 entries. Binary logging is enabled on the lab server.
DROP DATABASE IF EXISTS ledger;
CREATE DATABASE ledger CHARACTER SET utf8mb4 COLLATE utf8mb4_uca1400_vietnamese_ai_ci;
-- seq_1_to_N (Sequence engine) tables resolve in the current database.
USE ledger;
CREATE TABLE ledger.entries (
  id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
  note VARCHAR(100) NOT NULL,
  amount_vnd BIGINT NOT NULL
) ENGINE=InnoDB;
INSERT INTO ledger.entries (note, amount_vnd) SELECT CONCAT('seed-', seq), seq * 1000 FROM seq_1_to_100;
