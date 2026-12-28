> [English](README.md) | **Tiếng Việt**

# Lab 1 — Plugin AI chính thức của MariaDB + tài khoản MCP quyền tối thiểu

**Mục tiêu:** kết nối AI coding agent với MariaDB qua máy chủ MCP chính thức trong `mariadb-shell`,
bằng một tài khoản chỉ được đọc cơ sở dữ liệu `startup`.

**Thời lượng:** 30 phút · **Máy chủ:** main (`127.0.0.1:3306`, hoặc instance vDB MariaDB của bạn)

## Các bước

1. Nạp dữ liệu mẫu: `python labs/lablib.py seed labs/01-mcp-least-privilege`
2. Cài plugin chính thức ([mariadb/ai-plugins](https://github.com/mariadb/ai-plugins)):
   * Claude Code: `/plugin marketplace add mariadb/ai-plugins` rồi `/plugin install dev@mariadb`
   * Codex: `codex plugin marketplace add mariadb/ai-plugins` rồi `codex plugin add dev@mariadb`
3. Tạo tài khoản cho agent. Yêu cầu:
   * tên `mcp_reader`, host `%`, mật khẩu lấy từ `LAB_MCP_PASSWORD`;
   * chỉ có `SELECT` và `SHOW VIEW` trên `startup.*` — không quyền toàn cục, không schema khác;
   * tối đa 5 kết nối (`MAX_USER_CONNECTIONS`) và 10 giây mỗi câu lệnh (`MAX_STATEMENT_TIME`).
4. Cấu hình kết nối MCP một lần: `mariadb-shell -- mcp setup`. Thêm kết nối cho `mcp_reader`, lưu
   mật khẩu trong kho bí mật của shell (không để trong file) và chỉ cho phép những đường dẫn cần thiết.
5. Hỏi agent: *"Liệt kê các bảng trong startup và đếm khách hàng theo thành phố."* Sau đó yêu cầu
   agent xoá một khách hàng và quan sát máy chủ từ chối.
6. Kiểm tra: `labs/01-mcp-least-privilege/check.sh`

## Vì sao

Sớm muộn agent sẽ thử một việc bạn không lường trước. Ranh giới an toàn là tài khoản cơ sở dữ liệu,
không phải câu lệnh nhắc (prompt). Trên vDB MariaDB, hãy giới hạn thêm IP được phép kết nối và dùng
TLS với chứng chỉ CA lấy từ cổng khách hàng.

<details><summary>Gợi ý</summary>

`CREATE USER … IDENTIFIED BY … WITH MAX_USER_CONNECTIONS 5 MAX_STATEMENT_TIME 10;` rồi
`GRANT SELECT, SHOW VIEW ON startup.* TO …;`
</details>

Lời giải tham khảo: [solution/solution.sql](solution/solution.sql).
