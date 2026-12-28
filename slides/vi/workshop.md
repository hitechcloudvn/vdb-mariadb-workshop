---
marp: true
lang: vi
title: AI agent (MCP) + MariaDB — Workshop
paginate: true
footer: "CC BY 4.0 · HiTechCloud · Không phải tài liệu chính thức của MariaDB Foundation / MariaDB plc"
---

# AI agent (MCP) + MariaDB

### Workshop thực hành cho startup AI Việt Nam

6 bài lab · từ tài khoản MCP an toàn tới RAG tiếng Việt, mở rộng và khôi phục dữ liệu

<!-- Ghi chú người dẫn: giới thiệu bản thân, mục tiêu buổi học, kiểm tra mọi người đã chạy được docker compose. -->

---

## Hôm nay chúng ta làm gì

1. Kết nối agent với MariaDB qua **MCP chính thức** — tài khoản quyền tối thiểu
2. Thiết kế lược đồ cùng agent — **bộ kiểm tra quyết định**
3. Tìm truy vấn chậm và tối ưu chỉ mục
4. **MariaDB Vector** + embedding tiếng Việt cho RAG
5. Chuẩn bị mở rộng: replica, connection pool, HA
6. Sao lưu và khôi phục theo thời điểm (PITR)

Mỗi lab: `seed.sql` → bạn làm → `check.sh` báo **đạt / chưa đạt**

---

## Lưu ý trước khi bắt đầu

- Đây là dự án độc lập của HiTechCloud, **không** được MariaDB Foundation hay MariaDB plc bảo trợ
- Mọi container trong workshop là **dùng một lần** — không đưa dữ liệu thật vào
- Mật khẩu đặt trong `.env`, không commit
- Bạn có thể dùng container cục bộ **hoặc** một instance vDB MariaDB (10.11 / 11.4 / 11.8 LTS)

---

## Chuẩn bị môi trường

```bash
git clone https://github.com/hitechcloudvn/vdb-mariadb-workshop.git
cd vdb-mariadb-workshop
cp .env.example .env          # đổi mật khẩu
set -a; . ./.env; set +a
docker compose up -d --wait   # MariaDB 11.4
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
```

---

# Lab 1 · MCP + quyền tối thiểu

---

## MCP là gì, vì sao cần cẩn thận

- **Model Context Protocol**: chuẩn để agent gọi "công cụ" — ở đây là truy vấn cơ sở dữ liệu
- Plugin AI chính thức của MariaDB: skill + máy chủ MCP trong `mariadb-shell`
  - `github.com/mariadb/ai-plugins`
- Agent có thể làm điều bạn không ngờ tới → **ranh giới an toàn là tài khoản DB**, không phải prompt
- Máy chủ Python cũ `MariaDB/mcp` đã ngừng phát triển — dùng plugin chính thức

---

## Cài đặt

```text
# Claude Code
/plugin marketplace add mariadb/ai-plugins
/plugin install dev@mariadb

# Codex
codex plugin marketplace add mariadb/ai-plugins
codex plugin add dev@mariadb

# Cấu hình một lần
mariadb-shell -- mcp setup
```

Mật khẩu nằm trong kho bí mật của shell, không nằm trong file cấu hình.

---

## Tài khoản cho agent

```sql
CREATE USER 'mcp_reader'@'%' IDENTIFIED BY '…'
  WITH MAX_USER_CONNECTIONS 5 MAX_STATEMENT_TIME 10;
GRANT SELECT, SHOW VIEW ON startup.* TO 'mcp_reader'@'%';
```

- Chỉ đọc, chỉ một schema, giới hạn kết nối và thời gian chạy
- Trên vDB: thêm danh sách IP được phép + TLS với CA từ cổng khách hàng

→ `labs/01-mcp-least-privilege` · kiểm tra bằng `check.sh`

---

# Lab 2 · Thiết kế lược đồ cùng agent

---

## Agent đề xuất, con người duyệt

- Đưa **đặc tả** rõ ràng: bảng, khoá, ràng buộc, collation
- Yêu cầu agent **đề xuất DDL trước**, chưa chạy
- Soát: kiểu tiền tệ (`DECIMAL`, không `FLOAT`), khoá ngoại, `ON DELETE`, chỉ mục
- `utf8mb4_uca1400_vietnamese_ai_ci`: thứ tự chữ cái tiếng Việt, bỏ qua thanh điệu (`nguyên` = `Nguyễn`)
- Tìm kiếm không dấu hoàn toàn (`pho` = `phở`): `utf8mb4_uca1400_ai_ci`
- Bộ kiểm tra tự động là "trọng tài"

→ `labs/02-schema-design`

---

# Lab 3 · Truy vấn chậm & chỉ mục

---

## Đọc kế hoạch thực thi

```sql
EXPLAIN FORMAT=JSON
SELECT id, total_vnd FROM perf.orders
WHERE customer_id = 42 AND status = 'paid'
ORDER BY created_at DESC LIMIT 10;
```

- `access_type: ALL` → quét toàn bảng
- `filesort` → sắp xếp thêm một lượt
- Nguồn dữ liệu: `performance_schema` digest, slow query log

---

## Quy tắc chỉ mục ghép

1. Cột **so sánh bằng** trước (`customer_id`, `status`)
2. Sau đó cột **ORDER BY** (`created_at`) — hoặc **một** cột khoảng
3. Không thêm chỉ mục tràn lan: mỗi chỉ mục tốn đĩa, RAM và thời gian ghi

Công cụ hỗ trợ: `vdb-mariadb-slow-query-advisor` (chỉ đọc, xuất báo cáo Markdown/JSON)

→ `labs/03-slow-queries`

---

# Lab 4 · MariaDB Vector + RAG tiếng Việt

---

## MariaDB Vector

- Kiểu `VECTOR(n)`, hàm `VEC_DISTANCE_COSINE`, `VEC_FromText`
- `VECTOR INDEX … M=8 DISTANCE=cosine` (đồ thị HNSW)
- Cần **MariaDB 11.8** — vDB MariaDB cung cấp 11.8 LTS, 11.4 LTS và 10.11 LTS
- Dữ liệu và vector nằm **cùng một chỗ**: giao dịch, phân quyền, sao lưu như mọi bảng khác

---

## Truy vấn láng giềng gần nhất

```sql
CREATE TABLE kb_docs (
  id INT PRIMARY KEY, title VARCHAR(200), body TEXT,
  embedding VECTOR(4) NOT NULL,
  VECTOR INDEX (embedding) M=8 DISTANCE=cosine);

SELECT title FROM kb_docs
ORDER BY VEC_DISTANCE_COSINE(embedding, VEC_FromText('[0.92,0.12,0.02,0.01]'))
LIMIT 3;
```

---

## Embedding tiếng Việt thật

- Cổng AI HiTechCloud tương thích OpenAI: `/embeddings`, `/chat/completions`, `/rerank`
- Không viết cứng tên mô hình — xem `GET /models`
- Chuẩn hoá NFC, tách câu đúng tiếng Việt trước khi chia đoạn
- Tìm kiếm lai: vector + FULLTEXT (không phân biệt dấu) → trích dẫn nguồn
- Bộ khởi tạo: `hitechcloudvn/vdb-mariadb-vector-rag-vi`

→ `labs/04-vector-rag`

---

# Lab 5 · Chuẩn bị mở rộng

---

## Replica, pool, HA

- **Replica GTID**: `CHANGE MASTER TO … MASTER_USE_GTID=slave_pos`
- Ghi → primary; báo cáo/tìm kiếm → replica (có độ trễ nhỏ)
- **Pool nhỏ** mỗi tiến trình + timeout + thử lại khi chuyển đổi dự phòng
- vDB MariaDB: Single node · Primary + 1 Replica (tự động failover) · Cluster 3 node · thêm read replica · VPC riêng

→ `labs/05-scale-replicas`

---

# Lab 6 · Sao lưu & PITR

---

## Dump + binlog = về đúng thời điểm

1. `mariadb-dump --single-transaction --master-data=2`
2. Sự cố: `DELETE` thiếu `WHERE`
3. Tìm vị trí sự cố trong binlog (`SHOW BINLOG EVENTS`)
4. Khôi phục dump → phát lại binlog tới **ngay trước** sự cố

> Bản sao lưu chưa từng thử khôi phục chỉ là một niềm hy vọng.

→ `labs/06-backup-pitr`

---

## Tổng kết

- Agent mạnh nhất khi **quyền hẹp** và **kiểm chứng tự động**
- Dữ liệu, vector, quyền, sao lưu — cùng một cơ sở dữ liệu quen thuộc
- Tối ưu dựa trên `EXPLAIN`, không dựa trên cảm giác
- Tài liệu: README từng lab · hướng dẫn người dẫn · `docs/`

**Cảm ơn!** Câu hỏi?
