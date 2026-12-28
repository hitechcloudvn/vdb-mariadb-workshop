-- Lab 3 seed: 50 000 orders and no secondary indexes.
-- Uses the Sequence engine (bundled with MariaDB) to generate rows.
DROP DATABASE IF EXISTS perf;
CREATE DATABASE perf CHARACTER SET utf8mb4 COLLATE utf8mb4_uca1400_vietnamese_ai_ci;
-- seq_1_to_N (Sequence engine) tables resolve in the current database.
USE perf;
CREATE TABLE perf.customers (
  id INT UNSIGNED NOT NULL PRIMARY KEY,
  full_name VARCHAR(120) NOT NULL,
  province VARCHAR(60) NOT NULL
) ENGINE=InnoDB;
INSERT INTO perf.customers (id, full_name, province)
SELECT seq, CONCAT('Khách hàng ', seq), ELT(1 + seq % 5, 'Hà Nội', 'TP. Hồ Chí Minh', 'Đà Nẵng', 'Hải Phòng', 'Cần Thơ')
FROM seq_1_to_5000;
CREATE TABLE perf.orders (
  id INT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY,
  customer_id INT UNSIGNED NOT NULL,
  status VARCHAR(16) NOT NULL,
  total_vnd BIGINT UNSIGNED NOT NULL,
  created_at DATETIME NOT NULL
) ENGINE=InnoDB;
INSERT INTO perf.orders (customer_id, status, total_vnd, created_at)
SELECT 1 + seq % 5000, ELT(1 + seq % 4, 'new', 'paid', 'shipped', 'cancelled'), (seq % 97) * 10000,
       '2026-01-01' + INTERVAL seq MINUTE
FROM seq_1_to_50000;
ANALYZE TABLE perf.customers, perf.orders;
