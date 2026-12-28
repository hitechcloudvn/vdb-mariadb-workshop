> [English](README.md) | **Tiếng Việt**

# Lab 4 — MariaDB Vector + embedding tiếng Việt (RAG)

**Mục tiêu:** lưu embedding trong cột `VECTOR` có chỉ mục vector và truy xuất các tài liệu gần nhất
với câu hỏi.

**Thời lượng:** 45 phút · **Máy chủ:** vector — MariaDB **11.8** (`127.0.0.1:3308` qua
`docker compose --profile lab4 up -d`, hoặc một instance vDB MariaDB 11.8)

> vDB MariaDB cung cấp 11.8 LTS, 11.4 LTS và 10.11 LTS; MariaDB Vector cần bản 11.8.

## Các bước

1. Nạp dữ liệu: `python labs/lablib.py seed labs/04-vector-rag` — bảng `rag.kb_source` gồm sáu
   tài liệu tiếng Việt và embedding mẫu 4 chiều trong cột `emb_json`.
2. Tạo `rag.kb_docs (id, title, body, embedding VECTOR(4) NOT NULL)` với
   `VECTOR INDEX (embedding) M=8 DISTANCE=cosine`.
3. Chép dữ liệu: `VEC_FromText(emb_json)` chuyển mảng JSON thành vector.
4. Truy vấn các tài liệu gần nhất:
   ```sql
   SELECT title FROM rag.kb_docs
   ORDER BY VEC_DISTANCE_COSINE(embedding, VEC_FromText('[0.92,0.12,0.02,0.01]')) LIMIT 2;
   ```
5. Kiểm tra: `labs/04-vector-rag/check.sh`

## Nâng cao: embedding thật

Vector mẫu giúp bài lab cho kết quả cố định. Để có embedding tiếng Việt thật, hãy gọi cổng AI
HiTechCloud tương thích OpenAI (`https://ai-hub.hitechcloud.vn/gateway/v1/embeddings`, khoá lấy tại
<https://ai-hub.hitechcloud.vn>; xem danh sách mô hình bằng `GET /models` — ở đây không cố định tên
mô hình) và dùng đúng số chiều của mô hình trong `VECTOR(n)`. Bộ khởi tạo đầy đủ có chia đoạn tiếng
Việt, tìm kiếm lai và trích dẫn nguồn:
[vdb-mariadb-vector-rag-vi](https://github.com/hitechcloudvn/vdb-mariadb-vector-rag-vi).

Lời giải tham khảo: [solution/solution.vector.sql](solution/solution.vector.sql).
