-- Lab 1 seed: a small startup database the agent will be allowed to read.
DROP DATABASE IF EXISTS startup;
CREATE DATABASE startup CHARACTER SET utf8mb4 COLLATE utf8mb4_uca1400_vietnamese_ai_ci;
CREATE TABLE startup.customers (
  id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
  full_name VARCHAR(120) NOT NULL,
  city VARCHAR(60) NOT NULL
);
INSERT INTO startup.customers (full_name, city) VALUES
  ('Nguyễn Thị Mai', 'Hà Nội'), ('Trần Văn Bình', 'Đà Nẵng'), ('Lê Hoàng Phúc', 'Cần Thơ');
CREATE TABLE startup.invoices (
  id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
  customer_id INT UNSIGNED NOT NULL,
  amount_vnd BIGINT UNSIGNED NOT NULL
);
INSERT INTO startup.invoices (customer_id, amount_vnd) VALUES (1, 1500000), (2, 320000), (1, 89000);
CREATE DATABASE IF NOT EXISTS internal_hr;
DROP USER IF EXISTS 'mcp_reader'@'%';
