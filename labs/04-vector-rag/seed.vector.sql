-- Lab 4 seed (MariaDB 11.8): a tiny knowledge base with toy 4-dimensional embeddings.
-- Dimensions roughly mean: [food, travel, weather, technology]. Real embeddings come from a model.
DROP DATABASE IF EXISTS rag;
CREATE DATABASE rag CHARACTER SET utf8mb4 COLLATE utf8mb4_uca1400_vietnamese_ai_ci;
CREATE TABLE rag.kb_source (
  id INT UNSIGNED PRIMARY KEY,
  title VARCHAR(200) NOT NULL,
  body TEXT NOT NULL,
  emb_json VARCHAR(200) NOT NULL
);
INSERT INTO rag.kb_source VALUES
  (1, 'Phở bò', 'Nước dùng phở bò được ninh từ xương bò với gừng nướng, hành nướng và hoa hồi.', '[0.95, 0.10, 0.02, 0.01]'),
  (2, 'Bánh mì', 'Bánh mì Việt Nam có vỏ giòn, ruột xốp, nhân pa-tê, chả lụa và dưa góp.', '[0.90, 0.15, 0.01, 0.02]'),
  (3, 'Vịnh Hạ Long', 'Vịnh Hạ Long ở Quảng Ninh có gần 2.000 hòn đảo đá vôi.', '[0.05, 0.95, 0.10, 0.01]'),
  (4, 'Mùa mưa ở miền Nam', 'Miền Nam có mùa mưa từ khoảng tháng Năm đến tháng Mười Một.', '[0.02, 0.20, 0.95, 0.01]'),
  (5, 'MariaDB Vector', 'MariaDB 11.8 có kiểu VECTOR, hàm VEC_DISTANCE_COSINE và chỉ mục VECTOR.', '[0.01, 0.02, 0.01, 0.98]'),
  (6, 'Đà Lạt', 'Đà Lạt ở độ cao khoảng 1.500 mét, khí hậu mát mẻ quanh năm.', '[0.05, 0.80, 0.50, 0.01]');
