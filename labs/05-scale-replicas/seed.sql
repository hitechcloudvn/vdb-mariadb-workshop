-- Lab 5 seed (primary): application data that must reach the replica.
DROP DATABASE IF EXISTS appdata;
CREATE DATABASE appdata CHARACTER SET utf8mb4 COLLATE utf8mb4_uca1400_vietnamese_ai_ci;
CREATE TABLE appdata.events (
  id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(100) NOT NULL,
  created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
);
INSERT INTO appdata.events (name) VALUES ('đăng ký'), ('đăng nhập'), ('thanh toán');
DROP USER IF EXISTS 'repl'@'%';
