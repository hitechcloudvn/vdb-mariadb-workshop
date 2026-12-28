> [English](prerequisites.md) | **Tiếng Việt**

# Chuẩn bị trước

Vui lòng chuẩn bị **trước** buổi workshop (≈ 20 phút, cần internet):

* Máy tính có từ 8 GB RAM, Docker kèm Compose v2, Git, Python 3.10+.
* Tải sẵn image: `docker pull mariadb:11.4 && docker pull mariadb:11.8`.
* Một AI coding agent hỗ trợ plugin/MCP (ví dụ Claude Code hoặc Codex) và plugin AI chính thức của
  MariaDB: <https://github.com/mariadb/ai-plugins>.
* Tuỳ chọn, cho lab 4 với embedding thật: khoá cổng AI HiTechCloud (<https://ai-hub.hitechcloud.vn>).
* Tuỳ chọn: một instance vDB MariaDB (đặt mua tại <https://my.hitechcloud.vn>) thay cho container
  cục bộ. Dùng một cơ sở dữ liệu riêng cho workshop.

Kiểm tra nhanh:

```bash
cp .env.example .env && set -a && . ./.env && set +a
docker compose up -d --wait
python -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt
python labs/lablib.py seed labs/01-mcp-least-privilege   # in ra "ran …/seed.sql"
```

Kiến thức: SQL cơ bản (SELECT, JOIN, CREATE TABLE). Không cần kinh nghiệm quản trị MariaDB.
